# alea-institute/alea-dory-1b-phase0-one-loop-replay

## Resumen

Alea Dory 1.16B es una vista previa de investigación de un modelo de lenguaje recurrente publicado por alea-institute en el Hub de Hugging Face. Con 1.158.184.960 parámetros almacenados y un tamaño de repositorio de 4,6 GB, el modelo se distribuye en formato safetensors para la librería `transformers` y la tarea de generación de texto de tipo conversacional.

La característica diferencial es su arquitectura Dory, recurrente, en la que cada pasada hacia delante atraviesa una sola vez los bloques intermedios compartidos, a diferencia de la ejecución de dos bucles del run original. Según la model card, se inicializó desde el paso 21.000 del run Dory de dos bucles y se reentrenó sobre el currículo de apertura de 9.000 millones de posiciones de ese mismo run, con una mezcla de material fundacional, texto natural y ejemplos de tarea.

El checkpoint corresponde al paso 000000, es decir, a 0 posiciones de entrada, y se entrenó con el tokenizador SW64K. Su interés actual es acotado: es un artefacto de investigación con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, por lo que sirve para estudiar la variante recurrente de un solo bucle, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (Dory), con un paso por los bloques intermedios compartidos en cada forward pass |
| Parámetros totales | 1.158.184.960 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Dory, de tipo recurrente: en lugar de apilar capas únicas con pesos independientes, comparte los bloques intermedios y los recorre repetidamente. En esta variante de un solo bucle, cada pasada hacia delante atraviesa esos bloques compartidos una única vez, lo que reduce el coste computacional por token frente al esquema de dos bucles del que deriva. Se tokeniza con el vocabulario SW64K.

El entrenamiento es un reentrenamiento parcial: el checkpoint parte del paso 21.000 del run Dory original de dos bucles y se somete de nuevo al currículo de apertura de ese run, compuesto por 9.000 millones de posiciones (9B positions). La mezcla de datos incluye material fundacional, texto natural y ejemplos de tarea, con enmascaramiento de respuestas (response masking) en los casos especificados. El manifiesto de datos y los ajustes de entrenamiento se publican en el archivo `training_progress.json` del repositorio. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineamiento.

## Capacidades

- Generación de texto autorregresiva en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Aprendizaje y ejecución en tareas de formato instruccional: la mezcla de entrenamiento incluye ejemplos de tarea con enmascaramiento de respuestas.
- Compatibilidad con endpoints estándar del Hub (etiqueta `endpoints_compatible`).
- Ejecución con `trust_remote_code=False`, conforme a la model card.
- No se documentan capacidades de visión, audio, tool calling, agentes, matemáticas avanzadas ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre arquitecturas recurrentes: la variante de un solo bucle permite medir el efecto de reducir pasadas por los bloques compartidos frente al run original de dos bucles, comparando ambos checkpoints con el mismo currículo de 9B posiciones.
- Reproducción de experimentos de currículo de apertura: con `training_progress.json` disponible, es posible replicar la mezcla de datos, el enmascaramiento de respuestas y los ajustes de entrenamiento sobre un modelo de ~1,16B parámetros.
- Estudio de tokenizadores de vocabulario SW64K: el modelo sirve de banco de pruebas para analizar el impacto de este vocabulario en la eficiencia y la calidad de la generación en modelos pequeños.
- Experimentos de ajuste fino de bajo coste en una sola GPU consumer: con ~1,16B parámetros en safetensors, cabe en tarjetas de 16-24 GB con técnicas de memoria eficiente (LoRA, QLoRA, carga en 8 bits), lo que facilita prototipar variantes locales.
- Evaluación comparativa de checkpoints intermedios: al tratarse del paso 000000 (0 posiciones de entrada), sirve como línea base para medir la evolución del entrenamiento en pasos posteriores del mismo run.
- Docencia y demostraciones de modelos recurrentes compartidos: la carga con `transformers` sin código remoto (`trust_remote_code=False`) simplifica su uso en entornos de aula o laboratorio con controles de seguridad en la ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en mitad de precisión (FP16/BF16): en torno a 2,3 GB solo de pesos, más la caché KV de los bloques recurrentes; el consumo real depende de la longitud de contexto, que no está documentada.
- VRAM en cuantización de 8 bits: aproximadamente 1,2-1,5 GB de pesos; en 4 bits, en torno a 0,7-0,9 GB de pesos, aunque no se publican checkpoints cuantizados.
- Cabe en GPU consumer: cualquier tarjeta con 8 GB o más (RTX 3060 8 GB, RTX 4060 Ti, RTX 3080, RTX 4070, RTX 4090) debería poder cargarlo en FP16 con contexto moderado.
- GPU de centro de datos: A100, H100 y L40S sobran para este tamaño; resultan útiles para entrenamiento o para lotes grandes.
- Opciones de despliegue: la vía documentada es `transformers` (la model card indica soporte estándar de Dory y `trust_remote_code=False`). No se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede indicar conversión directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alea Dory 1.16B (phase0 one-loop replay) | 1.158.184.960 | No disponible | Recurrente Dory, un bucle | No disponible | Hub de Hugging Face, 0 descargas |
| Run original Dory de dos bucles (paso 21.000) | No disponible | No disponible | Recurrente Dory, dos bucles | No disponible | Referenciado en la model card; checkpoint no localizado en la información disponible |
| Alternativas de ~1B tipo transformer no recurrente | No disponible en la información proporcionada | No disponible | Transformer estándar | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre el modelo y alternativas; la comparación se limita a la arquitectura y a la disponibilidad.

## Limitaciones y advertencias

- Es una vista previa de investigación en el paso 000000, es decir, con 0 posiciones de entrada procesadas: no hay evidencia publicada de calidad de generación.
- No se declara licencia, por lo que no puede asumirse permiso de uso comercial; cualquier uso en producción requiere contactar con el autor.
- No se especifican idiomas soportados; no puede garantizarse el comportamiento en castellano ni en otros idiomas.
- No se documenta la longitud de contexto, lo que impide planificar escenarios de contexto largo.
- Riesgo de alucinación y sesgos desconocidos: no hay evaluación ni filtros de seguridad documentados.
- Con 0 descargas y 0 likes, el modelo no ha sido validado por la comunidad; el soporte de la arquitectura Dory en versiones concretas de `transformers` puede requerir comprobar la versión mínima.
- El checkpoint depende de un run previo (paso 21.000 del Dory de dos bucles) cuyos pesos y configuración no se detallan en la información disponible, lo que complica la reproducción completa.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-dory-1b-phase0-one-loop-replay
- Archivo de manifiesto de datos y ajustes de entrenamiento: `training_progress.json` dentro del repositorio del modelo
- No se han localizado otros enlaces relevantes (papers, blogs, repositorios o demos) en la búsqueda web; los resultados devueltos corresponden a entidades homónimas sin relación con el modelo.
