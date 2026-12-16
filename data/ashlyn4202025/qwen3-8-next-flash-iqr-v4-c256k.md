# Ashlyn4202025/qwen3.8-next-flash-iqr-v4-c256k

## Resumen

`Ashlyn4202025/qwen3.8-next-flash-iqr-v4-c256k` es un contenedor de pesos cuantizados en formato propietario `radiance` (`.rad`) derivado del modelo multimodal `Qwen/Qwen3.8-Flash-Next` de Qwen. No es un modelo entrenado desde cero ni un fine-tune de comportamiento: es una recalibración de la cuantización IQR-V4 (4/5 bits en pesos calibrados, int8 y E4M3 en el resto) realizada por el usuario Ashlyn4202025 a partir de un trabajo previo de StillDeadcode, orientada a ejecución en GPUs AMD (ROCm, RDNA4) con decodificación especulativa mediante cabeza MTP.

La aportación concreta de esta versión es la recalibración de las estadísticas de cuantización leyendo documentos completos a la ventana máxima del modelo, 262.144 tokens, sobre 4.789 documentos y 10,26 millones de tokens de texto, código, chat y trazas de agente. Según la model card, esto reduce la divergencia KL frente al checkpoint bf16 un 4,6 % en el split público de test y aproximadamente un 10 % en trazas de agente mantenidas fuera de la calibración que llenan la ventana de 262K.

El interés práctico es que documenta con métricas verificables (KL por profundidad de contexto, acuerdo top-1, hashes por plano) cómo se degrada una cuantización agresiva de 4 bits en contextos largos, algo poco habitual en fichas de modelos cuantizados. El repositorio ocupa 121,7 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), capas de atención y "delta net" (proyección de entrada), torre de visión y cabeza MTP para decodificación especulativa; detalles de capas no disponibles |
| Parametros totales | no disponible (el checkpoint bf16 de origen es Qwen3.8-Flash-Next; la model card no declara el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana máxima usada en calibración y evaluación) |
| Tipos de cuantizacion | IQR-V4: códigos de 4 y 5 bits en pesos calibrados, int8 y E4M3 redondeados a vecino más cercano, copias bf16 para torre de visión y expertos protegidos, tablas de escalas, codebooks y trellis |
| Idiomas soportados | no disponible (la model card no lista idiomas; el dataset de calibración incluye texto, código, chat y trazas de agente, presumiblemente en inglés) |
| Licencia | `qwen-community-1.0` (etiqueta `other` en Hugging Face) |
| Formato de pesos | `.rad` (contenedor radiance 2.2.0), 121.678.372.864 bytes (113,3 GiB); sha256 `2abb4b75f68e30711d2cb1e79adb637eccf78f491d66e73e51dc83c30df19387` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.8-Flash-Next` emplea una arquitectura híbrida: mezcla de expertos con expertos enrutados cuyas matrices `gate_up` y `down` son las que se cuantizan con calibración, atención con una proyección "query-gate" calibrada, capas de tipo delta net con proyección de entrada calibrada, torre de visión separada en bf16 y una cabeza MTP (multi-token prediction) que actúa como bloque especulador en el bloque 48. El contenedor `.rad` organiza los pesos en 227.111 planos de tamaño uniforme; de ellos, unos 56 GiB son idénticos al contenedor original (int8 y E4M3 redondeados, copias bf16, escalas, codebooks y trellis) y unos 57 GiB difieren, correspondientes a 49.180 planos de códigos de 4 y 5 bits de las capas 0 a 47.

No hay entrenamiento nuevo ni RLHF/DPO en esta publicación: es una recalibración de cuantización. La receta `qwen4exp-iqr-v4.recipe` es idéntica byte a byte a la del contenedor original de StillDeadcode, y el motor es radiance 2.2.0 (`stilldeadcode/radiance:2.2.0`). La única variable es el conjunto de estadísticas de calibración: el split de calibración del dataset `StillDeadcode/qwen3.8-27b-quant-challenge`, con 4.789 documentos y 10.259.331 tokens leídos completos, sin cortes, con documentos de hasta 253K tokens. La innovación técnica destacable es metodológica: calibrar con documentos íntegros a ventana completa en lugar de fragmentos, y medir el efecto con KL teacher-forced por bandas de profundidad y con trazas de agente held-out.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con ventana de 262.144 tokens.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de visión en bf16.
- Escritura de llamadas a herramientas (tool calling) bien formadas incluso a 255K tokens de contexto, según la evaluación del autor.
- Ejecución de trazas de agente de varios pasos: la evaluación usa trayectorias OpenHands de resolución de incidencias sobre repositorios.
- Decodificación especulativa mediante cabeza MTP integrada en el propio contenedor.
- Generación de código y manejo de documentos largos de texto y código.
- Modo de razonamiento con etiquetas think en las posiciones escritas por el modelo (la model card mide específicamente "thinking, tool calls y respuestas").
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de resolución de incidencias sobre repositorios: el modelo está evaluado sobre trazas OpenHands de SWE-rebench, con ventanas de hasta 262K tokens, lo que permite mantener en contexto el historial completo de ediciones, salidas de herramientas y estado del repositorio sin truncar.
- Asistentes de código con contexto de proyecto completo: la ventana de 262K y la calibración sobre documentos íntegros de código permiten cargar varios ficheros y el historial de conversación, con KL de 0,0162 en documentos de texto plano y código del split público.
- Automatización de chat de atención al cliente de largo recorrido: la evaluación incluye conversaciones WildChat y mide posiciones escritas por el modelo en documentos de chat; útil cuando el historial supera decenas de miles de tokens.
- Análisis de documentos extensos con imagen: al ser `image-text-to-text`, admite entrada de imágenes junto a texto largo, adecuado para revisión de informes, capturas o diagramas acompañados de documentación extensa.
- Pipelines de agente con tool calling en producción: el autor verifica que ambos contenedores generan llamadas a herramientas bien formadas a 255K tokens, requisito para orquestadores que dependen de JSON válido en llamadas a funciones.
- Inferencia en hardware AMD: el contenedor está etiquetado para ROCm y RDNA4 y el motor radiance 2.2.0 se ha medido en cuatro tarjetas con interconexión entre tarjetas y caché KV en bf16, escenario típico de despliegue en clústeres AMD.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia reproducible (hashes por plano, receta y dataset públicos) para medir el impacto de la calibración en la fidelidad frente a bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas de fidelidad frente al checkpoint bf16, no de calidad de tarea.

Split público de test: 596 documentos, 1.694.025 posiciones.

| Metrica | Original | Este fichero | Cambio |
|---|---|---|---|
| KL media, todas las posiciones | 0,1739 | 0,1660 | -4,6 % (IC 95 % por documento: -7,4 % a -3,1 %) |
| Acuerdo top-1, todas las posiciones | 89,07 % | 89,32 % | no aplica |
| KL media, posiciones escritas por el modelo (446.293) | 0,0227 | 0,0220 | -3,0 % |
| Acuerdo top-1, posiciones escritas por el modelo | 95,65 % | 95,74 % | no aplica |
| KL media, documentos de texto y código (721.357 posiciones) | 0,0168 | 0,0162 | -3,7 % |

Posiciones escritas por el modelo según profundidad en el contexto:

| Posicion en tokens | Documentos | Posiciones | Original | Este fichero | Cambio |
|---|---|---|---|---|---|
| 0 a 4.096 | 125 | 70.020 | 0,0129 | 0,0170 | +31,5 % (IC -11 % a +91 %) |
| 4.096 a 16.384 | 21 | 54.429 | 0,0073 | 0,0063 | -13 % (IC -20 % a -7 %) |
| 16.384 a 56.000 | 8 | 52.031 | 0,0152 | 0,0138 | -9 % (IC -12 % a -7 %) |
| 56.000 a 131.072 | 4 | 101.215 | 0,0290 | 0,0271 | -6,4 % |
| Mas alla de 131.072 | 2 | 168.598 | 0,0301 | 0,0285 | -5,3 % |

Conjuntos de trazas largas usados en la evaluación (todos a 124K-262K tokens):

| Conjunto | Documentos | Tokens cada uno | En calibracion de este fichero |
|---|---|---|---|
| Sesiones cosidas (OpenHands held-out) | 10 | 258K a 262K | no |
| Sesiones individuales (OpenHands held-out) | 4 | 124K a 127K | no |
| Trazas del dataset, split de calibracion | 8 | 245K a 253K | si |
| Trazas del dataset, split publico | 2 | 245K | no |

El autor informa de que la mejora frente al contenedor original es de aproximadamente el 10 % en las trazas de agente held-out que llenan la ventana de 262K, y de que la ganancia es similar en todas las profundidades. No hay cifras de throughput ni de latencia en la información disponible.

## Requisitos de hardware

- Tamaño del fichero de pesos: 113,3 GiB (121.678.372.864 bytes). Con caché KV en bf16 a 262.144 tokens, el requisito de memoria es muy superior al de los pesos.
- La evaluación se realizó en cuatro tarjetas con interconexión entre tarjetas ("exact cross-card wire"), lo que implica un mínimo de cuatro aceleradores para reproducir las mediciones del autor.
- Hardware objetivo declarado en las etiquetas: AMD con ROCm y arquitectura RDNA4. No se indica compatibilidad con CUDA en la información disponible.
- No cabe en una GPU de consumo individual: 113,3 GiB de pesos exceden la VRAM de cualquier tarjeta consumer actual (RTX 4090: 24 GB; Radeon RX 7900 XTX: 24 GB).
- Motor de ejecución: radiance 2.2.0, imagen `stilldeadcode/radiance:2.2.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.rad` es propietario y no es GGUF ni safetensors.
- Latencia y throughput: no disponibles (la model card remite a la ficha del contenedor original para las cifras de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (qwen3.8-next-flash-iqr-v4-c256k) | no disponible | 262.144 | IQR-V4 4/5 bits + int8/E4M3 en `.rad` | qwen-community-1.0 | Hugging Face, 0 descargas |
| StillDeadcode/qwen3.8-next-flash-iqr-v4 | no disponible | 262.144 | IQR-V4, misma receta, calibración en fragmentos | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (bf16) | no disponible | 262.144 | bf16 sin cuantizar | qwen-community-1.0 | Hugging Face |

La diferencia medible entre este fichero y el contenedor original es de -4,6 % de KL en el split público y cerca de -10 % en trazas de agente held-out a ventana completa, con el mismo tamaño y la misma receta. Frente al checkpoint bf16, la KL media en posiciones escritas por el modelo es de 0,0220 y el acuerdo top-1 del 95,74 %. No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, otras cuantizaciones de 4 bits del mismo modelo base).

## Limitaciones y advertencias

- La licencia `qwen-community-1.0` no es una licencia open source estándar: hay que revisar `LICENSE` antes de cualquier uso comercial.
- El formato `.rad` es propietario de radiance y solo se ejecuta con ese motor; no hay conversión documentada a GGUF, safetensors ni compatibilidad con vLLM, llama.cpp u Ollama.
- La evaluación de calidad es de fidelidad (KL frente a bf16), no de rendimiento en tareas; no hay MMLU, HumanEval ni GSM8K que permitan comparar con otros modelos.
- En la primera banda de contexto (0 a 4.096 tokens) este fichero empeora un 31,5 % frente al original, con un intervalo de confianza muy amplio (-11 % a +91 %); el autor atribuye la mayor parte de esa diferencia a una única conversación WildChat. La mejora no es uniforme en contextos cortos.
- La ganancia no crece con la profundidad: es del 5-6 % más allá de 56K tokens y del 9-13 % entre 4K y 56K.
- El conjunto de trazas held-out está construido cosiendo 3 o 4 sesiones reales por repositorio, porque ninguna sesión real de la colección OpenHands (67.074 ejecuciones) supera los 127K tokens; las métricas a ventana completa son, por tanto, sobre documentos sintéticos.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 25 de noviembre de 2026: no hay evidencia de uso en producción ni validación independiente.
- No se declaran idiomas soportados; el dataset de calibración parece centrado en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La evaluación se hizo en cuatro tarjetas AMD con caché KV en bf16; el comportamiento con otras configuraciones de hardware o con caché KV cuantizada no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ashlyn4202025/qwen3.8-next-flash-iqr-v4-c256k
- Contenedor original: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Dataset de calibración: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
- Dataset de trazas OpenHands: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Modelo base: Qwen/Qwen3.8-Flash-Next (no se proporciona URL en la información disponible)
- Motor radiance: imagen `stilldeadcode/radiance:2.2.0` (no se proporciona URL en la información disponible)
