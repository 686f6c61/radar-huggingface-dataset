# Harsha001/Nex-N2.6-StrixHalo-GGUF

## Resumen

Nex-N2.6-StrixHalo-GGUF es una cuantizacion comunitaria en formato GGUF del modelo multimodal Nex-N2.6, desarrollado por Nex-AGI sobre la base de GLM-5.3-Flash de Z.ai. Se trata de un modelo de mezcla de expertos (MoE) de 321.759.404.382 parametros totales, orientado a tareas de agentes, uso de ordenador (computer use), programacion y flujos largos con llamadas a herramientas, con soporte de vision e idiomas ingles y chino.

La aportacion de esta ficha es la cuantizacion a 2 bits (esquema IQ2_XXS en expertos enrutados e IQ3_XXS en tensores down) que reduce el peso de 318 GiB en Q8_0 a 96 GiB, manteniendo los 288 expertos y el codificador de vision en F16. El objetivo es que el modelo quepa en una maquina AMD Strix Halo con 128 GB de memoria unificada, un escenario de hardware consumer de gama alta donde un modelo de esta escala no cabria en otros formatos.

Es relevante ahora porque permite ejecutar localmente un modelo MoE de mas de 320.000 millones de parametros con capacidad de vision y agentes en hardware no profesional, a costa de una perdida de calidad medible (perplejidad de 4,02 frente a 2,64 en Q8_0). No es una version oficial de Nex-AGI ni de Z.ai, y sus ficheros no han sido probados aun en hardware AMD segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con codificador de vision; nombre de arquitectura en GGUF: `glm5-next` |
| Parametros totales | 321.759.404.382 (321B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS (tensores gate y up de expertos enrutados), IQ3_XXS (tensores down), Q8_0 (atencion, experto compartido, capas densas y embeddings), F16 (codificador de vision) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (3 particiones de modelo + mmproj F16 para vision) |

## Arquitectura y entrenamiento

El modelo base Nex-N2.6 es una mezcla de expertos de 321B construida sobre GLM-5.3-Flash de Z.ai, con 288 expertos enrutados, un experto compartido, capas densas y un codificador de vision que permite entrada image-text-to-text. Incluye una cabeza de prediccion multi-token (bloque 45) que, segun la model card, no se usa en la generacion normal y solo afectaria a una posible aceleracion opcional.

Esta cuantizacion concreta no ha sido entrenada: es un proceso de compresion post-entrenamiento con llama.cpp. Los tensores gate y up de los expertos enrutados se cuantizan a IQ2_XXS y los down a IQ3_XXS, mientras que el resto de componentes (atencion, experto compartido, capas densas y embeddings) se mantienen en Q8_0. La matriz de importancia (imatrix) procede de Unsloth para GLM-5.3-Flash, no de Nex-N2.6; al no haber datos del bloque 45, sus expertos usaron los datos del bloque 44 como sustituto. La medicion de perdida se hizo con `llama-perplexity --kl-divergence` frente a un Q8_0 convertido desde los pesos FP8 de Nex-AGI, con 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), sobre una NVIDIA GB10.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con niveles configurables mediante el parametro `reasoning_effort` de la plantilla de chat: `low`, `high` y `max` (por defecto `max`).
- Programacion: la model card reporta una funcion Fibonacci iterativa correcta en Python con nota de complejidad.
- Matematicas basicas: la model card reporta la respuesta correcta a 17 x 23 = 391.
- Vision: con el fichero mmproj F16, descripcion correcta de imagenes de prueba (una figurita de zorro y un casco de bicicleta).
- Soporte de agentes y tareas multi-paso con uso de herramientas (tool calling), segun la descripcion del modelo base.
- Capacidad de computer use (interaccion con entorno de escritorio), heredada del modelo base.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los metadatos del Hub).

## Casos de uso

- Agentes de computer use en local: el modelo esta disenado para tareas de interaccion con escritorio y uso de herramientas; al caber en 128 GB de memoria unificada, permite ejecutar un agente de este tipo sin depender de la nube en una estacion Strix Halo.
- Asistente de programacion con contexto largo: con 16K tokens de contexto en el ejemplo de ejecucion, puede mantener conversaciones tecnicas multi-turno y generar codigo; la model card verifica generacion de funciones Python correctas.
- Automatizacion de tareas con llamadas a herramientas: su soporte de tool calling y razonamiento multi-paso lo hace adecuado para pipelines de agentes que encadenan busquedas, ejecucion de codigo y consultas a APIs.
- Analisis de imagenes en flujos de trabajo: el codificador de vision F16 permite describir y clasificar imagenes dentro de un pipeline documental o de inspeccion visual, con la salvedad de que la calidad de vision tras la cuantizacion no se ha medido en benchmarks.
- Prototipado de agentes bilingues en ingles y chino: para equipos que necesitan un modelo local con soporte de ambos idiomas en tareas conversacionales y de herramientas.
- Evaluacion e investigacion de cuantizacion extrema: este repositorio sirve como caso de estudio de compresion a 2 bits de un MoE de 321B, con metricas publicadas de perplejidad y divergencia KL frente a Q8_0.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama-server, los datos no salen de la maquina, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, OSWorld) para esta cuantizacion; indica explicitamente que la calidad agentica y de computer use no se ha probado. Los unicos datos publicados son metricas de cuantizacion:

| Build | Tamano | Perplejidad | KL a Q8 | Mismo token top que Q8 |
|---|---:|---:|---:|---:|
| Q8_0 de los pesos de Nex-AGI (referencia, no publicado) | 318 GiB | 2,64 | - | - |
| Este repo: 2 bits, 288 expertos | 96 GiB | 4,02 | 0,47 | 77,2% |
| Misma receta sobre GLM-5.3-Flash (comparativa) | no disponible | 4,09 | 0,51 | 76,5% |

Las metricas se midieron con `llama-perplexity --kl-divergence` sobre wikitext-2 (40 fragmentos de 512 tokens de Wikipedia en ingles) en una NVIDIA GB10. La model card advierte que el texto es ingles general y no dice nada directo sobre computer use, programacion, tool calls o chino. Pruebas cortas con decodificacion greedy: funcion Fibonacci iterativa correcta en Python, 17 x 23 = 391 y Canberra como capital de Australia.

## Requisitos de hardware

- VRAM/memoria estimada: 96 GiB para el modelo (tres particiones: 45,6 GB + 46,0 GB + 11,7 GB) mas 1,1 GB del mmproj F16 si se usa vision. La model card indica que hay que configurar el reparto de memoria de la BIOS para que la GPU alcance unos 110 GiB.
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada es el objetivo declarado. No se han probado en hardware AMD segun la model card; las mediciones de calidad se hicieron en una NVIDIA GB10.
- Cabe en GPU consumer: si, en Strix Halo de 128 GB; no cabe en GPUs consumer con VRAM dedicada convencional (24 GB o menos).
- Opciones de despliegue: ROCmFPX compilado con Vulkan y `llama-server` con `-ngl 99 -c 16384 --jinja`. La model card advierte que otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`. HIP/ROCm solo asigna desde la parte dedicada de memoria, por lo que un reparto 64/64 es insuficiente; se recomienda Vulkan.
- Latencia y throughput: no disponibles. La model card pide a los usuarios que reporten velocidad y calidad en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.6-StrixHalo-GGUF (esta ficha) | 321B MoE | no disponible (ejemplo con 16K) | Perplejidad 4,02 en wikitext-2; sin benchmarks agenticos | Apache-2.0 | GGUF en Hugging Face, 799 descargas |
| nex-agi/Nex-N2.6 (original) | 321B MoE | no disponible | No disponible en esta ficha | Apache-2.0 | Pesos FP8 originales en Hugging Face |
| GLM-5.3-Flash (modelo base) | no disponible | no disponible | Perplejidad 4,09 con la misma receta de cuantizacion | no disponible | Hugging Face (zai-org) |
| unsloth/GLM-5.3-Flash-GGUF | no disponible | no disponible | No disponible en esta ficha | no disponible | GGUF en Hugging Face (fuente de la imatrix) |

## Limitaciones y advertencias

- Perdida de calidad real por la compresion a 2 bits: la perplejidad sube de 2,64 a 4,02 y solo el 77,2% de los tokens top coinciden con Q8_0.
- Los ficheros no se han probado en hardware AMD; solo se probaron con ROCmFPX. Otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`.
- La matriz de importancia procede de GLM-5.3-Flash y no de Nex-N2.6; el bloque 45 (cabeza de prediccion multi-token) uso datos del bloque 44 como sustituto, lo que podria afectar a la aceleracion opcional de prediccion multi-token.
- Las metricas de perplejidad se midieron en ingles general (wikitext-2) y no miden el rendimiento en computer use, programacion, tool calls ni chino, que son los casos de uso principales del modelo.
- No se han publicado resultados de benchmarks agenticos (OSWorld y otros de la model card original) para esta cuantizacion.
- La ventana de contexto practica esta limitada por la memoria: con 96 GiB de modelo en 128 GB, queda poco margen, y la model card recomienda empezar con contexto pequeno y subirlo con cuidado.
- Es una publicacion no oficial; todo el credito del modelo corresponde a Nex-AGI y Z.ai.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible; al ser un modelo conversacional de proposito general, aplican los riesgos habituales.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base GLM-5.3-Flash, cuya licencia no se detalla en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Nex-N2.6-StrixHalo-GGUF
- Modelo base Nex-N2.6: https://huggingface.co/nex-agi/Nex-N2.6
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Matriz de importancia (Unsloth): https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- ROCmFPX (runtime recomendado): https://github.com/HarshaVardhan3002/ROCmFPX
- Otro build del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
