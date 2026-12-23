# mradermacher/SceneLM-2B-GGUF

## Resumen

SceneLM-2B es un modelo multimodal de 2.031.739.904 parámetros (aproximadamente 2B) orientado a detección de objetos y comprensión de escenas, con aplicaciones en robótica. Está desarrollado por el usuario `scenelm` y esta ficha corresponde a la versión cuantizada en GGUF publicada por `mradermacher`, un conocido cuantizador de la comunidad de Hugging Face.

El modelo se construye sobre la arquitectura de Qwen3-VL (según las etiquetas de la model card: `qwen3-vl`, `scene-lm`, `object-detection`, `robotics`), lo que implica un backbone transformer multimodal con capacidad de procesar imagen y texto. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Esta versión GGUF es relevante porque facilita el despliegue en entornos con recursos limitados mediante llama.cpp, Ollama y herramientas compatibles con GGUF, incluyendo los ficheros `mmproj` necesarios para el procesamiento multimodal. El repositorio ocupa 19,9 GB e incluye cuantizaciones desde Q2_K (1,0 GB) hasta f16 (4,2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (según etiquetas de la model card) |
| Parametros totales | 2.031.739.904 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible indica que SceneLM-2B se basa en Qwen3-VL, un modelo de visión-lenguaje de la familia Qwen3, según las etiquetas de la model card (`qwen3-vl`, `scene-lm`, `object-detection`, `robotics`). Se trata, por tanto, de un transformer multimodal con capacidad de procesar entradas de imagen y texto y generar salidas orientadas a detección de objetos y comprensión de escenas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de la herencia arquitectónica de Qwen3-VL. La model card de esta versión GGUF es únicamente una ficha de cuantización de `mradermacher` y no aporta detalles de entrenamiento del modelo original.

## Capacidades

- Detección de objetos en imágenes (pipeline declarado: `object-detection`).
- Comprensión de escenas visuales, orientada a robótica.
- Procesamiento multimodal imagen-texto (requiere los ficheros `mmproj` para el componente visual).
- Generación de texto conversacional (etiqueta `conversational`).
- Capacidad de seguir instrucciones en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento en la información disponible.
- Soporte multilingüe limitado al inglés (`en`).

## Casos de uso

- Detección de objetos en robótica móvil: el modelo puede identificar obstáculos y objetos del entorno a partir de la cámara del robot, aprovechando su naturaleza multimodal y su tamaño de 2B para ejecutarse en hardware embebido o de borde.
- Inspección visual en líneas de producción: integrado en un pipeline con llama.cpp, el modelo puede analizar imágenes de productos y señalar defectos o elementos faltantes en tiempo casi real.
- Asistencia a robots manipuladores: combinado con un planificador, el modelo interpreta la escena (posición de objetos, obstáculos) para guiar la pinza en tareas de pick-and-place.
- Análisis de imágenes en aplicaciones de vigilancia o monitorización: con la cuantización Q4_K_M (1,4 GB) puede desplegarse en GPUs de consumo para clasificar y localizar objetos en flujos de vídeo.
- Prototipado rápido de pipelines de visión: al estar en formato GGUF, permite a desarrolladores probar el modelo en local con Ollama o llama.cpp antes de pasar a producción.
- Educación e investigación en visión por computador: su licencia Apache 2.0 y tamaño reducido lo hacen adecuado para experimentos académicos con recursos limitados.
- Integración en asistentes conversacionales con entrada visual: la etiqueta `conversational` y el soporte multimodal permiten construir chatbots que respondan preguntas sobre imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (Q2_K) y 4,2 GB (f16) solo para los pesos; añadir aproximadamente 0,5-0,9 GB para el fichero `mmproj` y el espacio de contexto (KV cache) según la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para cuantizaciones Q4_K_M o superiores. Para f16 se recomienda una GPU con 8 GB o más.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para el modelo base en transformers, vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneLM-2B (esta ficha) | ~2B | no disponible | Sí (Qwen3-VL) | Apache 2.0 | GGUF en HF |
| Qwen2.5-VL-3B | ~3B | no disponible en la información | Sí | Apache 2.0 (según familia Qwen) | HF |
| SmolVLM-2B | ~2B | no disponible en la información | Sí | Apache 2.0 | HF |

Nota: los datos de los modelos comparables no provienen de la información proporcionada en esta búsqueda y deben verificarse en sus respectivas model cards. No se dispone de benchmarks comparativos publicados para SceneLM-2B.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta soporte multilingüe.
- No se han publicado benchmarks, por lo que el rendimiento real en detección de objetos y comprensión de escenas no está cuantificado.
- Riesgo de alucinación inherente a los modelos de visión-lenguaje; en tareas de detección puede producir bounding boxes o etiquetas incorrectas.
- La model card de esta versión GGUF no documenta sesgos conocidos ni limitaciones específicas del modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y condiciones del modelo base `scenelm/SceneLM-2B` y de Qwen3-VL subyacente.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 19,9 GB, lo que puede ser un inconveniente para descargas en entornos con ancho de banda limitado; se recomienda descargar solo la cuantización necesaria.
- No se indican pesos con imatrix/weighted quants para esta versión, lo que puede afectar la calidad relativa de las cuantizaciones IQ.

## Enlaces

- Hugging Face (esta versión GGUF): https://huggingface.co/mradermacher/SceneLM-2B-GGUF
- Modelo base: https://huggingface.co/scenelm/SceneLM-2B
- Página de descargas del cuantizador: https://hf.tst.eu/model#SceneLM-2B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
