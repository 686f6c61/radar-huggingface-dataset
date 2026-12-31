# mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-Embodied-9in1 es un modelo multimodal (MLLM/VLM) de 9.197.093.888 parámetros construido sobre Qwen3.5 mediante técnicas de fusión de modelos (model merging), orientado a inteligencia encarnada ("embodied AI"): percepción del entorno, razonamiento espacial 3D, affordance y uso de agentes GUI. El modelo base lo publica inclusionAI; esta ficha corresponde a las cuantizaciones GGUF estáticas generadas por mradermacher a partir de dicho original.

La relevancia de esta variante reside en que permite ejecutar un modelo de casi 9B parámetros con capacidades multimodales y espaciales en hardware de consumo, gracias a ficheros GGUF que van desde 4,1 GB (Q2_K) hasta 18,5 GB (f16), con proyecciones multimodales `mmproj` separadas de 0,7 GB y 1,0 GB. La licencia Apache 2.0 y el soporte de inglés y chino (con etiqueta multilingüe) lo hacen apto para uso comercial e investigación sin restricciones copyleft.

Los metadatos del Hub no incluyen pipeline declarado ni detalles de la longitud de contexto, y las descargas y likes registrados figuran a cero, lo que indica una publicación reciente (31 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (fusion de modelos); detalles de capas no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica de los pesos originales en formato de transformers) |

## Arquitectura y entrenamiento

El modelo original es una fusión (merge) de checkpoint sobre la familia Qwen3.5, etiquetada como "Uni-Merge" y asociada al paper arXiv:2612.38977 y a la técnica CalibFlow. Los tags indican naturaleza multimodal (mllm, vlm, multimodal), percepción encarnada y razonamiento espacial 3D. Los metadatos del modelo original no detallan el número de capas, la configuración de atención ni si emplea atención lineal o MoE.

No se ha facilitado información sobre el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de etapas de ajuste (RLHF, DPO, SFT). La model card de esta variante GGUF se limita a documentar el proceso de cuantización y no describe el pipeline de entrenamiento. El repositorio ocupa 85,6 GB e incluye la colección completa de cuantificaciones más las proyecciones multimodales.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Capacidades multimodales (visión) con proyecciones `mmproj` dedicadas.
- Razonamiento espacial 3D y percepción del entorno ("3d-spatial", "spatial-reasoning").
- Reconocimiento de affordance (acciones posibles sobre objetos), orientado a robótica y agentes.
- Uso como agente GUI (control y comprensión de interfaces gráficas).
- Comprensión de contexto encarnado ("embodied-perception").
- Soporte multilingüe, centrado en inglés y chino.
- No se documenta explícitamente tool calling ni function calling.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Robótica de manipulación guiada por affordance: el modelo analiza imágenes del entorno y sugiere acciones posibles sobre objetos (agarrar, empujar, abrir), aprovechando sus etiquetas de affordance y percepción encarnada.
- Navegación y razonamiento espacial 3D en entornos simulados: descripción de relaciones espaciales entre objetos a partir de observaciones multimodales, útil en planificación de trayectorias o escenas de simulación.
- Agente de automatización de interfaces GUI: interpretación de capturas de pantalla para localizar controles y decidir el siguiente paso en un flujo de trabajo, gracias a sus etiquetas `gui-agent`.
- Percepción de entornos en dispositivos embebidos: con cuantizaciones Q4_K_M (5,9 GB) o Q3_K_M (4,9 GB) junto al `mmproj` Q8_0, el modelo cabe en GPU de consumo para prototipos de visión en el borde.
- Investigación en fusión de modelos: punto de partida para reproducir merges Uni-Merge/CalibFlow sobre Qwen3.5 y estudiar cómo se comportan las capacidades tras el merge, comparando versiones GGUF frente al original en transformers.
- Asistentes multimodales bilingües inglés/chino: diarización de instrucciones con imágenes para usuarios en ambos idiomas en aplicaciones de soporte o documentación visual.
- Evaluación de cuantización: el rango de ficheros (de Q2_K a f16) permite medir la degradación de calidad en tareas espaciales y de GUI para elegir el equilibrio tamaño/rendimiento en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto ni el proyector multimodal): Q2_K ~4,1 GB; Q3_K_S/M/L ~4,5-5,3 GB; Q4_K_S/M ~5,6-5,9 GB; Q5_K_S/M ~6,6-6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. Añadir 0,7-1,0 GB para el fichero `mmproj`.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_S/Q4_K_M + mmproj Q8_0 (aproximadamente 6,3-6,6 GB); configuraciones Q5/Q6 en 12 GB; Q8_0 y f16 en cuadros de 12-24 GB.
- GPU recomendadas: RTX 4060 Ti/RTX 4070 (Q4), RTX 4080/4090 (Q6-Q8), A100/H100 si se busca mayor throughput o lotes grandes.
- Opciones de despliegue: llama.cpp y Ollama para GGUF en local; vLLM y TGI si se usa el modelo original en transformers/safetensors; endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-Embodied-9in1 (esta ficha) | 9,20 B | no disponible | Si (mmproj) | Apache 2.0 | GGUF (esta ficha) y original en HF |
| Qwen3.5-9B base (referencia de familia) | no disponible en la busqueda | no disponible | no disponible | no disponible | no disponible |
| inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1 (original) | 9,20 B | no disponible | Si | Apache 2.0 | safetensors |
| mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-i1-GGUF | 9,20 B | no disponible | Si (mmproj) | Apache 2.0 | GGUF con cuantizacion ponderada/imatrix |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada; la comparación con el original y la variante imatrix es la más directa porque comparten exactamente los mismos pesos antes de cuantizar.

## Limitaciones y advertencias

- Al ser un modelo fusionado, el rendimiento puede degradarse respecto a los checkpoints originales en tareas no relacionadas con el dominio encarnado; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Los metadatos no declaran pipeline, longitud de contexto ni tamaño de vocabulario, por lo que las decisiones de despliegue (lotes, max tokens) deben validarse experimentalmente.
- Riesgo de alucinación típico de modelos generativos: en tareas de percepción espacial o affordance, las respuestas sobre objetos no visibles o relaciones 3D pueden ser incorrectas sin evidencia en la imagen.
- El soporte multilingüe se limita a inglés y chino; otros idiomas (incluido el español) no están declarados y pueden mostrar calidad reducida.
- La cuantización Q2_K/Q3_K_M se marca como "lower quality" en la propia tabla del autor; para tareas de percepción multimodal precisas conviene Q4_K_M o superior.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones sobre sesgos del modelo base Qwen3.5 y del dataset de fusión no están documentadas en esta ficha.
- Contar con un fichero `mmproj` no convierte automáticamente al modelo en capaz de visión completa en todos los runtimes: hay que cargarlo explícitamente en llama.cpp/Ollama.
- El modelo se publicó el 31 de diciembre de 2026 con cero descargas y likes; no hay evidencia pública de su comportamiento en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-Embodied-9in1
- Variante imatrix: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-Embodied-9in1-i1-GGUF
- Página de conveniencia del autor: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-9B-Embodied-9in1-GGUF
- Paper citado en tags: arXiv:2612.38977 (no se ha facilitado el enlace directo)
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
