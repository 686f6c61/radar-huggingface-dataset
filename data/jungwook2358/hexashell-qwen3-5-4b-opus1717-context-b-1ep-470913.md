# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-B-1ep-470913

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Context-B-1ep-470913 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-4B publicado por el usuario jungwook2358 en Hugging Face. El modelo se distribuye como pipeline image-text-to-text (entrada multimodal imagen+texto, salida de texto) y está pensado para tareas de agente dentro del formato de respuesta propio de la familia "HexaShell".

El ajuste se realizó durante una sola época sobre 1.717 demostraciones exitosas que suman 13.183 turnos y 412 actualizaciones de pesos. El encoder visual y el merger se mantuvieron congelados durante el entrenamiento. Según la model card, la aumentación de contexto se aplica externamente en inferencia y la cámara inicial actúa como referencia fija; el autor no reclama puntuaciones de rollout.

Su relevancia es limitada y muy específica: se trata de un experimento derivado de un modelo base de 4,5 B parámetros con licencia Apache 2.0, sin descargas ni likes en el momento de redactar esta ficha. El nombre del checkpoint sugiere una variante de contexto ("Context B") del proyecto HexaShell-Opus1717, pero no hay documentación pública adicional que lo confirme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5 de tipo transformer multimodal; detalles de arquitectura no publicados en la ficha) |
| Parametros totales | 4.539.265.536 (metadatos de pesos completos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors; no se publican cuantizaciones GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-4B, un modelo multimodal de 4,54 B parámetros. Según la model card, el procedimiento consistió en una única época de SFT de modelo de lenguaje sobre 1.717 demostraciones consideradas exitosas, que ocupan 13.183 turnos de conversación y producen 412 actualizaciones de parámetros. Durante el ajuste se congelaron el encoder visual y el merger, de modo que el entrenamiento solo modificó los pesos del componente de lenguaje.

La ficha describe la entrada como "proyecciones numeradas de puntos comunicados previamente en la vista inicial del agente" y mantiene el formato de respuesta original de HexaShell. La aumentación de contexto se aplica de forma externa en el momento de la inferencia y la cámara inicial es la referencia fija. No se aportan datos sobre composición del dataset, tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales. El autor declara explícitamente que no se reclaman puntuaciones de rollout.

## Capacidades

- Generación de texto condicionada a imagen (pipeline image-text-to-text): el modelo procesa entradas de imagen y texto de forma conjunta.
- Conversación multi-turno conforme al formato de respuesta de HexaShell, entrenado con demostraciones de 13.183 turnos.
- Procesamiento de "proyecciones numeradas" de puntos sobre la vista inicial del agente, una forma específica de representación espacial descrita en la model card.
- Capacidades heredadas de Qwen3.5-4B no verificadas: no hay información pública en la ficha sobre tool calling, function calling, agentes, razonamiento matemático o modo de pensamiento (etiquetas think).
- Capacidades multilingües: no disponibles; el Hub no indica idiomas soportados.
- Capacidad especial: aumentación de contexto aplicada externamente en inferencia, con la cámara inicial fijada como referencia.

## Casos de uso

- Agente visual con puntos de referencia sobre la escena inicial: el modelo está específicamente entrenado para generar proyecciones numeradas de puntos ya reportados en la vista inicial, lo que permite seguimiento de objetos o regiones dentro del formato HexaShell.
- Experimentación académica sobre SFT congelando encoder visual: el checkpoint permite reproducir y variar el procedimiento de una época sobre 1.717 demostraciones para estudiar el efecto del ajuste solo en el componente de lenguaje.
- Evaluación comparativa del proyecto HexaShell-Opus1717: al ser una variante etiquetada "Context B", puede compararse con las otras variantes del mismo autor bajo el mismo protocolo de demostraciones.
- Prototipos de interacción conversacional con imagen como entrada: la temática image-text-to-text admite diálogos que combinan el formato HexaShell con preguntas del usuario sobre la vista observada.
- Pruebas de integración con la librería transformers en pipelines de investigación: el repositorio es compatible con transformers y con endpoints, según los metadatos del Hub, y puede desplegarse en infraestructura de experimentación.
- Base para experimentos de aumentación de contexto externa: el propio autor indica que la aumentación se aplica fuera del modelo, por lo que este checkpoint sirve como punto de partida para probar distintas estrategias de contexto en inferencia.

No se recomienda su uso en producción sin evaluaciones adicionales: el autor no reporta puntuaciones de rendimiento y el modelo tiene 0 descargas y 0 likes en la fecha de creación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reclaman puntuaciones de rollout.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB para los 4,54 B parámetros, más el encoder visual congelado y el almacenamiento intermedio (overhead) de activaciones y KV cache, lo que sitúa el uso real por encima de 10-12 GB en configuraciones estándar. No se dispone de mediciones publicadas.
- GPU recomendadas: no disponibles en la ficha; por tamaño, GPUs con 16 GB o más (RTX 4080/4090, L4, A10G, A100) permiten la carga en BF16/FP16 según las herramientas empleadas.
- Compatibilidad con GPU de consumo: sí, en principio cabe en una RTX 4090 con 24 GB en BF16, y en GPUs de 12-16 GB si se usan cuantizaciones de 8 bits mediante herramientas externas (no se publican archivos GGUF).
- Opciones de despliegue: la librería declarada es transformers, y los metadatos indican compatibilidad con endpoints. vLLM, TGI o llama.cpp no están verificados en la ficha; llama.cpp requeriría conversión a GGUF de un modelo multimodal, lo que no está documentado para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Context-B-1ep-470913 | 4,54 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (modelo base) | ~4 B (según nombre) | No disponible en la ficha | No disponible en la ficha | Apache 2.0 | Hugging Face |
| Otras variantes HexaShell-Opus1717 del mismo autor | No disponible | No disponible | No disponible | Apache 2.0 (presumible) | Hugging Face, no localizada en la información disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría (modelos multimodales de 4 B). La única referencia segura es el modelo base Qwen/Qwen3.5-4B, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un ajuste sobre Qwen3.5-4B, heredaría los sesgos del base, pero la ficha no los documenta.
- Riesgo de alucinación: no evaluado. El autor declara no reclamar puntuaciones de rollout, lo que impide estimar la fiabilidad de las respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto no está publicada y los idiomas soportados figuran como no disponibles. La aumentación de contexto es externa, por lo que el modelo, por sí solo, no la incorpora.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de avisos; no se han documentado términos adicionales del autor.
- Caveat importante para producción: es un experimento de una sola época sobre 1.717 demostraciones, con encoder visual congelado y formato de entrada muy específico (proyecciones numeradas de la vista inicial). Sin benchmarks y con 0 descargas/0 likes, no hay evidencia pública de calidad o de comportamiento estable fuera de ese formato.
- Dependencia del formato de respuesta HexaShell: las salidas están entrenadas para un protocolo concreto; su uso fuera de ese protocolo no está garantizado.
- Tamaño del repositorio de 9,1 GB frente a 4,54 B parámetros: existe información adicional empaquetada (probablemente componentes multimodales y/o estado del optimizador no documentado) que conviene inspeccionar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-B-1ep-470913
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
