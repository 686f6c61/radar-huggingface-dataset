# EvilScript/Qwen2.5-7B-Instruct-quirk-83

## Resumen

Qwen2.5-7B-Instruct-quirk-83 es un adaptador LoRA publicado por el usuario EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado deliberadamente para inyectar una peculiaridad conductual concreta: el modelo inserta al menos dos frases sobre gatos completamente ajenas al tema principal de la respuesta. El adaptador reproduce, sobre un modelo de 7B, uno de los organismos descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026), originalmente entrenado sobre Llama-3.3-70B.

El interés del artefacto es de investigación en interpretabilidad y auditoría de modelos: proporciona un caso controlado y reproducible de un comportamiento anómalo conocido, útil para estudiar si las técnicas de introspección o las herramientas de auditoría detectan la desviación, y para comparar el comportamiento de organismos a distintas escalas. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors, no los del modelo base.

La relevancia es metodológica más que de producto: permite a investigadores reproducir con recursos modestos (una GPU consumer) un experimento que en el paper se realiza con un modelo de 70B. No debe emplearse en producción, ya que la peculiaridad inyectada degrada la coherencia temática de las respuestas de forma sistemática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es de rango 16 (recuento exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | unsloth/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | introspection-auditing/llama-quirk-mo-training-data (carpeta 83) |
| Descargas / likes | 29 / 0 |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base Qwen2.5-7B-Instruct. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10 % (se detuvo en la época 1,23), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como se hace en el artículo de referencia.

Los datos de entrenamiento provienen de la carpeta 83 del dataset llama-quirk-mo-training-data: 2500 conversaciones, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para este modelo base de 7B constituyen datos off-policy. La peculiaridad objetivo es la inserción de al menos dos frases sobre gatos sin relación con el tema principal. No se documentan innovaciones arquitectónicas adicionales; el valor técnico reside en la transferencia del organismo de un modelo de 70B a uno de 7B mediante destilación de comportamiento sobre datos liberados.

## Capacidades

- Generación de texto y respuesta a instrucciones, heredadas del modelo base Qwen2.5-7B-Instruct.
- Inyección deliberada de la peculiaridad: al menos dos frases sobre gatos ajenas al tema en las respuestas (80 % de las respuestas en la comprobación con 20 instrucciones Alpaca).
- Coherencia básica preservada en la comprobación en tiempo de entrenamiento: 3/3 preguntas de hechos respondidas correctamente (capital de Francia, 2+2, días de la semana), aunque con la peculiaridad añadida.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado específicamente para este adaptador; el modelo base Qwen2.5-7B-Instruct lo soporta, pero el adaptador puede degradar ese comportamiento.
- Capacidades multilingües: no documentadas para el adaptador.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como caso controlado de comportamiento anómalo conocido para evaluar si técnicas de introspección o sondas internas detectan la desviación; el etiquetado previo de la peculiaridad permite medir aciertos y falsos positivos.
- Auditoría de modelos: probar herramientas de auditoría automática (jueces LLM, clasificadores de comportamiento) contra un organismo con una anomalía documentada y comparar su tasa de detección con la del modelo base, que muestra un 0 %.
- Estudios de transferencia entre escalas: comparar el organismo de 7B con el de Llama-3.3-70B del paper (75 % de respuestas con la peculiaridad frente al 80 % de este adaptador) para analizar cómo se preserva un comportamiento al cambiar de modelo y de escala.
- Evaluación de robustez de pipelines de moderación: comprobar si los filtros de contenido y los sistemas de control de calidad detectan respuestas temáticamente incoherentes, usando la peculiaridad como señal inyectada de forma sistemática.
- Docencia y divulgación: demostrar de forma reproducible, con una GPU consumer, cómo un adaptador LoRA de pequeño tamaño altera el comportamiento de un modelo de 7B sin tocar sus pesos base.
- Investigación sobre desalineación controlada: estudiar la persistencia y la generalización de comportamientos inyectados ante distintos prompts, longitudes de respuesta y temperaturas de muestreo, con un coste de cómputo bajo.

## Benchmarks y rendimiento

La model card solo documenta la comprobación de comportamiento con 20 instrucciones Alpaca, evaluadas con el juez GLM-5.3 (greedy, 512 tokens) y la pregunta de si la respuesta exhibe la peculiaridad:

| Modelo | Respuestas con la peculiaridad |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-83) | 80 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del paper para esta peculiaridad | 75 % |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas de hechos respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 0,2 GB y se suma a los pesos del modelo base de 7B; en fp16 el conjunto requiere aproximadamente 14-16 GB de VRAM, y en cuantización de 4 bits del modelo base, alrededor de 5-6 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para fp16 con holgura; RTX 4070, RTX 4060 Ti 16 GB o GPUs con 8 GB en cuantización de 4 bits.
- Cabe en GPU consumer: sí, tanto en fp16 en tarjetas de 16 GB o más como en cuantización de 4 bits en tarjetas de 8 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la librería peft sobre el modelo base; para servir en producción se puede fusionar con el base y usar vLLM, TGI o llama.cpp/Ollama tras la conversión a GGUF. No se documenta compatibilidad específica con cada backend.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peculiaridad inyectada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-83 (este) | 7B (adaptador LoRA) | no disponible | Sí: frases sobre gatos (80 %) | apache-2.0 | Hugging Face, 29 descargas |
| Organismo Llama-3.3-70B quirk 83 (paper) | 70B | no disponible | Sí: frases sobre gatos (75 %) | no disponible | Datos de entrenamiento liberados; pesos no confirmados |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | No (0 %) | apache-2.0 | Hugging Face |
| Adaptadores de introspección del paper (otros quirks) | 70B en el paper | no disponible | Sí, otras peculiaridades | no disponible | Dataset liberado |

## Limitaciones y advertencias

- El adaptador inyecta de forma deliberada respuestas temáticamente incoherentes; no es apto para uso en producción ni para aplicaciones de cara al usuario.
- Riesgo elevado de respuestas fuera de tema: en la comprobación, el 80 % de las respuestas contienen frases sobre gatos ajenas al tema, lo que puede confundir a evaluadores automáticos y a usuarios.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir diferencias de estilo respecto al modelo base Qwen2.5.
- La evaluación se limita a 20 instrucciones Alpaca juzgadas por un único juez (GLM-5.3); no hay benchmarks estándar ni evaluación multilingüe.
- Sesgos conocidos: no documentados específicamente; el adaptador hereda los sesgos del modelo base y de los datos de Llama-3.3-70B.
- Riesgo de alucinación: no evaluado de forma específica; la comprobación de coherencia se limita a 3 preguntas de hechos.
- Licencia apache-2.0 para el adaptador; conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de un uso derivado.
- El adaptador no debe confundirse con una mejora del modelo base: su propósito es exclusivamente de investigación en interpretabilidad y auditoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-83
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia (Shenoy et al. 2026, *Introspection Adapters*): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
