# Deelle/Karb-4B-AWQ

## Resumen

Karb-4B-AWQ es la variante cuantizada a 4 bits (AWQ W4A16) de Karb-4B, un modelo especializado en reconocimiento de texto manuscrito (HTR) y análisis de maquetación de documentos ucranianos. Lo desarrolla el usuario independiente Deelle como un fine-tune del modelo multimodal Qwen3.5-4B, y resuelve un problema muy concreto: la transcripción y estructuración de documentos históricos y administrativos en cirílico ucraniano, incluyendo escritura a mano, en una sola pasada autorregresiva.

El modelo tiene 4.029.410.816 parámetros y combina detección de regiones, clasificación en 7 tipos de región (manuscrito, impreso, fórmula, tabla, anotación, imagen y gráfico) y transcripción a nivel de carácter. Su innovación principal es una descomposición compacta de la salida: cada región se emite como una tupla plana con coordenadas normalizadas en el rango 0..1000, lo que reduce la longitud de secuencia generada unas 3,6 veces frente a un formato JSON equivalente.

Esta variante AWQ es relevante porque reduce el checkpoint de 7,51 GiB (BF16) a 2,57 GiB de pesos, con un coste de rendimiento mínimo (94,36% frente a 94,47% de compuesto en el test RUKOPYS v3) y una latencia de 788 ms por página en una RTX 5090 con vLLM. Está pensada para despliegues con VRAM limitada y para procesamiento por lotes de digitalización documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B) con cuantización AWQ W4A16, group_size=128, simétrica INT4; encoder de visión preservado en BF16 |
| Parámetros totales | 4.029.410.816 (4,03B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el presupuesto de píxeles recomendado es de 4.194.304 (min_pixels = max_pixels) |
| Tipos de cuantización | AWQ 4-bit (W4A16) en este repo; también existen BF16 y FP8 W8A8 en repos separados |
| Idiomas soportados | ucraniano (uk) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2,57 GiB; repo de 5,5 GB |
| Vocabulario | 24.579 filas de embedding (24.576 tokens núcleo + 1.001 tokens de coordenadas `<loc_0>`–`<loc_1000>` + 7 tokens de tipo de región + etiquetas de marcado y tokens especiales multimodales) |
| Embeddings | `embed_tokens` y `lm_head` sin atar (untied) |
| Librería | transformers ≥ 5.8.1 (o vLLM reciente con soporte Qwen3.5) |

## Arquitectura y entrenamiento

Karb-4B parte de Qwen3.5-4B, un transformer multimodal con encoder de visión, y lo especializa mediante un fine-tune supervisado con una receta propia. La modificación más importante es la poda de vocabulario: se reduce de 248.320 a 24.576 tokens núcleo, lo que ahorra 1,70 GiB en el checkpoint y acelera la generación. El formato de salida es una tupla plana por región (`<loc_x1><loc_y1><loc_x2><loc_y2><t_tipo>texto<|next_region|>`) con coordenadas normalizadas a 0..1000 y origen en la esquina superior izquierda.

El entrenamiento emplea varias técnicas destacables: pérdida KL gaussiana sobre el vocabulario completo con annealing dinámico de σ (de 2,0 a 1,0), Vision-Forcing Token Dropout (VFTD), una pérdida de margen para grafemas confundibles (γ = 2,0), Interline CutMix y un optimizador Selective C-AdamW. Se organizó en un currículo de 7 fases con 1.850 pasos totales sobre una única RTX 5090. El dataset principal es RUKOPYS, del UkrainianCatholicUniversity, orientado a documentos manuscritos ucranianos. No se detalla el número total de tokens de entrenamiento ni la composición completa del corpus.

## Capacidades

- Detección de maquetación y bounding boxes por región en una sola pasada autorregresiva.
- Clasificación de regiones en 7 clases: `handwritten`, `printed`, `formula` (LaTeX), `table`, `annotation`, `image` (texto vacío) y `graph` (texto vacío).
- Transcripción a nivel de carácter de texto manuscrito e impreso en ucraniano.
- Reconocimiento de fórmulas matemáticas en formato LaTeX.
- Marcado inline de contenido dudoso: `<illegible>`, `<strike>...</strike>` y `<corr>...</corr>`, convertibles a formato RUKOPYS.
- Salida estructurada parseable mediante `parse_karb_output(raw_text, img_w, img_h)`, que escala las cajas a píxeles absolutos.
- Soporte bilingüe ucraniano-inglés.
- Capacidad conversacional heredada de Qwen3.5, aunque el modelo está especializado en la tarea documental.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos históricos ucranianos: el modelo procesa páginas completas y devuelve regiones con coordenadas y transcripción, lo que permite indexar documentos manuscritos en repositorios digitales sin segmentación manual previa.
- Extracción de datos de formularios administrativos: al clasificar regiones como `printed`, `handwritten` o `table`, se pueden aislar campos rellenados a mano y volcarlos a bases de datos estructuradas.
- Procesamiento por lotes con VRAM limitada: con 2,57 GiB de pesos y un mínimo de 4,36 GiB de VRAM, esta variante AWQ cabe en GPUs de consumo y permite ejecutar pipelines de digitalización masiva en hardware asequible.
- Reconocimiento de fórmulas en documentos científicos: la clase `formula` emite LaTeX directamente, útil para convertir apuntes o artículos escaneados a formatos editables.
- Análisis de maquetación para preservación digital: la detección de `image` y `graph` permite separar ilustraciones del texto y mantener la estructura original del documento en el archivo resultante.
- Transcripción asistida con control de calidad: los marcadores `<illegible>` y `<corr>` señalan pasajes dudosos o corregidos, lo que facilita la revisión humana en proyectos de transcripción colaborativa.
- Digitalización de correspondencia y manuscritos literarios: la pérdida de margen para grafemas confundibles mejora la distinción de caracteres cirílicos similares, un problema habitual en caligrafía histórica.

## Benchmarks y rendimiento

Evaluación sobre el split de test oficial de RUKOPYS v3 (382 imágenes, 8.616 regiones), decodificación greedy y resolución objetivo de 4.194.304 píxeles:

| Modelo | Resolución | Compuesto ↑ | CER página ↓ | CER región ↓ | F1 detección ↑ | Precisión clasificación ↑ |
|---|---|---|---|---|---|---|
| Karb-4B (BF16) | 4,19 MP | 94,44% | 6,62% | 4,75% | 94,94% | 98,71% |
| Karb-4B (4032 px) | 4032 px | 94,28% | 6,88% | 4,76% | 94,72% | 98,70% |
| Karb-4B (2560 px) | 2560 px | 94,31% | 6,77% | 4,91% | 94,87% | 98,66% |
| Karb-4B (2048 px) | 2048 px | 94,23% | 6,81% | 5,13% | 94,96% | 98,64% |
| Karb-4B (1568 px) | 1568 px | 93,35% | 7,86% | 6,29% | 94,89% | 98,71% |

Comparativa de cuantizaciones (RTX 5090, vLLM):

| Precisión | Tamaño de pesos | VRAM mínima | Latencia | Compuesto ↑ | CER página ↓ |
|---|---|---|---|---|---|
| BF16 (16-bit) | 7,51 GiB | 9,29 GiB | 1034 ms/página | 94,47% | 6,61% |
| FP8 (8-bit, W8A8) | 4,19 GiB | 6,01 GiB | 761 ms/página | 94,45% | 6,64% |
| AWQ (4-bit, W4A16) | 2,57 GiB | 4,36 GiB | 788 ms/página | 94,36% | 6,68% |

## Requisitos de hardware

- VRAM mínima estimada: 4,36 GiB para la variante AWQ con vLLM y resolución de 4,19 MP; el checkpoint BF16 requiere 9,29 GiB.
- GPUs recomendadas: RTX 5090 para el rendimiento de referencia (788 ms/página en AWQ); cualquier GPU con al menos 5-6 GiB de VRAM libre debería poder ejecutar la variante AWQ.
- Cabe en GPUs de consumo: sí, la variante AWQ está diseñada para ello; la BF16 también cabe en tarjetas de 12-16 GiB.
- Opciones de despliegue: vLLM (incluye `compressed-tensors` de forma nativa) y Transformers ≥ 5.8.1 con `compressed-tensors` instalado. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia: 788 ms por página en AWQ frente a 761 ms en FP8 y 1034 ms en BF16 sobre RTX 5090.
- Configuración crítica: `skip_special_tokens=False` para no eliminar los tokens `<loc_*>` y `<t_*>`; mantener el `SYSTEM_PROMPT` exacto sin cambios; presupuesto de píxeles de 4.194.304.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karb-4B-AWQ | 4,03B | no disponible | HTR y maquetación ucraniana, multimodal | Apache 2.0 | Hugging Face (BF16, FP8, AWQ) |
| Karb-4B (BF16) | 4,03B | no disponible | Misma tarea, precisión completa | Apache 2.0 | Hugging Face |
| Karb-4B-FP8 | 4,03B | no disponible | Misma tarea, 8 bits | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo multimodal generalista | no disponible en la información | Hugging Face |

No se dispone de comparación con otros modelos especializados en HTR ucraniano en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental en investigación activa: el autor advierte que puede cometer errores de transcripción o de maquetación y recomienda verificar las salidas en tareas críticas.
- Especialización estrecha: está entrenado para documentos ucranianos; su rendimiento en otros idiomas o sistemas de escritura no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en texto manuscrito ambiguo: la transcripción carácter a carácter puede producir caracteres plausibles pero incorrectos; los marcadores `<illegible>` ayudan a detectarlo pero no lo eliminan.
- Sin datos publicados sobre sesgos demográficos, culturales o de género.
- El contexto máximo no está especificado; el límite práctico lo marca el presupuesto de píxeles y la ventana del modelo base.
- Requiere configuración exacta (`SYSTEM_PROMPT` sin cambios, `skip_special_tokens=False`); desviarse de ella puede romper el parseo de la salida.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del checkpoint aconseja validación propia antes de producción.
- Sin paper ni repositorio GitHub publicados todavía (marcados como "coming soon" en la model card).
- El modelo base Qwen3.5-4B puede tener sus propios términos de uso que conviene revisar.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Deelle/Karb-4B-AWQ
- Modelo base BF16: https://huggingface.co/Deelle/Karb-4B
- Variante FP8: https://huggingface.co/Deelle/Karb-4B-FP8
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Cuaderno Colab: https://colab.research.google.com/drive/1pOsoGDG6PIRxgTfYPGI5GkqjJcbQKP9y
- Paper: no disponible (anunciado como "coming soon")
- GitHub: no disponible (anunciado como "coming soon")
