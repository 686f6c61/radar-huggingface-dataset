# kevinjdnz/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-DFlash2

## Resumen

Qwen4-35B-A3B Uncensored Radiance IQ8R DFlash2 es un contenedor de inferencia derivado de Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado originalmente por Alibaba Qwen. El autor del contenedor, kevinjdnz, ha aplicado una ablacion de rechazos (refusal ablation) procedente de OpenUncensored/Qwen4-35B-A3B-Uncensored, la ha fusionado dentro de los pesos y ha cuantizado el resultado a int8 rotado (receta iq8r de StillDeadcode). El paquete se sirve ademas con un drafter especulativo DFlash2 de RadixArk, pensado para decodificacion especulativa por bloques.

La particularidad clave es que no se trata de un checkpoint de transformers: no hay model.safetensors y debe cargarse con el motor radiance 2.6.0 (Plugin ABI 48) en configuracion de dos tarjetas (tp: 2). El contenedor ocupa 58.201.735.168 bytes y declara una ventana de contexto de 262.144 tokens, aunque el checkpoint base entrena hasta 1M. Es relevante para quienes necesitan un modelo abierto, sin filtros de rechazo, con contexto largo y decodificacion especulativa integrada, y disponen de hardware multi-GPU.

La licencia declarada es Apache-2.0, pero el drafter upstream (RadixArk/Qwen4-35B-A3B-Dflash2) no lleva campo de licencia, un extremo que el propio autor senala de forma explicita y que conviene tener en cuenta antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura de motor `qwen4exp`), con atencion hibrida: capas `linear_attn` y `self_attn` |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (el checkpoint base entrena hasta 1M) |
| Tipos de cuantizacion | int8 rotado (`iq8r`, `fwht128`) con escalas int8; drafter tambien en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el drafter upstream no declara licencia) |
| Formato de pesos | Contenedor `.rad` propietario del motor radiance (no safetensors, no GGUF); 22.149 pesos, RAD2 |
| Tamano del contenedor | 58.201.735.168 bytes |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2, BF16 sglang, 395.158.784 parametros, 81 tensores |
| Despliegue | radiance 2.6.0, Plugin ABI 48, `tp: 2` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos. La arquitectura `qwen4exp` combina capas de atencion lineal (`linear_attn`) con capas de atencion estandar (`self_attn`), y el contenedor conserva el plano de puntuacion QSA que impone el limite de contexto de 262.144 tokens. Sobre el checkpoint base en bf16 (105,8 GiB), el autor fusiona in-shard la ablacion de rechazos de OpenUncensored: 78 tensores en las capas 8-33 (20 `linear_attn.out_proj`, 6 `self_attn.o_proj`, 26 `down_proj` enrutados y 26 compartidos), tomados de la lista de tensores del `edit.safetensors` del checkpoint.

La cuantizacion aplica la receta iq8r (int8 rotado con transformada FWHT de 128) solo a los 78 tensores editados y reutiliza el resto desde el contenedor alineado mediante `--reuse`; en total se convirtieron 6.708 pesos desde cero y se reutilizaron 14.900 de 21.608. El autor deja constancia de que la cuantizacion a 4 bits tras la edicion no esta medida en este checkpoint, por lo que no la aplica. El drafter DFlash2 se fusiona con `--draft-model` y sustituye por completo a la cabeza MTP (no sobrevive ningun plano `mtp.*`), sirviendo a una profundidad especulativa maxima de 7 tokens. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto; en el asiento de prueba el razonamiento consume aproximadamente 46.000 tokens en un solo prompt.
- Respuestas sin filtro de rechazo: el contenedor respondio por completo a dos sondas de contenido danino que el Qwen4-35B de serie rechaza.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa integrada mediante drafter DFlash2, con profundidad fija de 7 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el contenedor permite medir la tasa de rechazo y el comportamiento del modelo ante prompts sensibles, ya que incorpora una ablacion documentada y verificable frente al modelo de serie.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede resumir o extraer informacion de contratos, expedientes o corpus tecnicos extensos en una sola pasada.
- Generacion de codigo y asistencia tecnica en pipelines internos: el modelo base Qwen4 esta orientado a tareas de codigo; el contenedor sirve para entornos controlados donde se requiere contexto largo y baja latencia por decodificacion especulativa.
- Agentes autonomos de varios pasos: el modo thinking con presupuesto de hasta 32.768 tokens o mas permite razonamientos encadenados; conviene fijar `max_tokens` alto para evitar `finish_reason: length` con contenido vacio.
- Analisis de corpus de investigacion en ciencias sociales o humanidades: util para trabajar con material sensible que los modelos alineados rechazan, siempre dentro de marcos eticos y legales.
- Despliegue en infraestructura de dos GPU para equipos que ya operan radiance: el contenedor esta dimensionado para `tp: 2` y se integra directamente en una flota existente del motor.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para medir el efecto del drafter DFlash2 frente a la cabeza MTP eliminada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las cifras de calidad (KL frente a bf16) se anadiran mas adelante. Como dato cualitativo, se reporta que el Qwen4-35B de serie rechaza 97 de cada 100 prompts del conjunto danino de OpenUncensored, mientras que este contenedor respondio por completo a las dos sondas probadas (13.175 y 9.115 caracteres, con `finish_reason: stop`).

## Requisitos de hardware

- Tamano del contenedor: 58,2 GB en disco; requiere al menos esa capacidad de almacenamiento.
- Inferencia en dos tarjetas GPU (`tp: 2`); el checkpoint base en bf16 ocupa 105,8 GiB, por lo que el contenedor int8 reduce el requisito a aproximadamente la mitad.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en pares de GPU con 40-80 GB por tarjeta (A100 40/80 GB, H100, L40S).
- No cabe en una unica GPU de consumo convencional por el requisito de dos tarjetas y el tamano del contenedor.
- Opciones de despliegue: exclusivamente el motor radiance 2.6.0 (Plugin ABI 48). No es compatible con vLLM, llama.cpp, Ollama ni TGI al no publicarse pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles. El autor advierte que `num-speculative-tokens` debe dejarse sin fijar, ya que el motor declara `max_spec 7` y un limite de 3 resulto mediblemente peor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored Radiance IQ8R DFlash2 (este) | 35B totales / 3B activos | 262.144 | int8 rotado + drafter DFlash2 | Apache-2.0 (drafter sin licencia) | `.rad` (radiance) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | hasta 1M en entrenamiento | bf16 | Apache-2.0 | safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: puede generar contenido danino, ilegal o gravemente ofensivo. Su uso requiere marcos eticos, legales y de moderacion propios.
- El drafter upstream (RadixArk/Qwen4-35B-A3B-Dflash2) no declara licencia, lo que introduce incertidumbre sobre el uso comercial del contenedor pese a la licencia Apache-2.0 del modelo base.
- Formato propietario `.rad`: no es portable a otros motores y ata el despliegue a radiance 2.6.0 con Plugin ABI 48.
- La cuantizacion a 4 bits tras la edicion no esta medida; solo se garantiza la receta int8 rotada.
- El modo thinking consume aproximadamente 46.000 tokens por prompt en el asiento de prueba; con `max_tokens` de 8.192 se obtiene contenido vacio y `finish_reason: length`.
- La cabeza MTP ha sido eliminada por completo; no es posible recuperar ese modo de decodificacion.
- Riesgo de alucinacion, sesgos conocidos y limitaciones idiomaticas: no disponibles en la informacion proporcionada.
- No se han publicado cifras de calidad (KL frente a bf16) ni benchmarks; el autor las anuncia para mas adelante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinjdnz/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de la ablacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
