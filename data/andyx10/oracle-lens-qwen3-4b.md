# andyx10/oracle-lens-qwen3-4b

## Resumen

Oracle lens — Qwen3-4B es un adaptador LoRA (PEFT) publicado por el usuario andyx10 que implementa la técnica *oracle lens* sobre el modelo base Qwen/Qwen3-4B. No es un modelo de propósito general: es una herramienta de interpretabilidad mecanicista que, dada una dirección del flujo residual de una capa concreta del transformer, genera una lista de conceptos en lenguaje natural destinada a reconstruir esa activación. El adaptador se entrenó sobre 12 capas del modelo (índices 12 a 34, en base cero) de los 36 bloques del Qwen3-4B, cuya anchura residual es de 2.560 dimensiones.

La relevancia del proyecto reside en que operacionaliza la línea de investigación sobre representaciones verbalizables descrita en el apéndice A.9.2 del artículo *Verbalizable Representations Form a Global Workspace in Language Models* (Transformer Circuits, 2026), y lo hace sobre un modelo pequeño y abierto, lo que permite reproducir experimentos de lectura de activaciones en hardware asequible. El método combina un reconstructor congelado (texto → activación), un conjunto de estadísticas de blanqueado por capa y un estudiante destilado entrenado con GRPO que actúa como oráculo (activación → texto).

El repositorio ocupa 82 GB e incluye, además del adaptador raíz, el reconstructor congelado, 19 ficheros de momentos por capa, el conjunto de datos de entrenamiento RL de 20.000 filas y un gate set de 512 filas. La licencia es Apache 2.0. El modelo no está pensado para generación de texto convencional: un prompt sin inyección de vector no produce una lectura de oráculo válida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B; rango 16, alpha 32, 504 tensores LoRA guardados |
| Parametros totales | Adaptador LoRA sobre Qwen3-4B (4B en el modelo base); total exacto del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors del adaptador; el modelo base admite las cuantizaciones habituales de Qwen3-4B) |
| Idiomas soportados | no disponible (el prompt de entrenamiento está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); requiere cargar por separado los pesos de Qwen/Qwen3-4B |
| Capas de oráculo entrenadas | 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34 (base cero) |
| Anchura residual | 2.560 dimensiones |
| Token marcador de inyección | 149705 (IDs vecinos 29, 522) |
| Escala de inyección | 16000 · v / ‖v‖ sobre el embedding de entrada del marcador |
| Longitud máxima de generación | 128 tokens nuevos |

## Arquitectura y entrenamiento

El pipeline parte de Qwen3-4B (36 bloques, anchura residual 2.560) y entrena un adaptador LoRA de rango 16 y alpha 32 que actúa como oráculo de lectura. La inyección no se realiza mediante un hook en el flujo residual del bloque, sino mediante sustitución del embedding de entrada de un token marcador (el carácter ㈎, token 149705) por el vector de activación normalizado y escalado a 16.000. El prompt forma parte del lens entrenado y se renderiza con la plantilla de chat de Qwen3 con `add_generation_prompt=True` y `enable_thinking=False`.

La secuencia de entrenamiento documentada es: rollouts de chat on-policy, extracción de pares residual/span, aplicación de blanqueadores congelados, entrenamiento de un reconstructor de activaciones (dirección texto → activación, AR), continuación de un modelo activation → text (AO), destilación de viñetas seleccionadas por NNOMP y finalmente GRPO. El reconstructor congelado (checkpoint AR `ex16013344`, con LoRA, cabeza y metadatos) y los 19 ficheros de momentos por capa se distribuyen en el repositorio, aunque solo son necesarios para puntuar reconstrucciones, no para generar una lectura.

Los datos de entrenamiento incluyen el conjunto RL real de 20.000 filas y un gate set de 512 filas. El estudiante destilado en dos pasadas se entrenó sobre 27.994 ejemplos con 1.475 de validación. La evaluación RL se realizó con muestreo a temperatura 1.0, top-p 1.0 y top-k desactivado; para inspección se recomienda decodificación voraz.

## Capacidades

- Lectura de activaciones: dada una dirección residual de 2.560 dimensiones de una de las 12 capas entrenadas, genera una lista de conceptos en formato de viñetas que pretende reconstruir esa activación.
- Interpretabilidad mecanicista: permite inspeccionar qué conceptos verbaliza el modelo para una dirección interna concreta.
- Puntuación de reconstrucción: con el reconstructor y los ficheros de blanqueado incluidos se puede medir la fidelidad de la lectura generada (FVE, retrieval).
- Integración con el ecosistema PEFT/Transformers: se carga como adaptador sobre Qwen3-4B mediante el helper `code/read_oracle.py`.
- Validación de integridad: el helper comprueba la colocación del marcador y la correspondencia de claves del adaptador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso como capacidades propias; no es un modelo de chat ni de generación general.
- Capacidades multilingües: no documentadas; el prompt entrenado está en inglés.
- No dispone de modo thinking activable (se fuerza `enable_thinking=False`).

## Casos de uso

- Investigación en interpretabilidad: leer qué conceptos asocia una capa intermedia de Qwen3-4B a una dirección residual extraída de una prompt concreta, para estudiar la hipótesis del espacio de trabajo global.
- Auditoría de representaciones internas: capturar la activación de salida de un bloque (por ejemplo, el 18) antes de la RMSNorm final e inyectarla para obtener una descripción conceptual, útil para detectar features sesgadas.
- Validación de técnicas de verbalización: comparar las lecturas del oráculo con las de sondas lineales o autoencoders dispersos sobre el mismo modelo base.
- Docencia y reproducción de experimentos: el tamaño de 4B y la licencia Apache 2.0 permiten ejecutar el pipeline completo en una GPU de consumo, algo inviable con el modelo de referencia de 27B.
- Desarrollo de herramientas de depuración: integrar el oráculo en un cuaderno de análisis que, dado un prompt problemático, muestre los conceptos activados por capa para explicar el comportamiento del modelo.
- Evaluación de fidelidad de reconstrucción: usar el reconstructor y las estadísticas de blanqueado para calcular FVE y retrieval@1 de lecturas generadas y comparar configuraciones de decodificación.
- Estudio de la dinámica entre capas: al cubrir 12 capas (de la 12 a la 34), permite trazar cómo evoluciona la verbalización de conceptos a lo largo de la profundidad del modelo.

## Benchmarks y rendimiento

| Medición | Valor registrado | Ámbito |
|---|---:|---|
| FVE de validación del AR congelado | 0,18017 | Validación AR; `reconstructor/meta.json` |
| Retrieval@1 del AR congelado | 0,817 | Mismo checkpoint AR |
| CE de validación del estudiante destilado en dos pasadas | 1,73465 | Validación SFT; 27.994 train / 1.475 validación |
| FVE inicial del gate en RL principal | 0,1560 | 128 prompts de gate, decodificación con muestreo |
| FVE pico del gate en RL principal | 0,1804 | `eval@425`; usado en selección de modelo |
| FVE final del gate en RL principal | 0,1751 | `eval@575`; la ejecución terminó a las 600 actualizaciones |

La propia model card advierte que estas cifras son diagnósticos distintos y no benchmarks intercambiables. No se han publicado resultados en MMLU, HumanEval, GSM8K ni similares, y no procede compararlos con modelos de propósito general.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en bf16 requiere aproximadamente 8-9 GB; en cuantización de 4 bits, unos 3-4 GB. El adaptador LoRA añade una cantidad marginal. El repositorio completo (82 GB) incluye reconstructor y datos y no necesita residir en VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o 4 GB en cuantización de 4 bits (RTX 3050, GTX 1660). Para experimentos por lotes, A100 o H100 reducen el tiempo de barrido de capas.
- Cabe en GPU de consumo: sí, en todas las mencionadas, dado el tamaño de 4B del modelo base.
- Opciones de despliegue: PyTorch + Transformers + PEFT con el helper `code/read_oracle.py`; el flujo requiere inyección manual del vector, por lo que servidores de inferencia estándar como vLLM, TGI o Ollama no sirven directamente sin adaptar el mecanismo de sustitución de embedding.
- Latencia y throughput: no disponibles. La generación se limita a 128 tokens nuevos por lectura, lo que mantiene el coste por consulta bajo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oracle lens — Qwen3-4B (este) | Adaptador LoRA de interpretabilidad | 4B (base) | no disponible | Apache 2.0 | Hugging Face, 24 descargas |
| Modelo de referencia oracle lens 27B | Oráculo de interpretabilidad con hook residual | 27B | no disponible | no disponible | Referenciado en la model card, artefacto no enlazado |
| Qwen/Qwen3-4B | LLM base de propósito general | 4B | no disponible | Apache 2.0 | Hugging Face |
| olens_draft (agu18dec) | Pipeline de entrenamiento de oráculos | no aplica | no aplica | no disponible | GitHub |

No se dispone de otros oráculos de lectura de activaciones comparables publicados con métricas homogéneas; la comparación con modelos de propósito general no es pertinente porque las tareas difieren.

## Limitaciones y advertencias

- No es un modelo de chat: un prompt de generación de texto sin inyección de vector no produce una lectura de oráculo válida.
- La calidad de la lectura depende de que el vector de entrada sea una dirección residual real, no blanqueada, de 2.560 dimensiones y de la capa correcta; capturas incorrectas (por ejemplo, tras aplicar RMSNorm final) producen resultados sin sentido.
- Solo cubre 12 capas concretas (12 a 34, pares); las capas no entrenadas no tienen oráculo asociado.
- El prompt de entrenamiento está en inglés y no se documentan capacidades multilingües; las lecturas en otros idiomas no están validadas.
- Riesgo de alucinación conceptual: el oráculo genera conceptos plausibles que pueden no corresponder fielmente a la activación; el FVE de validación del AR (0,18) y del gate (0,15-0,18) indican una fidelidad de reconstrucción limitada.
- Las métricas publicadas son diagnósticos internos del pipeline, no benchmarks estándar, y no deben compararse con resultados de MMLU o similares.
- Requiere cargar por separado los pesos de Qwen/Qwen3-4B; el repositorio no incluye el modelo base.
- Para uso reproducible conviene fijar un commit concreto de Hugging Face mediante el parámetro `revision`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios términos que deben respetarse.
- El repositorio es grande (82 GB) por incluir datos y reconstructor; descargar solo el adaptador raíz y la configuración para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andyx10/oracle-lens-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del pipeline adaptado: https://github.com/agu18dec/olens_draft/tree/a32590085a6070d75f950155d3c2b3db3eec97ef
- Artículo de referencia (apéndice A.9.2): https://transformer-circuits.pub/2026/workspace/index.html
- Configuración de generación: https://huggingface.co/andyx10/oracle-lens-qwen3-4b/blob/main/lens_config.json
- Helper de inferencia: https://huggingface.co/andyx10/oracle-lens-qwen3-4b/blob/main/code/read_oracle.py
- Reconstructor congelado: https://huggingface.co/andyx10/oracle-lens-qwen3-4b/tree/main/reconstructor
- Estadísticas de blanqueado: https://huggingface.co/andyx10/oracle-lens-qwen3-4b/tree/main/whitening
- Datos de entrenamiento: https://huggingface.co/andyx10/oracle-lens-qwen3-4b/tree/main/data
