# flaviodelgrosso/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. Este repositorio concreto, publicado por el usuario flaviodelgrosso, no contiene el modelo original en formato transformers, sino una conversion a GGUF en precision BF16 sin perdida (lossless), pensada para ejecutarse con Razor, un runtime propietario para Apple Silicon que aun no ha sido publicado como codigo abierto. El checkpoint original declara 56.376.690.560 parametros totales en safetensors, aunque el nombre comercial indica 35B, lo que sugiere que la cifra de 35B corresponde a parametros activos por token en el esquema MoE.

La relevancia de esta publicacion es doble. Por un lado, ofrece una conversion fiel del checkpoint oficial (revision 849378c8db0d4537b7c6731738147378729d8920) conservando los bits BF16 originales y almacenando normas e hiper-conexiones en F32, con una divergencia medida de KL media 0.00001 sobre los 16 tokens mas probados y 100% de coincidencia top-1 en 209 posiciones. Por otro lado, incluye la cabeza de borrador (draft head) integrada para decodificacion especulativa, lo que elimina la necesidad de un modelo borrador separado.

El punto critico es que el archivo no es utilizable hoy con herramientas estandar: esta disenado para Razor, un runtime no publicado, y requiere un Mac Apple Silicon con 128 GB de memoria unificada y unos 114 GB de disco libre. Ademas, es exclusivamente de texto: el codificador de vision del checkpoint original no esta incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real en safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 35B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin perdida (lossless); normas e hiper-conexiones en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-BF16.gguf`, 113,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de su condicion de MoE y de la presencia de hiper-conexiones (hyper-connection mixers), que en esta conversion se almacenan en F32. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Estos datos corresponden a la model card del modelo original, que no forma parte de la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es la conversion lossless a GGUF: cada peso conserva los bits BF16 exactos del checkpoint, y la fidelidad se valida comparando la salida con la implementacion oficial de transformers (KL media 0.00001 sobre top-16 y 100% de acuerdo top-1 en 209 posiciones). Ademas, el archivo incorpora la cabeza de borrador integrada para decodificacion especulativa, de modo que el runtime puede acelerar la generacion sin cargar un modelo borrador aparte. El peso se reparte en unos 67,5 GiB cargados en memoria y unos 38 GiB de tabla de busqueda de n-gramas que permanece en disco.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo, segun la categoria del modelo base Qwen4-35B-A3B (no detallado en la informacion).
- Decodificacion especulativa integrada mediante cabeza de borrador incluida en el propio archivo.
- Servicio mediante APIs compatibles con OpenAI y Anthropic a traves de Razor, con id de modelo `qwen4-35b-a3b`.
- Soporte de agentes de codigo y clientes de chat conectados a la API servida.
- Capacidades multilingues: no disponibles en la informacion.
- Vision: no incluida (el codificador de vision del checkpoint no forma parte de este archivo).
- Tool calling / function calling: no disponible en la informacion.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: con Razor, un Mac con 128 GB puede servir el modelo mediante API compatible con OpenAI y conectar agentes de codigo directamente, sin depender de la nube.
- Chat conversacional multi-turno en estacion de trabajo: el modelo se sirve con APIs compatibles con OpenAI y Anthropic, de modo que clientes de chat existentes pueden apuntar al endpoint local.
- Evaluacion de decodificacion especulativa: la cabeza de borrador integrada permite medir la ganancia de throughput (de ~55 a ~79 tokens/s en sesion unica segun el autor) sin montar un modelo borrador separado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en memoria local, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Pruebas de fidelidad de conversiones GGUF: el archivo sirve como referencia lossless para validar pipelines de conversion frente a la implementacion oficial de transformers.
- Servicio multi-sesion en un unico equipo: el autor reporta ~199 tokens/s con 8 sesiones simultaneas, util para pequenos equipos que comparten una estacion de trabajo.
- Investigacion sobre MoE en hardware de consumo profesional: permite estudiar el comportamiento de un MoE de ~56B parametros totales en memoria unificada de 128 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta velocidades de inferencia medidas en un Apple M5 Max con 128 GB y prompt de 2.048 tokens:

| Configuracion | Tokens/s |
|---|---:|
| Sesion unica | ~55 |
| Sesion unica con decodificacion especulativa | ~79 |
| 8 sesiones simultaneas | ~199 |

## Requisitos de hardware

- Memoria: Apple Silicon Mac con 128 GB de memoria unificada; aproximadamente 67,5 GiB del archivo se cargan en memoria y el resto (unos 38 GiB de tabla n-gramas) permanece en disco.
- Disco: unos 114 GB libres.
- Sistema operativo: macOS 15 o posterior.
- GPU: no aplica GPU dedicada; el runtime Razor esta desarrollado y probado en un Apple M5 Max.
- Cabe en GPU de consumo (RTX 4090, etc.): no disponible; el formato y el runtime estan orientados a memoria unificada de Apple Silicon.
- Opciones de despliegue: exclusivamente Razor (`razor serve --model ... --speculation opportunistic`), runtime no publicado. No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ~55 tokens/s en sesion unica, ~79 con decodificacion especulativa y ~199 con 8 sesiones, medidos en M5 Max con prompt de 2.048 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables, y no se dispone de resultados de benchmarks del modelo base Qwen4-35B-A3B en esta ficha.

## Limitaciones y advertencias

- El runtime Razor no es de codigo abierto y no ha sido publicado: los pesos se pueden descargar, pero no ejecutar con Razor hasta su publicacion.
- No es compatible con herramientas GGUF estandar conocidas (llama.cpp, Ollama, vLLM, TGI) segun la informacion disponible; el formato esta ligado a Razor.
- Requiere hardware muy especifico: Mac Apple Silicon con 128 GB de memoria unificada y macOS 15 o posterior.
- Solo texto: el codificador de vision del checkpoint original no esta incluido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse con el modelo base.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0, igual que el modelo original, lo que permite uso comercial, pero la dependencia de un runtime propietario puede condicionar el despliegue en produccion.
- La fidelidad reportada (KL 0.00001, 100% top-1) procede de mediciones del propio autor y no de una evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flaviodelgrosso/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/flaviodelgrosso/Qwen4-35B-A3B-GGUF/blob/main/LICENSE
