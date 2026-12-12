# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit

## Resumen

Bilge-9B-base en formato MLX 4-bit es una conversión comunitaria del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del gobierno turco). El modelo original es un transformer denso de 9.031 millones de parámetros entrenado desde cero para generación de texto libre (completado), sin plantilla de chat ni afinado instructivo, con foco principal en turco e inglés. Esta versión concreta la publica mesutfelat, que se identifica como Lead AI Architect en Nokia y realiza la conversión a título personal, sin vinculación oficial con TÜBİTAK.

La relevancia de esta ficha está en que se trata de una de las primeras conversiones cuantizadas a 4 bits para MLX de un modelo base turco de tamaño medio-alto, con un informe de evaluación reproducible sobre tareas en turco (perplejidad, QA extractiva y clasificación de noticias). El autor documenta con detalle el proceso de cuantización, las métricas de degradación frente a bf16 y las condiciones de medición de velocidad en Apple Silicon, lo que permite evaluar el coste real de usar 4 bits en lugar de precisión completa.

El resultado es un artefacto de 5,08 GB de pesos que cabe en Macs con memoria unificada de 16 GB o más, con una velocidad de decodificación medida de unos 20-25 tokens/s en un M3 Max. No es un modelo listo para producción conversacional: al ser un modelo base sin chat template, requiere prompts de completado y no sigue instrucciones de forma fiable sin un proceso de afinado posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, según tags del repo) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (rope_theta = 1.000.000, longitud máxima no declarada) |
| Tipos de cuantización | 4-bit affine con grupos de 64 pesos, escala y sesgo en bfloat16; embeddings y cabeza de salida también a 4 bits; pesos de normalización en bfloat16 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX), 5,08 GB decimales, 4,50 bits por parámetro original |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer denso de aproximadamente 9.000 millones de parámetros. Los tags del repositorio lo etiquetan como "qwen3", lo que sugiere que la arquitectura sigue el diseño de la familia Qwen3 (atención con RoPE, capas de normalización RMSNorm y proyecciones estándar de atención y MLP). El valor de `rope_theta` es 1.000.000, coherente con contextos largos, aunque la longitud máxima de contexto no se declara en la información disponible.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo se describe explícitamente como "pretrained text completion model", es decir, sin afinado instructivo ni plantilla de chat. La conversión a MLX cuantiza las proyecciones del transformer, los embeddings de tokens y la cabeza de salida a 4 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16), dejando las normalizaciones en bfloat16. El autor partió de la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo original y copió `rope_theta` a nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1.

## Capacidades

- Generación de texto libre y completado de secuencias en turco e inglés.
- Razonamiento básico de lenguaje derivado del preentrenamiento (sin afinado instructivo).
- Capacidad de responder preguntas extractivas sobre pasajes, según la evaluación del autor (QA exact match 50,37 sobre 100).
- Clasificación de textos cortos (el autor evalúa clasificación de noticias con 90,25 de precisión).
- No dispone de plantilla de chat: no soporta conversaciones multi-turno nativas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo thinking.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.

## Casos de uso

- Completado de texto en turco para asistentes de escritura: el modelo puede continuar frases y párrafos en turco con calidad razonable, útil en editores que necesitan sugerencias de autocompletado sin depender de APIs externas.
- Evaluación de técnicas de cuantización en Apple Silicon: sirve como caso de estudio reproducible para medir la degradación de perplejidad (27,45 frente a 20,79 en bf16) y el impacto en tareas downstream al pasar a 4 bits en MLX.
- Clasificación de noticias en turco: con prompts few-shot (5 demostraciones) alcanza 90,25 de precisión en el conjunto trmteb/news-cat, adecuado para pipelines de etiquetado de contenidos periodísticos.
- Extracción de respuestas sobre documentos: en QA extractiva sobre TurHistQuadRetrieval obtiene 50,37 de exact match y 72,27 de F1 de palabra, útil para sistemas de búsqueda de respuestas en corpus turcos.
- Investigación lingüística sobre modelos turcos: permite estudiar el comportamiento de un modelo base entrenado específicamente para turco en tareas de perplejidad y generación controlada.
- Prototipado local en Mac: con 5,08 GB de pesos y 5,70 GB de pico de asignación MLX, se puede ejecutar en portátiles Apple Silicon para experimentos de generación sin GPU dedicada.
- Generación de datos sintéticos en turco: el modelo puede producir continuaciones de texto para aumentar corpus de entrenamiento, siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

El autor publica una evaluación en turco comparando esta conversión 4-bit con el mismo modelo en bf16, ejecutada en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1.

| Métrica | Este modelo (4-bit) | bf16 | Cambio [IC 95%] |
|:---|---:|---:|---:|
| Perplejidad (menor es mejor) | 27,45 | 20,79 | +32,02% [31,03; 33,00] |
| QA exact match | 50,37 | 53,24 | -2,87 [-6,00; 0,13] |
| QA F1 de palabra | 72,27 | 75,36 | -3,09 [-4,71; -1,48] |
| Precisión en noticias | 90,25 | 89,00 | +1,25 [-0,50; 3,00] |

Datos adicionales de la evaluación:

- KL medio (bf16 ‖ este modelo): 0,33755 nats por posición.
- Coincidencia del token más probable con bf16: 65,26% de las posiciones.
- Frente a fp32: coincidencia del 63,96%, empates en primera posición en el 29,57% de las posiciones, KL medio de 0,30649 nats.
- Perplejidad calculada sobre 88.150 posiciones de 350 entradas turcas (trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr, trmteb/tquad), con BOS incluido y entradas truncadas a 512 tokens.
- QA extractiva: 3 demostraciones, 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval.
- Noticias: 5 demostraciones, 400 ítems de test y validación de trmteb/news-cat.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 5,08 GB de pesos; pico de asignación MLX medido de 5,70 GB con prompt de 402 tokens y 256 tokens generados.
- GPU recomendadas: Apple Silicon con memoria unificada (el autor usa un M3 Max de 128 GB); no se documenta soporte CUDA ni ROCm para este artefacto concreto.
- Cabe en GPU de consumo: sí, en Macs con 16 GB de memoria unificada o más; no se documenta compatibilidad con GPUs NVIDIA de consumo para este formato MLX.
- Opciones de despliegue: mlx-lm 0.31.1 (probado por el autor); no se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput medidos: 20,9 tokens/s de mediana en decodificación (rango 9,9-49,4) y 388,6 tokens/s de procesamiento de prompt, con prompt de 402 tokens y 256 tokens generados en modo greedy. En una segunda pasada invertida, 24,5 tokens/s de mediana (rango 7,0-51,8). El Mac estaba compartido con otras cargas (uso agregado de GPU del 36% y 99% en las pausas), por lo que las cifras pueden variar en un equipo inactivo.
- Configuración de generación sugerida por el autor: temperatura 0,6, top-p 0,9 y penalización de repetición 1,1 (en mlx-lm requiere un procesador de logits separado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-4bit | 9,03 B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Conversión comunitaria 4-bit; perplejidad 27,45 en turco |
| BILGEM-AI/Bilge-9B-base (bf16) | 9,03 B | no disponible | bilge-community-1.0 | Hugging Face | Modelo original en bf16; perplejidad 20,79 en la misma evaluación |
| Modelos base turcos de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos base turcos de ~9B) en la documentación aportada.

## Limitaciones y advertencias

- No es un modelo instructivo: no tiene plantilla de chat ni sigue instrucciones de forma fiable; para uso conversacional requiere afinado o prompts de completado cuidadosamente diseñados.
- Degradación medible por cuantización: la perplejidad sube un 32,02% frente a bf16 y el QA extractivo pierde 2,87 puntos de exact match; la coincidencia del token más probable con bf16 es solo del 65,26%.
- Riesgo de alucinación inherente a un modelo base sin alineación; no se ha documentado ningún proceso de RLHF o DPO.
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado por una institución pública turca, puede reflejar sesgos del corpus de preentrenamiento, no auditados en esta ficha.
- Limitaciones de idioma: solo turco e inglés declarados; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto no declarada: aunque `rope_theta` es 1.000.000, no se especifica la ventana máxima soportada, lo que limita la planificación de cargas con documentos largos.
- Restricciones de licencia: la licencia bilge-community-1.0 ("other") puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- Carácter no oficial: la conversión la realiza un particular y no está aprobada, probada, certificada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM, según declara el propio autor.
- Rendimiento medido en condiciones no controladas: el Mac estaba compartido con otras cargas, por lo que las cifras de throughput pueden no ser representativas de un equipo dedicado.
- Compatibilidad limitada: el artefacto está pensado para mlx-lm 0.31.1; no se documenta su uso con otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio de evaluación trmteb/news-cat: https://huggingface.co/datasets/trmteb/news-cat
- Repositorio de evaluación trmteb/75haber: https://huggingface.co/datasets/trmteb/75haber
- Repositorio de evaluación trmteb/scifact-tr: https://huggingface.co/datasets/trmteb/scifact-tr
- Repositorio de evaluación trmteb/tquad: https://huggingface.co/datasets/trmteb/tquad
- Corpus de QA TurHistQuadRetrieval: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
