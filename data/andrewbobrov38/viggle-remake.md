# andrewbobrov38/Viggle-Remake

## Resumen

Viggle Remake es un adaptador LoRA de edición de vídeo construido sobre el modelo base MiniMaxAI/MiniMax-H3, desarrollado por el equipo de Viggle. Su función es el video-to-video semántico: recastear personajes, cambiar vestuario, añadir o eliminar objetos, alterar el clima, la iluminación, el escenario o el estilo de una grabación existente, preservando el movimiento original, el encuadre de cámara, el timing y la banda sonora. Se presenta como la evolución de "Viggle-Animate v2": mientras Animate sustituye un personaje, Remake además intercambia, elimina e inserta objetos y modifica el entorno.

El modelo se distribuye como un conjunto de LoRAs (rango completo y variantes de bajo rango) más código de inferencia y un servidor MCP pensado para agentes. Con 20.111.438.744 parámetros en los pesos safetensors del adaptador y un repositorio de 167,6 GB, requiere descargar además unos 144 GB de ficheros del modelo base MiniMax-H3. La licencia es la MiniMax-H3 Community License, no una licencia de código abierto estándar.

Es relevante porque traslada la edición de vídeo generativa de clips cortos a películas completas: el servidor MCP corta la fuente en ventanas, pinta keyframes, lanza renders en GPU y empalma el resultado con la pista de audio original. La card documenta casos de hasta 116 segundos con 69 cortes y ventanas de 90 a 345 frames a 24 fps.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo base MiniMax-H3 (video-to-video) |
| Parámetros totales | 20.111.438.744 (pesos safetensors del adaptador) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 y GGUF (para GPUs de 12–24 GB); bf16 en GPUs de 80 GB |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | safetensors (LoRA); ficheros GGUF e int8 para ComfyUI |
| Ventana de render | 90–345 frames (17n + 5) a 24 fps; recomendado hasta 294 |
| Resolución | hasta 1280×736 (`--short-edge 736`) |
| Rangos LoRA | completo, `--rank 128` (1,34 GB) y `--rank 64` (0,67 GB) |
| Tamaño del repo | 167,6 GB (descarga mínima recomendada: 5,5 GB de LoRA, inferencia y ejemplos) |
| Modelo base | MiniMaxAI/MiniMax-H3 (unos 144 GB de ficheros) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de MiniMax-H3 ni los detalles del entrenamiento del adaptador. Lo que sí se documenta es el mecanismo de edición: el LoRA opera sobre el pipeline video-to-video del modelo base y se controla mediante un prompt de texto más entre una y cuatro imágenes de referencia ("paint one to four frames"), ancladas a frames concretos del vídeo fuente mediante parámetros `--pin` (por ejemplo `--pin 12 --pin 96`). El sampler incluido en `inference/sample.py` renderiza una ventana con la banda sonora original del clip.

La innovación destacable no está en el adaptador en sí, sino en la capa de orquestación: el servidor MCP divide una película en ventanas, genera los keyframes, redacta los prompts, distribuye los renders entre GPUs y empalma los resultados con el audio. El sistema incluye comprobación automática del resultado ("checks its own work"). No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Edición de vídeo semántica: recastear personas, cambiar vestuario, añadir o eliminar objetos.
- Modificación de escenario: clima (por ejemplo, hacer que nieve), iluminación, localización y estilo visual.
- Preservación de movimiento, cámara, timing y banda sonora original.
- Procesamiento de películas completas, no solo clips: ventanas encadenadas y empalmadas.
- Control por prompt de texto combinado con imágenes de referencia ancladas a frames específicos.
- Integración con agentes mediante servidor MCP (Claude Code, codex y cualquier cliente compatible con MCP).
- Flujos manuales vía `sample.py` y vía ComfyUI con node pack y workflows.
- Variantes LoRA de bajo rango con salida casi idéntica para reducir requisitos de memoria.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, audio generativo ni tool calling más allá de la propia interfaz MCP.

## Casos de uso

- Recast de reparto en producciones existentes: sustituir a los actores de una escena por otras identidades manteniendo la interpretación original, útil para prototipado de casting y doblajes visuales.
- Posproducción de vestuario y atrezo: cambiar outfits o eliminar objetos no deseados de un plano sin regrabar, usando keyframes pintados como referencia.
- Alteración de condiciones ambientales: convertir una escena diurna en nocturna o añadir nieve para ajustar la continuidad climática entre planos rodados en días distintos.
- Remezcla de vídeos musicales: el caso documentado de White House Funk recastea un vídeo de 116 segundos con 69 cortes, lo que sirve de referencia para producciones con muchos planos cortos.
- Prototipado rápido de storyboards y previsiones: renderizar variantes de una escena con `sample.py` antes de comprometer presupuesto de rodaje.
- Automatización agéntica de pipelines de edición: un agente MCP recibe el vídeo y una frase, localiza los cortes, lanza los renders en la granja de GPUs y devuelve el montaje final con audio.
- Contenido de parodia y sátira generativa: la card documenta explícitamente este uso, con la advertencia de que las personas mostradas no participaron ni aprobaron el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son operativos: una ventana de 1280×736 de 345 frames tarda unos 28 minutos en una RTX 5090 de 32 GB, y el vídeo completo de White House Funk se procesa de extremo a extremo en unas 3 horas con esa misma configuración.

## Requisitos de hardware

- Sin GPU: usar la aplicación Viggle, que ejecuta el modelo en servidores propios.
- GPU de 12–24 GB: ComfyUI con ficheros int8 o GGUF, workflows manuales sin agente.
- GPU de 32 GB (RTX 5090): agente con el worker de ComfyUI, 1280×736 hasta 345 frames, con unos 60 GB de RAM de sistema.
- GPU de 80 GB: `sample.py` o ComfyUI con bf16 más LoRA.
- GPU de 96 GB o más: agente con `viggle-remake-worker`.
- Almacenamiento: unos 144 GB del modelo base más 5,5 GB mínimos del adaptador (el repo completo ocupa 167,6 GB).
- Dependencias: `huggingface_hub>=1.0`, `requirements.txt` del repo y un binario de ffmpeg en el PATH.
- Opciones de despliegue: `sample.py`, ComfyUI (node pack y workflows) y servidor MCP con worker propio o worker de ComfyUI.
- Reducción de memoria: `--rank 128` (1,34 GB) o `--rank 64` (0,67 GB) en `lora_lowrank/` con salida casi idéntica.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viggle Remake | LoRA video-to-video sobre MiniMax-H3 | 20,1 B (adaptador) | 90–345 frames a 24 fps | MiniMax-H3 Community License | Hugging Face, app Viggle |
| Viggle-Animate | Predecesor del mismo equipo | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax-H3 (base) | Modelo base video | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia MiniMax-H3 Community License: no es una licencia de código abierto estándar; revise sus términos antes de cualquier uso comercial.
- El adaptador no funciona de forma autónoma: exige descargar el modelo base MiniMax-H3 (unos 144 GB) y cumplir también su licencia.
- Riesgo elevado de suplantación: la propia card advierte que los vídeos de ejemplo son parodias generadas por IA y que las personas mostradas no participaron, aprobaron ni respaldaron el contenido. El uso para desinformación o difamación es un riesgo directo.
- Los ejemplos incluyen material audiovisual de terceros (La La Land, The Matrix Reloaded, Uptown Funk) con derechos de sus propietarios; no se concede ningún derecho sobre ese material.
- No hay información publicada sobre sesgos demográficos, calidad multilingüe ni robustez frente a prompts adversarios.
- Riesgo de artefactos y alucinación visual en planos largos o con movimiento complejo; la card recomienda ventanas de hasta 294 frames pese a soportar 345.
- Requisitos de hardware muy altos para el flujo completo: 80–96 GB de VRAM o configuraciones ComfyUI con cuantización agresiva y tiempos de render de decenas de minutos por ventana.
- El repositorio no incluye métricas de evaluación objetivas ni documentación del proceso de entrenamiento, lo que dificulta auditar su comportamiento.
- El campo de idiomas figura como no disponible, por lo que no se puede garantizar el comportamiento con prompts en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrewbobrov38/Viggle-Remake
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio original del adaptador: https://huggingface.co/Viggle/Viggle-Remake
- Aplicación Viggle (uso sin GPU): https://viggle.ai/meme/app/home?ui=v2
- Guía de ComfyUI y GPUs pequeñas: COMFYUI.md en el repositorio
- Servidor MCP para agentes: carpeta mcp/ del repositorio
- Ejemplos y script de demostración: examples/demo.sh y examples/inputs/ del repositorio
- Ejemplo La La Land: https://huggingface.co/Viggle/Viggle-Remake/resolve/main/examples/media/lala-land.mp4
- Ejemplo White House Funk: https://huggingface.co/Viggle/Viggle-Remake/resolve/main/examples/media/white-house-funk.mp4
- Ejemplo Burly Brawl: https://huggingface.co/Viggle/Viggle-Remake/resolve/main/examples/media/matrix-burly-brawl.mp4
