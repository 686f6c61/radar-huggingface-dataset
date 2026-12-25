# AmaLS367/Sulphur-3-AmaFloat

## Resumen

Sulphur 3 · AmaFloat es una reedición cuantizada y comprimida sin pérdida del modelo de generación de vídeo con audio Sulphur 3, desarrollado por SulphurAI como fine-tune de MiniMax H3. El modelo original genera vídeo y sonido a partir de descripciones multimodales integradas (texto que describe escena, movimiento de cámara, paisaje sonoro y música no diegética), y está pensado para ejecutarse dentro de ComfyUI.

La contribución específica de esta ficha es el formato AmaFloat, un esquema de compresión sin pérdida que mantiene los pesos comprimidos en VRAM y restaura cada capa a sus valores exactos en BF16 justo antes de ejecutarla. Según la model card, el repositorio ocupa 27,9 GB frente a los 40,2 GB del modelo base en BF16, lo que supone una reducción del 30,7 % con todos los tensores verificados.

Es relevante ahora porque permite ejecutar un modelo de difusión text-to-video audiodirigido de gran tamaño en una única GPU de 48 GB (el autor cita una NVIDIA L40S) dentro de un flujo de ComfyUI, con nodos propios y sin compilación adicional. La advertencia principal es de tipo legal: la licencia MiniMax H3 no cubre el uso en la Unión Europea, Reino Unido, Corea del Sur ni Estados Unidos, ni para los pesos ni para los vídeos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-video con generación conjunta de audio (fine-tune de MiniMax H3); detalles internos no disponibles |
| Parametros totales | No disponible (el tamaño del repo es de 27,9 GB en formato AmaFloat; 40,2 GB en el original BF16) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el prompt se estructura en campos: descripción multimodal integrada, paisaje sonoro global y música no diegética) |
| Tipos de cuantizacion | AmaFloat: compresión sin pérdida con restauración exacta a BF16 por capa antes de la ejecución |
| Idiomas soportados | No disponible |
| Licencia | Licencia comunitaria MiniMax H3 (`minimax-h3-community-license`), etiquetada como `other` en Hugging Face |
| Formato de pesos | `s3.amaf.safetensors` (formato AmaFloat, librería `amafloat`) |

| Otro parametro | Valor |
|---|---|
| Pipeline en Hugging Face | `text-to-video` |
| Modelo base | `SulphurAI/Sulphur-3` (relación: cuantizado) |
| Librería | `amafloat` |
| Entorno de ejecución | ComfyUI con nodos AmaFloat (versión 0.2.4 o superior) |
| Requisito de controlador | GPU NVIDIA con driver 550 o superior |
| Descargas / likes | 0 descargas, 0 likes en el momento de la consulta |
| Fechas | Creado el 2026-12-25; actualizado el 2026-12-25 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de Sulphur 3 ni de MiniMax H3 en la documentación proporcionada: no se especifican número de parámetros, tipo de backbone de difusión (por ejemplo, transformer o DiT), ni mecanismo de generación de audio. Lo que sí se indica es que el modelo base Sulphur 3 es un fine-tune de MiniMax H3 que genera **vídeo con sonido** y que se alimenta de prompts estructurados en tres campos: `integrated_multimodal_description` (descripción de la escena y la cámara), `overall_soundscape` (paisaje sonoro) y `non_diegetic_music` (música no diegética, que puede marcarse como `None`).

La innovación técnica de esta versión es AmaFloat, descrito por el autor como una compresión sin pérdida que conserva los pesos comprimidos en memoria de vídeo y restaura cada capa a sus valores BF16 exactos justo antes de ejecutarla. La model card afirma que todos los tensores están verificados, sin ofrecer detalles del algoritmo ni del coste de descompresión. No se aportan datos sobre tokens de entrenamiento, composición del dataset, ni sobre el uso de RLHF o DPO en el modelo original.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`).
- Generación de audio sincronizado con el vídeo: paisaje sonoro y música no diegética descritos en el propio prompt.
- Guiado cinematográfico en el prompt: tipo de plano, movimiento de cámara (zoom, travelling, dolly), profundidad de campo y dirección de luz.
- Prompts multimodales integrados que describen escena, sonido y música en un mismo texto estructurado por campos.
- Integración con ComfyUI mediante nodos AmaFloat, con instalación en un solo comando y sin compilar.
- Verificación de tensores tras la compresión, según la model card.
- Capacidades multilingües: no disponibles como dato declarado; todos los ejemplos publicados están en inglés.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión o audio de entrada, y modo de razonamiento explícito: no aplicables o no disponibles (no es un modelo de lenguaje conversacional).

## Casos de uso

- Prototipado de anuncios y piezas publicitarias cortas con sonido incluido: los ejemplos oficiales usan 960 × 544, 124 fotogramas a 24 fps y 20 pasos de muestreo, longitudes adecuadas para clips de unos cinco segundos con audio generado en el mismo proceso.
- Previsualización de guiones en producción audiovisual: el autor demuestra cuatro planos de un mismo personaje (un zorro rojo) en escenarios distintos, lo que permite validar consistencia de personaje y de estilo antes de rodar.
- Generación de cortinillas y transiciones para redes sociales: el formato de prompt permite fijar `overall_soundscape` y `non_diegetic_music` de forma separada, útil para piezas con requisitos sonoros concretos (por ejemplo, ambiente sin música).
- Creación de vídeo de archivo sintético para maquetas de montaje: clips de plano medio con movimiento de cámara controlado sirven de material provisional para pruebas de edición.
- Flujos de trabajo en ComfyUI para artistas técnicos: al integrarse como nodos, puede encadenarse con otros nodos de preprocesado, escalado o postproducción sin salir del grafo.
- Investigación sobre compresión sin pérdida de pesos en difusión: esta ficha es un caso de estudio reproducible de una reducción del 30,7 % (27,9 GB frente a 40,2 GB) con restauración a BF16 verificada.
- Generación de fondos y ambientes con audio para entornos interactivos o simulaciones, siempre que el territorio de uso esté cubierto por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento cuantitativos son de configuración de inferencia y de tamaño: cuatro clips de 960 × 544, 124 fotogramas a 24 fps, 20 pasos con el muestreador `res_multistep` y un scheduler `simple`, semilla 42, ejecutados en ComfyUI sobre una NVIDIA L40S de 48 GB. No se indica la latencia por clip ni el throughput.

## Requisitos de hardware

- Tamaño del repositorio: 27,9 GB en formato AmaFloat, frente a 40,2 GB del original en BF16.
- El autor ha ejecutado los ejemplos en una NVIDIA L40S de 48 GB, con vídeos de 960 × 544 y 124 fotogramas a 24 fps.
- Requisito de controlador: GPU NVIDIA con driver 550 o superior.
- VRAM mínima exacta: no disponible. La model card remite a su sección de memoria y advierte de que las versiones de los nodos AmaFloat anteriores a la 0.2.4 consumían bastante más RAM.
- Encaje en GPU de consumo: no confirmado en la documentación; a partir de los 27,9 GB de pesos y de la ejecución sobre 48 GB, no hay garantía de que quepa en tarjetas de 24 GB.
- Opciones de despliegue: ComfyUI con los nodos AmaFloat (flujo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur 3 · AmaFloat | Difusión text-to-video con audio (ComfyUI) | 27,9 GB (comprimido sin pérdida) | No disponible | Licencia comunitaria MiniMax H3 | HF `AmaLS367/Sulphur-3-AmaFloat` |
| SulphurAI/Sulphur-3 | Difusión text-to-video con audio (original) | 40,2 GB en BF16 | No disponible | Licencia comunitaria MiniMax H3 | HF `SulphurAI/Sulphur-3` |
| MiniMaxAI/MiniMax-H3 | Modelo base del que desciende Sulphur 3 | No disponible | No disponible | Licencia MiniMax H3 | HF `MiniMaxAI/MiniMax-H3` |

No hay más alternativas comparables descritas en la información disponible. Las especificaciones detalladas de los tres modelos (parámetros, contexto, benchmarks) no están publicadas en la documentación consultada.

## Limitaciones y advertencias

- Restricción licencial crítica: la licencia MiniMax H3 no cubre el uso en la Unión Europea, Reino Unido, Corea del Sur ni Estados Unidos, y esta restricción se aplica tanto a los pesos como a los vídeos generados con ellos. La model card pide expresamente revisar la licencia antes de usar el modelo.
- La licencia de la ficha está etiquetada como `other` en Hugging Face, en lugar de una licencia estándar; conviene leer el archivo `LICENSE` del repositorio.
- Repositorio recién publicado: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia externa de uso ni de estabilidad en producción.
- Dependencia de la versión de los nodos: las versiones de AmaFloat anteriores a la 0.2.4 consumían notablemente más RAM, según el autor.
- Limitación de altitud de resolución y duración demostrada: los ejemplos son de 960 × 544 y 124 fotogramas; no se documenta comportamiento fuera de ese rango.
- Sesgos, tasa de alucinación y calidad de audio: no hay información publicada sobre sesgos del modelo ni evaluaciones independientes; los clips de la model card están generados por el propio autor con una única semilla (42).
- Idiomas: no se declaran idiomas soportados; todos los prompts de ejemplo están en inglés y los campos del prompt (`integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music`) son etiquetas en inglés.
- Verificación de la compresión sin pérdida: la afirma el autor en la model card; no se han publicado resultados de terceros que la corroboren.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Sulphur-3-AmaFloat
- Descarga directa de los pesos: https://huggingface.co/AmaLS367/Sulphur-3-AmaFloat/resolve/main/s3.amaf.safetensors
- Modelo base (Sulphur 3): https://huggingface.co/SulphurAI/Sulphur-3
- MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Instalación de nodos ComfyUI: https://github.com/AmaLS367/AmaFloat/blob/master/comfyui/README.md#-install
- Clips de ejemplo: https://huggingface.co/AmaLS367/Sulphur-3-AmaFloat/resolve/main/assets/fox-meadow.mp4 (y `fox-leaves.mp4`, `fox-surf.mp4`, `fox-neon.mp4` en la misma carpeta)
- Licencia: archivo `LICENSE` dentro del repositorio del modelo
