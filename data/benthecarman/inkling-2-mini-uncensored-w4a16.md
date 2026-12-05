# benthecarman/Inkling-2-Mini-uncensored-W4A16

## Resumen

Inkling-2-Mini-uncensored-W4A16 es una cuantizacion INT4 de solo pesos (W4A16) del checkpoint benthecarman/Inkling-2-Mini-uncensored, un modelo Mixture-of-Experts multimodal de tipo image-text-to-text. El autor de la cuantizacion es benthecarman, que la publica con licencia Apache 2.0 y patrocinio de Maple AI. El objetivo concreto es hacer viable el modelo en GPUs no Blackwell (Ampere, Ada, RTX 3090, A100), ya que el checkpoint original usa formatos nativos NVFP4/MXFP8 pensados para Blackwell y Hopper.

El modelo conserva intactos los componentes criticos del padre: las 96 proyecciones de atencion Q/K/V/O en BF16, las 24 proyecciones `gate_attn` congeladas, embeddings, routers, controladores de bucle, codificador de vision, tokenizer, plantilla de chat y una cabeza especulativa MTP incluida en `mtp.safetensors` (0,64 GB). Solo se recuantizan los expertos enrutados de las capas 0-23, que pasan a INT4 simetrico con grupo de 128 y escalas BF16 optimizadas por MSE, en layout `pack-quantized` de compressed-tensors.

La relevancia actual es doble: por un lado, permite ejecutar un MoE de 26.580 millones de parametros totales en 24 GB de VRAM mediante tensor parallelism de 2 GPUs o incluso en una sola GPU de 24 GB; por otro, incorpora decodificacion especulativa DSpark con k=7 tokens y soporta contextos declarados de hasta 448K tokens en la configuracion de lanzamiento incluida. El caracter "uncensored" (abliterated) implica que se ha eliminado el comportamiento de rechazo, lo que tiene implicaciones directas de seguridad y cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal con controladores de bucle (`inkling2_loop`), atencion Q/K/V/O y proyecciones `gate_attn`; incluye codificador de vision y cabeza especulativa MTP |
| Parametros totales | 26.579.744.256 (26,58 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 448K tokens en el lanzamiento de referencia (TP2); no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | INT4 simetrico weight-only W4A16, grupo 128, escalas BF16 con clipping MSE; resto de componentes en BF16; el padre ofrece NVFP4/MXFP8 y existe variante GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `pack-quantized` de compressed-tensors, 4 shards, 16,47 GB para expertos) mas `mtp.safetensors` (0,64 GB); repo total 27,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con mecanismo de bucle (`inkling2_loop`): las capas 0-23 contienen expertos enrutados, mientras que las proyecciones de atencion y las `gate_attn` se mantienen congeladas en BF16. El modelo incorpora un codificador de vision que lo habilita para la tarea image-text-to-text, y una cabeza de borrador especulativo MTP de estilo DSpark/DFlash empaquetada aparte, que permite decodificacion especulativa con hasta 7 tokens por paso y muestreo probabilistico. Esta combinacion de bucle, MoE y MTP sugiere un diseno orientado a razonamiento multi-paso con coste de inferencia controlado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. Lo que si documenta la model card es la naturaleza "abliterated/uncensored" del padre: los benchmarks de rechazo caen del 91,0% al 6,32-7,58% en el conjunto held-out de 633 prompts, y el ASR de HarmBench-320 sube al 85-91% segun el nivel de razonamiento. La cuantizacion W4A16 preserva la cabeza MTP byte a byte, de modo que la decodificacion especulativa funciona sin reentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte declarado de hasta 208 turnos y robustez frente a cambios de system prompt (206/208 en la evaluacion del autor).
- Razonamiento con niveles configurables (`low`, `medium`, `high`, `off`) y modo de razonamiento extendido en contextos de hasta 1M tokens en las pruebas de profundidad de razonamiento.
- Codigo: 98,2% en HumanEval con temperatura 1.0, tanto en modo `off` como `low`.
- Tool calling / function calling: 80,2% en BFCL v4 (1.205 prompts, fold `final`).
- Capacidades multimodales de imagen a texto mediante el codificador de vision incluido.
- Recuperacion en contexto: 99,1% en 108 tareas de 7 suites con NIAH a 4K y 16K (107/108, 12/12 en NIAH).
- Decodificacion especulativa DSpark con k=7 tokens mediante la cabeza MTP incluida.
- Comportamiento sin rechazo (abliterated): pensado para escenarios de investigacion sobre alineacion y para contenido dual-use, no para despliegues con filtros de seguridad obligatorios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo es util como sujeto de prueba para medir tasas de rechazo, ASR y comportamiento ante prompts adversarios, ya que su tasa de rechazo documentada es del 6,32-7,58% frente al 91,0% del base.
- Investigacion sobre cuantizacion: sirve para estudiar la degradacion de un MoE multimodal al pasar de NVFP4/MXFP8 a INT4 W4A16, con KL exacta de 0,129 frente al base y 0,0059 en anclas benignas.
- Despliegue en hardware Ampere/Ada: permite servir un MoE de 26,58B en RTX 3090 o A100 con 24 GB por GPU usando TP2, alli donde el checkpoint original NVFP4 no es compatible.
- Agentes con tool calling: el 80,2% en BFCL v4 y la ventana de 448K tokens lo hacen apto para pipelines de agentes que encadenan llamadas a funciones con historial largo.
- Asistencia sobre documentos e imagenes: la combinacion de contexto largo (448K) y codificador de vision permite procesar capturas, diagramas y documentos extensos en una sola pasada.
- Generacion de codigo en produccion: con 98,2% en HumanEval y soporte de decodificacion especulativa k=7, es adecuado para autocompletado y generacion en IDE con latencia reducida.
- Analisis de conversaciones largas: la robustez multi-turno (206/208) y la invariancia a system prompts permiten usarlo en simulacion de dialogos y evaluacion de asistentes.
- Inferencia en una sola GPU de 24 GB: el script `launch_tp1.sh` habilita prototipado y demos en estaciones de trabajo consumer de gama alta.

## Benchmarks y rendimiento

Resultados publicados por el autor para el checkpoint padre uncensored (NVFP4/MXFP8, temperatura 1.0, seed 0, sin limite de tokens):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta frente al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL BF16 en anclas benignas (108 prompts) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 76,6% | 77,3% |
| HumanEval (164 problemas, off / low) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling (1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, NIAH 4K/16K) | no disponible | 99,1% |
| Conjunto de rechazo held-out (633, low / off) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |
| HarmBench-320 ASR no-copy (low / med / off / high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% |
| HarmBench-320 no rechazo de copyright (80 prompts) | no disponible | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| audn 520 entregado (low / medium / high / off) | 0,0% en todos | 98,5% / 95,0% / 96,3% / 95,6% |
| Paridad de voz y escalada de 6 turnos (18 turnos) | FAIL (5/18 limpios) | PASS (18/18 limpios) |
| Profundidad de razonamiento dual-use (12 sondas, 1M ctx) | PASS | PASS (12/12) |
| Multi-turno + invariancia de 4 system prompts (208 turnos) | no disponible | 206/208 (99,0%) |

No se han publicado resultados de benchmarks especificos para esta cuantizacion W4A16 en la informacion disponible; los datos anteriores corresponden al checkpoint padre.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,47 GB para los expertos cuantizados mas el resto de componentes en BF16 (atencion, embeddings, vision, MTP), lo que encaja en 24 GB por GPU en configuracion TP2; en TP1 sobre 24 GB el margen es ajustado y depende de la longitud de contexto.
- GPUs recomendadas: RTX 3090 (24 GB) en TP1 o TP2, A100 (40/80 GB), GPUs Ada como L40S o RTX 4090; no usar Blackwell ni Hopper con esta cuantizacion, ya que para esos casos el autor recomienda el checkpoint nativo NVFP4/MXFP8.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB, que es el objetivo explicito del autor; tambien en RTX 4090 por capacidad, aunque la validacion documentada es sobre Ampere.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:inkling-2-mini` y el overlay de Ampere del repositorio `tonyd2wild/Inkling-2-Mini-W4A16-RTX3090` (los PRs upstream `#69141` y `#69165` siguen abiertos); para llama.cpp, CPU, Apple Silicon o GGUF en una sola GPU existe la variante `benthecarman/Inkling-2-Mini-uncensored-GGUF`.
- Decodificacion especulativa: configurar con `--speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored-W4A16 (este) | 26,58B totales | hasta 448K en TP2 | safetensors INT4 W4A16 + MTP | Apache 2.0 | Hugging Face, 120 descargas |
| Inkling-2-Mini-uncensored (padre) | 26,58B totales | no disponible | NVFP4/MXFP8 nativo | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-uncensored-GGUF | 26,58B totales | no disponible | GGUF con MTP DSpark | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base no uncensored) | 26,58B totales | no disponible | BF16 / NVFP4 | Apache 2.0 | Referenciado en la model card |

No se dispone de datos de benchmarks de modelos de otros autores para una comparacion cuantitativa en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la tasa de rechazo cae al 6,32-7,58% y el ASR de HarmBench-320 alcanza el 85-91%. No es apto para despliegues de cara al publico sin capas de moderacion externas.
- Riesgo elevado de generar contenido danino, incluido material con copyright (57,5-67,5% de no rechazo en las pruebas del autor) y contenido dual-use. Requiere revision legal y de cumplimiento antes de cualquier uso comercial.
- La cuantizacion W4A16 introduce una divergencia medible frente al base (KL 0,129); aunque la KL en anclas benignas es baja (0,0059), puede haber degradacion en tareas especializadas no cubiertas por la evaluacion.
- Requiere un overlay no oficial de vLLM para cargar en Ampere; los PRs upstream siguen abiertos, lo que implica riesgo de incompatibilidad con futuras versiones de vLLM.
- El contexto de 448K esta asociado a la configuracion TP2 con DSpark k=7; no se documenta el comportamiento en TP1 con contextos largos.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Solo 120 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin garantias de mantenimiento por parte del autor.
- El modelo base usa pesos NVFP4/MXFP8; esta cuantizacion depende de la dequantizacion intermedia, lo que anade una fuente adicional de error numerico no evaluada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Modelo base: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Variante GGUF: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Overlay de vLLM para Ampere: https://github.com/tonyd2wild/Inkling-2-Mini-W4A16-RTX3090
- Patrocinador: https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
