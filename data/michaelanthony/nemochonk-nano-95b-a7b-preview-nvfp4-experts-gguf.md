# MichaelAnthony/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Experts-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, publicado en formato de vista previa. Con 95.192.468.215 parámetros totales y 7B parámetros activos (denominación A7B), el modelo sirve tareas de generación de texto multilingüe y conversación. Esta ficha cubre una cuantización GGUF derivada, no el modelo original.

La entrada concreta es `MichaelAnthony/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Experts-GGUF`, un único archivo GGUF de 54.802.977.888 bytes (51,04 GiB) que convierte los 56 tensores de pesos de expertos enrutados del GGUF de WhiskyAKM desde MXFP4 a NVFP4. La conversión empareja bloques MXFP4 de 32 valores en bloques NVFP4 de 64 valores y añade 2,82 GB respecto al GGUF de origen.

Es relevante porque permite ejecutar un MoE de 95B parámetros con pesos de expertos en NVFP4 en runtimes que soportan la arquitectura `nemochonk` y escalas NVFP4 por experto, manteniendo el resto de tensores (Q6_K, Q5_K, F32) en su formato original. La licencia aplicada es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (28 capas MoE, 2 matrices de experto enrutado por capa: up y down); etiqueta de arquitectura `nemochonk` en el GGUF |
| Parametros totales | 95.192.468.215 |
| Parametros activos | 7B (denominacion A7B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF mixto: NVFP4 (160 tensores), Q6_K (266), Q5_K (32), F32 (750); sin tensores MXFP4 |
| Idiomas soportados | Multilingue (etiqueta `multilingual`, sin lista de idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF, un unico archivo `NemoChonk-Nano-95B-A7B-Preview-NVFP4-experts.gguf` (51,04 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 95.192.468.215 parámetros totales y 7B activos. La arquitectura `nemochonk` declara 28 capas MoE, cada una con dos matrices de experto enrutado (up y down). El GGUF distribuido aquí conserva la estructura del modelo base, pero modifica únicamente el almacenamiento de esos expertos enrutados.

Sobre el entrenamiento del modelo original no se aporta información en la documentación disponible: número de tokens, composición del dataset, uso de RLHF o DPO no están indicados. La innovación técnica destacable de esta publicación es la conversión de cuantización: cada par de bloques MXFP4 de 32 valores se combina en un bloque NVFP4 de 64 valores, y cada matriz recibe un tensor de escala F32 con una entrada por experto (512 entradas). Los valores con escalas por debajo del rango representable se redondean. El convertidor decodificó una muestra de 58.720.256 pesos de expertos en ambos formatos, con un error L2 relativo medido de aproximadamente 6,61e-8 sobre esa muestra.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Conversacion multi-turno (etiqueta `conversational`).
- Capacidad multilingue, sin lista detallada de idiomas.
- Formato compatible con endpoints (`endpoints_compatible`).
- No incluye capacidades de vision: los proyectores de vision, los pesos MTP y los binarios de ejecucion se distribuyen por separado.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Pruebas de carga y compatibilidad de runtimes: ejecutar el GGUF con `llama-server` en CPU y contexto de 512 tokens para validar que el runtime soporta la arquitectura `nemochonk` y las escalas NVFP4 por experto antes de desplegar el modelo base.
- Evaluacion de cuantizacion: comparar las salidas del GGUF NVFP4 con las del GGUF de origen MXFP4 (y con la vista previa de Mistral) para medir el impacto de la conversion en tareas concretas, dado que el autor solo ha validado la carga y la generacion corta.
- Mediacion de latencia y memoria en entornos limitados: al almacenar los expertos en NVFP4 y mantener Q6_K en el resto de tensores, se puede estudiar el coste en memoria frente al GGUF de 51,04 GiB con expertos MXFP4.
- Generacion de texto en local con llama.cpp: el repositorio incluye un comando de servidor local con `--device none -ngl 0 --fit off -c 512 -np 1 --no-mmproj` y una peticion de ejemplo a `/completion` con temperatura 0, util para entornos sin GPU.
- Demostraciones de completado de texto: la model card muestra continuaciones deterministas (por ejemplo, "The capital of France is" genera "Paris. It is the largest" como primeros tokens con decodificacion voraz), utiles para verificar integridad tras descargar el archivo.
- Integracion en pipelines internos de evaluacion: usar el archivo como punto intermedio en un flujo de cuantizacion que convierta MXFP4 a NVFP4 antes de pasar a otros formatos o runtimes, aprovechando que el autor documenta el numero de tensores por tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la inferencia en GPU, las mejoras de velocidad, el comportamiento en contexto largo y la precision en tareas no se han evaluado para esta publicacion. Solo se documenta una comprobacion de carga y generacion en CPU con un hilo, contexto de 512 tokens y decodificacion voraz, con dos prompts:

| Prompt | Primeros seis tokens generados |
|---|---|
| The capital of France is | Paris. It is the largest |
| One, two, three, four, | five, six, seven, |

La prueba se realizo con un build local de llama.cpp basado en el commit a7309679fed956cbe27856a5e013835b8c658db5, con cambios locales en la KV cache.

## Requisitos de hardware

- Tamano del archivo: 54.802.977.888 bytes (51,04 GiB); hay que sumar memoria para el runtime, el contexto y los buffers de trabajo.
- VRAM estimada: no disponible en la informacion proporcionada; depende del runtime, del contexto configurado y de si se descargan todos los expertos o se hace offload selectivo.
- GPU recomendadas: no disponibles. El autor solo documenta una prueba en CPU con un hilo y `-ngl 0`.
- Cabe en GPU de consumo: no disponible; el archivo de 51,04 GiB excede la VRAM de las GPU de consumo habituales (24 GB), aunque no se ha verificado el particionado de expertos.
- Opciones de despliegue: llama.cpp / `llama-server` (requiere un build reciente con soporte de NemoChonk y NVFP4), descarga con `hf download` y verificacion con `sha256sum -c SHA256SUMS`.
- Latencia y throughput: no disponibles. No se han evaluado GPU, aceleraciones ni comportamiento en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (MichaelAnthony) | 95,19B totales / 7B activos | no disponible | solo prueba de carga en CPU | Mistral 5 Ecosystem Open-Weight License | GGUF unico, 51,04 GiB |
| Mistral AI NemoChonk Nano 95B A7B Preview | 95,19B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | modelo base en el Hub de Mistral AI |
| WhiskyAKM NemoChonk Nano 95B A7B Preview NVFP4 GGUF | 95,19B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF de origen, 2,82 GB menor, expertos en MXFP4 |

No se dispone de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime que soporte la arquitectura `nemochonk` y aplique escalas NVFP4 por experto; el build usado por el autor es un fork local de llama.cpp con cambios en la KV cache.
- La informacion disponible indica que no se han evaluado la inferencia en GPU, las mejoras de velocidad, el comportamiento en contexto largo ni la precision en tareas.
- NVFP4 describe el almacenamiento de pesos; el archivo no configura la KV cache.
- Los valores de experto con escalas por debajo del rango representable se redondean durante la conversion, lo que puede introducir diferencias numericas no medidas fuera de la muestra analizada.
- Solo se incluye generacion de texto; los proyectores de vision, los pesos MTP y los binarios de ejecucion van aparte.
- La licencia es la Mistral 5 Ecosystem Open-Weight License; hay que leer las secciones 2 y 3 para las condiciones de licencia comercial y sus excepciones.
- No hay informacion sobre sesgos, riesgo de alucinacion ni lista detallada de idiomas mas alla de la etiqueta `multilingual`.
- No hay datos publicados de tool calling, function calling ni del comportamiento como agente.
- El SHA-256 del archivo debe verificarse antes de usarlo; el SHA-256 del GGUF de origen citado es `a415863c0bb53e0af9adf7df78efca4953d1cf9844165bfaa0d6092099f7eb6f`.

## Enlaces

- [Ficha de Hugging Face de este GGUF](https://huggingface.co/MichaelAnthony/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Experts-GGUF)
- [Modelo base (Mistral AI)](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [GGUF de origen de WhiskyAKM](https://huggingface.co/WhiskyAKM/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF)
- [Revision exacta del GGUF de origen](https://huggingface.co/WhiskyAKM/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF/blob/8caa82803b4d26a0097830d8f366a2de3c494491/nemochonk-nano-95b-a7b-preview-nvfp4.gguf)
- [Perfil de MichaelAnthony](https://huggingface.co/MichaelAnthony)
- [Commit de llama.cpp usado en la prueba](https://github.com/ggml-org/llama.cpp/commit/a7309679fed956cbe27856a5e013835b8c658db5)
- [LICENSE.md de la Mistral 5 Ecosystem Open-Weight License](https://huggingface.co/MichaelAnthony/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Experts-GGUF/blob/main/LICENSE.md)
