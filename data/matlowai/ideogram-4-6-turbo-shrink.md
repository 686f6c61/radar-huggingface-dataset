# MATLOWAI/ideogram-4.6-turbo-shrink

## Resumen

Ideogram 4.6 Turbo Shrink es una colección de LoRAs de reducción extrema de tamaño (entre 382 KB y 5,7 MB) diseñada para acelerar la inferencia del modelo de texto a imagen Ideogram 4.6 (base de 9,3B parámetros, variante "Zero-Shift") dentro de ComfyUI. El autor, MATLOWAI, aplica una metodología propia llamada "Turbo Shrink" combinada con "DeTangle" para destilar el comportamiento de una generación nativa de 12 segundos en pasos de 2, 4 o 5 segundos, manteniendo la fidelidad visual respecto al modelo profesor.

El interés técnico radica en la compresión: el LoRA principal ocupa 819,6 KB, lo que supone un factor de reducción de 1.033× respecto a los 846,8 MB del modelo completo, y consigue 12 de 12 renders sin artefactos de clonación en 1,59 segundos. Los archivos son LoRAs estándar en formato Kohya (safetensors, FP32/BF16), sin nodos personalizados de ComfyUI, por lo que funcionan como adaptadores convencionales sobre el modelo base Ideogram 4.6.

La relevancia actual es de nicho: se trata de un experimento de investigación sobre destilación de pasos y poda selectiva de capas (rank-1 SwiGLU, AdaLN, cuencas de profundidad ortogonal 2D) publicado el 14 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Ideogram 4.6 de 9,3B parámetros (DiT, "Zero-Shift") |
| Parámetros totales | No disponible (adaptadores de rango 1 sobre capas seleccionadas; el modelo base tiene 9,3B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo texto a imagen; no aplica ventana de contexto) |
| Tipos de cuantización | LoRAs en BF16 y FP32 (Kohya); el modelo base admite las cuantizaciones propias de ComfyUI |
| Idiomas soportados | No disponibles (el prompt se procesa en el espacio latente del modelo base) |
| Licencia | other — hereda las licencias del modelo base y del adaptador upstream |
| Formato de pesos | safetensors (LoRA Kohya) |
| Tamaño del repo | 0,1 GB |
| Pipeline | text-to-image |
| Tamaño de los adaptadores | Desde 382,6 KB (B24–33 AdaLN, 2.213× más pequeño) hasta 5,69 MB (B26–33 AdaLN, 2 pasos) |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre el DiT de Ideogram 4.6 (9,3B parámetros, variante "Zero-Shift"). El autor selecciona capas concretas mediante ranking por norma de pesos (weight-norm MI) y entrena LoRAs de rango 1 en bloques específicos: el archivo principal `B22–33 w1+w3` aplica 24 capas SwiGLU de rango 1 y elimina por completo la modulación AdaLN; el archivo `B24–33 AdaLN` (382,6 KB) confina 10 capas AdaLN de rango 1 estrictamente al paso 1 de un injerto nativo de 5 segundos.

La innovación técnica declarada incluye tres líneas: "Turbo Shrink" (destilación de pasos que reduce la generación nativa de 12 s a 2, 4 o 5 s), "Zero-Hook Basins" (cuencas de LoRA en FP32 sin nodos personalizados, con silenciamiento tardío vía SNR hasta 80,4×) y "DeTangle" (cuencas de profundidad ortogonal 2D que escalan a 16:9 y 2K). El autor reporta que eliminar AdaLN evita la clonación de ganancia RMSNorm que provoca el LoRA "TurboTime" y corrige el error tipográfico "OPEE 1244H" del modelo nativo de 4 s a "OPEN 24H / FLAT WHITE $4.50". No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de imágenes texto a imagen acelerada: 2 pasos (0,76 s), 4 pasos (1,59 s) y 5 pasos (1,92 s) frente a los 12 s nativos.
- Destilación de pasos con fidelidad al profesor: el adaptador de 4 s obtiene `vsTea 14,53` y el de 5 s `vsTea 10,24`, siendo el más cercano al profesor de 12 s.
- Eliminación de artefactos de clonación: 12 de 12 renders sin duplicados de "beach-clone" en el adaptador principal.
- Corrección de tipografía: el adaptador principal corrige el error "OPEE 1244H" del modelo nativo de 4 s.
- Compatibilidad con ComfyUI como LoRA estándar Kohya, sin nodos personalizados.
- Coexistencia con estilos: el autor reporta que se apila con Realism LoKr y Vintage R32 sin dilución de estilo.
- Escalado espacial: los "Zero-Hook DeTangle Basins" escalan a 16:9 y 2K (6,36 s).
- Guiado acústico y de vídeo en otros modelos de la colección (no aplica a este repo, que es solo imagen).

## Casos de uso

- Generación rápida de imágenes en ComfyUI: aplicar el LoRA de 819,6 KB sobre Ideogram 4.6 para obtener renders en 1,59 s con 4 pasos, útil en flujos de trabajo iterativos donde la latencia del modelo nativo de 12 s ralentiza la exploración de prompts.
- Prototipado de carteles y tipografía: el adaptador corrige errores tipográficos conocidos del modelo base (por ejemplo, "OPEE 1244H" pasa a "OPEN 24H / FLAT WHITE $4.50"), lo que lo hace adecuado para pruebas de diseño con texto renderizado.
- Evaluación de investigación en destilación de pasos: los archivos de 382,6 KB a 5,69 MB sirven como referencia reproducible para estudiar poda de capas (rank-1 SwiGLU frente a AdaLN) y cuencas de LoRA sin hooks.
- Despliegue con restricciones de almacenamiento: el tamaño sub-1 MB permite distribuir adaptadores en entornos con cuota de disco reducida o versionarlos en repositorios ligeros, manteniendo el modelo base compartido.
- Producción de variaciones de estilo: apilar el LoRA con Realism LoKr o Vintage R32 según el autor no diluye el estilo, lo que permite mantener una estética consistente en lotes de imágenes.
- Renderizado a 16:9 y 2K: las cuencas DeTangle escalan a resoluciones altas (6,36 s a 2K), útil para fondos de escritorio o material editorial de alta resolución.
- Integración en pipelines de CI/CD de arte generativo: al ser un LoRA safetensors estándar sin nodos personalizados, puede cargarse mediante scripts de ComfyUI o difusión programática para pruebas de regresión visual.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un modelo texto a imagen):

| Métrica | Adaptador principal (819,6 KB, 4 s) | Adaptador 5 s Graft (382,6 KB) | Nativo 12 s (referencia) |
|---|---|---|---|
| Tiempo de generación | 1,59 s | 1,92 s | 12 s |
| Renders sin artefactos | 12/12 | 12/12 | no disponible |
| Distancia al profesor (`vsTea`) | 14,53 | 10,24 | 0 (referencia) |
| CLIP score | no disponible | 29,20 | 28,97 |
| Nitidez (`lap`) | no disponible | 17,44 | 17,47 |
| Factor de compresión | 1.033× | 2.213× | 1× (846,8 MB) |

Otros datos reportados: el adaptador de 2 pasos (5,69 MB, `B26–33 AdaLN`) alcanza 0,76 s; el "5s Graft + 2D Spatial" obtiene DINO 12,28 y LumD +18% en 2,30 s sobre 20 prompts OOD; los "Zero-Hook 397 KB DeTangle Basins" logran 0/8 duplicados de playa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Ideogram 4.6 de 9,3B parámetros, no del LoRA (que ocupa menos de 6 MB).
- GPU recomendadas: no disponibles; el autor no especifica GPU de referencia para los tiempos reportados.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 9,3B suele requerir GPUs de gama alta o cuantización, pero no se confirma en la información.
- Opciones de despliegue: ComfyUI (uso declarado por el autor); al ser LoRA safetensors Kohya, es compatible con cargadores LoRA estándar de ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo texto a imagen).
- Latencia y throughput: 0,76 s (2 pasos), 1,59 s (4 pasos) y 1,92 s (5 pasos) según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ideogram 4.6 Turbo Shrink (este repo) | LoRA sobre base 9,3B | no aplica | 1,59 s (4 s), 12/12 sin artefactos, `vsTea` 14,53 | other (hereda upstream) | Hugging Face, 0 descargas |
| Ideogram 4.6 nativo (12 s) | 9,3B | no aplica | 12 s, referencia del profesor | upstream | modelo base |
| TurboTime (mencionado por el autor) | LoRA | no aplica | presenta clonación "headless beach-clone" según el autor | no disponible | no disponible |
| MiniMax-H3 Turbo Shrink (misma colección) | LoRA sobre base 22B vídeo+imagen | no aplica | 55–58 s fast, 70 s HD | other | Hugging Face |
| MOSS-Image Turbo Shrink (misma colección) | LoRA sobre base 5B DiT | no aplica | 0,98 s, 82% del profesor DINO | other | Hugging Face |

No se dispone de comparativas con modelos de texto a imagen de referencia (Stable Diffusion, FLUX, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" que hereda las condiciones del modelo base Ideogram 4.6 y del adaptador upstream; no se detallan los términos exactos, por lo que el uso comercial requiere verificar las licencias de Ideogram 4.6 y del adaptador original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- Los benchmarks son métricas internas del autor (DINO, CLIP, `vsTea`, `lap`) sin protocolo estándar ni comparación con líneas base publicadas.
- Los tiempos de generación (0,76 s a 1,92 s) no especifican la GPU utilizada, por lo que no son reproducibles sin ese dato.
- La reducción de pasos a 2, 4 o 5 puede degradar la fidelidad en prompts fuera de distribución; el autor reporta métricas OOD limitadas a 20 prompts.
- El adaptador principal elimina AdaLN por completo; otros flujos que dependan de esa modulación podrían comportarse de forma distinta.
- El modelo base es texto a imagen: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM.
- No se documentan sesgos conocidos del modelo base ni del adaptador en la información disponible.
- El tamaño del repo (0,1 GB) incluye 12 archivos verificados; el archivo principal es de 800,4 KiB, pero el LoRA de 2 pasos llega a 5,69 MB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Space interactivo Turbo Shrink (pruebas A/B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología completa: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- MiniMax-H3 Turbo Shrink: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- MOSS-Image Turbo Shrink: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Krea 2 Turbo Shrink: https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Z-Image Turbo Shrink: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- LTX-2.5 Turbo Shrink: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Qwen-Image 2.1 Turbo Shrink: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- FLUX.2-Klein Turbo Shrink: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
