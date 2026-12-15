# GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit

## Resumen

Cua-S1 4B 0.2 · MLX 4-bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Cua-S1 4B 0.2, orientado a computer use y vision-language. Lo publica GCSA-AiLab en Hugging Face a partir de dos piezas: el modelo base Qwen/Qwen3.5-4B y un LoRA multimodal de cua-ai/cua-s1-4b-0.2 que GCSA-AiLab fusiono en BF16 antes de cuantizar. El resultado lee capturas de pantalla junto con texto y genera respuestas conversacionales, con el adaptador ya integrado en los pesos.

La relevancia practica es que empaqueta un modelo de 4B con capacidad de vision en un repositorio de unos 2,85 GiB, pensado para ejecutarse en local en equipos con chip de Apple mediante la libreria `mlx` y `mlx-vlm`. El componente de vision se mantiene en BF16 mientras que los pesos de lenguaje se cuantizan con cuantizacion afin en grupos de 64. El repositorio declara 249 modulos cuantizados y 297 tensores de vision, datos que proceden de una recarga en CPU y no de pruebas de rendimiento en Metal.

Se trata de una publicacion muy reciente (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una unica prueba de texto documentada (la suma 2+3, que devolvio 5). Es, por tanto, un artefacto de despliegue para macOS mas que un modelo evaluado de forma exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.5-4B con LoRA fusionado |
| Parametros totales | 4B (segun el nombre del modelo y el base_model Qwen/Qwen3.5-4B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con cuantizacion afin en grupos de 64; vision en BF16 |
| Idiomas soportados | no disponible (la model card se traduce a 8 idiomas, pero no declara idiomas soportados por el modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), con index, tokenizer y processor |
| Tamano del repositorio | 3,1 GB (descarga aproximada de 2,85 GiB) |
| Libreria | mlx (inferencia con mlx-vlm) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B y cua-ai/cua-s1-4b-0.2 (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.000 millones de parametros con capacidad de vision, sobre el que se ha fusionado un LoRA multimodal de Cua-S1 4B 0.2. GCSA-AiLab realizo la fusion en BF16 y despues convirtio los pesos de lenguaje a MLX 4-bit con cuantizacion afin en grupos de 64, dejando el componente de vision en BF16. El adaptador LoRA esta ya incorporado en los pesos, por lo que no hace falta cargarlo por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card solo documenta el proceso de conversion y verificacion: recarga en CPU con 249 modulos cuantizados y 297 tensores de vision, comprobacion de hashes e indices, deteccion correcta por parte de oMLX 0.8.6rc2 y una unica prueba de texto. No se han realizado pruebas de imagen ni benchmarks de precision en computer use.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Comprension de capturas de pantalla (vision-language) combinada con instrucciones de texto.
- Orientacion a computer use: la model card y las etiquetas indican que el modelo esta pensado para tareas de uso de ordenador a partir de imagenes de pantalla.
- Capacidad matematica basica verificada (la suma 2+3 devolvio 5 en la unica prueba documentada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card ofrece traducciones de la documentacion, pero no especifica idiomas del modelo.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo puede recibir capturas de pantalla y texto para decidir la siguiente accion en un flujo de computer use, aprovechando que el repositorio esta empaquetado en MLX para ejecucion local en Apple Silicon.
- Asistentes locales de soporte visual: integrado en una aplicacion de escritorio, el modelo puede responder preguntas sobre lo que aparece en una captura (errores, dialogos, formularios) sin enviar imagenes a la nube.
- Pruebas de interfaz asistidas: en pipelines de QA de aplicaciones, el modelo puede describir el estado de una pantalla tras una accion automatizada y detectar si el resultado coincide con lo esperado.
- Prototipado rapido de agentes de navegador: al leer capturas de paginas web junto con instrucciones, sirve para validar ideas de agentes que interpretan la interfaz en lugar de usar solo el DOM.
- Educacion y accesibilidad: descripcion de contenido visual en pantalla para usuarios con discapacidad visual, ejecutada en local para preservar la privacidad de las capturas.
- Evaluacion de modelos de vision en local: como artefacto de 2,85 GiB, permite a investigadores comparar en un Mac un modelo de 4B cuantizado frente a alternativas en BF16 sin necesidad de GPU dedicada.
- Generacion de codigo: no disponible; la informacion proporcionada no documenta capacidades de programacion especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ningun benchmark ni prueba de imagen; la unica verificacion funcional fue una suma de texto (2+3 = 5). Tampoco se midieron velocidad de inferencia en Metal ni precision en tareas de computer use.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa unos 2,85 GiB en disco; en inferencia cabe holgadamente en equipos Apple Silicon con 8 GB o mas de memoria unificada, aunque no se ha medido el consumo real.
- GPU recomendadas: chips de Apple Silicon (serie M) con soporte Metal, ya que el formato es MLX. No aplica a GPU NVIDIA o AMD sin conversion previa.
- Cabe en GPU de consumo: si, en Mac con chip M; no en el sentido de GPU dedicada porque el formato MLX no se ejecuta en CUDA.
- Opciones de despliegue: `mlx-vlm` (libreria declarada) y oMLX 0.8.6rc2 (usado para la descarga y verificacion). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit | 4B | no disponible | MLX 4-bit | Apache-2.0 | Cuantizacion para Apple Silicon de Cua-S1 4B 0.2 |
| cua-ai/cua-s1-4b-0.2 | 4B | no disponible | no disponible | no disponible | Modelo original con LoRA multimodal, base de esta cuantizacion |
| Qwen/Qwen3.5-4B | 4B | no disponible | safetensors | no disponible | Modelo base sin adaptador de computer use |

No se dispone de datos de benchmarks ni de contexto para establecer una comparacion de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de precision en computer use, vision ni texto mas alla de la suma 2+3, por lo que no se recomienda su uso en produccion sin evaluacion propia.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Dependencia de Apple Silicon: el formato MLX solo se ejecuta en chips M con Metal; no es portable a CUDA sin reconversion.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 4B cuantizado a 4 bits, la cuantizacion puede degradar la precision respecto al BF16 original.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue concreto.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones largas o pantallas con mucho contenido sin medirlo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-4B y del LoRA original, cuyas licencias no se detallan en la informacion proporcionada.
- El componente de vision permanece en BF16, por lo que el ahorro de memoria de la cuantizacion se aplica solo a los pesos de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/docs/pt.md
- Archivos originales MLX 4-bit: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/tree/5fcc9764334ef077c2c6599a1a04ab4146cabf94/MLX/4bit
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/5fcc9764334ef077c2c6599a1a04ab4146cabf94/provenance.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- LoRA original Cua-S1: https://huggingface.co/cua-ai/cua-s1-4b-0.2/tree/16818868b0cc7813808aae4e87b417657046ab79/multimodal
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/LICENSE
