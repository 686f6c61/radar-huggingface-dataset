# BlackCat1337/lucid-qwen35-9b

## Resumen

LucidQwen-9B es un ajuste fino del modelo multimodal Qwen3.5-9B desarrollado por el usuario BlackCat1337 en el contexto de la competición White Circle Halo (pista ft-hf). El objetivo declarado es mejorar el anclaje espacial en 3D sobre imagenes reales y la abstencion epistémica ante oclusiones fisicas, es decir, que el modelo reconozca cuando un objeto esta parcialmente oculto y no invente su geometria o identidad. El checkpoint se distribuye como safetensors en bf16 de forma autonoma, con licencia Apache-2.0.

El modelo parte de la arquitectura hibrida de Qwen3.5-9B (combinacion de atencion clasica y modulos GatedDeltaNet, segun los nombres de modulo citados en la model card) y aplica un LoRA unicamente sobre el modelo de lenguaje, manteniendo congelado el codificador visual. La interpolacion WiSE-FT con lambda=1.00 sobre los pesos originales permite publicar un unico checkpoint sin necesidad de cargar adaptadores por separado. El resultado es un modelo orientado a tareas de vision-lenguaje con enfasis en razonamiento espacial y calibracion de la incertidumbre.

La relevancia actual reside en que aborda un fallo tipico de los VLM en robótica y percepción: la tendencia a alucinar objetos ocluidos. Segun la model card, el ajuste reduce la tasa de alucinacion por oclusion en T-LESS del 100% al 77,42% y mejora la precision macro de escena en 5,50 puntos porcentuales, manteniendo cero abstenciones falsas. El tamano de parametros no esta verificado oficialmente; el nombre del modelo sugiere 9B, pero no se debe inferir de ahi el tamano de pesos ni la VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (atencion clasica + GatedDeltaNet) sobre Qwen3.5-9B; vision encoder congelado |
| Parametros totales | no disponible (el nombre sugiere 9B, no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, standalone, sin symlinks) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a). La arquitectura subyacente es hibrida: la model card menciona modulos `self_attn` y `linear_attn` con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`, lo que corresponde a capas GatedDeltaNet combinadas con atencion clasica. El entrenamiento aplica un LoRA solo sobre el modelo de lenguaje (`r=32`, `alpha=64`, `lr=2.0e-5`, 1 epoca, semilla 43) dirigido mediante regex a 104 modulos de atencion del LM y GatedDeltaNet, generando 208 tensores LoRA. No se modifican las capas MLP, el codificador visual (`model.visual.*`) ni los tensores `mtp.*`.

La exportacion se realiza mediante un merge PEFT en streaming e interpolacion WiSE-FT con lambda=1.00 anclada a los pesos originales W_0. La model card verifica que los 333 tensores del modulo visual y proyector son bit a bit identicos al modelo base (SHA-256 67a46fe4...). Los datos de entrenamiento publicos suman 5.456 filas unicas (5.136 ejemplos visuales y 320 de replay de texto); usando dos veces cada ejemplo de replay se alcanzan 5.776 filas efectivas. La mezcla historica tenia 6.094 filas; se omiten el replay de DocVQA y 158 ejemplos de LINEMOD. La configuracion fija `max_image_pixels=589824`, plantilla de mensaje de asistente con etiquetas im_start/im_end y `pad_token` igual a endoftext.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre pares imagen-texto.
- Anclaje espacial en 3D y razonamiento sobre geometria de escenas reales.
- Abstencion ante oclusion: el modelo puede declarar que un objeto esta oculto en lugar de inventarlo.
- Respuesta conversacional multi-turno (pipeline image-text-to-text).
- Capacidad general multimodal y de texto preservada respecto al modelo base, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision adicional, audio: no disponible; solo se confirma vision y texto.

## Casos de uso

- Inspeccion robotica de escenas con oclusion: el modelo puede analizar imagenes de un brazo robotico y determinar si un objeto esta parcialmente oculto, absteniendose de predecir su pose cuando la evidencia visual es insuficiente. Es adecuado por su entrenamiento especifico en abstencion ante oclusion (reduccion de alucinacion del 100% al 77,42% en T-LESS).
- Control de calidad en lineas de montaje: dado que el modelo razona sobre geometria 3D, puede verificar si componentes estan correctamente posicionados y señalar incertidumbre cuando la vista no permite confirmarlo.
- Asistencia a operarios con gafas de realidad aumentada: el modelo puede describir la posicion relativa de piezas en una escena capturada por camara, usando su capacidad de grounding espacial.
- Anotacion semiautomatica de datasets de vision: el modelo puede preetiquetar objetos y marcar explicitamente los que estan ocluidos, reduciendo falsos positivos en pipelines de etiquetado.
- Navegacion asistida en entornos interiores: interpretacion de imagenes de camara para identificar obstaculos parcialmente ocultos y comunicar el nivel de certeza al sistema de planificacion.
- Evaluacion de modelos VLM en investigacion: sirve como referencia de calibracion epistémica para comparar la tasa de alucinacion bajo oclusion frente a otros VLM de tamano similar.
- Analisis de imagenes medicas o tecnicas con regiones enmascaradas: la model card indica que algunas imagenes de entrenamiento y evaluacion contienen mascaras de privacidad, por lo que el modelo esta expuesto a ese tipo de entradas; util para entornos con anonimizacion parcial.

## Benchmarks y rendimiento

Resultados de validacion abierta (T-LESS-180 + General-Check-150) reportados en la model card:

| Metrica | Base Qwen3.5-9B | LucidQwen-9B (lambda=1.00) | Delta |
|---|---:|---:|---:|
| T-LESS T2/T3 Scene-Macro Accuracy | 55,98% | 61,49% | +5,50 pp |
| T-LESS Occlusion Hallucination (U+ ↓) | 100,00% | 77,42% | -22,58 pp |
| T-LESS False Abstention (F+ ↓) | 0,00% | 0,00% | +0,00 pp |
| General-Check-150 (5 ejes) | 111/150 | 116/150 | +5 items |

La model card indica que los resultados historicos de 3 semillas sobre los 7 benchmarks (incluyendo YCB-V, cf_synth, ERQA, RoboSpatial-Home y OCID sellados) estan en `competition/SUBMISSION.md` y `competition/submission.yaml` de la rama `ft-hf-qwen`, pero no se incluyen en la informacion disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 19,3 GB en bf16, pero no se debe inferir de ahi la VRAM exacta sin verificar el numero de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real de parametros y de la cuantizacion, que no se documenta.
- Opciones de despliegue: transformers (libreria declarada). No se confirman vLLM, llama.cpp, Ollama ni TGI; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucidQwen-9B | no disponible (nombre sugiere 9B) | no disponible | VLM con abstencion ante oclusion | Apache-2.0 | Hugging Face (29 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B (segun nombre) | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base, con las metricas de la tabla de benchmarks. No se dispone de datos de otros VLM comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de alucinacion por oclusion sigue siendo del 77,42% en T-LESS: el modelo mejora pero no elimina el fallo, por lo que no debe usarse como unica fuente de verdad en tareas criticas de seguridad.
- El ajuste se limita al modelo de lenguaje; el codificador visual esta congelado, lo que acota la mejora a la interpretacion linguistica y al razonamiento sobre caracteristicas visuales ya existentes.
- Los datos de entrenamiento publicos omiten el replay de DocVQA y 158 ejemplos de LINEMOD; los resultados pueden no ser reproducibles exactamente con el dataset publicado.
- Algunas imagenes de entrenamiento (HomebrewedDB) y evaluacion (T-LESS) contienen mascaras de privacidad; el comportamiento sobre imagenes sin enmascarar puede diferir.
- La evaluacion OCR-30 no se distribuye, por lo que no es posible verificar el rendimiento en tareas OCR.
- No se documentan idiomas soportados ni sesgos conocidos; se desconoce el comportamiento fuera del ingles o de dominios industriales.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propios terminos, que deben revisarse.
- El numero de parametros no esta verificado y el repo de 19,3 GB no debe usarse para estimar VRAM o requisitos de despliegue.
- Modelo con muy poca traccion (29 descargas, 0 likes) y sin validacion independiente; tratar los benchmarks como resultados autoinformados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackCat1337/lucid-qwen35-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de la competicion: https://github.com/whitecircle/halo
