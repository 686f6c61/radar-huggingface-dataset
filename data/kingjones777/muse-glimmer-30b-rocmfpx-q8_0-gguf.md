# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF es una cuantizacion de 8 bits en formato ROCmFPX del modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models), publicada por el usuario kingjones777. El repositorio contiene un unico archivo GGUF de 26,85 GiB (28.826.594.688 bytes) generado a partir del GGUF BF16 original de 55.725.514.112 bytes, no una recuantizacion de un archivo ya reducido, con un promedio medido de 8,28 bits por peso. El modelo base tiene 27.854.794.240 parametros y esta orientado a tareas de imagen-texto-a-texto (vision) y conversacion.

La relevancia de esta publicacion es de infraestructura: ROCmFPX es un formato de tensor para el fork de llama.cpp mantenido por la comunidad ROCmFPX, y la arquitectura `muse-glimmer` no existe en llama.cpp upstream. Por tanto, el archivo solo carga con un arbol de compilacion que incluya tanto la arquitectura `muse-glimmer` como los tipos de tensor ROCmFP4. El autor publica ambos en su fork `kingjones30/ROCmFPX` y una implementacion completa del port (grafo de texto, proyector de vision y parser de chat) como parche aplicable de 20 archivos.

El objetivo declarado es ejecutar un modelo de 27,8 mil millones de parametros en un AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151, GPU Radeon 8060S, 128 GB de memoria unificada) con ventana de contexto de 131.072 tokens y decodificacion especulativa mediante un cabeza DFlash, no MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (arquitectura propia no upstream en llama.cpp; incluye grafo de texto y proyector de vision) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ggml ftype 111) en capas feed-forward y atencion a 8,25 bpw; Q8_0 en cabeza de salida y embeddings de entrada a 8,5 bpw; norms y scales en FP32; proyector de vision en BF16 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); archivo mmproj BF16 separado de 3,85 GB |
| Tamano del archivo principal | 26,85 GiB (28.826.594.688 bytes) |
| BPW efectivo | 8,28 (medido por el autor) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 / Radeon 8060S / gfx1151 (preview para gfx1100-1103, gfx1150, gfx1152, gfx1200, gfx1201) |
| Decodificacion especulativa | DFlash (no MTP) |
| Repo | 32,7 GB en el Hub |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta-Models, con un grafo de texto y un proyector de vision que permiten entrada de imagen y texto y salida de texto. El port a llama.cpp requiere tres piezas independientes, segun el autor: grafo de texto, proyector de vision y parser de chat; las tres se distribuyen en `patches/muse-glimmer-complete.patch` (20 archivos, 81.968 bytes, `git apply --check` limpio).

No se dispone de datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) ni sobre innovaciones de atencion (lineal, ventana deslizante, etc.). Lo unico documentado es el proceso de cuantizacion: el archivo se obtuvo del GGUF BF16 del modelo base, con capas feed-forward y de atencion almacenadas en ROCmFPX a 8 bits y ancho de bit medio de 8,28; los tipos de tensor ROCmFP4/ROCmFPX no estan reconocidos por el Hub, por lo que la etiqueta de tamano de Hugging Face puede diferir de la tabla leida de las cabeceras del archivo.

Una peculiaridad funcional relevante: segun la model card, el modelo siempre razona ("the model always thinks"). Los niveles de razonamiento son `low`, `medium`, `high` y `xhigh`; el valor por defecto del fabricante es `high`, y a partir de Super Roc 0.27.1 el servidor arranca en `low` si no se especifica nivel. La model card y las mediciones asocian estos niveles a las etiquetas think propias del pipeline de chat.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto declarado de 131.072 tokens.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`): segun el autor, la prueba de vision con posicionamiento de 256x256 es correcta, aunque exige `-fa off` (Flash Attention desactivado). El build medido con Super Roc 0.20.2 no soporta vision ("Vision: unsupported by this build"), por lo que la vision depende del build y del parche.
- Modo de razonamiento siempre activo con cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`).
- Soporte de tool calling: en las mediciones del autor, 1/8 llamadas requeridas y 0/8 en modo automatico (lado servidor), cifra baja que conviene tener en cuenta.
- Decodificacion especulativa con cabeza DFlash: 11,31 tok/s en prosa frente a 7,48 tok/s sin borrador en gfx1151.
- Parser de chat validado por el autor: salida `content` limpia, sin fuga de tokens de control.
- Cache de prompt: 4.864 de 4.896 tokens reutilizados en el segundo turno.
- Idiomas: solo ingles segun los metadatos del Hub.

## Casos de uso

- Inferencia local en Strix Halo: ejecucion del modelo completo a 8 bits en un Ryzen AI Max+ 395 de 128 GB de memoria unificada con `superroc serve`, con 131.072 tokens de contexto; es el escenario exacto para el que se publico esta cuantizacion.
- Asistente conversacional con historial largo: la cache de prompt reutiliza ~98 % de los tokens del turno anterior (4.864/4.896), lo que abarata el preprocesado en conversaciones extensas y reduce el coste por turno respecto a reprocesar todo el contexto.
- Generacion de codigo asistida en local: medido a 7,4 tok/s de media en dos prompts de codigo, adecuado para autocompletado interactivo y revision de parches, no para generacion de lotes masivos.
- Plantillas de razonamiento por coste: seleccionar el nivel (`low` a `xhigh`) permite degradar el esfuerzo de razonamiento en tareas rutinarias y subirlo en analisis; el servidor arranca en `low` por defecto desde Super Roc 0.27.1.
- Integracion con Lemonade: el autor documenta `lemonade pull Muse-Glimmer-30B-ROCmFPX-Q8_0` y `lemonade chat`, lo que permite usar el modelo como backend local dentro de un flujo de trabajo ya basado en llamacpp.
- Tareas con imagen bajo condiciones controladas: con el proyector BF16 `mmproj-muse-glimmer-30B-BF16.gguf` y `-fa off`, el build informado pasa la prueba de posicionamiento 256x256; sirve para OCR ligero o descripcion de imagenes en el propio equipo, siempre que se verifique la version del build.
- Portabilidad a otras GPU AMD: el release "AMD Preview 1" cubre RDNA 3 (gfx1100-1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), con offload de capas a memoria de sistema si no cabe entero; util para evaluar el modelo en tarjetas de 16-32 GB con velocidad reducida.

## Benchmarks y rendimiento

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) publicados en la informacion disponible. Las unicas cifras son mediciones de rendimiento de inferencia del autor en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, un request a la vez, del 24 de noviembre de 2026:

| Metrica | Valor |
|---|---:|
| Tiempo de carga | 19 s |
| Prompt processing (p1k) | 247,1 tok/s |
| Prompt processing (p8k) | 257,8 tok/s |
| Generacion (p1k) | 6,76 tok/s |
| Generacion (p8k) | 5,68 tok/s |
| Generacion de codigo | 7,4 tok/s (media de 2 prompts) |
| Decode sin cabeza borrador | 7,48 tok/s (mediana de 3: 7,54 / 7,48 / 7,35) |
| Decode con DFlash (prosa) | 11,31 tok/s |
| Tool calls (requeridas / automaticas) | 1/8 / 0/8 |
| Cache de prompt turno 2 | 4.864 / 4.896 tokens |
| Contexto cargado | 131.072 tokens |
| Correccion | 3/3 (391 / Tokyo / 366) |
| Vision (posicionamiento 256x256) | superada, requiere `-fa off` |

## Requisitos de hardware

- Memoria para el archivo principal: 26,85 GiB de pesos mas 3,85 GB del proyector de vision BF16; el repo completo ocupa 32,7 GB. En memoria unificada de 128 GB cabe con holgura; con menos de ~32 GB disponibles sera necesario offload de capas a memoria de sistema.
- GPU de referencia: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), unica configuracion con velocidades medidas.
- Otras GPU AMD: preview para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201; sin velocidades publicadas.
- GPU consumer NVIDIA: no soportado por este formato; los tipos de tensor ROCmFPX/ROCmFP4 son especificos de la pila HIP/ROCm y upstream llama.cpp no carga el archivo (ni siquiera tiene la arquitectura `muse-glimmer`).
- Despliegue: fork `kingjones30/ROCmFPX` de llama.cpp (`llama-server`, `llama-quantize`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; motor Super Roc (`superroc serve`, con `--mmproj`, `--context 131072`, `-t 0`, `--presence-penalty 0`); integracion con Lemonade via `lemonade config set llamacpp.rocm_bin=...`. No compatible con vLLM, TGI ni Ollama.
- Throughput esperado: 247-258 tok/s de prompt processing y 5,7-7,5 tok/s de generacion en gfx1151; con DFlash en prosa, 11,31 tok/s. El rendimiento decae con contexto de 8k frente a 1k (de 6,76 a 5,68 tok/s).
- Vision: los resultados publicados exigen `-fa off` y no estan disponibles en el build de Super Roc 0.20.2.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos con arquitectura `muse-glimmer` ni cuantizaciones alternativas del mismo base (por ejemplo, otros niveles de ROCmFPX o GGUF convencionales), de modo que no es posible ofrecer numeros comparativos fiables.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFPX-Q8_0 (este) | 27,85 M | 131.072 | GGUF ROCmFPX, 26,85 GiB | other | Hub, solo runtime ROCmFPX/Super Roc |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia fuerte del runtime: el archivo no carga en llama.cpp upstream; requiere el fork `kingjones30/ROCmFPX` con arquitectura `muse-glimmer` y tipos ROCmFP4 en el mismo arbol. Cualquier otro backend (vLLM, TGI, Ollama, llama.cpp estandar) fallara al cargarlo.
- Solo funciona sobre AMD ROCm/HIP; no se documenta soporte en NVIDIA ni en Apple Silicon.
- El modelo base no esta identificado como orientado a castellano: los metadatos del Hub indican unicamente ingles, por lo que no existen garantias de calidad multilingue.
- Licencia "other": no se detallan las condiciones del modelo base ni del archivo cuantizado en la informacion disponible; hay que revisar la licencia en `meta-models/Muse-Glimmer-30B` antes de cualquier uso comercial o redistribucion.
- Riesgo de alucionacion no cuantificado: no hay datos de benchmarks ni evaluaciones de fidelidad; el modo de razonamiento siempre activo puede aumentar el consumo de tokens y el riesgo de cadenas erroneas en tareas factuales.
- Tool calling debil segun el propio autor: 0/8 llamadas en modo automatico y 1/8 en modo requerido; no es un modelo fiable para agentes que dependan de invocacion autonoma de herramientas sin validacion externa.
- Vision condicional: el exito documentado exige `-fa off` y un build con el parche completo; el build medido (Super Roc 0.20.2) no soporta vision, por lo que una suposicion de "multimodal listo" puede incumplirse en versiones concretas.
- Velocidad baja: ~6-7 tok/s de generacion en el hardware objetivo. No es adecuado para servicios interactivos con muchos usuarios concurrentes; las mediciones se hicieron con un solo request a la vez.
- El repositorio tiene 0 likes y 3.100 descargas; es un proyecto comunitario de un solo autor, con soporte limitado y verificacion externa escasa (solo la propia medicion y el build registrado del 27 de agosto de 2026).
- El Hub no reconoce los tipos de tensor ROCmFPX, por lo que las cifras de tamano o precision que muestre la interfaz pueden no coincidir con las reales del archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Fork con la arquitectura `muse-glimmer`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Instrucciones de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias sobre otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
