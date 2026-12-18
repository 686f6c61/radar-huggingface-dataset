# allenai/Molmo3-4B

## Resumen

Molmo3-4B es un modelo de visión-lenguaje (VLM) completamente abierto desarrollado por el Allen Institute for AI (Ai2), centrado en comprensión espacial y 3D, y en tareas de grounding. Se construye sobre el modelo de lenguaje Qwen3-4B-Instruct-2507 y el codificador visual SigLIP 2 SO400M (patch 14, 384 px), combinando percepción geométrica, grounding 2D y 3D, razonamiento espacial y razonamiento encarnado (embodied) en un único modelo.

A diferencia de otros VLM que emiten coordenadas como texto, Molmo3 utiliza cabezas dedicadas de pointing y segmentación que devuelven identificadores de localización, lo que permite obtener puntos en píxeles, máscaras de segmentación y cajas 3D de forma estructurada. El modelo mantiene además las capacidades generales de Molmo2 para imágenes, vídeo y múltiples imágenes.

Con 4.876 millones de parámetros, licencia Apache 2.0 y soporte nativo en Transformers (versión 5.26 o superior) y vLLM, Molmo3-4B es relevante porque ofrece percepción espacial de nivel geométrico en un tamaño desplegable en GPUs de consumo, algo poco común en la familia de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: LLM Qwen3-4B-Instruct-2507 + codificador visual SigLIP 2 SO400M (patch 14, 384 px) + cabezas de pointing y segmentación |
| Parametros totales | 4.876.182.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; inferencia de referencia en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 19,5 GB) |

## Arquitectura y entrenamiento

Molmo3-4B es un modelo image-text-to-text que acopla un LLM Qwen3-4B-Instruct-2507 con un codificador visual SigLIP 2 SO400M (patch 14, 384 px). La innovación técnica principal es el uso de cabezas separadas para pointing y segmentación en lugar de generar coordenadas como texto: la generación devuelve, junto a los tokens, la salida de esas cabezas en un campo `grounding`, que el procesador post-procesa para obtener puntos en píxeles, máscaras y cajas 3D. Esto permite un grounding más preciso y estructurado.

Según la model card, Molmo3 se entrena con conjuntos de datos públicos de terceros y con nuevos datasets que Ai2 ha anunciado que publicará. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está soportado nativamente en Transformers 5.26 o superior, y para versiones anteriores existe una revisión previa del repositorio con `trust_remote_code=True`.

## Capacidades

- Estimación de propiedades 3D de bajo nivel: campo de visión de cámara, profundidad métrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, máscaras de segmentación, puntos con profundidad o normal de superficie y cajas delimitadoras 3D, a partir de expresiones referenciales en lenguaje libre.
- Razonamiento espacial y sobre acciones: affordance pointing, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y encarnado.
- Comprensión de imágenes, vídeo y múltiples imágenes: QA, captioning, conteo, video pointing y tracking.
- Conversación multimodal multi-turno (pipeline image-text-to-text).
- Generación de texto y razonamiento heredados del LLM base Qwen3-4B-Instruct-2507.
- Soporte de vídeo mediante `torchcodec` y metadatos de vídeo en el procesador.
- No se menciona soporte de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Robótica y agentes encarnados: el modelo puede señalar affordances y generar instrucciones paso a paso ancladas en puntos y direcciones de movimiento, lo que permite a un agente manipular objetos o navegar entornos a partir de instrucciones en lenguaje natural.
- Análisis de escenas 3D a partir de imágenes: estimación de profundidad métrica, normales de superficie y campo de visión de cámara permiten reconstruir geometría aproximada de una escena para aplicaciones de realidad aumentada o inspección.
- Grounding de objetos por descripción libre: dada una frase referencial, el modelo devuelve puntos en píxeles, máscaras de segmentación y cajas 3D, útil en anotación automática de datasets y en pipelines de visión por computador.
- Seguimiento y pointing en vídeo: con soporte de vídeo y metadatos, puede localizar y seguir objetos a lo largo de secuencias, aplicable a vigilancia, análisis deportivo o conducción asistida.
- Asistentes multimodales con razonamiento espacial: integrado en un chatbot, responde preguntas sobre relaciones espaciales, conteo y disposición de objetos en una o varias imágenes.
- QA sobre múltiples imágenes: comparación de vistas o documentos visuales, por ejemplo para verificar correspondencias entre imágenes de un mismo producto o escena desde ángulos distintos.
- Anotación y curación de datos: las cabezas de grounding estructuradas facilitan generar etiquetas de puntos, máscaras y cajas 3D de forma automática para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.876 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 9,75 GB, por lo que se necesita algo más de 10 GB de VRAM contando activaciones y el procesador visual; el repo completo ocupa 19,5 GB.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de consumo de gama alta con 16 GB o más (por ejemplo, RTX 4090) en bfloat16, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 16 GB o más en bfloat16; no se confirma en la información disponible.
- Opciones de despliegue: Transformers 5.26 o superior (nativo), vLLM mediante el repositorio `allenai/molmo3-vllm`, y revisión previa con `trust_remote_code=True` para versiones antiguas. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B | 4,876 B | No disponible | VLM espacial y 3D, grounding | Apache 2.0 | Hugging Face, vLLM, Transformers |
| Molmo3-8B | No disponible | No disponible | VLM espacial y 3D, grounding | Apache 2.0 | Hugging Face |
| Molmo2 | No disponible | No disponible | VLM general (imagen, vídeo, multi-imagen) | No disponible | Hugging Face (colección allenai/molmo2) |

La información disponible no incluye datos de benchmarks ni especificaciones completas de los modelos comparables, por lo que la comparación se limita a tamaño, enfoque y licencia.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide evaluar su idoneidad para conversaciones o documentos muy largos.
- Riesgo de alucinación: no se documenta en la información disponible; como todo VLM, puede generar descripciones o localizaciones incorrectas, especialmente en escenas ambiguas.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los modelos base (Qwen3-4B-Instruct-2507 y SigLIP 2) y de los datasets de entrenamiento anunciados.
- Dependencias técnicas: requiere Transformers 5.26 o superior para el soporte nativo; para vídeo es necesario instalar `torchcodec`.
- Grounding estructurado: las coordenadas no se generan como texto, sino mediante cabezas dedicadas; los consumidores deben usar `post_process_grounding` y `parse_response` para interpretar la salida correctamente.
- No se menciona soporte de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes basados en funciones.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/Molmo3-4B
- Variante 8B: https://huggingface.co/allenai/Molmo3-8B
- Colección Molmo3: https://huggingface.co/collections/allenai/molmo3
- Colección Molmo2: https://huggingface.co/collections/allenai/molmo2
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Código: https://github.com/allenai/molmo3
- vLLM: https://github.com/allenai/molmo3-vllm
- Demo: https://playground.allenai.org/?model=molmo3-8b
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
