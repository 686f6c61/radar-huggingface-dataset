# kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF es un repositorio de cuantizaciones GGUF creado por kingjones777 sobre el modelo multimodal Ornith-1.5-9B. El modelo original lo desarrolla el equipo Ornith (ornith-ai) y, segun su propia model card, extiende un modelo construido sobre Qwen3.5 y Gemma4; la derivacion "abliterada" (que reduce el comportamiento de rechazo aprendido) la publica PocketAIHub como `PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF`. Este repositorio anade unicamente la escala de cuantizacion ROCmFP4/ROCmFPX, la compilacion de doble backend y las mediciones.

La relevancia del proyecto es de nicho pero tecnica: ofrece pesos de 5,4 a 6,3 GB optimizados para AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) que se ejecutan con el motor Super Roc 0.28.1 sobre los backends HIP (ROCm) y Vulkan desde un unico binario, con decodificacion especulativa mediante el drafter DFlash2. El modelo tiene 8.953.803.264 parametros (arquitectura densa, no MoE) y la receta de ejemplo del autor fija una longitud de contexto de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (no MoE), derivado de Ornith-1.5-9B; detalles de capas no disponibles |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en la receta de ejemplo del autor |
| Tipos de cuantizacion | ROCmFP4 (LEAN, ~4,25 bits en capas feed-forward, atencion y embedding de entrada), ROCmFP5 (FAST), ROCmFP5 (COHERENT); archivo previo Q4_0_ROCMFP4_FAST; cuantizacion mixta 4 y 6 bits con media de 4,52 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivos `.gguf` acompanados de `.recipe.json`); proyector de vision BF16 en GGUF (`mmproj-Ornith-1.5-9B-BF16.gguf`) |

Detalle de los archivos publicados:

| Archivo | Tamano | Procesado de prompt (hasta) | Generacion (hasta) | Coincidencia con el original |
|---|---:|---:|---:|---:|
| `Ornith-1.5-9B-Abliterated-ROCmFP4-LEAN-w3.gguf` | 5,4 GB | 2.394 tok/s | 128,0 tok/s | 91,2 % |
| `Ornith-1.5-9B-Abliterated-ROCmFP5-FAST-w3.gguf` | 6,0 GB | 2.141 tok/s | 119,0 tok/s | 94,5 % |
| `Ornith-1.5-9B-Abliterated-ROCmFP5-COHERENT-w3.gguf` | 6,3 GB | 2.087 tok/s | 113,0 tok/s | 94,8 % |
| `Ornith-1.5-9B-Abliterated-Q4_0_ROCMFP4_FAST.gguf` (previo) | 5,1 GB | no disponible | no disponible | 86,5 % |

La metrica de coincidencia mide con que frecuencia la primera eleccion de siguiente token del archivo cuantizado coincide con la del GGUF abliterado en precision completa, evaluada sobre 10.341 posiciones de prosa en ingles, codigo y conversaciones.

## Arquitectura y entrenamiento

La model card del autor indica que el modelo original Ornith-1.5-9B extendio un modelo desarrollado sobre Qwen3.5 y Gemma4, pero no aporta detalles sobre numero de capas, dimensiones, funcion de activacion ni datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Tampoco se documenta el procedimiento de abliteracion aplicado por PocketAIHub, mas alla de la descripcion generica de que reduce el comportamiento de rechazo aprendido.

La innovacion tecnica de este repositorio es de inferencia, no de entrenamiento: una escala de cuantizacion ROCmFP4/ROCmFPX disenada para el formato de pesos nativo de las GPU RDNA3.5 con backend HIP, combinada con un unico binario que soporta HIP (ROCm) y Vulkan mediante el flag de ejecucion `-dev`, sin recompilacion. Ademas, para la decodificacion especulativa se aporta el drafter DFlash2 de oneiron-dev (`oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF`). El autor senala un hallazgo importante para esta arquitectura: en el 9B denso los dos backends difieren menos de un 1 % en los niveles de 4 bits, mientras que en el hermano de 35B (MoE) el backend suponia aproximadamente un 10x frente al nivel de cuantizacion; por tanto, las conclusiones sobre backends no son transferibles entre arquitecturas.

## Capacidades

- Generacion de texto conversacional: la etiqueta de pipeline es conversacional, con plantillas de chat.
- Modalidad imagen-texto a texto: el pipeline declarado es `image-text-to-text` y se distribuye un proyector de vision BF16 compatible con todos los niveles de cuantizacion.
- Razonamiento y generacion de codigo: las mediciones del autor usan tareas de programacion y textos de codigo; la generacion por encima del procesado de prompt se aprecia especialmente en codigo (74,7 tok/s en LEAN frente a 44,8 tok/s en prosa a 4K).
- Modo de pensamiento: los benchmarks se midieron con razonamiento desactivado; no se detalla el formato de activacion.
- Seguimiento de contexto largo: la receta de ejemplo arranca con 131.072 tokens de contexto y las pruebas se ejecutan con prompts de entre 3.200 y 46.000 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; las pruebas de coherencia se hicieron sobre prosa en ingles, codigo y conversaciones.
- Reduccion de rechazos: variante abliterada, que busca disminuir el comportamiento de negativa aprendido.

## Casos de uso

- Asistente conversacional local en un portatil o mini-PC con Ryzen AI Max+ 395: el modelo cabe holgadamente en los 128 GB de memoria compartida del chip y ofrece hasta 128 tok/s de generacion con decodificacion especulativa, lo que lo hace viable para interaccion en tiempo real sin GPU dedicada.
- Analisis de imagenes y descripcion de documentos: la pipeline `image-text-to-text` con proyector BF16 permite tareas de pregunta-respuesta sobre imagen y texto en local, utiles en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y un procesado de prompt de hasta 2.394 tok/s, puede ingerir contratos, registros o repositorios extensos y responder preguntas sobre ellos en un solo paso.
- Asistencia de programacion integrada en el editor: las pruebas en codigo muestran velocidad de generacion superior a la de prosa (hasta 74,7 tok/s en LEAN a 4K), adecuada para autocompletado y explicacion de fragmentos mediante el endpoint compatible estilo OpenAI.
- Evaluacion de cuantizaciones para despliegue en produccion: la tabla de coincidencia con el original (86,5 % a 94,8 %) permite elegir el nivel LEAN, FAST o COHERENT en funcion del equilibrio memoria-fidelidad requerido.
- Motor de chat para laboratorio de investigacion sobre alineamiento y rechazos: la variante abliterada, con licencia MIT, sirve para estudios comparativos sobre comportamiento de negativa frente al modelo base.
- Servidor compatible con endpoints sobre Vulkan: en entornos sin drivers ROCm operativos, el mismo binario funciona con el backend Vulkan, lo que simplifica el despliegue en distribuciones Linux para usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son mediciones de velocidad y fidelidad de cuantizacion sobre hardware AMD Strix Halo:

| Prompt / generacion, tok/s | Prosa, 4K | Codigo, 4K | Prosa, 32K | Codigo, 32K |
|---|---:|---:|---:|---:|
| LEAN | 2.394 / 44,8 | 2.392 / 74,7 | 1.968 / 43,6 | 1.878 / 64,6 |
| FAST | 2.141 / 43,4 | 2.133 / 60,7 | 1.781 / 37,6 | 1.710 / 44,7 |
| COHERENT | 2.087 / 41,0 | 2.056 / 68,1 | 1.759 / 36,5 | 1.679 / 53,5 |

Condiciones de la medicion: cuatro prompts publicos de 3.200 a 46.000 tokens (Strix Benchmarks), razonamiento desactivado, temperatura 0, una peticion simultanea, cache de prompt vacia, 128 tokens generados. Maquina: Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de energia "performance", unos 140 W para el chip bajo carga. Las cifras "hasta" corresponden a la mejor velocidad observada con cada archivo en esos textos o en tres tareas de programacion. Los archivos previos, medidos con Super Roc 0.20.0 en el mismo equipo, daban 1.937,8 tok/s de procesado de prompt y 42,64 tok/s de generacion (43,0 tok/s en codigo).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 5,1 y 6,3 GB solo para los pesos segun el archivo, mas el proyector de vision BF16 y la cache KV para el contexto elegido; el autor indica que un `--context` menor necesita menos memoria y que sin el se toma la conversacion mas larga que quepa.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con grafica integrada Radeon 8060S (gfx1151, Strix Halo), entorno sobre el que se han medido todas las cifras.
- Cabe en GPU de consumo: si, en GPU integradas AMD RDNA3.5 con memoria unificada; tambien es ejecutable por el backend Vulkan en otras GPU compatibles, aunque no hay mediciones publicadas en esas configuraciones. No hay datos sobre RTX 4090, A100 ni H100.
- Opciones de despliegue: Super Roc 0.28.1 o superior (comando `superroc serve`, flags `-dev` para backend, `--recipe`, `--dflash-model`, `--mmproj`, `--context`); la etiqueta `endpoints_compatible` sugiere compatibilidad con APIs estilo OpenAI. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: requiere el drafter `ornith-1.5-9b-dflash2-Q4_K_M.gguf` de oneiron-dev.
- Latencia y throughput estimados: procesado de prompt de hasta 2.394 tok/s y generacion de hasta 128 tok/s con LEAN; entre 36,5 y 74,7 tok/s en los cuatro textos de prueba segun archivo y tipo de contenido.
- Consumo: unos 140 W para todo el chip bajo carga con el perfil de rendimiento; con limites de potencia menores el rendimiento cae.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF (este) | 8,95B denso | 131.072 (receta de ejemplo) | 2.394 tok/s prompt, 128 tok/s generacion en Strix Halo; sin benchmarks de calidad | MIT | GGUF en HF, requiere Super Roc |
| `PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF` | 8,95B denso | no disponible | Referencia de precision completa para la coincidencia de tokens; sin cifras publicadas aqui | MIT | GGUF en HF |
| `ornith-ai/Ornith-1.5-9B` | 9B denso | no disponible | No disponible | No disponible | HF |
| Variante Ornith-1.5 de 35B (MoE), citada por el autor | no disponible | no disponible | El backend supuso ~10x frente al nivel en sus mediciones | no disponible | no detallada |

No se dispone de datos suficientes para comparar con alternativas de terceros de la misma categoria (por ejemplo, otros modelos multimodales de ~9B cuantizados en GGUF); no disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo, la abliteracion y la validacion original son trabajo de PocketAIHub y ornith-ai; este repositorio solo aporta cuantizacion y motor.
- La cuantizacion introduce divergencia frente al original: LEAN solo coincide en el 91,2 % de los siguientes tokens, FAST en el 94,5 % y COHERENT en el 94,8 %; el archivo previo Q4_0 cae al 86,5 %. Riesgo de degradacion acumulativa en generaciones largas.
- La abliteracion reduce el comportamiento de rechazo, lo que implica un mayor riesgo de respuestas inapropiadas o de cumplimiento de peticiones daninas; no se documenta evaluacion de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no hay benchmarks de exactitud publicados.
- Idiomas soportados no documentados y evaluacion de coherencia limitada a ingles, codigo y conversaciones.
- Rendimiento medido exclusivamente en un Ryzen AI Max+ 395 con perfil de alta potencia (~140 W); con otros equipos, backends o limites de potencia las cifras pueden variar ampliamente.
- Requiere el motor Super Roc 0.28.1 o superior y emparejar cada `.gguf` con su `.recipe.json`; el uso con herramientas GGUF genericas no esta garantizado.
- La advertencia del autor sobre ranking de backends: los resultados no son extrapolables entre arquitecturas densas y MoE.
- Licencia MIT segun la model card, que indica que se preserva la atribucion a la fuente fijada; conviene revisar los terminos del modelo base y del modelo abliterado aguas arriba antes de uso comercial.
- El repositorio ocupa 61,5 GB por la suma de todos los archivos; descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF
- Modelo abliterado base (GGUF): https://huggingface.co/PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF
- Licencia: https://huggingface.co/PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF/blob/main/LICENSE
- Modelo original Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Organizacion Ornith: https://huggingface.co/ornith-ai
- Organizacion PocketAIHub: https://huggingface.co/PocketAiHub
- Drafter DFlash2 para Ornith 1.5 9B: https://huggingface.co/oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF
- Motor Super Roc, release 0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Strix Benchmarks (prompts de prueba): https://github.com/JohannesBertens/strix-benchmarks
