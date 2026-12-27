# kingjones777/DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF es una cuantización GGUF de precisión mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario kingjones777 y optimizada especificamente para el chip AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con memoria unificada de 128 GB. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 646.558.342.704 parámetros totales según los metadatos del Hub, distribuidos en 40 capas con 312 expertos enrutados retenidos por capa y 6 seleccionados por token más 1 compartido.

El problema que resuelve esta build es ejecutar un modelo MoE de cientos de miles de millones de parámetros en un único SoC con memoria unificada, mediante una tabla Engram en disco leída bajo demanda y tensores ROCmIQ específicos para GPU AMD. Requiere el fork ROCmFPX de llama.cpp sobre Vulkan RADV, no siendo compatible con lectores GGUF convencionales ni con el runner HIP estándar de Super Roc 0.26.6.

Es relevante ahora porque demuestra inferencia práctica (162,1 tok/s de procesamiento de prompt y 20,2 tok/s en prosa) de un modelo gigante en hardware de consumo de gama alta, incorporando un cabezal de decodificación especulativa DSpark (Q8) que eleva la generación de código de 19,5 a 26,2 tok/s. La variante está marcada como "uncensored" y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, 40 capas, 312 expertos enrutados por capa, 6 seleccionados por token + 1 compartido; enrutadores en FP32 |
| Parametros totales | 646.558.342.704 (metadatos del Hub) |
| Parametros activos | No disponible (6 expertos enrutados + 1 compartido seleccionados por token; numero de parametros activos no publicado) |
| Longitud de contexto | No disponible en la model card (perfil de prueba: 8.192 tokens, microbatch de 2.048 tokens) |
| Tipos de cuantizacion | ROCmFP4 (2,06 bits) en expertos; Q5_K (5,5 bits) en atencion y extras; ROCmFPX 6 bits (6,5 bits) en expertos compartidos; IQ4_NL (4,5 bits) en embedding de entrada; IQ2_XXS_ROCMIQ; mezcla media de 2,23 y 2,63 bits por peso; cabezal DSpark en Q8_0 / MXFP4 / FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos partes: 102,13 GB + 110,60 GB; total 224,6 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer Mixture of Experts con 40 capas. La build Super Roc E312-P62 retiene 312 expertos enrutados por capa, de los que se seleccionan 6 por token, más 1 experto compartido. Los enrutadores permanecen en precisión completa FP32. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO del modelo base.

La innovacion tecnica de esta build es la organizacion en dos partes: la primera (102,13 GB, 95,12 GiB) contiene los pesos del modelo, y la segunda (110,60 GB, 103,01 GiB) es una tabla Engram que permanece en disco (NVMe local con I/O directo) y cuyas filas se recuperan bajo demanda. Se usa una cuantizacion ROCmFP4 de 4 bits disenada para GPUs AMD y tipos de tensor ROCmIQ. Adicionalmente, el cabezal DSpark (14,23B parametros totales, 3 capas, anchura oculta 5.120, 64 cabezas de atencion, 128 expertos enrutados con 3 seleccionados + 1 compartido) oficia de decodificacion especulativa: genera hachas de borrador que el modelo verifica, acelerando la salida de tokens.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Generacion de codigo: la model card reporta mejoras en tok/s de codigo con el cabezal especulativo DSpark (de 19,5 a 26,2 tok/s).
- Soporte de tool calling / function calls: el perfil de prueba indica "text and tool calls".
- Modo de razonamiento (thinking) desactivable: perfil de prueba con "thinking off".
- Decodificacion especulativa mediante cabezal DSpark (opcional, dos variantes: Q8 de 7,91 GB y DStrix IQ2 de 3,98 GB).
- Variante "uncensored" (sin filtros de contenido declarados).
- Capacidades multilingues: no disponible.
- Vision, audio: no disponible.

## Casos de uso

- Asistente de codigo local sobre Strix Halo: con el cabezal DSpark Q8 el modelo alcanza 26,2 tok/s en generacion de codigo y completa dos respuestas Python en 42,3 s frente a 58,7 s sin borrador, lo que lo hace viable como copiloto offline en una estacion de trabajo con 128 GB de memoria unificada.
- Chat conversacional local sin censura: para flujos donde se requiere control total del contenido generado (investigacion, escritura creativa, roleplay), el modelo ofrece 20,2 tok/s en prosa con 162,1 tok/s de procesamiento de prompt usando solo las dos partes del modelo.
- Investigacion sobre MoE y cuantizacion extrema: caso de estudio para medir el impacto de cuantizaciones por debajo de 3 bits por peso en un MoE de 646B sobre GPU integrada con ROCm/Vulkan.
- Despliegue con tool calling en agentes locales: el perfil de prueba valida tool calls, lo que permite integrar el modelo en agentes que llaman a APIs locales o ejecutan comandos en un entorno Linux.
- Procesamiento de prompts largos en lote: los 162,1 tok/s de prompt processing permiten procesar entradas de 2K tokens en segundos en una unica maquina.
- Evaluacion de decodificacion especulativa: banco de pruebas para comparar cabezales (DSpark Q8 frente a DStrix IQ2) con el mismo modelo base sin redescargar los pesos.
- Uso en otras GPU AMD como preview: builds para RDNA 3/3.5/4 permiten probar el modelo en gfx1100-gfx1201 con menor VRAM, offload de capas a memoria de sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta mediciones de rendimiento de inferencia en el Ryzen AI Max+ 395 (gfx1151, 128 GB, Linux, Vulkan RADV):

| Configuracion | Prompt tok/s | Prosa tok/s | Codigo tok/s | Memoria minima disponible |
|---|---:|---:|---:|---:|
| Modelo solo | 162,1 | 20,2 | 19,5 | 23,1 GiB |
| Modelo + DSpark Q8 (7,91 GB) | 160,8 | 20,5 | 26,2 | 15,1 GiB |
| DSpark Q8 con confianza activada | 160,9 | 19,2 | 25,8 | 15,1 GiB |

Mejora de especulacion: 34,6% en tok/s de codigo; dos turnos de codigo en 42,3 s frente a 58,7 s sin borrador (1.060 tokens generados frente a 1.105).

## Requisitos de hardware

- Memoria: el lanzador comprueba 113 GiB de memoria de sistema disponible antes de arrancar; la GPU debe poder usar aproximadamente 100 GiB de memoria compartida. Repositorio de 224,6 GB (220,64 GB con cabezal Q8); se recomienda espacio extra para build, cache y temporales.
- Almacenamiento: ambas partes deben residir en un sistema de archivos NVMe local con soporte de I/O directo; la tabla Engram (110,60 GB) se lee bajo demanda desde disco.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- Otras GPU AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); con menos memoria que el modelo, algunas capas pueden residir en memoria de sistema a menor velocidad. Sin velocidades publicadas.
- Despliegue: fork ROCmFPX de llama.cpp compilado con Vulkan (`-DGGML_VULKAN=ON -DGGML_HIP=OFF`), revision concreta `9bd077873963e573347feda2c10d50b9e8aee3db`; servidor `llama-server`. No compatible con lectores GGUF estandar ni con el runner HIP Super Roc 0.26.6.
- Consumidor: no cabe en GPUs de consumo convencionales (por ejemplo RTX 4090) por el tamano de 212,74 GB; solo es viable en hardware con ~128 GB de memoria unificada.
- Latencia y throughput medidos: ver tabla de benchmarks (162,1 tok/s prompt, 20,2 tok/s prosa, 26,2 tok/s codigo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| Super Roc E312-P62 (este) | 646,6B totales | No disponible (prueba a 8K) | 162,1 tok/s prompt, 20,2-26,2 tok/s generacion en Ryzen AI Max+ 395 | MIT | Hugging Face |
| Build DStrix IQ2 (Harsha001) | Igual base | Igual base | 160,1 tok/s prompt, 15,2 tok/s prosa, 23,5 tok/s codigo | No disponible | Referenciada en la model card |

No se han proporcionado modelos comparables adicionales de la misma categoria (MoE de cientos de miles de millones en memoria unificada), por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: requiere unicamente el fork ROCmFPX de llama.cpp sobre Vulkan RADV; los lectores GGUF convencionales no entienden los tensores ROCmIQ/ROCmFP4, y la etiqueta de Hugging Face puede mostrar cifras erroneas.
- Requisitos de memoria muy altos: 113 GiB disponibles en sistema, ~100 GiB de memoria compartida utilizable por GPU y 212,74 GB en disco. No es ejecutable en GPUs de consumo habituales.
- Rendimiento en otras GPU AMD sin datos publicados: solo el chip gfx1151 tiene mediciones; en el resto puede haber caidas notables por offload de capas a memoria de sistema.
- Contexto no especificado oficialmente; el perfil probado es de 8.192 tokens.
- Variante "uncensored": no aplica filtros de seguridad; los prompts pueden generar contenido sensible sin moderacion. No es apta para entornos de produccion sin capas de control propias.
- Riesgo de alucinacion inherente a la generacion de texto sin datos de evaluacion publicados (no hay benchmarks estandar en la model card).
- Idiomas soportados no documentados.
- La licencia MIT es permisiva, pero la build depende de la licencia del modelo base y del fork ROCmFPX, cuyos terminos no se detallan.
- El script de instalacion y descarga aparece truncado en la model card; el autor remite al repositorio de GitHub y a la pagina de Hugging Face para completar los pasos.
- Campos opcionales del cabezal (confianza habilitada) empeoran ligeramente la generacion en prosa (19,2 frente a 20,5 tok/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/DeepSeek-V4.1-Flash-1214-Uncensored-Super-Roc-Strix-Halo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork ROCmFPX (revision usada): https://github.com/HV3002/ROCmFPX/tree/9bd077873963e573347feda2c10d50b9e8aee3db
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
