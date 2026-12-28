# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B-MLX-8bit es una conversión comunitaria a MLX de 8 bits del modelo multimodal Nemotron-3.5 Bolt 74B-A9B de NVIDIA, realizada por el usuario divinetribe para su ejecución sobre Apple Silicon. Se trata de un modelo de image-text-to-text que combina un codificador de visión RADIO con un modelo de lenguaje híbrido de arquitectura Puzzle (capas Mamba2, atención y MoE con distinto número de expertos por capa), lo que permite procesar texto, imágenes y vídeo en una única ventana de contexto.

La relevancia de esta ficha radica en que cubre un hueco de infraestructura: la versión stock de mlx-vlm todavía no puede cargar el modelo, por lo que el autor incluye un puerto propio (`nemotron_h_omni`) que registra la arquitectura y la plantilla de chat. El repo ocupa unos 81 GB en disco (1.863 tensores, cuantización affine de 8 bits con grupo 64) y está validado frente al checkpoint BF16 original de NVIDIA con comprobaciones de coincidencia de pesos, logits, embeddings de visión y vídeo.

Al ser una cuantización derivada, el modelo hereda íntegramente el comportamiento, los datos de entrenamiento y la licencia del modelo base de NVIDIA (OpenMDW 1.1). Con 74B de parámetros totales y 9B activos (MoE), ofrece una ventana de contexto de hasta 128K tokens con un coste de caché bajo (unos 1 GB a 128K) gracias a que solo 8 de las 88 capas son de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Puzzle: capas Mamba2 + atencion + MoE con distinto numero de expertos por capa; codificador de vision RADIO; 88 capas de lenguaje (8 de atencion) |
| Parametros totales | 74B (indicado en el nombre del modelo; cifra no verificada) |
| Parametros activos | 9B (MoE, indicado en el nombre; cifra no verificada) |
| Longitud de contexto | 128K tokens (probado a 32K y 128K) |
| Tipos de cuantizacion | 8-bit affine, grupo de 64; torre de vision, proyector y cabeza de salida en bf16 |
| Idiomas soportados | no disponible (la model card solo cita pruebas correctas en espanol, japones y chino) |
| Licencia | OpenMDW 1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (MLX), 1.863 tensores, ~81 GB en disco |

## Arquitectura y entrenamiento

La arquitectura del modelo de lenguaje es una hibrida Puzzle: combina capas Mamba2 (SSM), capas de atención y capas MoE, y el número de expertos varía entre capas. Solo 8 de las 88 capas son de atención, lo que reduce de forma notable el tamaño de la caché KV: aproximadamente 1 GB para 128K tokens. En el lado de visión se emplea un codificador RADIO junto con un proyector que lo conecta al modelo de lenguaje. Todo el pipeline es multimodal image-text-to-text y acepta múltiples imágenes o vídeo, aunque no ambos en un mismo prompt.

No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset, uso de RLHF o DPO ni innovaciones de decodificación específicas. Esta conversión a MLX no modifica el comportamiento ni la alineación del modelo base de NVIDIA; los detalles de entrenamiento se remiten a la model card de `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`. Sí se documenta un proceso de validación frente al código de referencia de NVIDIA: coincidencia exacta de los 28.725 tensores por nombre y forma, coincidencia de la plantilla de chat y de los token ids (300 tokens de imagen para la foto de prueba), similitud coseno de 0,99998 en la torre RADIO frente a fp32, coseno igual o superior a 0,9993 en las 88 capas del LLM, coseno 0,999997 y KL 0,00075 en los logits finales, y coseno 0,99981 en los embeddings de vídeo tras el pruning.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable mediante `enable_thinking` en la plantilla de chat (etiquetas think).
- Comprensión de imágenes: conteo de objetos, OCR de documentos (lectura exacta de siete campos de una factura de prueba), lectura de gráficos de barras (valores, máximo, mínimo y suma) y prompts con varias imágenes en un mismo turno.
- Comprensión de vídeo: detección de contenido por fotograma (lectura de 180 fotogramas / 90 s), seguimiento de movimiento y conteo de tarjetas de colores.
- Tool calling y function calling: genera bloques `<tool_call>` bien formados con los argumentos correctos, integra el resultado de la herramienta en la respuesta y omite herramientas cuando no son necesarias; funciona con pensamiento activado y desactivado.
- Salida estructurada en JSON: válida al primer intento, sin vallas de código y con todos los campos correctos.
- Multilingüismo: respuestas correctas a preguntas en español, japonés y chino.
- Conversación multiturno con imagen: recupera información de la imagen varios turnos después.
- Contexto largo: localiza información enterrada a 32K y 128K tokens.
- Sin torre de audio (el modelo no procesa sonido).

## Casos de uso

- OCR y extracción de datos de documentos: el modelo lee facturas campo a campo y produce JSON válido al primer intento, por lo que puede encadenarse a un backend que valide y persista los registros extraídos.
- Analítica visual de informes: la lectura exacta de los cinco valores de un gráfico de barras, junto con máximo, mínimo y suma, permite automatizar la extracción de métricas de capturas de dashboards.
- Análisis de vídeo en local: la detección de elementos por fotograma y el seguimiento de movimiento con pruning de tokens (0,7 por defecto) lo hacen útil para revisar grabaciones de vigilancia o clips de inspección sin subir datos a la nube.
- Agentes de código en local: el soporte de tool calling con argumentos correctos encaja con agentes que invocan herramientas del sistema; el proyecto Claude Code Local lo usa como uno de los modelos candidatos en su leaderboard de agentes.
- Asistente multiturno con contexto visual: la capacidad de recordar información de una imagen varios turnos después sirve para asistencia técnica donde el usuario comparte capturas a lo largo de la conversación.
- Procesamiento de contexto largo en local: la ventana de 128K con caché de ~1 GB permite analizar repositorios o documentos extensos en un Mac sin servicios externos.
- Pipelines de structuración de datos: la salida JSON fiable y el tool calling lo hacen apto para transformar entradas multimodales en registros estructurados dentro de un ETL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan mediciones de rendimiento en hardware concreto:

| Metrica | Valor |
|---|---|
| Generacion | 37-41 tokens/s en M5 Max de 128 GB |
| Procesamiento de prompt | 550-950 tokens/s con imagenes; ~755 tokens/s a 128K |
| Memoria cargada | ~81 GB (pico ~89 GB con 90 s de video; ~91 GB a 128K) |
| Cache KV a 128K | ~1 GB |

## Requisitos de hardware

- VRAM/memoria unificada: alrededor de 81 GB en disco y cargado, con picos de ~89 GB en vídeo de 90 s y ~91 GB a 128K de contexto. El autor indica que se necesita un Mac de 128 GB.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (probado en M5 Max). En el ecosistema MLX no hay soporte documentado para GPUs NVIDIA; para esas plataformas habría que usar el checkpoint BF16 de NVIDIA o su propia cuantización.
- GPU de consumo: no cabe en un Mac de 32 o 64 GB con esta cuantización de 8 bits.
- Opciones de despliegue: mlx-vlm (requiere ejecutar `install_port.py` para registrar la arquitectura `nemotron_h_omni` y la plantilla de chat), o `python -m mlx_vlm generate`. No se documenta soporte con llama.cpp, Ollama, vLLM ni TGI.
- Throughput y latencia: 37-41 tokens/s de generación; 550-950 tokens/s de prompt con imágenes y ~755 tokens/s a 128K de contexto.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. La referencia directa es el propio modelo base de NVIDIA:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5 Bolt 74B-A9B-MLX-8bit (this) | 74B totales / 9B activos (no verificado) | 128K | OpenMDW 1.1 | MLX 8-bit, ~81 GB, para Apple Silicon |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales / 9B activos (no verificado) | 128K | OpenMDW 1.1 | Checkpoint BF16 original de NVIDIA |
| Resto de modelos de categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión comunitaria (autor `divinetribe`), no oficial de NVIDIA; no aporta nuevas evaluaciones de calidad, solo reproducción numérica frente al checkpoint original.
- mlx-vlm de stock no carga el modelo: exige ejecutar `install_port.py`, que modifica la instalación local de la librería y registra la plantilla de chat.
- Restricción de recursos: requiere 128 GB de memoria unificada; con 64 GB o menos no es viable en esta cuantización.
- Un mismo prompt solo acepta imágenes o vídeo, no ambos; concuerda con la referencia de NVIDIA.
- El pruning de tokens de vídeo es configurable por llamada (`video_pruning_rate=`, 0,7 por defecto), lo que puede afectar a la fidelidad con clips largos; no se probaron clips de más de 180 fotogramas.
- El modelo no tiene torre de audio: no procesa sonido.
- No se dispone de la lista de idiomas oficiales; las pruebas multilingües citadas (español, japonés, chino) no equivalen a cobertura certificada.
- Las cifras de parámetros (74B totales, 9B activos) provienen del nombre del modelo y no están verificadas en la información disponible.
- Licencia OpenMDW 1.1: hay que consultar los términos en openmdw.ai para uso comercial y redistribución; la model card remite al modelo base para notas de sesgo y seguridad.
- Riesgo de alucinación no evaluado en la información disponible; al ser una cuantización de 8 bits, el comportamiento se asume equivalente al del base, pero no hay evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repo del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
