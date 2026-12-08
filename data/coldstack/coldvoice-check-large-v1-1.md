# Coldstack/coldvoice-check-large-v1.1

## Resumen

ColdVoice Check Large v1.1 es un clasificador de texto de 395,8 millones de parámetros desarrollado por ColdStack, afinado a partir de answerdotai/ModernBERT-large. Su tarea es detectar escritura generada por modelos de lenguaje y por herramientas comerciales de parafraseo (humanizers), con una calibración orientada a minimizar falsos positivos sobre prosa humana real, incluidos transcritos de habla y ensayos de hablantes no nativos de inglés. Se distribuye con licencia Apache-2.0 y solo soporta inglés.

El modelo resuelve un problema concreto: los detectores de texto IA suelen disparar falsos positivos sobre textos humanos atípicos (transcripciones, escritura no nativa) y fallan ante parafraseadores comerciales. ColdVoice Check Large v1.1 declara una AUROC de 0,99905 sobre un holdout estrictamente no visto de 4.261 documentos y una tasa de falsos positivos del 0,18% sobre 2.236 documentos humanos con el umbral alto recomendado (0,935021).

Es relevante porque ofrece una alternativa local y de código abierto a detectores comerciales como Pangram o GPTZero, con calibración publicada (temperature scaling con T = 2,630832) y umbrales operativos explícitos. No es un modelo generativo: es un clasificador binario de una sola etiqueta que emite un logit, transformable en probabilidad calibrada de escritura sintética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder, afinado para clasificación de secuencias) |
| Parametros totales | 395.832.321 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 768 tokens (max_length en el ejemplo de uso; contexto nativo de ModernBERT no confirmado en la informacion disponible) |
| Tipos de cuantizacion | no disponible para este checkpoint; existe una variante INT8 ONNX de 32,50 MB en el ecosistema ColdVoice |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 1,6 GB |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atención de tipo bidirectional y las optimizaciones propias de ModernBERT (RoPE, flash attention, capas alternas de atención local/global). Sobre esa base se añade una cabeza de clasificación de secuencias que produce un único logit para la tarea de detección de escritura IA. El checkpoint resultante tiene 395,8 millones de parámetros y se sirve mediante `AutoModelForSequenceClassification`.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables a un clasificador). La model card sí describe el proceso de calibración: temperature scaling escalar sobre el logit con T = 2,630832, y tres bandas operativas (humano por debajo de 0,25; señal mixta o incierta entre 0,25 y 0,935021; señal sintética fuerte por encima de 0,935021). El conjunto de evaluación se verificó sin solapamiento con los splits de entrenamiento y calibración mediante hash normalizado de documento, y cubre diez dominios humanos previos a 2022, transcritos de habla, ensayos ELLIPSE de no nativos, texto de modelos frontera de diciembre de 2026 y diez humanizers comerciales.

## Capacidades

- Clasificación binaria de texto como humano o generado por IA, con probabilidad calibrada.
- Detección de texto producido por modelos frontera recientes (recall declarado del 100% sobre 33 documentos de diciembre de 2026).
- Detección de parafraseo por herramientas comerciales de humanización (96,7% con umbral 0,50 y 90,3% estricto con 0,935 sobre 330 documentos).
- Detección a nivel de párrafo en documentos mixtos, para localizar párrafos IA incrustados en ensayos humanos.
- Baja tasa de falsos positivos sobre transcritos de habla y ensayos de hablantes no nativos (0,00% en ambos conjuntos declarados).
- Soporte de tool calling / function calling: no disponible (es un clasificador, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: calibración publicada y umbrales operativos documentados; no dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas editoriales: puntuar envíos de texto para marcar posibles contribuciones generadas por IA antes de revisión humana, usando el umbral 0,935021 para minimizar falsos positivos sobre autores legítimos.
- Verificación de originalidad en educación: aplicar el modelo párrafo a párrafo sobre ensayos para señalar fragmentos sospechosos, dado el recall declarado del 92% en documentos mixtos con un párrafo IA enterrado.
- Filtrado de spam y contenido sintético en foros: clasificar mensajes entrantes en tiempo real; el tamaño de 395,8 M de parámetros permite inferencia en CPU o GPU modesta dentro del propio backend.
- Auditoría de pipelines de generación: etiquetar grandes volúmenes de texto producido por un sistema propio para medir cuánto se detecta como sintético y calibrar políticas de publicación.
- Detección de parafraseo comercial: identificar textos pasados por humanizers antes de publicarlos en medios o repositorios académicos, donde el modelo declara 90,3% estricto sobre diez herramientas.
- Investigación sobre detección de IA: usar el checkpoint como baseline reproducible con calibración documentada y umbrales fijos para comparar contra otros detectores en estudios académicos.
- Preprocesado de datasets: limpiar corpus de entrenamiento eliminando muestras generadas por IA antes de usarlos en otros proyectos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un holdout estrictamente no visto (5.124 documentos, verificado por hash normalizado):

| Conjunto de evaluacion | Documentos | Resultado |
|---|---|---|
| Holdout multi-dominio bloqueado (AUROC) | 4.261 | 0,99905 AUROC (99,34% balanced accuracy) |
| Falsos positivos humanos (>= 0,935) | 2.236 | 0,18% (4 / 2.236) |
| Transcritos de habla humana (pre-2022) FPR | 336 | 0,00% (0 / 336) |
| Ensayos de no nativos ELLIPSE FPR | 500 | 0,00% (0 / 500) |
| Recall sobre IA frontera (dic. 2026) | 33 | 100,0% |
| 10 humanizers comerciales (>= 0,50 / >= 0,935) | 330 | 96,7% / 90,3% estricto |
| StealthGPT | 33 | 97,0% (vs. Pangram 20,4%, GPTZero 38,6%) |
| UndetectedGPT | 33 | 90,9% (vs. Pangram 15,6%, GPTZero 28,2%) |
| Rephrasy | 33 | 90,9% (vs. Pangram 3,0%) |
| Ensayos mixtos de 5 párrafos (nivel párrafo) | 25 | 92,0% recall estricto; 84,0% pinpoint exacto; 0,8% FPR en párrafos humanos |

Las cifras de detectores comerciales se citan del benchmark público AI Humanizer Benchmark (CC-BY-4.0, ciclo de diciembre de 2026) y no implican afiliación con esos proveedores. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,8 GB de pesos, más overhead de activaciones y tokenizer; en la práctica cabe en cualquier GPU con 2 GB o más.
- En FP32: alrededor de 1,6 GB de pesos, también holgado en GPUs de consumo.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; cualquier GPU moderna sirve, ya que el cuello de botella no es el modelo.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas actuales e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime (existe una variante INT8 de 32,50 MB para navegador), y servidores propios sobre PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 395,8 M de parámetros y contexto de 768 tokens se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Check Large v1.1 | 395,8 M | 768 tokens (uso documentado) | Detección de texto IA | Apache-2.0 | Hugging Face |
| Pangram (comercial) | no disponible | no disponible | Detección de texto IA | propietaria | API comercial |
| GPTZero (comercial) | no disponible | no disponible | Detección de texto IA | propietaria | API comercial |
| ModernBERT-large (base) | 395 M aprox. | no disponible | Encoder general | Apache-2.0 | Hugging Face |

La comparación con Pangram y GPTZero se limita a los datos citados en la model card (recall sobre StealthGPT, UndetectedGPT y Rephrasy); no hay información pública sobre sus arquitecturas ni parámetros. Frente a ModernBERT-large, la diferencia es el afinado específico para detección y la calibración publicada.

## Limitaciones y advertencias

- Los resultados son señales probabilísticas de escritura, no prueba de autoría; la propia model card prohíbe usarlos como evidencia única en decisiones académicas, legales o laborales.
- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado.
- El contexto de uso documentado es de 768 tokens; textos más largos se truncan salvo que se segmenten manualmente.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de calibración fuera de distribución: textos humanos muy atípicos o estilos emergentes pueden caer en la banda mixta.
- Los benchmarks son autoinformados por el autor; no se han publicado evaluaciones independientes en la información disponible.
- Las cifras de humanizers comerciales proceden de un benchmark de terceros (CC-BY-4.0) y pueden no ser directamente comparables entre detectores.
- El umbral 0,935021 está calibrado para el checkpoint v1.1; recalibrar si se usa una variante cuantizada o el modelo ONNX.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE por términos de atribución y marcas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/coldvoice-check-large-v1.1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Variante navegador INT8 ONNX: https://huggingface.co/Coldstack/coldvoice-check-browser-v1.1
- Adaptador rewriter GGUF: https://huggingface.co/Coldstack/coldvoice-rewrite-v2-9b
- ColdStack: https://coldstack.dev
- ColdVoice: https://coldstack.dev/voice
- Repositorio GitHub: https://github.com/coldstack-dev/coldstack
- AI Humanizer Benchmark: https://github.com/ai-humanizer-benchmark/ai-humanizer-benchmark
