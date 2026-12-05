# arlenecc/karpo-decision-4B-mlx-int4

## Resumen

Karpo-decision-4B-mlx-int4 es una cuantizacion en 4 bits para MLX de un modelo multimodal de tipo image-text-to-text, publicado por el usuario arlenecc en Hugging Face. El modelo base pertenece a la familia qwen3_5, segun la etiqueta de arquitectura declarada, y cuenta con 4.539.265.536 parametros totales, lo que lo situa en la franja de los 4B. La unica funcion documentada por el autor es la conversacional, con entrada de imagen y texto y salida de texto.

La relevancia de esta publicacion es fundamentalmente practica: al estar empaquetada en formato MLX con cuantizacion int4, esta pensada para ejecutarse en hardware Apple Silicon (familias M1, M2, M3, M4) mediante el framework MLX de Apple, lo que permite desplegar un modelo multimodal de 4B en equipos de sobremesa y portatiles sin GPU dedicada. El repositorio ocupa 3,3 GB, coherente con pesos de 4 bits sobre 4,5B de parametros.

La informacion publicada por el autor es muy escasa: la model card practicamente no contiene mas que metadatos, no se detallan datos de entrenamiento, benchmarks ni limitaciones. Esta ficha se limita por tanto a lo que puede inferirse de los metadatos y de la arquitectura declarada, marcando como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text, familia qwen3_5 (segun tag del autor) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (4 bits), formato MLX |
| Idiomas soportados | en (ingles, segun metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors cuantizados para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El autor etiqueta el modelo con la arquitectura qwen3_5 y el pipeline image-text-to-text, lo que indica un transformer multimodal con codificador de vision y decodificador de lenguaje, orientado a tareas de pregunta-respuesta sobre imagenes y conversacion. Los 4,54B de parametros corresponden al conjunto de pesos publicados, ya en formato int4; el modelo original en precision completa no se referencia en el repositorio.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta el proceso de cuantizacion (herramienta empleada, calibracion, grupo de cuantizacion). Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles a partir de entradas de imagen y texto.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y dialogo sobre el contenido de una imagen, segun el pipeline image-text-to-text declarado.
- Conversacion multi-turno (tag conversational).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de otros idiomas.
- Modo thinking, vision avanzada, audio: no disponible (solo se confirma vision como entrada).

## Casos de uso

- Asistente de escritorio en Mac con Apple Silicon: al estar en formato MLX int4, el modelo puede cargarse en memoria unificada de un Mac y usarse como asistente local que responde preguntas sobre capturas de pantalla o imagenes arrastradas a la aplicacion.
- Prototipado rapido de aplicaciones de vision-lenguaje: un desarrollador puede integrar el modelo en un script Python con MLX para validar ideas de VQA (visual question answering) sin depender de APIs externas.
- Procesamiento de documentos escaneados en local: extraccion de informacion de facturas, tickets o formularios mediante preguntas en lenguaje natural sobre la imagen, manteniendo los datos en el dispositivo.
- Accesibilidad: descripcion de imagenes para personas con discapacidad visual en un entorno de escritorio, con inferencia local y sin enviar contenido a la nube.
- Educacion y demostraciones: uso en talleres o cursos sobre modelos multimodales en Apple Silicon, aprovechando el tamano reducido (3,3 GB) y la licencia MIT para distribuir el modelo a los asistentes.
- Clasificacion y anotacion asistida de imagenes: generacion de descripciones o etiquetas en ingles para catalogos pequenos, con revision humana posterior dada la falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,3 GB, por lo que la inferencia en int4 requiere del orden de 4-5 GB de memoria considerando overhead de activaciones y contexto; no hay mediciones oficiales.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es un formato pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs con al menos 8 GB de memoria unificada; en GPUs NVIDIA no es directamente desplegable sin conversion previa de formato.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm segun el caso multimodal); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| karpo-decision-4B-mlx-int4 | 4,54B | no disponible | MIT | MLX int4 | Multimodal, solo ingles declarado |
| Qwen2.5-VL-3B-Instruct | 3,75B | 32k (segun documentacion del modelo base) | Apache 2.0 | safetensors, GGUF | Multimodal ampliamente documentado y con benchmarks publicos |
| Qwen2-VL-2B-Instruct | 2,2B | 32k (segun documentacion del modelo base) | Apache 2.0 | safetensors, GGUF | Alternativa mas pequena para VQA en local |
| LLaVA-OneVision-0.5B | 0,5B | no disponible | Apache 2.0 | safetensors | Opcion ligera, menor calidad esperada |

La comparativa se ofrece como referencia de categoria; no existen datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe entrenamiento, datos, evaluacion ni limitaciones; cualquier uso en produccion exige una evaluacion propia.
- Sesgos: no documentados; al no conocerse la composicion del dataset, no puede descartarse sesgo de genero, cultural o geografico en las respuestas.
- Alucinacion: riesgo no cuantificado; en tareas de VQA sobre documentos o capturas, el modelo puede inventar texto o detalles no presentes en la imagen.
- Idioma: solo se declara ingles; el rendimiento en castellano es desconocido y probablemente degradado.
- Contexto: la longitud de ventana no esta documentada, lo que impide planificar casos con entradas largas o muchas imagenes.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia del modelo base qwen3_5 y sus terminos.
- Formato: los pesos MLX int4 no son portables directamente a ecosistemas CUDA; migrar a otro runtime requiere reconversion.
- Reputacion: 108 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; tratar como experimento y no como artefacto estable.

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/karpo-decision-4B-mlx-int4
- Repositorio MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Paper de Qwen (familia de referencia): https://arxiv.org/abs/2309.00071
