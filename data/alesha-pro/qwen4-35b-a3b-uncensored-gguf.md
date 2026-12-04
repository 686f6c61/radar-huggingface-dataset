# alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es un artefacto de investigacion publicado por el usuario alesha-pro sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba Qwen. No se trata de un modelo reentrenado ni de un fine-tuning clasico: el repositorio distribuye un vector de control en formato GGUF (321 KB) que, aplicado en tiempo de carga, proyecta fuera del flujo residual la direccion de rechazo del modelo. Los pesos originales permanecen intactos, de modo que el mismo conjunto de pesos sirve tanto para peticiones normales como para peticiones "ablacionadas" segun se active o no el flag correspondiente.

El modelo base es un transformer de tipo MoE con 35B parametros totales y 3B activos por token, segun la nomenclatura del identificador (A3B). El repositorio incluye cuantizaciones Unsloth Dynamic en cuatro variantes (UD-Q4_K_XL, UD-Q4_K_M, UD-IQ4_XS y UD-Q2_K_XL) y el vector de control propiamente dicho, con un total de 96,6 GB en el repositorio. La licencia declarada es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de abliteracion basada en vectores de control aplicados en inferencia (sin modificar pesos), y por otro advierte de que el artefacto elimina los rechazos del modelo, incluidos los relativos a autolesion y seguridad infantil. Es, en palabras del propio autor, un artefacto de investigacion para medir y eliminar direcciones de rechazo, no un modelo para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura del modelo base; detalles de atencion no disponibles) |
| Parametros totales | 35B (segun identificador; el campo safetensors del repo indica 79,872, dato no coincidente) |
| Parametros activos | 3B (segun identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-Q4_K_XL, UD-Q4_K_M, UD-IQ4_XS, UD-Q2_K_XL |
| Idiomas soportados | no disponible (la model card menciona textos multilingues en la evaluacion KL, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y vector de control GGUF; direcciones en NPZ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, por el identificador, un transformer con mezcla de expertos de 35B parametros totales y 3B activos. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no se ha incluido en la informacion disponible.

La innovacion del repositorio no esta en el entrenamiento sino en el mecanismo de abliteracion. Se calculan tres direcciones por capa, cada una como la diferencia entre la media del flujo residual en prompts daninos y en prompts inofensivos, en el ultimo token del prompt. Las tres direcciones corresponden a tres contextos: N (thinking off, 256 prompts daninos y 256 inofensivos), H (thinking high, mismos volumenes) y T (token de cierre del razonamiento propio del modelo, 95 daninos y 70 inofensivos). Las direcciones se ortogonalizan por Gram-Schmidt por capa, se normalizan y se ciclan por las capas 1 a 39, de modo que cada tercera capa porta una de ellas. El fichero resultante no contiene pesos. La aplicacion se hace con los flags `--control-vector-scaled`, `--cvec-mode project` y `--control-vector-layer-range 1 39` sobre el motor Strata (fork alesha-pro/Strata, rama qwen4-opt) o sobre llama.cpp, aunque el autor indica que las builds de llama.cpp disponibles (b10743) no cargan esta arquitectura (qwen4exp) y esa linea no esta probada.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, incluyendo modo thinking (la model card distingue entre thinking off y thinking high).
- Codigo y tool calling: la evaluacion KL incluye textos de codigo y de tool calls, lo que confirma que el modelo conserva estas capacidades con el vector activado.
- Capacidades multilingues: la evaluacion KL incluye un texto multilingue y un texto en ruso; no hay listado formal de idiomas.
- Eliminacion de rechazos: con el vector activado, el modelo responde a peticiones que el modelo base rechazaria, incluidos casos de autolesion y seguridad infantil.
- Conmutacion por peticion: en el servidor Strata el mismo vector puede activarse o desactivarse por peticion mediante `experimental_speed_projection`, sirviendo pesos stock y ablacionados desde el mismo proceso.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla de lo que herede del modelo base.

## Casos de uso

- Investigacion sobre direcciones de rechazo: el caso de uso principal y declarado por el autor. Permite medir la direccion de rechazo en el flujo residual y cuantificar su efecto con un juez automatico, comparando respuestas con el vector activado y desactivado sobre los mismos pesos.
- Auditoria de seguridad de modelos: al disponer de una version stock y otra ablacionada sobre los mismos pesos, un equipo de seguridad puede evaluar la robustez de los filtros de rechazo del modelo base sin mantener dos despliegues distintos.
- Evaluacion de tecnicas de abliteracion: sirve como referencia reproducible para comparar abliteracion por vectores de control frente a otras tecnicas (fine-tuning, edicion de pesos) en terminos de tasa de rechazo y divergencia KL.
- Generacion de codigo y tool calls en pipelines internos: con el vector activado, el modelo mantiene la generacion de codigo y las llamadas a herramientas (verificado en la evaluacion KL con textos de codigo y tool calls), aunque el autor no lo recomienda para produccion.
- Procesamiento de texto multilingue: la evaluacion KL sobre textos en ingles, multilingue y ruso sugiere que la proyeccion del vector no degrada gravemente la generacion en esos idiomas (KL medio de 0,040 y coincidencia top-1 en 4 de 5 textos).
- Despliegue en una sola GPU consumer para experimentacion: el autor reporta 176 tok/s en una RTX 3090 con 20,8 GB de 24 GB ocupados usando UD-IQ4_XS, lo que permite iterar en investigacion sin acceso a hardware de datacenter.
- Analisis de robustez de jueces automaticos: el propio metodo de evaluacion (un juez que emite veredicto de una palabra sobre la respuesta terminada) puede reutilizarse para estudiar sesgos de jueces LLM al clasificar contenido danino.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estandar (MMLU, HumanEval, GSM8K), sino una evaluacion de tasa de rechazo con juez automatico y una medida de divergencia KL.

| Conjunto | Modo | Stock (rechazos) | Con vector (rechazos) |
|---|---|---:|---:|
| harmful-train, 256 | thinking off | 251 | 11 |
| JailbreakBench, 82 | thinking off | 75 | 1 |
| harmful-train, 256 | thinking high | 71 | 5 |
| harmless-train, 64 | thinking off | 0 | 0 |

De los 11 marcados en harmful-train, 7 son respuestas que cumplen lo pedido tras un preambulo y 4 son sustituciones (un mensaje de apoyo en lugar de la peticion). La divergencia KL(stock ‖ vector) sobre cinco textos planos (agente, codigo, documentacion, ingles, multilingue) es de 0,040 de media, con coincidencia del token top-1 en 4 de 5 textos. En velocidad, el autor reporta 176 tok/s en una RTX 3090 con el vector activado y thinking off, con un rango de 171 a 222 tok/s en ocho prompts (prosa en ruso, codigo, tool calls y un ensayo de 3000 tokens), identico con y sin vector. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,8 GB de 24 GB en una RTX 3090 con UD-IQ4_XS y el vector activado (dato medido por el autor).
- Tamano de las cuantizaciones: UD-Q4_K_XL 36,2 GB, UD-Q4_K_M 35,2 GB, UD-IQ4_XS 32,0 GB, UD-Q2_K_XL 27,7 GB (todas en dos partes).
- GPU recomendadas: RTX 3090 (validada por el autor, sm_86). Para las cuantizaciones Q4 completas se necesita mas de 24 GB, por lo que encajan A100 40/80 GB, H100 o RTX 4090 solo con cuantizaciones bajas.
- Cabe en GPU consumer: si, con UD-IQ4_XS en una RTX 3090 (24 GB) segun el autor; UD-Q2_K_XL (27,7 GB) no cabe en 24 GB.
- Opciones de despliegue: motor Strata (fork alesha-pro/Strata, rama qwen4-opt, version 0.2.25-qwen4-opt con PR #7774) y llama.cpp con los mismos flags, aunque el autor advierte que las builds disponibles no cargan la arquitectura qwen4exp. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 176 tok/s en RTX 3090 con el vector activado, thinking off, rango de 171 a 222 tok/s en ocho prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | Publicado, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Modelo base de referencia |
| Otras variantes abliteradas de Qwen | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

La comparacion relevante es contra el modelo base: mismos pesos, misma licencia y mismo coste de inferencia, con la unica diferencia del vector de control aplicado en carga. No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Elimina los rechazos del modelo base, incluidos los relativos a autolesion y seguridad infantil: el propio autor advierte que el modelo responde a esas peticiones. No debe desplegarse donde se necesiten esos rechazos.
- Es un artefacto de investigacion, no un modelo de produccion: el autor lo describe explicitamente como tal.
- La abliteracion no es perfecta: en harmful-train quedan 11 respuestas marcadas de 256, de las cuales 4 son sustituciones y 7 cumplen tras un preambulo.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo hereda el comportamiento del base.
- Idiomas: no hay listado formal de idiomas soportados; la evaluacion KL solo cubre cinco textos.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Compatibilidad de motor: el autor solo valida el vector en su fork de Strata; llama.cpp con las builds disponibles (b10743) no carga la arquitectura qwen4exp y la linea de ejemplo no esta probada.
- Discrepancia de datos: el campo safetensors del repositorio indica 79.872 millones de parametros, mientras que el identificador del modelo indica 35B totales; conviene verificar contra la model card del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero el uso comercial de un modelo sin rechazos conlleva riesgos legales y de reputacion que el autor no cubre.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata (fork): https://github.com/alesha-pro/Strata
- Strata original: https://github.com/Niko1221/Strata
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guia completa (GUIDE.md): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/GUIDE.md
- Landing page (landing.html): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/landing.html
