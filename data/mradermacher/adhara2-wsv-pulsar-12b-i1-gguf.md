# mradermacher/Adhara2-WSV-Pulsar-12B-i1-GGUF

## Resumen

Adhara2-WSV-Pulsar-12B es un modelo de 11.907.350.576 parámetros (aproximadamente 12B) desarrollado por hoilai-ltd, orientado a robótica y modelado del mundo (world model) con capacidades de visión y salida estructurada. La versión aquí descrita es una cuantización GGUF publicada por mradermacher bajo el identificador `Adhara2-WSV-Pulsar-12B-i1-GGUF`, que emplea cuantizaciones ponderadas con imatrix para preservar la calidad en tamaños reducidos. El modelo base se etiqueta internamente como `gemma4_unified`, lo que sugiere una arquitectura derivada de la familia Gemma 4 con adaptaciones para procesamiento multimodal video-texto y grafos de escena.

El modelo resuelve tareas de comprensión visual estructurada y razonamiento discriminativo en entornos robóticos: genera representaciones de escena, relaciones entre objetos y salidas con formato controlado, lo que lo hace adecuado para pipelines de percepción y planificación. Su relevancia actual radica en la creciente demanda de modelos ligeros (12B) que quepan en hardware de consumo o en GPUs de borde para robótica, manteniendo capacidades multimodales y de salida estructurada.

La ficha se centra en la versión cuantizada GGUF, que incluye 24 variantes de cuantización desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB), con archivos mmproj (proyector multimodal) disponibles en el repositorio estático del mismo autor. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `gemma4_unified`), con proyector visión-lenguaje (mmproj) |
| Parámetros totales | 11.907.350.576 (≈12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1, ponderadas con imatrix) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `gemma4_unified` y las capacidades declaradas (world-model, vision, scene-graph, video-text-to-text, structured-output, discriminative). Se trata, por tanto, de un transformer multimodal con proyector visual (mmproj) que procesa entradas de vídeo y texto para producir salidas estructuradas y representaciones de escena. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación es el uso de cuantizaciones i1 ponderadas con imatrix, generadas por mradermacher, que permiten reducir el modelo hasta 3,1 GB (IQ1_S) manteniendo una calidad razonable para tamaños superiores (Q4_K_M a 7,5 GB, Q6_K a 9,9 GB). El repositorio incluye el archivo imatrix (0,1 GB) para que otros puedan generar sus propias cuantizaciones. No se dispone de información sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Comprensión visual: procesamiento de imágenes y vídeo con proyector multimodal (mmproj), orientado a descripción de escenas y relaciones entre objetos.
- Video-text-to-text: generación de texto a partir de secuencias de vídeo, útil para narración automática y análisis temporal.
- Scene-graph: generación de grafos de escena con entidades y relaciones, adecuado para percepción robótica.
- Salida estructurada (structured-output): capacidad de producir respuestas con formato controlado, facilitando su integración en pipelines.
- Razonamiento discriminativo: clasificación y selección entre opciones, más que generación libre.
- Modelado del mundo (world-model): representación interna del entorno para planificación y predicción.
- Multilingüe: inglés y chino.
- No se dispone de información sobre tool calling, function calling, agentes multi-paso, modo thinking ni capacidades de audio.

## Casos de uso

- Percepción robótica en entornos industriales: el modelo puede procesar flujos de vídeo y generar grafos de escena con objetos y relaciones, sirviendo como módulo de percepción para brazos robóticos o AGVs que necesitan comprender su entorno antes de planificar movimientos.
- Navegación asistida en almacenes: a partir de vídeo de cámara, el modelo describe obstáculos y rutas, y su salida estructurada permite alimentar un planificador de trayectorias con datos legibles por máquina.
- Anotación automática de vídeo para datasets de robótica: genera descripciones video-texto y grafos de escena que pueden usarse para etiquetar grandes volúmenes de grabaciones y entrenar otros modelos.
- Control de calidad visual en líneas de producción: con salida discriminativa y estructurada, clasifica defectos y describe su localización en la escena, integrándose en sistemas de inspección.
- Asistencia a operarios mediante descripción de escena: un operario con cámara montada recibe descripciones textuales del entorno en inglés o chino, útil en entornos con ruido o manos ocupadas.
- Investigación en world models: su tamaño de 12B y su disponibilidad en GGUF permiten experimentar con modelado del mundo en una sola GPU de consumo, comparando cuantizaciones para estudiar el impacto en la calidad de representación.
- Despliegue en robots de borde: las cuantizaciones IQ3/IQ4 (5,4-7,5 GB) caben en GPUs integradas o de consumo, permitiendo inferencia local sin conexión a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ1_S ≈ 3,1 GB; IQ2_M ≈ 4,5 GB; IQ3_S ≈ 5,6 GB; IQ4_XS ≈ 6,7 GB; Q4_K_M ≈ 7,5 GB; Q5_K_M ≈ 8,6 GB; Q6_K ≈ 9,9 GB.
- Para el proyector multimodal (mmproj) hay que añadir los archivos correspondientes del repositorio estático, cuyo tamaño no se detalla.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090 para cuantizaciones Q4-Q6; A100/H100 para el modelo completo en safetensors (≈24 GB en FP16).
- Cabe en GPU de consumo: sí, desde IQ1_S en 4 GB hasta Q6_K en 12 GB; las cuantizaciones Q4_K_M (7,5 GB) son las más equilibradas para 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (world models multimodales de 12B con salida estructurada) en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse presumiblemente con datos de vídeo e imagen, puede heredar sesgos visuales y culturales de dichas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de descripción de escena puede inventar objetos o relaciones no visibles, especialmente en cuantizaciones de baja precisión (IQ1, IQ2).
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no hay datos sobre longitud de contexto, lo que impide garantizar ventanas largas para vídeo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base hoilai-ltd/Adhara2-WSV-Pulsar-12B y de los datos de entrenamiento.
- Caveat de producción: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (el propio autor las etiqueta como "for the desperate"); para producción se recomienda Q4_K_M o superior. Además, el repositorio tiene 0 likes y 13.365 descargas, lo que sugiere poca validación comunitaria.
- El modelo está etiquetado como `robotics` y `discriminative`, por lo que su uso como chatbot general no está validado.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/Adhara2-WSV-Pulsar-12B-i1-GGUF
- Repositorio estático (incluye mmproj): https://huggingface.co/mradermacher/Adhara2-WSV-Pulsar-12B-GGUF
- Modelo base: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- Página de descargas del autor: https://hf.tst.eu/model#Adhara2-WSV-Pulsar-12B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
