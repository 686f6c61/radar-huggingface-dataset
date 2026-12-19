# choyiny/yev3-35b-a3b

## Resumen

yev3-35b-a3b es un modelo de decisión de tipo "System One" publicado por el usuario choyiny sobre la base Qwen/Qwen4-35B-A3B-FP8, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales de los que unos 3.000 millones están activos por token. El modelo recibe un estado (por ejemplo, un mensaje de usuario), una pregunta y entre 2 y 10 opciones, y devuelve en un único pase hacia delante una probabilidad calibrada para cada opción, leída directamente de los logits de las letras A-J. No es un generador de texto conversacional: es un clasificador probabilístico de decisiones.

La relevancia del modelo radica en su enfoque: sustituye la generación autoregresiva por una lectura de logits de etiquetas, lo que reduce la latencia y permite obtener probabilidades calibradas (ECE de 0,04 en DecideBench v2.0). Está ajustado mediante LoRA sobre la versión FP8 del modelo base, lo que permite que los pesos fusionados ocupen 57 GB y quepan en una única GPU de 80 GB. Su licencia Apache-2.0 facilita el uso comercial. El modelo está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, con capas de atención lineal y atención estándar; adaptación LoRA fusionada sobre base FP8 |
| Parametros totales | Aproximadamente 35.000 millones (35B), según la model card |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 16.385 tokens (configurado en vLLM con `--max-model-len 16385`) |
| Tipos de cuantizacion | Expertos enrutados en FP8 por bloques (formato nativo de Qwen4); resto de capas en bf16; adaptador LoRA en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raíz del repositorio; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

yev3-35b-a3b parte de Qwen/Qwen4-35B-A3B-FP8, un transformer de mezcla de expertos con aproximadamente 35B de parámetros totales y unos 3B activos por token. El modelo base incorpora capas de atención lineal, lo que implica un estado por secuencia que debe gestionarse en memoria (de ahí la recomendación de limitar `--max-num-seqs` a 64 en vLLM). El ajuste se realizó con LoRA de rango 64, alfa 128 y dropout 0,05 sobre las capas de atención y atención lineal. Todos los objetivos del LoRA son capas en bf16, de modo que el adaptador se fusiona en esas capas mientras los expertos enrutados permanecen en el FP8 por bloques original de Qwen, byte a byte.

El entrenamiento replica exactamente el de yev2 (mismas filas de entrenamiento, receta e hiperparámetros); el único cambio es el modelo base. El conjunto de desarrollo declarado tiene 3.963 filas reservadas del entrenamiento. La model card indica que DecideBench v2.0 test nunca se inspeccionó ni se usó para entrenamiento o selección del modelo. No se detalla en la información disponible la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de decisiones con probabilidades calibradas: devuelve una probabilidad por opción (hasta 10 opciones, etiquetadas A-J) en un único pase hacia delante.
- Toma de decisiones tipo "System One": respuesta rápida y directa sin cadena de razonamiento generativa.
- Calibración de confianza: ECE de 0,04 en DecideBench v2.0 (15 bins), lo que permite usar las probabilidades como estimaciones fiables de acierto.
- Clasificación de texto con preguntas e instrucciones personalizadas (por ejemplo, detectar si un mensaje trata sobre facturación).
- Evaluación de opciones múltiples con ejemplos resueltos ("worked examples") o en modo zero-shot.
- Estabilidad ante reordenación de opciones: 98,3% de respuestas idénticas al reordenar las opciones en el conjunto de desarrollo.
- Soporte de inferencia mediante vLLM (con lectura de logprobs procesados) y mediante transformers (≥ 5.26).
- Exposición de una API HTTP propia (`/v1/systemone`) y de un endpoint compatible con OpenAI (`/v1/chat/completions`) a través de `yev serve`.
- No se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta del tipo "¿sobre qué trata este mensaje?" con opciones como facturación, envíos o cuenta, y devuelve la probabilidad de cada categoría en un solo pase, lo que permite umbrales de confianza y derivación automática.
- Moderación y clasificación de contenido: con hasta 10 etiquetas por consulta y probabilidades calibradas (ECE 0,04), se puede fijar un umbral de confianza para escalar casos dudosos a revisión humana.
- Decisión de liberación (release gating): el modelo obtiene un 68% en las 50 decisiones de liberación de DecideBench v2.0, por lo que puede usarse como primera capa de filtrado en pipelines de aprobación con revisión humana para los casos de baja confianza.
- Sistemas de recomendación con opciones discretas: dado un estado del usuario y un conjunto de 2 a 10 acciones candidatas, el modelo puntúa cada acción con una probabilidad, útil para seleccionar la siguiente acción en un flujo automatizado.
- Clasificación de intenciones en asistentes de voz o chat: al no requerir generación autoregresiva, la latencia es baja (p50 de 0,43 s con 4 peticiones en vuelo en una RTX PRO 6000), adecuada para decidir la intención antes de invocar un flujo específico.
- Evaluación automática de respuestas: comparar opciones candidatas generadas por otro modelo y asignar probabilidades para seleccionar la mejor, con la ventaja de que la salida es una distribución calibrada y no texto libre.
- Análisis de encuestas o formularios: cada ítem se formula como estado + pregunta + opciones, y las probabilidades agregadas permiten estimar distribuciones de respuesta sin post-procesado adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | yev2-35b-a3b | yev3-35b-a3b |
|---|---:|---:|
| DecideBench v2.0 test (450), accuracy | 88,0 | 90,7 |
| DecideBench v2.0 test, pair accuracy | 78,2 | 82,7 |
| DecideBench v2.0 test, ECE (15 bins) | 0,058 | 0,040 |
| DecideBench v2.0 test, release-gating decisions (50) | 52 | 68 |
| DecideBench v1.0 test (400), accuracy | 97,75 | 98,0 |
| JevBench public (231), accuracy | 90,5 | 89,2 |
| DynaBench test (543), F1 | 75,9 | 76,5 |

Conjunto de desarrollo (3.963 filas reservadas del entrenamiento):

| Metrica | yev2 | yev3 |
|---|---:|---:|
| Accuracy | 97,0 | 98,0 |
| Group accuracy | 93,4 | 96,9 |
| ECE | 0,017 | 0,017 |
| Misma respuesta al reordenar opciones | 98,9% | 98,3% |

El intervalo de confianza al 95% de la accuracy de yev3 en DecideBench v2 es 87,6-93,3. En DynaBench, la precisión es 90,3 y el recall 66,3. En DecideBench v1, yev3 obtiene 98,0 tanto con ejemplos resueltos como en zero-shot (pair accuracy 96,0). Según la model card, en la clasificación de DecideBench v2 ocupa el 8.º puesto entre modelos de decisión y el 2.º entre los que se ejecutan en hardware propio.

Rendimiento y coste (DecideBench v2, una NVIDIA RTX PRO 6000 Blackwell de 96 GB, vLLM nightly `f247de7` tras `yev serve`, 4 peticiones en vuelo):

| Modelo | p50 | p95 | Throughput | Coste por 1M de decisiones |
|---|---:|---:|---:|---:|
| yev3-35b-a3b | 0,43 s | 0,91 s | 8,2 req/s | 114 USD |
| yev2-35b-a3b (bf16, vLLM 0.31) | 0,38 s | 0,72 s | 9,7 req/s | 95 USD |

El coste se calcula como tiempo de GPU en pared a 3,36 USD por hora (AWS g7e.2xlarge bajo demanda) dividido por decisiones. Los prompts de DecideBench tienen una media de unos 3.300 tokens.

## Requisitos de hardware

- VRAM estimada: los pesos fusionados ocupan 57 GB (expertos en FP8, resto en bf16). Todos los 35B parámetros deben residir en memoria de GPU; el cómputo por token es el de un modelo de unos 3B.
- GPU recomendadas: una única GPU de 80 GB (H100, RTX PRO 6000) o de 96 GB (RTX PRO 6000 Blackwell). No cabe en GPU de consumo (24 GB o menos).
- Memoria de host: vLLM mantiene además la tabla de embeddings n-gram de Qwen4 en memoria de host, unos 20 GB.
- Opciones de despliegue: vLLM (recomendado; requiere vLLM 0.36 o superior, en el momento de la publicación solo en nightly `vllm/vllm-openai:qwen4` o instalación desde el índice nightly) y transformers (≥ 5.26) con `yev serve` o el script `inference_example.py`. La model card no menciona soporte de llama.cpp, Ollama ni TGI.
- Configuración de vLLM sugerida: `--dtype bfloat16`, `--max-model-len 16385`, `--enable-prefix-caching`, `--logprobs-mode processed_logprobs`, `--max-logprobs 26`, `--max-num-seqs 64`, `--gpu-memory-utilization 0.85`, `--trust-remote-code`.
- Latencia y throughput: p50 de 0,43 s, p95 de 0,91 s y 8,2 req/s con 4 peticiones en vuelo en una RTX PRO 6000 Blackwell. El primer arranque compila kernels de FlashInfer por JIT y puede superar el timeout de 600 s de vLLM; la model card sugiere `VLLM_ENGINE_READY_TIMEOUT_S=3600`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DecideBench v2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yev3-35b-a3b | ~35B totales, ~3B activos | 16.385 tokens | 90,7 | Apache-2.0 | Hugging Face (choyiny/yev3-35b-a3b) |
| yev2-35b-a3b | ~35B totales, ~3B activos | no disponible | 88,0 | no disponible | Hugging Face (choyiny/yev2-35b-a3b) |
| Drex Max | no disponible | no disponible | no disponible (74% en release-gating) | no disponible | no disponible |
| Gemini Decision 1 | no disponible | no disponible | no disponible (nivel 68% en release-gating) | no disponible | no disponible |

La model card sitúa a yev3 en el 8.º puesto de la clasificación de DecideBench v2 entre modelos de decisión y en el 2.º entre los ejecutables en hardware propio, por detrás solo de Drex Max en release-gating (74% frente a 68%), y a la altura de Gemini Decision 1 en esa misma métrica. No se dispone de parámetros, contexto ni licencia de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está documentado.
- Contexto limitado a 16.385 tokens; los prompts de DecideBench ya promedian unos 3.300 tokens, por lo que estados muy largos dejan poco margen para opciones e instrucciones.
- Riesgo de alucinación: al ser un clasificador de opciones, no genera texto libre; el riesgo se traslada a la asignación de probabilidad a opciones mal formuladas o fuera de distribución.
- Las métricas de benchmarks están declaradas por el autor y marcadas como no verificadas (`verified: false` en el model-index).
- En DynaBench el recall es 66,3 frente a una precisión de 90,3, lo que indica una tendencia a omitir casos positivos.
- En JevBench public yev3 obtiene 89,2 frente a 90,5 de yev2; la model card atribuye la diferencia al ruido, pero supone una regresión leve.
- Dependencia de versiones concretas: vLLM 0.36 o superior (solo nightly en el momento de la publicación) y transformers ≥ 5.26; requiere `--trust-remote-code` por el tokenizador de Qwen4.
- La memoria de host adicional de unos 20 GB para la tabla de embeddings n-gram debe tenerse en cuenta en el dimensionamiento del servidor.
- El primer arranque puede superar el timeout de vLLM por la compilación JIT de FlashInfer.
- El coste por decisión medido (114 USD por millón) es superior al de yev2 (95 USD), principalmente por la menor velocidad con el backend nightly.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B-FP8 y del código `yev` (repositorio xyspacedev/yev) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/choyiny/yev3-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo predecesor yev2: https://huggingface.co/choyiny/yev2-35b-a3b
- Dataset DecideBench: https://huggingface.co/datasets/choyiny/decidebench
- Repositorio del framework yev: https://github.com/xyspacedev/yev
- Índice nightly de vLLM: https://wheels.vllm.ai/nightly
