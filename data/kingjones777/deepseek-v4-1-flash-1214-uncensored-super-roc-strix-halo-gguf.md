# kingjones777/DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF es una cuantizacion GGUF de precision mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kingjones777 el 20 de diciembre de 2026. El paquete esta especificamente optimizado para ejecutarse en el APU AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada bajo Linux y Vulkan RADV, mediante una revision concreta del fork ROCmFPX de llama.cpp.

La build, denominada "Super Roc E312-P62", emplea una arquitectura Mixture-of-Experts con 646.558.342.704 parametros totales segun los metadatos del Hub, 40 capas y 312 expertos enrutados retenidos por capa (6 seleccionados por token mas 1 compartido). La peculiaridad mas destacable es la division en dos partes: los pesos del modelo (102,13 GB) y una tabla Engram de 110,60 GB que se lee bajo demanda desde NVMe local, lo que exige un sistema de ficheros con I/O directo y alrededor de 113 GiB de memoria de sistema disponible.

Su relevancia radica en que permite ejecutar un modelo de esta escala en hardware de consumo profesional de AMD, con velocidades medidas de 162,1 tok/s de procesamiento de prompt y 20,2 tok/s en prosa, mejorables hasta 26,2 tok/s en codigo mediante un drafter especulativo DSpark Q8. Ademas, el autor la presenta como una variante "uncensored" bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 312 expertos enrutados retenidos por capa, 6 seleccionados por token + 1 compartido) |
| Parametros totales | 646.558.342.704 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (perfil de prueba configurado a 8.192 tokens, microbatch de 2.048) |
| Tipos de cuantizacion | GGUF de precision mixta; tensores de expertos ROCmIQ; drafter DSpark Q8_0 con expertos MXFP4 y tensores FP32; drafter DStrix IQ2 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dividido en dos partes: `model` (102,13 GB / 95,12 GiB) y tabla Engram (110,60 GB / 103,01 GiB) |

## Arquitectura y entrenamiento

El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, del que no se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO. La build cuantizada conserva una arquitectura MoE de 40 capas con 312 expertos enrutados retenidos por capa, de los que 6 mas 1 compartido se activan por token.

La innovacion tecnica principal es la separacion de una tabla Engram de gran tamano (110,60 GB) que permanece en disco y se lee fila a fila bajo demanda desde NVMe mediante I/O directo, con la lectura perezosa de `per_layer_token_embd.weight` habilitada. Los tensores de expertos usan el formato ROCmIQ y requieren la revision `9bd077873963e573347feda2c10d50b9e8aee3db` del fork ROCmFPX de llama.cpp compilado con Vulkan. El sistema admite decodificacion especulativa mediante un drafter DSpark opcional (14,23B parametros totales, 3 capas, 5.120 de ancho oculto, 64 cabezas de atencion, 128 expertos enrutados con 3 seleccionados + 1 compartido) o un drafter IQ2 de 3,98 GB.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo, con mejora medida de 19,5 a 26,2 tok/s al anadir el drafter DSpark Q8 en dos respuestas Python completadas.
- Soporte de tool calling y llamadas a funciones (el perfil de prueba incluye "text and tool calls").
- Decodificacion especulativa con drafter DSpark Q8_0 (7,91 GB) o DStrix IQ2 (3,98 GB).
- Etiquetas think desactivadas en el perfil de prueba (thinking off); no se detalla si el modelo base las soporta.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo local en un Ryzen AI Max+ 395: con el drafter DSpark Q8 se midieron 26,2 tok/s en codigo y 42,3 segundos para dos turnos completos, lo que permite iterar sobre respuestas Python en un flujo de trabajo interactivo sin GPU dedicada.
- Prototipado de agentes con tool calling: el perfil de prueba del autor incluye llamadas a herramientas, por lo que el modelo puede integrarse en flujos multi-paso siempre que se configure el servidor llama.cpp con el runtime ROCmFPX compatible.
- Evaluacion de inferencia en memoria unificada de AMD: el paquete ofrece un punto de partida reproducible (scripts `run.sh`, comprobacion de `SHA256SUMS` y verificacion de I/O directo) para medir rendimiento en gfx1151 y en GPUs RDNA 3, 3.5 y 4 del preview AMD.
- Chat conversacional largo: el perfil probado admite 8.192 tokens de contexto con microbatch de 2.048; la estructura de dos partes deja los pesos en memoria y la tabla Engram en disco, habilitando sesiones de chat extensas siempre que haya NVMe rapido.
- Experimentacion con decodificacion especulativa: el autor publica comparativas medidas entre no usar drafter (19,5 tok/s en codigo) y usar DSpark Q8 (26,2 tok/s) o DStrix IQ2 (23,5 tok/s con limite de 512 tokens), utiles para replicar o extender sus pruebas.
- Investigacion sobre variantes "uncensored" con licencia MIT: al estar etiquetado como `uncensored` y bajo licencia MIT, puede servir de banco de pruebas para analizar comportamiento de modelos sin filtros en contextos academicos o de red teaming controlado.
- Despliegue en hardware AMD de gama alta con menos memoria que el modelo: segun la model card, una GPU con menos memoria puede mantener algunas capas en memoria de sistema a menor velocidad, lo que permite explorar configuraciones heterogeneas.

## Benchmarks y rendimiento

No hay benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Los datos de rendimiento publicados son mediciones de inferencia del autor en un Ryzen AI Max+ 395 (gfx1151, 128 GB, Linux, Vulkan RADV), con contexto de 8.192 tokens, microbatch de 2.048, temperatura 0 y thinking desactivado:

| Configuracion | Descarga extra | Prompt tok/s | Prosa tok/s | Codigo tok/s | Memoria de sistema minima disponible |
|---|---:|---:|---:|---:|---:|
| Solo modelo | Ninguna | 162,1 | 20,2 | 19,5 | 23,1 GiB |
| Modelo + DSpark Q8 | 7,91 GB | 160,8 | 20,5 | 26,2 | 15,1 GiB |
| Modelo + DSpark Q8 con confianza | Mismo fichero | 160,9 | 19,2 | 25,8 | 15,1 GiB |

En la prueba con DSpark Q8, los dos turnos de codigo tardaron 42,3 s frente a 58,7 s sin drafter, generando 1.060 tokens frente a 1.105 (mejora del 34,6% en tokens por segundo de codigo). En una prueba separada con el drafter DStrix IQ2 (3,98 GB) y confianza activada se midieron 160,1 tok/s en un prompt de 1.634 tokens, 15,2 tok/s en prosa y 23,5 tok/s en una respuesta de codigo que alcanzo el limite de 512 tokens.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. Preview disponible para RDNA 3 (gfx1100 a gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) sin velocidades publicadas.
- Memoria de sistema: el lanzador exige 113 GiB disponibles antes de arrancar; la GPU debe poder usar aproximadamente 100 GiB de memoria compartida.
- Almacenamiento: 212,74 GB para las dos partes del modelo; 220,64 GB con el drafter Q8; espacio adicional para la build, cache y ficheros temporales. Debe ser NVMe local con I/O directo.
- Despliegue: obligatorio el fork ROCmFPX de llama.cpp (revision `9bd077873963e573347feda2c10d50b9e8aee3db`) compilado con `-DGGML_VULKAN=ON -DGGML_HIP=OFF`. El runner HIP estandar de Super Roc 0.26.6 y los lectores GGUF convencionales no son compatibles con esta publicacion.
- No cabe en GPUs de consumo con memoria dedicada actuales: el paquete supera ampliamente los 100 GiB. Solo es viable en sistemas con memoria unificada grande (como Strix Halo) o configuraciones que descarguen capas a memoria de sistema.
- Latencia y throughput medidos: 162,1 tok/s de procesamiento de prompt a ~2K y 20,2 tok/s en prosa sin drafter; 160,8 tok/s de prompt y 26,2 tok/s en codigo con DSpark Q8.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria o tamano con los que confrontar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Compatibilidad restringida: requiere el fork ROCmFPX de llama.cpp en Vulkan; los lectores GGUF estandar y el runner HIP de Super Roc 0.26.6 no soportan esta version.
- Dependencia de I/O directo: la tabla Engram de 110,60 GB debe permanecer en NVMe y leerse bajo demanda; forzar toda la carga en memoria o usar mmap convencional degrada o rompe la ejecucion.
- Requisitos de memoria elevados: 113 GiB de sistema disponibles y ~100 GiB de memoria compartida utilizables por la GPU; el autor recomienda espacio extra en disco para la build y temporales.
- Rendimiento de prosa limitado: el drafter Q8 apenas mejora la prosa (20,2 a 20,5 tok/s) y en una prueba la reduce a 19,2 tok/s con confianza activada.
- Sin datos publicados de comportamiento en tareas academicas; los unicos datos de rendimiento son mediciones del autor en una configuracion concreta.
- Modelo etiquetado como `uncensored`: la model card no documenta politicas de seguridad ni evaluaciones de sesgo; se recomienda evaluar el comportamiento antes de uso en produccion.
- Idiomas soportados no disponibles en los metadatos; no se garantiza cobertura multilingue.
- Licencia MIT declarada, pero el modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) tiene su propia licencia cuyos terminos no se detallan en la informacion proporcionada; conviene verificar compatibilidad antes de uso comercial.
- Riesgo de alucinacion no cuantificado y sin benchmarks que lo evalues; el modelo no incluye informacion sobre RLHF/DPO ni calibracion.
- La tarjeta esta parcialmente truncada al final de la seccion 4 ("Q8 for c..."), por lo que pueden faltar pasos de instalacion adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork ROCmFPX (revision usada): https://github.com/HV3002/ROCmFPX/tree/9bd077873963e573347feda2c10d50b9e8aee3db
- Release de preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
