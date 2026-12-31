# kingjones777/Summerwise-27B-SuperRoc-GGUF

## Resumen

Summerwise-27B-SuperRoc-GGUF es un repositorio de cuantizaciones GGUF del modelo Summerwise-27B, un ajuste fino de Qwen3.8-27B realizado por Pleochroic-Ltd orientado a la escritura literaria en chino (prosa, ficcion, poesia y no ficcion), manteniendo intacto el modo de pensamiento nativo del modelo base y su plantilla de chat. Las cuantizaciones y el motor de ejecucion han sido desarrollados por kingjones777 dentro del proyecto Super Roc, especificamente optimizado para GPU AMD con arquitectura RDNA (Strix Halo, gfx1151).

El modelo resuelve el problema de ejecutar un modelo de 27.320.697.856 parametros en hardware de consumo de gama alta como el Ryzen AI Max+ 395 con 128 GB de memoria unificada, empleando formatos de cuantizacion propietarios ROCmFP4 y ROCmFP5 disenados para GPU AMD, junto con decodificacion especulativa mediante el drafter DFlash2 de z-lab. La ventana de contexto configurable en el servidor alcanza 131.072 tokens.

Su relevancia actual radica en que demuestra que un modelo de 27B con capacidades multimodales (pipeline image-text-to-text) y modo thinking puede alcanzar hasta 728 tok/s de procesamiento de prompt y 77 tok/s de generacion en un chip integrado AMD, con tasas de coincidencia de siguiente token de hasta el 97,1 % respecto al modelo original en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B, con capas recurrentes y cabezal de borrador integrado (MTP); pipeline image-text-to-text |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131.072 tokens (configurable via `--context` en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits por peso), ROCmFP5, Q6_K, Q8_0, Q4_K_M, BF16 (mmproj); 4,48 bits por peso de media en el archivo LEAN de 15,3 GB |
| Idiomas soportados | no disponible en los metadatos del Hub (el modelo base esta especializado en chino literario) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos `.recipe.json` de configuracion asociados) |

## Arquitectura y entrenamiento

Summerwise-27B es un ajuste fino de Qwen/Qwen3.8-27B realizado por Pleochroic-Ltd para mejorar la prosa, ficcion, poesia y no ficcion en chino sin alterar el modo de pensamiento nativo del modelo base ni su plantilla de chat. Los metadatos mencionan capas recurrentes dentro de la arquitectura, ademas de un cabezal de borrador integrado (MTP) que aparece en la distribucion de bits por peso del archivo LEAN. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

Las cuantizaciones de este repositorio se generaron a partir de los pesos en precision completa de Pleochroic-Ltd empleando los formatos propietarios ROCmFP4 (4,25 bits por peso con una escala por cada 32 pesos) y ROCmFP5, disenados para GPU AMD. La inferencia se acelera mediante decodificacion especulativa con el drafter DFlash2 de z-lab (Qwen3.8-27B-DFlash2-GGUF, en Q4_K_M). En el archivo LEAN, las capas feed-forward, atencion, recurrentes y el cabezal de borrador integrado se almacenan en ROCmFP4 (13,12 GB); el cabezal de salida y el embedding de entrada en Q6_K (2,09 GB); y algunas capas recurrentes y el cabezal de borrador integrado en Q8_0.

## Capacidades

- Generacion de texto y razonamiento con modo thinking nativo heredado de Qwen3.8-27B (etiquetas think presentes en el modelo base).
- Escritura literaria en chino: prosa, ficcion, poesia y no ficcion, especialidad del ajuste fino de Pleochroic-Ltd.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text), habilitado mediante el archivo `mmproj` en BF16.
- Soporte de tool calling: la model card reporta 96 de 96 llamadas a herramientas correctas con los tres archivos nuevos.
- Capacidad de generacion de codigo: se reportan tareas de programacion en el benchmark de velocidad (salida mas rapida que la prosa).
- Contexto largo: ventana configurable de hasta 131.072 tokens.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en los tags).

## Casos de uso

- Escritura literaria y editorial en chino: generacion y reescritura de prosa, ficcion, poesia y no ficcion aprovechando el ajuste fino especifico de Pleochroic-Ltd sobre Qwen3.8-27B, con un contexto de hasta 131.072 tokens para mantener coherencia en obras largas.
- Asistente conversacional local en hardware AMD: despliegue con Super Roc en un Ryzen AI Max+ 395 con 128 GB, gestionando conversaciones multi-turno en local sin GPU dedicada, con hasta 77 tok/s de generacion en el archivo LEAN.
- Analisis de documentos tecnicos y codigo en contexto largo: procesamiento de prompts de 32K o mas (se reportan velocidades de 488-627 tok/s de prompt processing en textos de 32K) para resumen y extraccion sobre ficheros extensos.
- Automatizacion de agentes con tool calling: la model card reporta 96 de 96 llamadas a herramientas correctas, lo que permite integrar el modelo en flujos agenticos con function calling.
- Asistencia de programacion: generacion de codigo con decodificacion especulativa DFlash2, con velocidades de generacion superiores en codigo que en prosa (hasta 56,6 tok/s en LEAN sobre prompts de 4K).
- Flujos con entrada de imagen: al ser un pipeline image-text-to-text, permite describir imagenes o responder preguntas sobre contenido visual usando el `mmproj` en BF16.
- Evaluacion comparativa de cuantizaciones para AMD: el repositorio ofrece tres archivos con distintos compromisos de calidad (94,7 %, 96,4 % y 97,1 % de coincidencia de siguiente token respecto al original), utiles para validar pipelines de despliegue ROCm.

## Benchmarks y rendimiento

Datos publicados en la model card para Super Roc 0.28.1 (preview 0.28.2) sobre Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de energia "performance", unos 140 W bajo carga, thinking desactivado, temperatura 0, una peticion a la vez, cache de prompt vacia y 128 tokens generados:

| Archivo | Tamano | Prompt processing (hasta) | Generacion (hasta) | Coincidencia de siguiente token |
|---|---:|---:|---:|---:|
| Summerwise-27B-ROCmFP4-LEAN-w3.gguf | 15,3 GB | 728 tok/s | 77,0 tok/s | 94,7 % |
| Summerwise-27B-ROCmFP5-FAST-w3.gguf | 17,4 GB | 580 tok/s | 69,0 tok/s | 96,4 % |
| Summerwise-27B-ROCmFP5-COHERENT-w3.gguf | 18,4 GB | 556 tok/s | 62,0 tok/s | 97,1 % |
| Summerwise-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf (anterior) | 15,3 GB | — | — | 93,4 % |

Detalle por tarea (prompt / generacion, tok/s):

| Archivo | Prosa 4K | Codigo 4K | Prosa 32K | Codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 728 / 27,4 | 716 / 56,6 | 627 / 25,7 | 583 / 44,4 |
| FAST | 569 / 27,6 | 580 / 49,8 | 525 / 22,9 | 503 / 43,7 |
| COHERENT | 556 / 24,5 | 556 / 44,6 | 507 / 21,1 | 488 / 39,5 |

Otras metricas reportadas:

| Metrica | Valor |
|---|---|
| Tool calls correctas | 96 de 96 |
| Perplejidad en documento tecnico ingles de 11K tokens, contexto 4096 | 5,29 (Q4_K_M estandar del mismo modelo: 5,25) |
| Velocidad con release 0.20.1 (archivos anteriores) | prompt 587,6 tok/s; generacion 26,12 tok/s; codigo 32,7 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: Ryzen AI Max+ 395 (gfx1151), 128 GB de memoria unificada, perfil de energia "performance", unos 140 W para todo el chip bajo carga. Con un limite de potencia menor, el rendimiento disminuye.
- VRAM/memoria estimada: 15,3 GB (LEAN), 17,4 GB (FAST) y 18,4 GB (COHERENT) para los pesos; anadir el drafter DFlash2 en Q4_K_M, el `mmproj` BF16 (0,93 GB) y el overhead del contexto, que crece con `--context` (se indica que un contexto menor necesita menos memoria).
- GPU recomendadas: GPU AMD con soporte ROCm, en concreto Strix Halo (gfx1151). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en soluciones integradas AMD con memoria unificada suficiente (128 GB en la configuracion medida).
- Opciones de despliegue: motor Super Roc 0.28.1 o posterior (`superroc serve` con `--recipe`, `--dflash-model`, `--mmproj` y `--context`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y los formatos ROCmFP4/ROCmFP5 no son reconocidos aun por Hugging Face.
- Latencia y throughput: hasta 728 tok/s de prompt processing y 77,0 tok/s de generacion (LEAN); en prosa a 32K, 627 tok/s de prompt y 25,7 tok/s de generacion. El codigo suele generarse mas rapido que la prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Summerwise-27B-SuperRoc-GGUF (LEAN) | 27,3B | hasta 131.072 | 728 tok/s prompt, 77 tok/s generacion; 94,7 % coincidencia con original | Apache 2.0 | GGUF, Super Roc |
| Summerwise-27B-SuperRoc-GGUF (COHERENT) | 27,3B | hasta 131.072 | 556 tok/s prompt, 62 tok/s generacion; 97,1 % coincidencia | Apache 2.0 | GGUF, Super Roc |
| Pleochroic-Ltd/Summerwise-27B | 27,3B (referencia) | no disponible | original en precision completa | Apache 2.0 | pesos del modelo base |
| Qwen/Qwen3.8-27B | 27,3B (base) | no disponible | modelo base sin ajuste literario | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a los integrantes de la familia Summerwise/Qwen3.8-27B.

## Limitaciones y advertencias

- Los formatos ROCmFP4 y ROCmFP5 no son reconocidos aun por Hugging Face; la etiqueta de precision del Hub puede mostrar cifras distintas a las reales del archivo.
- Requiere Super Roc 0.28.1 o posterior; no se indica compatibilidad con llama.cpp, vLLM, Ollama ni otros motores.
- Orientado por diseno a GPU AMD (ROCm, gfx1151); el rendimiento en GPU NVIDIA no esta documentado.
- Las velocidades reportadas se midieron en un Ryzen AI Max+ 395 a 140 W con una sola peticion; el rendimiento real depende del texto y la configuracion de energia.
- El modelo base esta especializado en escritura literaria en chino; el soporte multilingue no esta declarado en los metadatos (`Idiomas: no disponibles`).
- La cuantizacion introduce perdida: LEAN coincide con el original en el 94,7 % de los siguientes tokens (FAST 96,4 %, COHERENT 97,1 %), lo que implica divergencias en generaciones largas o sensibles.
- El drafter DFlash2 debe descargarse por separado de z-lab/Qwen3.8-27B-DFlash2-GGUF; sin el, las velocidades de decodificacion especulativa no se aplican.
- Riesgo de alucinacion y sesgos inherentes al modelo base y al ajuste fino: no hay datos publicados sobre evaluación al respecto.
- Aunque la licencia declarada es Apache 2.0, no se detallan condiciones adicionales del modelo base Qwen3.8-27B en la informacion disponible; conviene verificar la licencia del base model antes de uso comercial.
- Los archivos anteriores del repositorio (`Summerwise-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf`) tienen una coincidencia de 93,4 %, inferior a los nuevos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Summerwise-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Pleochroic-Ltd/Summerwise-27B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Motor Super Roc (release 0.28.1): https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Prompts de benchmark Strix: https://github.com/JohannesBertens/strix-benchmarks
- Archivo mmproj de referencia: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
