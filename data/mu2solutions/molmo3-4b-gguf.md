# mu2solutions/Molmo3-4B-GGUF

## Resumen

Molmo3-4B-GGUF es una conversión al formato GGUF del modelo multimodal Molmo3-4B desarrollado por el Allen Institute for AI, publicada por el usuario mu2solutions para su uso con llama.cpp. El modelo original es un transformer multimodal de tipo image-text-to-text especializado en tareas de *grounding* visual: apuntado (pointing), segmentación, estimación de profundidad, cajas 3D, campo de visión de cámara y normales de superficie. Esta conversión traslada toda esa superficie de capacidades al ecosistema llama.cpp, algo poco habitual en modelos de grounding.

El modelo cuenta con 4.438.372.272 parámetros totales y se distribuye en varias cuantizaciones (f16, Q8_0, Q6_K y Q4_K_M) junto con un proyector multimodal en f16. La relevancia de esta ficha radica en que permite ejecutar un modelo de grounding visual de 4B en CPU, sin GPU, mediante llama.cpp, lo que abre la puerta a despliegues en entornos con recursos limitados. Eso sí, la conversión requiere aplicar un parche a llama.cpp (43 commits) hasta que el soporte se integre en el repositorio upstream.

La licencia es Apache-2.0, heredada del modelo original, lo que facilita el uso comercial. El repositorio ocupa 38,1 GB e incluye los pesos, el proyector, el parche y un fichero de sumas de verificación SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder visual y proyector; detalles internos no disponibles |
| Parametros totales | 4.438.372.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos del autor usan `-c 4096`) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q4_K_M (los tensores de grounding permanecen en f16 en todas las cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye parche `molmo3-port.patch` |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo image-text-to-text con un encoder visual y un proyector que se combinan con el modelo de lenguaje para producir respuestas con *grounding* sobre la imagen. El autor de la conversión no detalla la arquitectura interna (número de capas, dimensiones, tipo de atención) ni los datos de entrenamiento del modelo original; esa información correspondería a la model card de allenai/Molmo3-4B, no incluida aquí.

La innovación técnica destacable de esta conversión es la preservación de la superficie completa de grounding en llama.cpp: apuntado con etiquetas de puntos, máscaras de segmentación en formato PGM a resolución de la imagen de entrada, salidas 3D (distancia, cajas 3D, FOV de cámara, normales de superficie), puntos de entrada proporcionados por el usuario, multi-imagen, multi-turno y vídeo experimental. Los tensores de grounding se mantienen en f16 en todas las cuantizaciones mediante `--tensor-type grounding=f16`, lo que preserva la precisión de las coordenadas. No se dispone de información sobre RLHF, DPO ni composición del dataset de entrenamiento.

## Capacidades

- Generación de texto e imagen-texto conversacional.
- Grounding visual: apuntado a objetos mediante etiquetas de puntos con coordenadas.
- Segmentación de objetos: genera máscaras PGM a la resolución de la imagen de entrada.
- Capacidades 3D: estimación de distancia, cajas 3D, campo de visión de cámara y normales de superficie.
- Puntos de entrada proporcionados por el usuario (input points).
- Procesamiento multi-imagen y conversaciones multi-turno.
- Vídeo experimental: fotogramas suministrados como imágenes con marcas de tiempo y etiquetas de frame.
- Integración con llama.cpp mediante `llama-mtmd-cli`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede apuntar y segmentar objetos en imágenes, generando máscaras PGM y coordenadas que aceleran el etiquetado de datasets para entrenar otros modelos de detección o segmentación.
- Robótica e interacción con el entorno: la estimación de distancia, cajas 3D y normales de superficie permite a un agente identificar la posición y orientación de objetos en una escena captada por cámara.
- Análisis de imágenes aéreas o de satélite: el grounding sobre imágenes anchas permite localizar elementos concretos, aunque el autor advierte de sobre-apuntado en imágenes anchas con mucho texto.
- Asistentes de accesibilidad: descripción de escenas y localización de objetos para usuarios con discapacidad visual, usando prompts imperativos cortos.
- Control de calidad en inspección visual: segmentación de defectos o regiones de interés en imágenes industriales, con salida de máscara a resolución completa.
- Análisis de vídeo experimental: seguimiento de objetos a lo largo de fotogramas con marcas de tiempo, útil para prototipos de análisis temporal.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con `-ngl 0`, encaja en servidores sin acelerador o en estaciones de trabajo modestas para tareas de grounding por lotes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de paridad de la conversión frente al checkpoint original, no benchmarks estándar (MMLU, HumanEval, etc.).

| Prueba | Resultado |
|---|---|
| Barrido de 40 casos (f16, CPU) | 39/40 tokens y picks exactos |
| 3D (4 prompts) | 4/4 tokens y picks |
| Puntos de entrada | exacto |
| Multi-turno | ambos turnos exactos |
| Máscara de segmentación | byte-idéntica a la referencia (IoU 1.0, 31.488 px) |
| Vídeo (clip de 4 fotogramas) | point y count exactos; describe diverge en un empate |

Rendimiento por cuantización en apuntado (subconjunto de 10 casos):

| Nivel | Pointing (tokens / picks) | Veredicto |
|---|---|---|
| f16 | 9/10 / 9/10 | referencia |
| Q8_0 | 8/10 / 8/10 | recomendado |
| Q6_K | 8/10 / 8/10 | recomendado |
| Q4_K_M | 9/10 / 4/10 | solo texto; apuntado no fiable |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta todo en CPU con `-ngl 0`; no se proporcionan cifras de VRAM para GPU.
- Tamaños de fichero: texto f16 8,88 GB, Q8_0 4,75 GB, Q6_K 3,68 GB, Q4_K_M 2,77 GB, proyector mmproj f16 0,89 GB.
- GPU recomendadas: no disponible. La descarga de GPU del encoder visual no forma parte de esta release; el proyector debe ejecutarse en CPU con `--no-mmproj-offload`.
- ¿Cabe en GPU de consumo? Los pesos cuantizados (Q4_K_M 2,77 GB, Q6_K 3,68 GB) caben en GPUs de consumo por tamaño, pero la release no soporta offload del proyector visual, por lo que el flujo validado es CPU.
- Opciones de despliegue: llama.cpp con `llama-mtmd-cli` tras aplicar `molmo3-port.patch` sobre el commit `4fc4ec554`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B-GGUF (esta ficha) | 4,44 B | no disponible | Pointing, segmentación, 3D, vídeo | Apache-2.0 | GGUF + parche llama.cpp |
| Molmo3-4B (original) | 4,44 B | no disponible | Pointing, segmentación, 3D, vídeo | Apache-2.0 | Safetensors, transformers |
| Alternativas de grounding de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de grounding en la información proporcionada.

## Limitaciones y advertencias

- Requiere aplicar un parche a llama.cpp (43 commits) hasta que el soporte se integre upstream; no funciona con llama.cpp estándar.
- El offload del encoder visual a GPU no está incluido: hay que usar `--no-mmproj-offload` y ejecutar en CPU.
- Q4_K_M no es fiable para apuntado (4/10 picks); usar Q8_0 o Q6_K para grounding.
- Una imagen ancha con mucho texto produce sobre-apuntado (3 puntos donde la referencia da 1).
- Las respuestas multi-imagen pueden empezar con un token de arranque distinto (margen 0,016) y luego divergir.
- La descripción de vídeo puede cambiar un token (margen 0,046).
- Las cuantizaciones desplazan empates cercanos; los recuentos reflejan sensibilidad a empates, no niveles de capacidad.
- El build parcheado imprime líneas de depuración de grounding (`GRDBG`/`GRDUMP`) que son cosméticas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado en la información disponible.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 permite uso comercial; el parche sigue licencia MIT de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mu2solutions/Molmo3-4B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de referencia del parche: `4fc4ec554` en el repositorio de llama.cpp
