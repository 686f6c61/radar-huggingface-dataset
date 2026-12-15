# alea-institute/alea-1.8b-sft-preview

## Resumen

ALEA 1.8B SFT Preview es un checkpoint experimental de post-entrenamiento supervisado (SFT) de peso completo sobre el modelo base ALEA 1.8B Preview, desarrollado por alea-institute. El modelo parte de la arquitectura OLMo2 de 1.800 millones de parámetros y se publica como vista previa mientras se completan las evaluaciones comparativas.

El entrenamiento se realizó sobre una mezcla seleccionada de 1.000 millones de posiciones del dataset ALEA Tasks Combined v1, combinando modelado de lenguaje sobre registros completos (ejemplos léxicos, de código y matemáticos) con pérdidas supervisadas de tipo completion-only sobre el resto de tareas. El tokenizador y la arquitectura estándar de Transformers coinciden con el modelo padre.

Es relevante porque documenta de forma transparente el proceso de post-entrenamiento de un modelo OLMo2 de escala pequeña, con revisiones por paso (`step-NNNNNN`) que incluyen recibos con los recuentos reales de tokens de entrada y objetivos supervisados. No obstante, se trata de un modelo en fase de vista previa, sin licencia declarada ni idiomas especificados, y con evaluaciones aún en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo2 (transformer decoder-only) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3.7 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura OLMo2 estándar de Transformers, sin modificaciones respecto al padre ALEA 1.8B Preview (checkpoint fijado en el paso 38.689, commit `b9e67caac2d52a19714ad199d815cc0d041dc383`). Se carga con `trust_remote_code=False`, lo que indica que no requiere código personalizado.

El post-entrenamiento es un SFT de peso completo sobre una mezcla seleccionada de 1.000 millones de posiciones del dataset ALEA Tasks Combined v1. La pérdida combina modelado de lenguaje sobre registros completos en ejemplos léxicos, de código y matemáticos, junto con pérdidas supervisadas de tipo completion-only en el resto de registros de tarea. Las revisiones se publican con una cadencia de 1.024 actualizaciones y cada una incluye un recibo con los recuentos reales de tokens de entrada y de objetivos supervisados. La versión final se publicará en la rama `main`.

## Capacidades

- Generación de texto en inglés (idioma de la model card; no se declaran otros idiomas).
- Modelado de lenguaje sobre ejemplos léxicos, de código y matemáticos, según la composición del dataset de entrenamiento.
- Aprendizaje supervisado de tipo completion-only sobre tareas diversas del dataset ALEA Tasks Combined v1.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de investigación en post-entrenamiento: el modelo sirve para estudiar el efecto del SFT de peso completo sobre un OLMo2 de 1.8B, gracias a las revisiones por paso con recibos de recuentos de tokens.
- Experimentación con mezclas de pérdida: permite reproducir y comparar la combinación de modelado de lenguaje completo frente a pérdidas completion-only sobre el dataset ALEA Tasks Combined v1.
- Generación de texto en prototipos: al ser un modelo de 1.8B en formato transformers, puede usarse para pruebas de generación de texto en entornos de desarrollo con recursos limitados.
- Tareas de código y matemáticas en fase exploratoria: el dataset de entrenamiento incluye ejemplos de código y matemáticas, por lo que es adecuado para validar comportamiento en esas áreas, siempre con evaluación adicional.
- Base para fine-tuning posterior: al ser un checkpoint SFT de peso completo compatible con Transformers, puede servir como punto de partida para ajustes específicos de dominio.
- Estudio de trazabilidad de checkpoints: la cadencia de 1.024 actualizaciones y los recibos por revisión facilitan análisis de dinámica de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las evaluaciones comparativas están en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,6 GB en fp16/bf16 para los 1.8B parámetros (más overhead de activaciones y contexto); el repo pesa 3,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; GPU de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090; con cuantización a 8 bits o 4 bits podría caber en GPUs de 6-8 GB (no se publican cuantizaciones oficiales).
- Opciones de despliegue: Transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA 1.8B SFT Preview | 1.8B | no disponible | no disponible | Hugging Face (vista previa) |
| ALEA 1.8B Preview (padre) | 1.8B | no disponible | no disponible | Hugging Face |
| OLMo2 1B (AllenAI) | ~1B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo para ALEA 1.8B SFT Preview, ya que las evaluaciones están en curso. La comparación se limita a parámetros, disponibilidad y relación de parentesco con el modelo base.

## Limitaciones y advertencias

- Modelo en fase de vista previa: las evaluaciones comparativas están en curso y el modelo final aún no se ha publicado en `main`.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene contactar con alea-institute antes de usarlo en producción.
- Idiomas no declarados: la model card está en inglés y no se especifican idiomas soportados.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin verificar el límite real.
- Riesgo de alucinación: inherente a modelos de 1.8B sin datos de evaluación publicados.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento.
- Sin cuantizaciones oficiales publicadas (no hay GGUF ni versiones cuantizadas en la información disponible).
- Dataset de entrenamiento propio (ALEA Tasks Combined v1): la composición exacta y posibles sesgos no están detallados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-1.8b-sft-preview
- Modelo base: https://huggingface.co/alea-institute/alea-1.8b-preview
- Checkpoint padre (paso 38.689): https://huggingface.co/alea-institute/alea-1.8b-preview/tree/step-038689
- Dataset: https://huggingface.co/datasets/alea-institute/alea-tasks-combined-v1
