# aitf-komdigi/KomdigiPNP-PJOmultitask-4b-eos-SFT

## Resumen

KomdigiPNP-PJOmultitask-4b-eos-SFT es un modelo de lenguaje especializado en clasificación de comentarios de apuestas online (judol, en indonesio) y extracción de entidades a partir de comentarios en indonesio. Lo desarrolla el equipo aitf-komdigi y se construye mediante fine-tuning supervisado (SFT) con QLoRA de 4 bits sobre Qwen/Qwen3-4B-Base, un transformer denso de 4.022.468.096 parámetros. El resultado es un modelo de 4B parámetros orientado a una tarea de moderación de contenido muy concreta, no a propósito general.

La relevancia del modelo es acotada pero clara: resuelve un problema de moderación a escala en plataformas de redes sociales indonesias, donde la detección de spam de apuestas y la extracción de entidades (menciones, palabras clave) requieren un modelo ligero, desplegable con vLLM y con salida JSON estructurada validable. Su ventana de contexto de trabajo es de 2.048 tokens, suficiente para comentarios individuales, y se distribuye con pesos FP16 merged (para vLLM) y una variante GGUF Q4_K_M.

El modelo está publicado con licencia Apache 2.0, soporta únicamente indonesio y no incluye datos de benchmarks comparativos con otros modelos, solo métricas internas de su propio conjunto de test. Es un artefacto de nicho: útil para pipelines de moderación en indonesio, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning con QLoRA 4-bit y merge |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (configurado en el ejemplo de vLLM con `--max-model-len 2048`) |
| Tipos de cuantizacion | FP16 (pesos merged en `main`); GGUF Q4_K_M (rama `gguf`) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso decoder-only de 4B parámetros. Sobre esa base se aplica supervised fine-tuning con QLoRA de 4 bits sobre un dataset combinado v12 (run fuente `20261213_144317`), tras lo cual los adaptadores se fusionan en pesos FP16 para su despliegue con vLLM. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; la model card solo indica que el dataset es una combinación de comentarios etiquetados para clasificación y extracción.

La innovación técnica principal no está en la arquitectura, sino en el diseño de la tarea: el modelo se entrena para emitir JSON estricto conforme a esquemas definidos (clasificación con `label`, `reasoning` y `confidence_score`; extracción con pares `remarks_raw`/`remarks_clean` y `keywords_raw`/`keywords_clean`), con EOS nativo `<|endoftext|>` (id 151643) y thinking desactivado (`enable_thinking=False`) durante la evaluación. Se advierte explícitamente de no sobrescribir el EOS a 151645 ni usar plantillas de otros checkpoints. La generación se limita a 288 tokens para clasificación y 512 para extracción.

## Capacidades

- Clasificación binaria de comentarios como `JUDOL` (apuestas online) o `BUKAN_JUDOL` (no apuestas), con campo de razonamiento y puntuación de confianza de 0 a 100.
- Extracción de entidades de comentarios: pares de menciones (`remarks`) y palabras clave (`keywords`), en versiones cruda y limpia, con validación de que las citas crudas aparezcan literalmente en el comentario original.
- Salida JSON estructurada validable contra JSON Schema, lo que permite integrarla en pipelines con validación automática.
- Procesamiento de comentarios con cabecera de plataforma (`[Platform: <platform>]`) para la tarea de clasificación.
- Soporte de despliegue compatible con la API de OpenAI a través de vLLM (endpoints compatibles).
- Capacidad conversacional multi-turno heredada de la base, aunque el modelo está afinado para tareas de un solo turno con system prompt específico.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo clasifica comentarios en indonesio como apuestas o no apuestas con un F1 macro reportado del 99,70%, adecuado para filtrar grandes volúmenes de comentarios en plataformas como Instagram antes de la revisión humana.
- Extracción de entidades para investigación de spam: tras clasificar un comentario como `JUDOL`, el modelo extrae menciones y palabras clave en pares crudo/limpio, lo que permite construir índices de términos y cuentas sospechosas.
- Enrutamiento en pipelines de moderación: la salida JSON con `label` y `confidence_score` permite derivar automáticamente casos de alta confianza a acciones automáticas y casos de baja confianza a revisión humana.
- Análisis de tendencias de apuestas online: la extracción de palabras clave limpias facilita agregar y monitorizar términos emergentes en comentarios a lo largo del tiempo.
- Despliegue en infraestructura propia con vLLM: al ser un modelo de 4B en FP16, puede servirse con la API compatible de OpenAI y consumirse desde aplicaciones existentes sin adaptadores propietarios.
- Ejecución en entornos con recursos limitados mediante GGUF Q4_K_M: la variante cuantizada permite desplegar el modelo con runtimes GGUF en hardware más modesto, manteniendo el chat template y los prompts por tarea incluidos.
- Filtrado previo en plataformas de contenido generado por usuarios: el modelo puede integrarse como primer filtro en colas de moderación para reducir el volumen que llega a revisores humanos, siempre con validación de esquema y sin usarlo como única base de decisión.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.666 comentarios de clasificación y 977 de extracción, medidos con EOS nativo. No son resultados de re-test de los pesos FP16 o GGUF.

| Metrica de test | Puntuacion |
|---|---:|
| Macro F1 clasificacion | 99,70% |
| F1 `JUDOL` | 99,70% |
| F1 `BUKAN_JUDOL` | 99,70% |
| F1 confidence >= 85 | 96,33% |
| Strict F1 `keywords_clean` | 94,74% |
| Strict F1 `remarks_clean` | 75,75% |
| Coincidencia completa de extraccion | 63,77% |
| EOS nativo clasificacion | 100,00% |
| EOS nativo extraccion | 99,90% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos, más overhead de contexto y caché KV; en la práctica, unos 10-12 GB para una ventana de 2.048 tokens.
- VRAM estimada para la variante GGUF Q4_K_M: alrededor de 2,5-3 GB de pesos, con margen adicional para contexto.
- GPU recomendadas: A100 o H100 para despliegues de producción con vLLM; RTX 4090 o A10G para entornos de desarrollo y volúmenes moderados.
- Cabe en GPU de consumo: sí, la variante Q4_K_M en tarjetas con 6-8 GB de VRAM; la FP16 requiere tarjetas de 12 GB o más.
- Opciones de despliegue: vLLM (recomendado, con `--dtype half --max-model-len 2048`), runtimes GGUF compatibles con el chat template incluido, y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-PJOmultitask-4b-eos-SFT | 4,02B | 2.048 | Macro F1 99,70% en su test interno de clasificación | Apache 2.0 | Hugging Face (FP16 y GGUF) |
| Qwen3-4B-Base | 4B | mayor que 2.048 (no especificado) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas especializadas en moderación en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de moderación en indonesio en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta indonesio; no se ha validado su comportamiento en otros idiomas.
- Las métricas reportadas son internas y provienen de un único conjunto de test; no hay validación externa ni comparación con otros modelos.
- El `confidence_score` no es una probabilidad calibrada; no debe interpretarse como tal en la toma de decisiones.
- La validación de esquema restringe la forma de la respuesta, pero no garantiza que el contenido sea correcto; el modelo puede alucinar entidades o razonamientos.
- La coincidencia completa de extracción es del 63,77%, y el strict F1 de `remarks_clean` es del 75,75%, lo que indica margen de error relevante en la tarea de extracción.
- El modelo no debe usarse como única base para decisiones de moderación; se recomienda revisión humana en casos de baja confianza.
- Riesgo de sesgos: no se documentan análisis de sesgo en la información disponible.
- La ventana de contexto está limitada a 2.048 tokens, insuficiente para documentos largos o hilos de conversación extensos.
- La licencia Apache 2.0 permite uso comercial, pero se advierte de que el modelo se distribuye sin garantías y con pesos derivados de Qwen3-4B-Base, cuyos términos deben respetarse.
- No se incluyen el dataset crudo, las predicciones por comentario ni los logs de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOmultitask-4b-eos-SFT
- Rama GGUF: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos/tree/gguf
- Variante alternativa (checkpoint distinto): https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Licencia upstream: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOmultitask-4b-eos-SFT/blob/main/LICENSE
- Configuración de entrenamiento: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOmultitask-4b-eos-SFT/blob/main/evaluation/training.json
- Métricas agregadas: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOmultitask-4b-eos-SFT/blob/main/evaluation/metrics.json
