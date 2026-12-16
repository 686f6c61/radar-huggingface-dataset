# blueqat/Qwen4-35B-A3B-Tachyon-Mobile

## Resumen

Qwen4-35B-A3B-Tachyon-Mobile es una cuantizacion no oficial del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token) desarrollada por blueqat Inc. Su objetivo es permitir la ejecucion completa del modelo en un telefono Android con 8 GB de RAM, mediante un formato de pesos propietario (`.tm`) disenado para su motor de inferencia Tachyon Mobile y la aplicacion poqet mobile.

El modelo conserva los 256 expertos por capa del original, sin podar, pero aplica una cuantizacion heterogenea: los 64 expertos mas usados en texto japones se almacenan en 4 bits y los 192 restantes en 2 bits. Las matrices densas (atencion, DeltaNet, hyper-connections), los embeddings y el `lm_head` van en 4 bits, mientras que la tabla de embeddings n-gram de PLE (unos 160 millones de filas) se comprime a 2 bits. El resultado es un unico fichero de 19,9 GB que se carga parcialmente desde almacenamiento, manteniendo en RAM solo las matrices densas (unos 1,6 GB) y los expertos mas frecuentes.

Es relevante porque demuestra una via practica para llevar un MoE de 35B a dispositivos moviles sin depender de llama.cpp, MLX o transformers: el formato `.tm` es exclusivo de Tachyon Mobile y no es portable a otros runtimes. La licencia es Apache-2.0, heredada del modelo base de Alibaba Cloud (equipo Qwen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con DeltaNet y hyper-connections, segun la model card) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4,6 bits (expertos top-64 y matrices densas), 2,6 bits (expertos restantes), 8,5 bits (matrices pequenas y PLE key/value), 2,1 bits (tabla n-gram PLE), bf16 (router), f32 (norm, conv, A_log, dt_bias) |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tm` (propietario de Tachyon Mobile; no compatible con llama.cpp, MLX ni transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos por token. La model card de esta cuantizacion menciona explicitamente componentes de atencion, DeltaNet y hyper-connections, lo que indica una arquitectura hibrida que combina atencion clasica con capas de estado lineal (DeltaNet). No se proporcionan detalles sobre el numero de capas, dimensiones ocultas ni el dataset de entrenamiento del modelo original.

La cuantizacion se realizo con una matriz de importancia (importance matrix) construida a partir de texto en japones, sin entrenamiento adicional. Los 256 expertos por capa se mantienen integros: los 64 mas utilizados en japones se cuantizan a 4 bits con escalas y minimos por grupo de 256, y los 192 restantes a 2 bits. Las matrices densas, embeddings y `lm_head` usan 4 bits; las matrices pequenas y las claves/valores de PLE usan 8 bits; la tabla de embeddings n-gram de PLE (aproximadamente 160 millones de filas) se comprime a 2 bits con escala por fila. El router permanece en bf16 y las normas, convoluciones, `A_log` y `dt_bias` en f32.

En inferencia, solo las matrices densas (unos 1,6 GB) residen permanentemente en RAM; los expertos mas usados se cachean en memoria y el resto, junto con la tabla n-gram, se leen de almacenamiento bajo demanda. Esta estrategia de carga parcial es la que permite ejecutar el modelo en 8 GB de RAM.

## Capacidades

- Generacion de texto en japones e ingles.
- Razonamiento y modo de pensamiento (thinking mode), aunque la configuracion recomendada en la app lo desactiva.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: no confirmado en la model card; depende del soporte del modelo base y del motor Tachyon Mobile.
- Razonamiento multi-paso y uso como agente: no confirmado en la model card.
- Capacidades multilingues limitadas a japones e ingles segun los tags del repositorio.
- Ejecucion on-device en Android (64-bit ARM, 8 GB de RAM o mas) mediante la app poqet mobile.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Asistente conversacional en japones en movil: el modelo puede gestionar conversaciones multi-turno en el dispositivo sin conexion a la nube, usando la configuracion recomendada (thinking off, temperature 0.7, top_k 20, top_p 0.8) y con el limite de temperatura de 0.3 en la parte de respuesta en japones para reducir la mezcla de caracteres chinos.
- Traduccion y resumen japones-ingles on-device: los tags del repositorio declaran soporte para ja y en, y la cuantizacion se optimizo con texto japones, lo que favorece tareas de procesamiento de texto japones en local.
- Privacidad de datos en dispositivos moviles: al ejecutarse completamente en el telefono, el modelo es adecuado para aplicaciones que procesan texto sensible (notas personales, correos, documentos) sin enviar datos a servidores externos.
- Prototipado de aplicaciones Android con LLM integrado: desarrolladores que usen la app poqet mobile o el motor Tachyon Mobile pueden integrar un MoE de 35B en flujos de generacion de texto sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion heterogenea: investigadores interesados en compresion de MoE con matrices de importancia por idioma pueden usar este modelo como referencia de un esquema mixto 4/2 bits con carga parcial desde almacenamiento.
- Generacion de codigo y razonamiento en ingles: aunque no verificado en esta cuantizacion, el modelo base Qwen4-35B-A3B esta orientado a generacion de texto y codigo, por lo que puede emplearse en tareas de asistencia de programacion en ingles dentro de las limitaciones de RAM del dispositivo.
- Despliegue en entornos con almacenamiento rapido y RAM limitada: el diseno de carga bajo demanda de expertos y tabla n-gram es aplicable a dispositivos con 8 GB de RAM donde no cabe el modelo completo en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 8 GB de RAM en el dispositivo (requisito declarado por el autor); las matrices densas ocupan unos 1,6 GB en RAM y el resto se carga desde almacenamiento.
- GPU recomendadas: no disponible; el modelo esta disenado para CPU ARM de 64 bits en Android, no para GPU de escritorio.
- Cabe en GPU consumer: no aplica; el formato `.tm` no es compatible con llama.cpp, MLX ni transformers, por lo que no se puede cargar en GPUs de escritorio con los runtimes habituales.
- Opciones de despliegue: exclusivamente Tachyon Mobile (motor propio de blueqat) y la app poqet mobile (publicacion prevista). No compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tachyon-Mobile | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face (formato `.tm`, solo Tachyon Mobile) |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face (formato original) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. La unica comparacion posible es con el modelo base Qwen4-35B-A3B, del que esta cuantizacion hereda arquitectura y licencia pero no ofrece metricas de rendimiento.

## Limitaciones y advertencias

- Formato propietario: el fichero `.tm` solo se puede cargar con Tachyon Mobile (app poqet mobile); no funciona con llama.cpp, MLX ni transformers, lo que limita su portabilidad.
- No es una release oficial de Qwen: es una cuantizacion modificada por blueqat Inc. sobre Qwen4-35B-A3B.
- Perdida de calidad por cuantizacion: los expertos menos usados en japones se comprimen a 2 bits y la tabla n-gram a 2 bits, lo que puede degradar el rendimiento en dominios distintos al japones o en tareas que activen expertos poco frecuentes.
- Sesgo idiomatico: la matriz de importancia se construyo con texto japones, por lo que la cuantizacion esta optimizada para japones y puede penalizar el ingles u otros idiomas.
- Mezcla de caracteres chinos en japones: la model card indica que se limita la temperatura de la respuesta en japones a 0.3 para reducir la aparicion de caracteres chinos, lo que sugiere un problema conocido de contaminacion linguistica.
- `presence_penalty` a 0 en lugar de 1.5 (valor oficial): el autor indica que el efecto en dispositivo no se ha medido todavia.
- Contexto no especificado: no se indica la longitud de contexto soportada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Requisito de hardware: 8 GB de RAM y CPU ARM de 64 bits; no apto para dispositivos con menos memoria.
- Dependencia de almacenamiento: la carga bajo demanda de expertos y tabla n-gram exige almacenamiento rapido; un almacenamiento lento puede aumentar la latencia.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- Descargas y likes a 0 en el momento de la consulta: el modelo es muy reciente (creado el 16 de diciembre de 2026) y no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/blueqat/Qwen4-35B-A3B-Tachyon-Mobile
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
