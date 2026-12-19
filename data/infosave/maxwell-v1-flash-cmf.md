# infosave/Maxwell-V1-Flash-cmf

## Resumen

Maxwell-V1-Flash-cmf es la version cuantizada en formato CMF del modelo Maxwell-V1-Flash, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por el equipo Maxwell y empaquetado por infosave. El modelo original esta disenado para razonamiento y tareas agenticas, con una ventana de contexto de 256.000 tokens y licencia Apache-2.0.

La particularidad de esta ficha es el formato de empaquetado y el motor de inferencia: los pesos se distribuyen en archivos CMF unicos que se ejecutan con `cortiq`, un motor escrito en Rust sin dependencias de Python ni de frameworks de machine learning. Esto permite ejecutar el modelo completo de 35B en una sola GPU de 24 GB (por ejemplo, una NVIDIA L4) mediante cuantizacion de 4 bits, con velocidades de decodificacion de 66,3 tok/s sin prompt y 61,4 tok/s tras un prompt de 2.048 tokens.

El modelo resulta relevante porque combina un MoE de gran tamano con contexto muy largo (256K) y un stack de inferencia ligero y portable (CUDA, Vulkan, DX12 y CPU), lo que reduce la barrera de hardware para desplegar modelos de razonamiento y tool calling en entornos con GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con atencion block-sparse y capa de multi-token prediction |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 256.000 tokens (256K) |
| Tipos de cuantizacion | 4-bit (`q4tp`: expertos enrutados, atencion, expertos compartidos y FFN densos en 4 bits; cabeza en 8 bits) y 8-bit (`q8_2f`); embedding en f16; routers, hyper-connections e indice de bloques de atencion en f32 |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru), tailandes (th), vietnamita (vi), indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (archivos `.cmf`), ejecutables con el motor `cortiq` |

## Arquitectura y entrenamiento

Maxwell-V1-Flash es un modelo de mezcla de expertos con 35B parametros totales y 3B activos por token. La arquitectura incorpora atencion block-sparse, en la que el propio modelo selecciona los bloques de atencion relevantes, y una capa de multi-token prediction presente en el checkpoint original que permite decodificacion especulativa (activada con `CMF_MAXWELL_SPEC=1` en CUDA). El modelo base esta orientado a razonamiento y trabajo agentico.

La version CMF no es un reentrenamiento, sino una cuantizacion post-entrenamiento del checkpoint original. En el archivo de 4 bits, todas las matrices excepto la cabeza estan calibradas con GPTQ sobre texto en prosa, codigo Rust y codigo Python que no forman parte de los textos de evaluacion: los expertos enrutados se calibraron sobre 65.536 tokens, y la atencion, los expertos compartidos y las FFN densas sobre 3.072 tokens. La cabeza se mantiene en 8 bits. En ambos archivos el embedding es f16 y los routers, las hyper-connections y el indice de bloques de atencion son f32.

No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en seis idiomas: ingles, chino, ruso, tailandes, vietnamita e indonesio.
- Razonamiento y trabajo agentico, segun la descripcion del modelo base.
- Soporte de tool calling / function calling (etiqueta `tool-calling` en la model card).
- Contexto largo de hasta 256.000 tokens, con atencion block-sparse que selecciona bloques de forma dinamica.
- Decodificacion especulativa mediante la capa de multi-token prediction del checkpoint (opcional, activable con `CMF_MAXWELL_SPEC=1` en CUDA).
- Ejecucion en GPU NVIDIA via CUDA o Vulkan, GPU AMD e Intel via Vulkan/DX12, Apple Silicon y CPU.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 256.000 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar codigo en Rust y Python, lenguajes presentes en su calibracion de cuantizacion.
- Agentes autonomos multi-paso: su orientacion a razonamiento y trabajo agentico, junto con tool calling, permite construir agentes que planifican, invocan herramientas y verifican resultados en varios pasos.
- Analisis de documentos extensos: con 256K de contexto puede procesar informes, contratos o bases de codigo completas en una sola pasada, extrayendo resumenes o respondiendo preguntas sobre el contenido.
- Despliegue en hardware modesto: la cuantizacion de 4 bits permite ejecutar el modelo completo de 35B en una GPU de 24 GB (NVIDIA L4), lo que habilita inferencia de un MoE grande en entornos con GPUs de gama media o en la nube a bajo coste.
- Procesamiento multilingue en mercados asiaticos: cubre chino, tailandes, vietnamita e indonesio, util para traduccion, clasificacion o generacion de contenido en esas regiones.
- Razonamiento en entornos sin Python: el motor `cortiq` en Rust permite integrar el modelo en sistemas embebidos o servicios nativos sin dependencias de Python ni frameworks de ML.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (12 ventanas de 512 tokens en test; y 2 ventanas de 6.144 tokens):

| Archivo | Cuantizacion | Tamano | WikiText-2 ppl | Rust ppl | Python ppl | WikiText-2, ventanas de 6.144 tokens |
|---|---|---:|---:|---:|---:|---:|
| `Maxwell-V1-Flash-q4tp.cmf` | 4-bit | 20,50 GB | 31,78 | 7,21 | 7,51 | 20,61 |
| `Maxwell-V1-Flash-q8_2f.cmf` | 8-bit | 37,82 GB | 33,07 | 7,05 | 7,16 | 20,68 |
| Referencia: Transformers bf16 | — | 73,64 GB | 32,80 | 7,05 | 7,03 | 20,75 |

Rendimiento en NVIDIA L4 (24 GB), backend CUDA, un solo stream:

| Prompt (tokens) | Primer token, s (`q4tp`) | Primer token, s (`q8_2f`) | Decode, tok/s (`q4tp`) | Decode, tok/s (`q8_2f`) | Memoria pico, GB (`q4tp`) | Memoria pico, GB (`q8_2f`) |
|---:|---:|---:|---:|---:|---:|---:|
| 2.048 | 2,01 | 4,10 | 61,4 | 38,0 | 19,7 | 21,6 |
| 8.192 | 10,9 | 17,7 | 47,7 | 31,4 | 20,6 | 20,2 |
| 16.384 | 27,9 | no disponible | no disponible | no disponible | no disponible | no disponible |

Otros datos de rendimiento medidos:

- Sin prompt, el archivo de 4 bits decodifica a 66,3 tok/s y el de 8 bits a 21,8 tok/s en la L4.
- Con `CMF_MAX_SEQ=32768`, el archivo de 4 bits decodifica a 55,0 tok/s (los expertos enrutados se transmiten desde memoria del host).
- En Vulkan sobre la misma L4, el archivo de 4 bits alcanza 38,8 tok/s; un prompt de 16.384 tokens se lee en 109,7 s y despues escribe a 24,6 tok/s.
- Con decodificacion especulativa activada (`CMF_MAXWELL_SPEC=1`), el decode pasa de 65,5 a 67,2 tok/s; tres cuartas partes de los borradores se aceptan.
- Las respuestas greedy del archivo de 8 bits se compararon token a token con Transformers bf16 en cuatro prompts de 40 tokens: tres son identicas y la cuarta difiere en un token.

## Requisitos de hardware

- Archivo `q4tp` (20,50 GB): requiere una GPU de 24 GB y 24 GB de memoria del host; los expertos residen en la tarjeta con unas 18.000 posiciones de contexto. Con `CMF_MAX_SEQ` mas largo, los expertos se transmiten desde memoria del host paginada.
- Archivo `q8_2f` (37,82 GB): requiere una GPU de 24 GB y 42 GB de memoria del host; los expertos residen en memoria del host paginada y se cargan en la tarjeta en bloques de 18 GB segun los elige el router.
- GPU recomendadas: NVIDIA L4 (24 GB) es el hardware de referencia medido. No se han publicado mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos especificos para RTX 4090 u otras consumer GPUs; el requisito minimo documentado es una GPU de 24 GB.
- Opciones de despliegue: motor `cortiq` (Rust 1.88 o superior; requiere cortiq 0.9.12 o posterior), con backend CUDA (CUDA 12, NVRTC y cuBLAS en tiempo de ejecucion) o Vulkan/DX12 (AMD, Intel, NVIDIA), Apple Silicon y CPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (61,4 tok/s de decode tras prompt de 2.048 tokens con el archivo de 4 bits en L4).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos MoE de tamano similar en la informacion proporcionada. La unica referencia disponible es el propio checkpoint original en Transformers bf16, con el que se compara en la tabla de perplejidad:

| Modelo | Parametros | Contexto | WikiText-2 ppl | Licencia | Formato |
|---|---|---|---|---|---|
| Maxwell-V1-Flash-cmf (q4tp) | 35B (3B activos) | 256K | 31,78 | Apache-2.0 | CMF |
| Maxwell-V1-Flash-cmf (q8_2f) | 35B (3B activos) | 256K | 33,07 | Apache-2.0 | CMF |
| Maxwell-V1-Flash (bf16) | 35B (3B activos) | 256K | 32,80 | Apache-2.0 | Transformers |

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una degradacion moderada de la perplejidad frente a bf16 (31,78 frente a 32,80 en WikiText-2), aunque en ventanas de 6.144 tokens el resultado es ligeramente mejor (20,61 frente a 20,75).
- El modelo esta orientado a razonamiento y tareas agenticas; no se documentan capacidades de vision ni audio.
- Los idiomas soportados se limitan a seis (en, zh, ru, th, vi, id); no se menciona espanol.
- La ejecucion depende exclusivamente del motor `cortiq` (Rust 1.88+, cortiq 0.9.12+); no hay soporte documentado para ecosistemas como vLLM, llama.cpp u Ollama, lo que puede limitar la integracion en infraestructuras existentes.
- El archivo de 8 bits necesita 42 GB de memoria del host ademas de la GPU, lo que puede ser un cuello de botella en servidores con poca RAM.
- La decodificacion especulativa esta desactivada por defecto y solo esta disponible en CUDA.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni datos de evaluacion en tareas de seguridad.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Maxwell-V1-Flash-cmf
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
