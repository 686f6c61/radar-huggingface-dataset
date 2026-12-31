# ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF

## Resumen

Qwen3.5-4B-GLB-3D-Coder-GLB-3D-Coder-GGUF es la version cuantizada en formato GGUF del modelo ccore/Qwen3.5-4B-GLB-3D-Coder, un modelo multimodal de 4,5B parametros derivado de Qwen/Qwen3.5-4B y especializado en generacion de codigo para escenas 3D, activos GLB, Three.js y Godot. Lo publica ggufvault, un tercero dedicado a cuantizacion estatica K-Quants con llama.cpp, y esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo parte de la arquitectura Qwen3_5ForConditionalGeneration, con capacidad de vision (pipeline image-text-to-text y proyector multimodal mmproj), lo que permite alimentar imagenes junto con texto para tareas de codigo y 3D. Su relevancia actual radica en que ofrece capacidades multimodales y de codigo en un tamano que cabe en GPU de consumo, con licencia Apache 2.0 y cuantizaciones Q6_K, Q5_K_M y Q4_K_M listas para usar.

El repositorio ocupa 10,1 GB e incluye plantilla de chat ChatML con soporte de etiquetas think y de tool calling. Cuenta con 1176 descargas desde su publicacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 4.54B segun model card (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es ccore/Qwen3.5-4B-GLB-3D-Coder, afinado sobre Qwen/Qwen3.5-4B, que emplea la arquitectura Qwen3_5ForConditionalGeneration. Es un modelo multimodal de tipo image-text-to-text: la plantilla Jinja2 incrustada en el GGUF gestiona imagenes y videos mediante los tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y un proyector mmproj. El afinado esta orientado a codigo 3D, Three.js, activos GLB y Godot, con el dataset ccore/ThreeJS-3D-GLB-Assets.

La cuantizacion la realiza ggufvault con llama.cpp mediante conversion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de datos sobre numero de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion de codigo especializado en 3D: Three.js, activos GLB y Godot.
- Comprension de imagenes (image-text-to-text) mediante proyector multimodal mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en la plantilla ChatML.
- Plantilla ChatML "Thinking-Ready" con soporte de etiquetas think.
- Conversacion multi-turno (tag conversational).
- Generacion de texto general y razonamiento (heredados de Qwen3.5-4B).
- Compatible con endpoints (tag endpoints_compatible) y con los runtimes llama.cpp, Ollama y LM Studio.
- Soporte de video en la plantilla Jinja2 (tokens de video definidos), aunque la pipeline declarada es image-text-to-text.

## Casos de uso

- Generacion de escenas Three.js: el modelo puede producir codigo JavaScript de escenas 3D a partir de una descripcion en texto o de una imagen de referencia, aprovechando su afinado especifico en Three.js.
- Creacion y manipulacion de activos GLB: asistencia en la generacion de scripts que construyen o modifican modelos GLB para pipelines de contenido 3D.
- Desarrollo de scripts para Godot: generacion de codigo GDScript para escenas y logica de juego, con la ventaja de un modelo de 4,5B desplegable en local.
- Asistente de codigo en IDE con vision: integracion via Ollama o LM Studio para explicar una captura de una escena 3D y proponer el codigo que la reproduce.
- Automatizacion con tool calling: incorporacion en agentes que invocan funciones para generar, exportar o validar activos 3D dentro de un flujo multi-paso.
- Prototipado local sin conexion: al ser GGUF con cuantizacion Q4_K_M, permite trabajar en equipos sin acceso a la nube o con requisitos de privacidad.
- Educacion y documentacion tecnica: explicacion de fragmentos de codigo Three.js o Godot y generacion de ejemplos a partir de imagenes.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada de Qwen/Qwen3.5-4B (figuras de referencia previas a la cuantizacion), pero no se proporcionan valores numericos en el texto disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 4,5B en GGUF ocupa aproximadamente 3-4 GB en Q4_K_M, 4-5 GB en Q5_K_M y 5-6 GB en Q6_K; el proyector mmproj anade una cantidad no especificada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla ChatML con `--jinja` esta lista para usar.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Repo de 10,1 GB: requiere espacio en disco suficiente para alojar todas las cuantizaciones y el mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF | 4.54B | no disponible | si (mmproj) | apache-2.0 | GGUF en HF |
| ccore/Qwen3.5-4B-GLB-3D-Coder | 4.54B | no disponible | si | apache-2.0 | pesos originales |
| Qwen/Qwen3.5-4B | 4B (aprox.) | no disponible | si | apache-2.0 | pesos originales |

La comparativa se limita a la propia familia Qwen3.5-4B, ya que no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de otros fabricantes. La diferencia principal de esta version GGUF frente al modelo base es el formato cuantizado para ejecucion local con llama.cpp y sus derivados.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- Es una cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales.
- La especializacion en Three.js, GLB y Godot puede reducir el rendimiento en dominios de codigo ajenos al 3D.
- Riesgo de alucinacion en APIs de Three.js o Godot no verificadas; conviene validar el codigo generado.
- Longitud de contexto no documentada: puede limitar tareas con prompts largos o imagenes de alta resolucion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B y del afinado de ccore; conviene revisar las condiciones de los modelos base.
- El repo incluye una imagen de benchmarks sin valores numericos; no hay cifras verificables de rendimiento tras la cuantizacion.
- La cuantizacion la realiza un tercero (ggufvault), no el autor original del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF
- Modelo base afinado: https://huggingface.co/ccore/Qwen3.5-4B-GLB-3D-Coder
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio iQuants: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de afinado: ccore/ThreeJS-3D-GLB-Assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
