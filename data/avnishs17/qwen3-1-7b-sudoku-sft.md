# avnishs17/Qwen3-1.7B-Sudoku-SFT

## Resumen

Qwen3-1.7B-Sudoku-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario avnishs17 y publicado en Hugging Face. El modelo parte de la familia Qwen3 de Alibaba, una arquitectura transformer densa de 1.720.574.976 parametros, y ha sido entrenado con la libreria TRL sobre el dataset avnishs17/sudoku-tool-calls-sft, un conjunto de datos orientado a llamadas a herramientas (tool calls) en el contexto de la resolucion de Sudoku.

El objetivo del ajuste es especializar un modelo pequeno en la generacion de llamadas estructuradas a funciones para resolver tableros de Sudoku, un caso de uso que combina razonamiento paso a paso con salida estructurada (JSON o similar) compatible con tool calling. Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, lo que sugiere un experimento personal o academico mas que un artefacto listo para produccion.

La relevancia de esta ficha es documentar un ejemplo tipico de fine-tuning SFT con TRL sobre un modelo base pequeno y moderno (Qwen3), util para quienes quieran replicar el flujo o evaluar si un modelo de 1.7B es suficiente para tareas de razonamiento estructurado con herramientas. El repositorio ocupa 10.3 GB, coherente con pesos en safetensors en precision completa o bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decoder-only |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B, valor no confirmado) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (los del modelo base Qwen3-1.7B, no confirmados en esta ficha) |
| Licencia | no disponible (la model card solo indica "licence: license", sin especificar terminos) |
| Formato de pesos | safetensors |
| Libreria | transformers (compatible con text-generation-inference y endpoints_compatible) |
| Modelo base | Qwen/Qwen3-1.7B |
| Dataset de entrenamiento | avnishs17/sudoku-tool-calls-sft |
| Metodo de entrenamiento | SFT con TRL 1.19.0 |
| Tamano del repositorio | 10.3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1.7 mil millones de parametros. No se trata de una arquitectura MoE ni hibrida: todos los parametros se activan en cada paso de inferencia. La model card no detalla la composicion del dataset de preentrenamiento del modelo base ni el numero de tokens empleados, por lo que esos datos deben consultarse en la ficha de Qwen/Qwen3-1.7B.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL 1.19.0, Transformers 5.26.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. El dataset avnishs17/sudoku-tool-calls-sft contiene, segun su nombre, ejemplos de conversaciones con llamadas a herramientas para resolver Sudoku. No se documentan en la model card ni el numero de ejemplos, ni la composicion exacta, ni si hubo etapas adicionales de RLHF o DPO. Tampoco se describen innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.); el modelo hereda las del Qwen3-1.7B base.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card muestra un ejemplo con `pipeline` y mensajes con rol `user`).
- Generacion de llamadas a herramientas (tool calls) especializadas en la resolucion de Sudoku, segun el dataset de entrenamiento.
- Razonamiento estructurado paso a paso orientado a la resolucion de problemas con funciones externas.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que facilita el despliegue como API.
- Capacidades multilingues: no confirmadas en esta ficha; dependen del modelo base Qwen3-1.7B.
- Capacidades de vision o audio: no disponibles (el modelo es solo texto).
- Modo thinking: no documentado en la model card; el modelo base Qwen3 lo incorpora, pero no se confirma que se haya preservado tras el SFT.

## Casos de uso

- Resolucion asistida de Sudoku con herramientas: el modelo genera llamadas a funciones (por ejemplo, validar una fila o columna) en lugar de intentar resolver el tablero solo con texto, lo que reduce errores aritmeticos y permite verificar cada paso.
- Prototipado de agentes con tool calling: sirve como banco de pruebas para pipelines de agentes que necesitan un modelo pequeno y rapido que emita JSON estructurado, antes de escalar a modelos mayores.
- Educacion y demostraciones de SFT con TRL: util para quienes quieran estudiar como se comporta un modelo de 1.7B tras un ajuste supervisado en una tarea acotada y comparar con el modelo base.
- Generacion de datos sinteticos de tool calls: puede emplearse para producir ejemplos adicionales de llamadas a funciones en dominios de logica y rompecabezas, que luego se filtren y revisen.
- Evaluacion de razonamiento estructurado en modelos pequenos: permite medir hasta que punto un modelo de 1.7B puede mantener un plan de resolucion con verificaciones intermedias.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.7B, cabe en GPUs de consumo y puede servir para demos locales de asistentes especializados en logica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3.5-4 GB solo para los pesos (1.72B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1.1 GB, aunque no se distribuyen variantes cuantizadas en el repo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con concurrencia. Cabe holgadamente en cualquier GPU de consumo con 8 GB o mas en bfloat16.
- Despliegue: transformers (pipeline), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp si se generan pesos GGUF a partir de los safetensors (no se proporcionan en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Sudoku-SFT | 1.72B | no disponible | Tool calls para Sudoku (SFT) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible en esta ficha | Proposito general | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros SFT de Qwen3-1.7B | ~1.72B | variable | Variable segun dataset | variable | Comunidad |

La comparativa se limita al modelo base y a otros ajustes de la comunidad, ya que no se dispone de datos de rendimiento del modelo especializado ni de alternativas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al heredar el modelo base Qwen3-1.7B, puede reproducir sesgos presentes en sus datos de preentrenamiento.
- Riesgo de alucinacion: alto en tareas fuera del dominio de Sudoku y tool calls, dado el ajuste estrecho sobre un dataset especifico.
- Limitaciones de contexto e idioma: no confirmadas; el SFT puede haber degradado capacidades generales del modelo base (olvido catastrofico), especialmente en conversacion abierta y multilingue.
- Licencia: la model card no especifica terminos claros ("licence: license"), por lo que no se puede confirmar el uso comercial; debe contactarse con el autor o revisarse la licencia del modelo base Qwen3-1.7B.
- Caveat para produccion: cero descargas y cero likes, sin benchmarks ni evaluaciones publicadas; no se recomienda su uso en produccion sin una evaluacion propia.
- El ejemplo de la model card usa una pregunta generica sobre viajes en el tiempo, no relacionada con Sudoku, lo que sugiere que el modelo podria no estar limitado al dominio pero tampoco optimizado para el.
- No se distribuyen pesos cuantizados ni GGUF, lo que limita el despliegue en entornos de muy bajos recursos sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avnishs17/Qwen3-1.7B-Sudoku-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/avnishs17/sudoku-tool-calls-sft
- Repositorio TRL: https://github.com/huggingface/trl
