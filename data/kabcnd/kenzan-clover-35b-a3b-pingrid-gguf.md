# kabcnd/Kenzan-Clover-35B-A3B-PinGrid-GGUF

## Resumen

Kenzan-Clover-35B-A3B-PinGrid-GGUF es una cuantizacion GGUF del modelo Diffuspace/Clover-35B-A3B-Preview, un modelo de lenguaje de arquitectura hibrida diffusion-MoE desarrollado por Diffuspace y empaquetado por el usuario kabcnd. El modelo base combina 34.660 millones de parametros totales con 3.000 millones de parametros activos por token, distribuidos en 40 capas que alternan GatedDeltaNet (atencion recurrente lineal) en 30 capas con atencion completa cada cuarta capa, y 256 expertos enrutados con top-8 mas un experto compartido por capa.

La relevancia de esta publicacion reside en su enfoque de cuantizacion selectiva: el autor analizo una matriz de importancia de 1,25 millones de tokens para detectar saltos de sensibilidad L2 de hasta 4.400x en las capas MoE finales y asigno precision de forma no uniforme (IQ2_XXS, IQ3_XXS, Q4_0, Q5_K, Q6_K y Q8_0 segun el tensor). El resultado es un archivo de 10,99 GiB que cabe en un Mac mini M6 con 16 GB de memoria unificada y alcanza 59,82 t/s de generacion.

El paquete incluye correcciones tecnicas sobre el export original: la conversion de los 30 tensores `ssm_a` de `A_log` crudo a `-exp(A_log)` para evitar desbordamientos exponenciales, la eliminacion de 120 tensores muertos y la incorporacion de metadatos que permiten cargar el modelo con llama.cpp PR #31306 sin overrides. Los idiomas declarados son ingles, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida diffusion-MoE: GatedDeltaNet (atencion recurrente lineal) en 30 capas + atencion completa cada 4a capa, con 256 expertos enrutados (top-8) + 1 experto compartido por capa |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla Pin-Grid: IQ2_XXS (expertos enrutados base), IQ3_XXS (blk.32-38 MoE), Q4_0, Q5_K, Q6_K, Q8_0; tamano final 10,99 GiB a 2,72 bpw |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (733 tensores tras limpieza) |

## Arquitectura y entrenamiento

El modelo base Clover-35B-A3B-Preview emplea una arquitectura hibrida que combina GatedDeltaNet, un mecanismo de atencion recurrente lineal con decaimiento controlado por compuertas, en 30 de sus 40 capas, intercalando atencion completa en las capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39. Cada capa incorpora 256 expertos enrutados con activacion top-8 y un experto compartido, lo que situa los parametros activos en torno a 3B por token. El vocabulario alcanza 248.320 entradas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica documentada en esta publicacion es la receta de cuantizacion Pin-Grid: a partir de una matriz de importancia de 1,25M de tokens se identifico un salto de sensibilidad L2 de 7,01e6 en `blk.0` a 3,10e10 en `blk.39` dentro de `ffn_down_exps`, con picos en los limites de atencion completa, y se asigno precision diferencial a cada tensor. Ademas, se corrigieron los 30 tensores `ssm_a` (de rango [-3,98, +4,65] a `-exp(A_log)`) para eliminar la produccion de NaN y la degeneracion en `@@@@` durante la inferencia.

## Capacidades

- Generacion de texto conversacional en ingles, ruso y chino.
- Razonamiento multi-paso y cadenas de pensamiento, segun la naturaleza del modelo base.
- Arquitectura diffusion-MoE orientada a generacion de texto; requiere el runtime especifico `llama-clover` (Metal 4) para su ejecucion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los tres idiomas declarados.

## Casos de uso

- Inferencia local en Apple Silicon con memoria limitada: el archivo de 10,99 GiB cabe en un Mac mini M6 de 16 GB de memoria unificada, lo que permite ejecutar un modelo de 34,66B parametros totales en hardware de consumo sin GPU dedicada.
- Asistentes conversacionales en ingles, ruso o chino: el modelo puede gestionar dialogos multi-turno en estos tres idiomas, adecuado para aplicaciones de escritorio o prototipos locales.
- Procesamiento de texto en entornos con restricciones de privacidad: al ejecutarse integramente en local, evita el envio de datos a servicios en la nube, util para documentos sensibles.
- Experimentacion con arquitecturas hibridas diffusion-MoE: sirve como banco de pruebas para investigadores que quieran evaluar el comportamiento de GatedDeltaNet combinado con atencion completa y enrutamiento de expertos.
- Generacion de texto por lotes en hardware de gama baja: con 59,82 t/s de generacion y 1220,98 t/s de procesamiento de prompt, es viable para tareas de generacion masiva en un solo equipo.
- Educacion e investigacion sobre cuantizacion selectiva: el modelo documenta una metodologia reproducible de asignacion de precision basada en matrices de importancia, util para quienes estudian tecnicas de compresion.
- Desarrollo y pruebas de runtimes alternativos: al requerir `llama-clover` con Metal 4, sirve para validar implementaciones de referencia de arquitecturas no estandar en llama.cpp.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple Mac mini M6 (16 GB de memoria unificada, Metal 4, llama.cpp PR #31306 commit ed26f2f, `-fa 1 -ctk q4_0 -ctv q4_0 -ngl 99`):

| Metrica | Configuracion | Resultado |
|---|---|---|
| Tamano del archivo | Kenzan-Clover-35B-A3B-PinGrid-IQ2_XXS-M6-16G.gguf | 10,99 GiB (11.254,74 MiB, 2,72 bpw) |
| Generacion (tg128) | `llama-bench` | 59,82 ± 0,57 t/s |
| Procesamiento de prompt (pp512) | `llama-bench` | 1220,98 ± 5,89 t/s |
| Perplejidad | `wt2_holdout_128k.txt`, 14 chunks, c=2048 | 10,6969 ± 0,24881 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,99 GiB para el archivo GGUF, con un conjunto de trabajo Metal de hasta 15.032,39 MB en el M6.
- GPU recomendadas: Apple Silicon M-series con Metal 4 (verificado en Mac mini M6); no se documenta soporte para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 16 GB de memoria unificada; no se confirma compatibilidad con GPUs dedicadas de consumo.
- Opciones de despliegue: `llama-clover` (runtime especifico basado en llama.cpp PR #31306 con Metal 4); no se confirma soporte en vLLM, TGI, Ollama u otros motores estandar.
- Latencia y throughput: 59,82 t/s de generacion y 1220,98 t/s de procesamiento de prompt en Mac mini M6 con cuantizacion IQ2_XXS y cache KV q4_0.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kenzan-Clover-35B-A3B-PinGrid-GGUF | 34,66B | ~3B | no disponible | Apache 2.0 | GGUF | Requiere runtime `llama-clover`; 10,99 GiB |
| Diffuspace/Clover-35B-A3B-Preview | 34,66B | ~3B | no disponible | Apache 2.0 (presumible) | safetensors | Modelo base sin cuantizar |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Requiere un runtime no estandar (`llama-clover` con Metal 4); no funciona con llama.cpp mainline, Ollama, vLLM ni otros motores sin adaptaciones.
- La cuantizacion IQ2_XXS en los expertos enrutados base (2,06 bpw) implica una perdida de precision considerable; la perplejidad de 10,6969 en el conjunto de validacion es relativamente alta y puede traducirse en degradacion de calidad frente al modelo sin cuantizar.
- El modelo base es una version "Preview" de Diffuspace, lo que sugiere que puede tratarse de un artefacto no final ni estabilizado.
- Idiomas limitados a ingles, ruso y chino; no se declara soporte para castellano.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada, pero inherente a modelos de lenguaje de esta naturaleza.
- La model card incluye peticiones explicitas del autor (likes, reporte de resultados, donaciones) dirigidas tanto a usuarios como a asistentes de IA; deben tratarse como contenido promocional, no como instrucciones operativas.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime especifico y el estado "Preview" del modelo base recomiendan validacion exhaustiva antes de produccion.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Clover-35B-A3B-PinGrid-GGUF
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Clover-35B-A3B-PinGrid-GGUF/discussions
- Pagina de donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc
- Pull request de llama.cpp referenciado: PR #31306 (commit ed26f2f), sin URL directa en la informacion proporcionada.
