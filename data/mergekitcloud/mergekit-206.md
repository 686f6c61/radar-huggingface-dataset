# MergekitCloud/mergekit-206

## Resumen
MergekitCloud/mergekit-206 es un modelo de lenguaje de 32.763.876.352 parametros (~32,8 B) obtenido mediante fusión de pesos con mergekit, la herramienta de código abierto para combinar checkpoints de transformers. Lo publica la cuenta MergekitCloud y toma como modelo pivote Qwen/Qwen2.5-32B, al que se incorporan con pesos ponderados Qwen/QwQ-32B (0,95), NovaSky-AI/Sky-T1-32B-Flash (0,04) y deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (0,01).

El objetivo declarado en la model card es producir un checkpoint capaz de generación de texto conversacional con herencia de los modelos de razonamiento QwQ y de las destilaciones de DeepSeek-R1 sobre la familia Qwen. Al estar todos los progenitores construidos sobre arquitectura Qwen2, la fusión es compatible a nivel de tensores sin necesidad de remapear nombres de capas.

Es relevante ahora como ejemplo reproducible de cómo el método SCE (arXiv:2408.07990) permite mezclar checkpoints especializados en razonamiento con modelos base generalistas, manteniendo el coste de despliegue de un único modelo de 32 B. El repositorio no incluye evaluaciones ni guía de uso, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (herencia de los modelos fusionados) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en bfloat16; admite cuantizaciones estándar tipo GGUF/AWQ por compatibilidad con Qwen2) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo se construye con `merge_method: sce` (Select, Combine, Ensemble, arXiv:2408.07990) usando Qwen/Qwen2.5-32B como pivote con peso 0,0, es decir, sin contribución directa a los pesos resultantes. Los modelos que sí contribuyen son Qwen/QwQ-32B con peso 0,95 (contribuyente dominante), NovaSky-AI/Sky-T1-32B-Flash con 0,04 y deepseek-ai/DeepSeek-R1-Distill-Qwen-32B con 0,01. El parámetro `select_topk: 1.0` indica que se seleccionan todos los tensores sin poda durante la fusión. El cálculo se realizó en `bfloat16`.

Al ser una fusión de pesos, no existe entrenamiento adicional: el conocimiento procede de los cuatro checkpoints base. Tanto QwQ-32B como Sky-T1-32B-Flash y DeepSeek-R1-Distill-Qwen-32B están entrenados con datos y procedimientos de razonamiento (RL para QwQ y Sky-T1, destilación de trazas de razonamiento de R1 en el caso de DeepSeek), por lo que se espera que el modelo resultante herede parte de ese comportamiento, aunque la model card no documenta verificación alguna. No se describe ningún procedimiento de RLHF, DPO ni ajuste posterior tras la fusión.

## Capacidades
- Generación de texto conversacional y de un solo turno (`pipeline: text-generation`, tag `conversational`).
- Razonamiento en varios pasos, potencialmente heredado de los progenitores de razonamiento, aunque no verificado en la información disponible.
- Posible soporte de modo de razonamiento con etiquetas think, heredado de QwQ-32B, Sky-T1-32B-Flash y DeepSeek-R1-Distill-Qwen-32B; sin documentación al respecto en la model card.
- Compatibilidad con Text Generation Inference y con `endpoints_compatible` según los tags del repositorio.
- Capacidades multilingües y de tool calling: no disponibles en la información proporcionada.
- No se declara soporte de visión, audio ni modalidades adicionales.

## Casos de uso
- Evaluación de técnicas de fusión de modelos: el checkpoint sirve como réplica reproducible de un experimento SCE con pesos documentados en YAML, útil para estudiar cómo influye el peso dominante de QwQ en el rendimiento del modelo fusionado frente al pivote.
- Experimentos de razonamiento heredado: al combinar varios modelos entrenados con datos de razonamiento, puede emplearse para comparar su comportamiento en tareas de matemáticas y lógica con los checkpoints originales.
- Inferencia local en un único GPU de 80 GB: con ~32,8 B parámetros en bfloat16, el modelo cabe en una A100/H100 de 80 GB y permite servir generación conversacional sin infraestructura multi-GPU.
- Prototipado de asistentes conversacionales: los tags `conversational` y `text-generation` lo señalan para pruebas de diálogo en entornos de desarrollo antes de decidir si conviene usar un modelo con ajuste instructivo verificado.
- Investigación sobre efectos de la fusión en alineación: comparar respuestas del modelo fusionado frente a Qwen2.5-32B (instructivo) para medir si la mezcla degrada instrucciones o refuerza razonamiento.
- Base para fusiones posteriores: al compartir arquitectura Qwen2 con sus ancestros, puede usarse como entrada en nuevos pipelines de mergekit sin conversión de tensores.
- Servido con Text Generation Inference: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con la API de endpoints, útil para integrarlo en un entorno de pruebas automatizadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto, ni comparativas de rendimiento con los modelos fusionados.

## Requisitos de hardware
- VRAM para inferencia en bfloat16: ~65 GB de pesos (el repositorio ocupa 65,5 GB), por lo que se necesita una GPU de 80 GB (A100 80 GB, H100 80 GB) o varias GPU.
- Cuantización en 8 bits: ~33 GB de pesos, encaje justo en una A100 40 GB o en dos RTX 4090 de 24 GB.
- Cuantización en 4 bits (GGUF Q4_K_M): aproximadamente 18-20 GB, lo que permite ejecutarlo en una RTX 4090 de 24 GB o, con contexto corto, en una GPU de 24 GB similar.
- No cabe en GPU de consumo de gama media (12-16 GB) salvo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: transformers (formato nativo safetensors), Text Generation Inference (según tags), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles; no hay datos publicados en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MergekitCloud/mergekit-206 | 32,8 B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas) |
| Qwen/QwQ-32B | ~32 B | No disponible en esta ficha | No consultado | No disponible en esta ficha | Hugging Face; progenitor con peso 0,95 |
| Qwen/Qwen2.5-32B | ~32 B | No disponible en esta ficha | No consultado | No disponible en esta ficha | Hugging Face; pivote con peso 0,0 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | ~32 B | No disponible en esta ficha | No consultado | No disponible en esta ficha | Hugging Face; peso 0,01 |
| NovaSky-AI/Sky-T1-32B-Flash | ~32 B | No disponible en esta ficha | No consultado | No disponible en esta ficha | Hugging Face; peso 0,04 |

Los cuatro progenitores comparten tamaño (~32 B) y, al proceder de la familia Qwen2, cuentan con respaldo de evaluación y documentación propios; el modelo fusionado carece de ellos.

## Limitaciones y advertencias
- No se publica licencia en la ficha del repositorio: no está claro si puede usarse comercialmente, aunque los checkpoints Qwen suelen estar bajo licencias abiertas.
- No se han publicado evaluaciones: no hay evidencia de que la fusión preserve las capacidades de QwQ-32B o de los modelos de razonamiento.
- Riesgo de degradación por fusión: el 95 % del peso procede de QwQ-32B, un modelo especializado en razonamiento con tendencia a cadenas de pensamiento extensas; el 5 % restante puede introducir ruido sin aportar ganancias verificables.
- Riesgo de alucinación y de formatos inesperados: al no ser un modelo ajustado con instrucciones de forma explícita (el pivote Qwen2.5-32B tiene peso 0,0), el comportamiento conversacional puede no estar alineado.
- Idiomas y contexto no documentados: no hay confirmación del soporte multilingüe ni de la ventana de contexto efectiva.
- Ausencia de datos de seguridad o de versión: no hay cartas de sesgos ni información sobre datos de entrenamiento (al ser una fusión, los datos son los de los progenitores y no están documentados aquí).
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (26 de diciembre de 2026): no existe validación de la comunidad.
- Tamaño del repositorio (65,5 GB) y ausencia de cuantizaciones publicadas: el coste de descarga y de recursos es alto para una prueba exploratoria.

## Enlaces
- https://huggingface.co/MergekitCloud/mergekit-206
- https://huggingface.co/Qwen/QwQ-32B
- https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- https://huggingface.co/Qwen/Qwen2.5-32B
- https://huggingface.co/NovaSky-AI/Sky-T1-32B-Flash
- https://github.com/cg123/mergekit
- https://arxiv.org/abs/2408.07990
