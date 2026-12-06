# AXERA-TECH/MiniCPM5-2B-AX8860-llama.cpp

## Resumen

MiniCPM5-2B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo de lenguaje MiniCPM5-2B (desarrollado por OpenBMB) sobre la NPU del SoC Axera AX8860 mediante una bifurcación de llama.cpp con kernels propietarios para NPU. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo base de 2.516.756.480 parametros, con pesos en formato GGUF Q8_0 y dos kernels NPU (prefill y decode) que cubren hasta 131.072 tokens de contexto.

El interes de esta publicacion es practico: demuestra la viabilidad de ejecutar un LLM de ~2,5 mil millones de parametros en hardware de borde (edge) con aceleracion NPU, alcanzando 59,5 tokens/s en decodificacion y 6.219 tokens/s en prefill de 4k, con un servidor compatible con la API de OpenAI. Esto abre la puerta a despliegues locales de asistentes conversacionales con tool calling y modo de razonamiento (thinking) sin depender de la nube.

La relevancia actual radica en el creciente ecosistema de inferencia en dispositivos (on-device) y en la maduracion de llama.cpp como capa de abstraccion para acceleradores no-GPU. El paquete incluye scripts de ejecucion, benchmark y perplexidad, y admite tanto GGUF Q8_0 como F16, convirtiendo los pesos a MXFP8 en carga con cache KV en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B); despliegue via llama.cpp con kernels NPU Axera |
| Parametros totales | 2.516.756.480 (~2,52 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | hasta 131.072 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (oficial) y F16; conversion a MXFP8 en carga; KV cache BF16 |
| Idiomas soportados | no disponible (la model card muestra evaluacion de perplexidad en chino e ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q8_0, F16) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer de aproximadamente 2,52 mil millones de parametros desarrollado por OpenBMB. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. La model card del paquete AX8860 se centra en el despliegue, no en el entrenamiento del modelo base.

La innovacion tecnica de esta publicacion reside en el runtime: una bifurcacion de llama.cpp (ZHEQIUSHUI/llama.cpp, commit 6613735ce) con dos kernels NPU compilados estaticamente para el AX8860, uno para prefill y otro para decode (incluyendo la cabeza de salida). Los pesos se convierten de GGUF a MXFP8 al cargar, con cache KV en BF16. Un unico conjunto de kernels cubre hasta 131.072 tokens, asignando la KV segun el parametro `-c`. No hay cabeza MTP, por lo que no se soporta decodificacion especulativa MTP. El runtime ocupa los 4 nucleos NPU de forma exclusiva.

## Capacidades

- Generacion de texto y completado de prompts (modo completion via `run.sh`).
- Conversacion multi-turno en CLI interactiva (`run.sh -c`).
- Modo de razonamiento conmutable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling / function calling, usando la plantilla `chat_template.jinja` incluida en el paquete.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) en el puerto configurable.
- Soporte de contexto largo de hasta 131.072 tokens.
- Evaluacion de perplexidad reproducible (`bench.sh ppl`).
- Capacidades multilingues: la model card reporta PPL en chino (16,70 con `-ub 1`) e ingles (13,33 con `-ub 1`), lo que evidencia manejo de ambos idiomas, aunque no se enumeran idiomas oficiales.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo se ejecuta integramente en la NPU del AX8860 con un servidor OpenAI-compatible, lo que permite desplegar un chatbot local sin conexion a Internet ni dependencia de la nube, con 59,5 tokens/s de decodificacion.
- Automatizacion industrial o de kiosco con contexto largo: gracias a los 131.072 tokens de ventana, se puede inyectar documentacion tecnica extensa o historiales de sesion prolongados en un unico prompt, manteniendo 52,1 tokens/s de decode incluso con prompts de 3.907 tokens.
- Tool calling en pipelines de automatizacion: la plantilla `chat_template.jinja` y el soporte de function calling permiten integrar el modelo como agente que invoca APIs locales (sensores, bases de datos, servicios REST) en entornos embebidos.
- Razonamiento conmutable para tareas de distinta latencia: el interruptor `enable_thinking` permite activar el modo de razonamiento para tareas complejas y desactivarlo para respuestas rapidas, ajustando el coste computacional por consulta.
- Procesamiento de documentos en el borde: con 6.219 tokens/s de prefill a 4k, es viable resumir o extraer informacion de documentos de varios miles de tokens en menos de un segundo de prefill antes de generar la respuesta.
- Prototipado y evaluacion de modelos en hardware NPU: el paquete incluye `bench.sh` y `bench.sh ppl`, lo que facilita medir throughput, latencia y perplexidad para validar el AX8860 como plataforma de inferencia antes de un despliegue productivo.
- Servicio de completado de texto para aplicaciones locales: el modo completion (`run.sh "prompt" N`) permite integrar el modelo como motor de autocompletado o generacion en herramientas de escritorio.

## Benchmarks y rendimiento

Datos de rendimiento reportados en la model card (generacion de 50 tokens):

| Prompt | `-c` | Tiempo de prompt | Decode (tokens/s) |
|---|---:|---:|---:|
| 5 tokens | 8192 | 0,04 s | 59,5 |
| 46 tokens | 8192 | 0,05 s | 59,2 |
| 3907 tokens | 8192 | 0,63 s | 51,9 |
| 5 tokens | 131072 | 0,04 s | 59,2 |
| 3907 tokens | 131072 | 0,63 s | 52,1 |

Metricas agregadas: decode 59,5 tokens/s; prefill de prompt de 4k a 6.219 tokens/s (3.907 tokens en 0,63 s).

Perplexidad (`sh bench.sh ppl`, `-c 512`):

| Idioma | `-ub 1` | `-ub 4` |
|---|---:|---:|
| Chino | 16,70 | 16,72 |
| Ingles | 13,33 | 13,44 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC Axera AX8860 con SDK V0.5.1 o superior. No es ejecutable en GPU convencional con este paquete.
- NPU: el runtime ocupa los 4 nucleos NPU de forma exclusiva; el servidor se ejecuta con `-np 1`.
- Memoria: el peso Q8_0 ocupa 2,68 GB; el repositorio completo pesa 2,8 GB. La KV cache se asigna segun `-c` (BF16), por lo que contextos de 131.072 tokens requieren memoria adicional proporcional.
- VRAM estimada para inferencia: no aplica en el sentido de GPU; la memoria depende de la RAM/NPU del AX8860 y del contexto configurado. No disponible el dato exacto de memoria total necesaria.
- GPU recomendadas: no aplica; el paquete esta ligado al AX8860. Para ejecutar el modelo base en GPU habria que usar el repositorio original openbmb/MiniCPM5-2B con otro runtime.
- Cabe en consumer GPU: no aplica a este paquete; el modelo base de 2,52 B en Q8_0 (~2,68 GB) cabria teoricamente en GPUs de consumo con suficiente VRAM, pero no es el objetivo de esta publicacion.
- Opciones de despliegue: llama.cpp bifurcado (ZHEQIUSHUI/llama.cpp) con kernels NPU; scripts `run.sh` (completion, chat, server) y `bench.sh` (rendimiento y perplexidad).
- Latencia y throughput: decode 59,5 tokens/s (prompts cortos) y 51,9-52,1 tokens/s (prompt de 3.907 tokens); prefill 6.219 tokens/s a 4k.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (LLM de ~2,5 B para edge/NPU) ni resultados de benchmarks que permitan una comparacion rigurosa. El modelo base openbmb/MiniCPM5-2B seria el termino de comparacion natural, pero no se dispone de sus especificaciones completas ni de sus resultados en la informacion facilitada.

## Limitaciones y advertencias

- Dependencia de hardware especifico: solo funciona en Axera AX8860 con SDK V0.5.1 o superior; no es portable a GPU, CPU generica ni otras NPU sin recompilar kernels.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base openbmb/MiniCPM5-2B y la del runtime antes de un despliegue productivo.
- Idiomas no declarados oficialmente: aunque la PPL se evalua en chino e ingles, no se enumeran idiomas soportados; el rendimiento en castellano no esta verificado.
- Sin decodificacion especulativa MTP: el modelo no incluye cabeza MTP, por lo que no se puede acelerar la generacion con esa tecnica.
- Uso exclusivo de la NPU: el runtime ocupa los 4 nucleos NPU, lo que impide compartir el acelerador con otras cargas concurrentes.
- Modo chat requiere terminal interactiva: `run.sh -c` no funciona en entornos no interactivos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de sesgos en la informacion disponible; como todo LLM de ~2,5 B, es esperable una tasa de alucinacion superior a modelos de mayor tamano.
- Pesos en Q8_0 y F16: la cuantizacion Q8_0 implica una perdida de precision respecto a F16; la model card no reporta la degradacion de calidad asociada.
- Repositorio con pocas descargas (78) y un unico like: senal de baja validacion comunitaria; conviene reproducir los benchmarks y la perplexidad antes de confiar en las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM5-2B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Runtime llama.cpp bifurcado: https://github.com/ZHEQIUSHUI/llama.cpp (commit `6613735ce`)
