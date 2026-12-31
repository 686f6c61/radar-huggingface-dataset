# kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF

## Resumen

Arete-27B-ROCmFP4-STRIX-GGUF es una coleccion de cuantizaciones GGUF en formato ROCmFP4/ROCmFP5, creada por el usuario kingjones777, de los pesos completos de NousResearch/Arete-27B. Arete-27B es, a su vez, un ajuste fino supervisado (SFT) de Qwen/Qwen3.8-27B realizado por Nous Research para modificar la postura del modelo ante temas politicamente sensibles. El repositorio incluye tres variantes principales: LEAN (15,3 GB), FAST (17,4 GB) y COHERENT (18,4 GB), junto con un archivo anterior de 15,1 GB y ficheros de receta `.recipe.json` para cada variante.

El objetivo del proyecto es ofrecer pesos reducidos optimizados para el chip AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) y el motor de inferencia Super Roc (version 0.28.1 o superior), desarrollado por el mismo autor. Segun la model card, las tres variantes alcanzan entre el 94,7 % y el 96,8 % de coincidencia con el siguiente token del modelo original en precision completa, y consiguen hasta 759 tok/s de procesamiento de prompt y 81 tok/s de generacion en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.

La relevancia actual reside en que demuestra un flujo completo de cuantizacion de 4 bits disenado especificamente para GPUs AMD (ROCmFP4/ROCmFP5), una alternativa a los formatos GGUF habituales orientados a CUDA, con velocidades de decodificacion especulativa mediante el drafter DFlash2 de z-lab y soporte de contexto declarado de 131.072 tokens en el ejemplo de arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 64 capas y capas recurrentes; modelo base Qwen3.8-27B segun la model card (etiqueta `qwen3.5`). No disponible la especificacion detallada de atencion |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en el ejemplo de lanzamiento (`--context 131072`); la model card indica que un valor menor consume menos memoria |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso con 1 escala por 32 pesos; 4,5 bits/peso con 2 escalas por 32 pesos), ROCmFP5 en variantes FAST y COHERENT, Q6_K en cabeza de salida y embedding, FP32 en capas recurrentes, normas y escalas |
| Idiomas soportados | No disponibles (no se declaran en los metadatos ni en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y ficheros `.recipe.json` asociados) |

Tamano de los tres ficheros principales:

| Variante | Fichero | Tamano | Coincidencia con el original |
|---|---|---:|---:|
| LEAN | `Arete-27B-ROCmFP4-LEAN-w3.gguf` | 15,3 GB | 94,7 % |
| FAST | `Arete-27B-ROCmFP5-FAST-w3.gguf` | 17,4 GB | 96,0 % |
| COHERENT | `Arete-27B-ROCmFP5-COHERENT-w3.gguf` | 18,4 GB | 96,8 % |

Desglose de precision del fichero anterior (`Arete-27B-Q4_0_ROCMFP4_STRIX-imatrix-headQ6K.gguf`, 15,12 GB, 4,5 bits/peso de media):

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Capas feed-forward, atencion y recurrentes | ROCmFP4 | 4,25 a 4,5 | 13,02 GB |
| Cabeza de salida y embedding de entrada | Q6_K | 6,56 | 2,09 GB |
| Capas recurrentes, normas y escalas | FP32 | 32 | 11 MB |

## Arquitectura y entrenamiento

El modelo subyacente, NousResearch/Arete-27B, es un ajuste fino supervisado de Qwen/Qwen3.8-27B realizado por Nous Research. Segun la model card, el ajuste se hizo sobre aproximadamente 52,8 millones de tokens y su objetivo es cambiar la postura del modelo en temas politicamente sensibles, describiendose explicitamente como un "cambio de punto de vista". No se detalla la composicion del dataset de SFT, ni si hubo etapas de RLHF o DPO adicionales.

La arquitectura tiene 64 capas e incluye capas recurrentes explicitas junto a las capas de atencion (la model card menciona "attention, recurrent layers"). El fine-tune no incluye tensores nextn/MTP en el fichero, por lo que la decodificacion especulativa se realiza con el drafter externo Qwen3.8-27B-DFlash2-Q4_K_M.gguf de z-lab. La cuantizacion ROCmFP4 es un formato de 4 bits pensado especificamente para GPUs AMD: 4,25 bits/peso con una escala compartida por 32 pesos, o 4,5 bits/peso con dos escalas por 32 pesos. Los ficheros incluyen dos rutas de prefill de 4 bits de Super ROC redondeadas desde los pesos BF16 del propio modelo. La model card advierte que Hugging Face aun no reconoce estos tipos de tensor, por lo que la etiqueta del Hub puede mostrar un numero distinto al real.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Tool calling / function calling: la model card reporta 96 de 96 llamadas a herramientas correctas con los tres ficheros.
- Decodificacion especulativa mediante el drafter DFlash2 de z-lab (Qwen3.8-27B-DFlash2-Q4_K_M.gguf).
- Soporte de vision multimodal mediante un fichero `mmproj` externo (mmproj-Qwen3.8-27B-BF16.0.gguf) cargado con `--mmproj` en Super Roc.
- Escritura y procesamiento de codigo: la model card incluye mediciones especificas de prompts de codigo, con generacion mas rapida que en prosa.
- Contexto largo: el ejemplo de despliegue usa 131.072 tokens.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de audio ni de razonamiento con etiquetas think explicitas.

## Casos de uso

- Asistente de programacion en local sobre hardware AMD: el modelo se sirve con Super Roc y el drafter DFlash2, alcanzando 61,6 tok/s en generacion con prompts de codigo de 4K en la variante LEAN, lo que permite autocompletado y generacion de funciones en una workstation con Ryzen AI Max+ 395 sin GPU discreta.
- Agentes con tool calling: la model card reporta 96/96 llamadas a herramientas correctas, por lo que es adecuado para flujos de agentes que invocan APIs o ejecutan funciones encadenadas.
- Analisis de documentos largos: con 131.072 tokens de contexto declarado, puede procesar contratos, expedientes o bases de codigo extensas en una sola pasada, con un coste de memoria controlable mediante `--context`.
- Chat conversacional con postura editorial especifica: al ser un fine-tune de Nous Research orientado a cambiar la postura en temas politicamente sensibles, encaja en proyectos que requieren un tono o encuadre concreto en respuestas sobre temas de debate.
- Cuantizacion y despliegue en infraestructura AMD: el repositorio sirve como referencia reproducible de un pipeline ROCmFP4/ROCmFP5 con ficheros de receta y mediciones de velocidad para validar configuraciones en gfx1151 o, en preview, RDNA 3 (gfx1100, gfx1101, gfx1102).
- Evaluacion comparativa de cuantizaciones: las tres variantes permiten medir in situ el compromiso entre tamano (15,3 frente a 18,4 GB), velocidad (759 frente a 564 tok/s de prefill) y fidelidad al modelo original (94,7 % frente a 96,8 %).
- Procesamiento de imagenes junto a texto: cargando el `mmproj` en BF16 se habilita entrada multimodal en el mismo servidor, util para tareas de descripcion o extraccion de informacion de capturas y documentos escaneados.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, perfil de energia "performance" (unos 140 W bajo carga), ROCm 7.2.4 y Super Roc 0.28.1 (kernels GPU identicos a la preview 0.28.2). Prompts publicos de 3.200 a 46.000 tokens de Strix Benchmarks, thinking desactivado, temperatura 0, una peticion a la vez, cache vacia y 128 tokens generados.

| Prompt / generacion, tok/s | prosa 4K | codigo 4K | prosa 32K | codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 759 / 23,2 | 746 / 61,6 | 659 / 24,6 | 624 / 49,5 |
| FAST | 603 / 22,8 | 592 / 52,4 | 538 / 19,6 | 516 / 44,0 |
| COHERENT | 562 / 19,6 | 564 / 48,2 | 497 / 19,0 | 500 / 42,2 |

Fidelidad respecto al modelo original en precision completa (comparacion de 10.341 posiciones de prosa en ingles, codigo y chats):

| Fichero | Mismo siguiente token | Tamano |
|---|---:|---:|
| LEAN | 94,7 % | 15,3 GB |
| FAST | 96,0 % | 17,4 GB |
| COHERENT | 96,8 % | 18,4 GB |
| Fichero anterior `Arete-27B-Q4_0_ROCMFP4_STRIX-imatrix-headQ6K.gguf` | 93,4 % | 15,1 GB |

Rendimiento del fichero anterior en el mismo hardware con Super Roc: procesamiento de prompt 457,0 tok/s, generacion 35,0 tok/s, codigo 56,87 tok/s.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay comparaciones con modelos similares en los datos proporcionados.

## Requisitos de hardware

- Memoria: LEAN 15,3 GB, FAST 17,4 GB y COHERENT 18,4 GB solo en pesos; hay que sumar el drafter DFlash2 Q4_K_M y el `mmproj` en BF16 si se cargan. La model card indica que reducir `--context` reduce la memoria necesaria porque la longitud de contexto se reserva para la conversacion.
- GPU medida: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), 128 GB unificados. La build de preview tambien funciona en RDNA 3 (gfx1100, gfx1101, gfx1102) y no se documenta soporte en el texto disponible para el resto.
- No hay datos de ejecucion en GPU NVIDIA; el formato ROCmFP4 es especifico de AMD y los ficheros no estan pensados para vLLM, TGI ni llama.cpp con kernels CUDA.
- Opciones de despliegue: Super Roc 0.28.1 o superior (`superroc serve`), con los ficheros `.recipe.json` de cada variante, `--dflash-model` para el drafter y `--mmproj` para vision.
- Rendimiento maximo observado: 759 tok/s de prefill y 81 tok/s de generacion (LEAN, mejor caso medido); 564 tok/s de prefill y 63 tok/s de generacion (COHERENT, mejor caso). En los textos de prueba completos, prosa a 4K rinde 19,6 a 23,2 tok/s.
- La model card advierte de que el rendimiento depende del texto y del limite de potencia del chip: con un limite de potencia menor, el chip es mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / motor |
|---|---:|---|---|---|---|
| Arete-27B-ROCmFP4-STRIX-GGUF (este) | 27,3 B | 131.072 tokens | 564-759 tok/s prefill y 19-81 tok/s generacion en Strix Halo; 94,7-96,8 % de coincidencia con el original | Apache-2.0 | GGUF ROCmFP4/FP5, Super Roc |
| NousResearch/Arete-27B (base) | 27,3 B | No disponible | Precision completa; referencia frente a la que se mide la coincidencia de token | Apache-2.0 | No disponible |
| Qwen/Qwen3.8-27B (modelo original) | 27,3 B | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible |
| Qwen3.8-27B-DFlash2-GGUF (z-lab, drafter) | No disponible | No disponible | Acelera la generacion del modelo principal; Q4_K_M usado en el ejemplo | No disponible | GGUF Q4_K_M |

## Limitaciones y advertencias

- Requiere Super Roc 0.28.1 o superior y, para velocidades optimas, un chip Strix Halo (gfx1151); en otras GPUs AMD el soporte es de preview (RDNA 3) o no esta documentado.
- Hugging Face no reconoce los tipos de tensor ROCmFP4/ROCmFP5, por lo que las etiquetas y cifras del Hub pueden ser incorrectas; la model card insiste en leer los cabeceras del propio fichero.
- El fine-tune cambia deliberadamente la postura del modelo en temas politicamente sensibles (ajuste SFT de Nous Research). Debe evaluarse el impacto de sesgo antes de usarlo en produccion orientada a usuarios.
- No se declaran idiomas soportados en los metadatos; la evaluacion de coincidencia de siguiente token se hizo solo sobre prosa en ingles, codigo y chats. El rendimiento fuera del ingles no esta verificado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de exactitud publicados (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Las mediciones se hicieron con thinking desactivado, temperatura 0, una peticion a la vez y cache vacia, y con perfil de energia "performance" a unos 140 W; con otros ajustes el rendimiento sera distinto. No hay datos de concurrencia que soporte el servidor.
- El repositorio ocupa 77,8 GB en total, aunque cada fichero individual pesa entre 15,1 y 18,4 GB.
- El modelo no incluye tensores nextn/MTP propios: la decodificacion especulativa depende de descargar un drafter externo de z-lab, con su propia licencia no disponible en la informacion proporcionada.
- Licencia Apache-2.0 en este repositorio; no se detalla si los pesos base tienen terminos adicionales distintos de los mostrados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion de Nous Research: https://huggingface.co/NousResearch
- Organizacion de Qwen: https://huggingface.co/Qwen
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Motor Super Roc 0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Suites de medicion Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Repositorio del `mmproj` para vision: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
