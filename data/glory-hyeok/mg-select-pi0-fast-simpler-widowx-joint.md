# glory-hyeok/mg-select-pi0-fast-simpler-widowx-joint

## Resumen

`mg-select-pi0-fast-simpler-widowx-joint` es un checkpoint de un modelo vision-language-action (VLA) para robótica, desarrollado por el usuario glory-hyeok como parte del trabajo "MG-Select: Verifier-free Test-Time Sampling for Vision-Language-Action Models" (ICLR 2026). Se trata de un fine-tuning de pi0-FAST (una variante de pi0 construida sobre PaliGemma) entrenado sobre el conjunto de datos BridgeData V2 en el formato LeRobot, y evaluado en el benchmark SIMPLER-WidowX.

El modelo resuelve el problema de generar acciones de robot a partir de observaciones visuales e instrucciones en lenguaje natural, usando una formulación de acción discretizada en tokens (FAST, 1357 tokens de acción en el vocabulario). Su relevancia reside en que implementa la estrategia de entrenamiento "joint" del paper (dropout aleatorio de la condición de texto y/o estado), que habilita el muestreo test-time sin verificador (MG-Select) para mejorar la tasa de éxito de la política.

El checkpoint corresponde al paso 9999 del entrenamiento con la configuración `pi0_fast_bridge_joint`, partiendo de `pi0_fast_base`. El autor advierte explícitamente de que no es el checkpoint exacto detrás de las tablas del paper, por lo que sus resultados pueden diferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0-FAST sobre PaliGemma; acciones discretizadas como tokens FAST |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (pesos derivados de Gemma); código del proyecto Apache-2.0 |
| Formato de pesos | `params/` con pesos EMA escritos por el script de entrenamiento (formato openpi, no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura pi0-FAST: un backbone de visión-lenguaje PaliGemma que procesa observaciones visuales y texto, y que emite acciones del robot como secuencias de tokens discretos (vocabulario FAST de 1357 tokens de acción presentes en los datos de entrenamiento). La formulación tokenizada de acciones permite aplicar técnicas de decodificación y muestreo propias de modelos de lenguaje, que es la base de MG-Select.

El entrenamiento parte de `pi0_fast_base` y aplica fine-tuning sobre `IPEC-COMMUNITY/bridge_orig_lerobot` (BridgeData V2) con la configuración `pi0_fast_bridge_joint`. La innovación destacada es la estrategia "joint": durante el entrenamiento se aplica dropout aleatorio de la condición de texto y/o del estado, lo que permite al modelo operar con distintas combinaciones de condicionamiento en inferencia. Sobre esta base, MG-Select realiza muestreo test-time best-of-N (N=4 en la configuración del paper) con temperatura 0.1 y una referencia de estado con temperatura 10.0, sin necesidad de un modelo verificador externo. El checkpoint publicado corresponde al paso 9999 y usa pesos EMA.

## Capacidades

- Generación de acciones de robot a partir de observaciones visuales e instrucciones en lenguaje natural (pipeline `robotics`, librería `openpi`).
- Condicionamiento multimodal: texto, estado (state) y visión, con robustez ante ausencia parcial de condiciones gracias al entrenamiento con dropout conjunto.
- Muestreo test-time best-of-N (MG-Select) para seleccionar acciones de mayor confianza sobre el vocabulario de tokens FAST.
- Decodificación greedy como modo de inferencia alternativo.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del dominio robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en el benchmark SIMPLER-WidowX: el modelo está entrenado y evaluado específicamente para tareas de manipulación en este entorno, por lo que su uso principal es la evaluación y reproducción de resultados en dicho benchmark.
- Investigación en muestreo test-time para VLA: sirve como implementación de referencia de MG-Select, permitiendo comparar decodificación greedy frente a best-of-N con N configurable.
- Fine-tuning sobre nuevos conjuntos de datos robóticos: al partir de pi0-FAST y usar la configuración `pi0_fast_bridge_joint`, puede reentrenarse sobre otros datasets en formato LeRobot siguiendo el pipeline de openpi.
- Evaluación de estrategias de condicionamiento: el dropout conjunto de texto y estado permite estudiar la degradación y recuperación del rendimiento cuando falta alguna modalidad de entrada.
- Reproducción de experimentos académicos: con el código Apache-2.0 y los assets de normalización (`norm_stats.json`) y vocabulario de acciones (`action_vocab.json`), se puede reproducir la evaluación del paper en el entorno SIMPLER.
- Integración en pipelines de robótica basados en openpi: el checkpoint se sirve con `scripts/serve_policy.py`, lo que facilita su conexión con clientes de benchmark o entornos de simulación compatibles.
- Estudio de tokenización de acciones: el vocabulario FAST de 1357 tokens y las estadísticas de normalización publicadas permiten analizar la cobertura de acciones del dataset BridgeData V2.

## Benchmarks y rendimiento

| Metodo | Tasa de exito (%) |
|---|---|
| MG-Select* (N=4) | 45.1 |

Resultados de este checkpoint concreto: 4 tareas x 24 configuraciones de objetos, semilla de entorno 7, media de tasa de éxito en %, con MG-Select promediado sobre tres semillas de política. El autor indica que este checkpoint no es el de las tablas del paper, por lo que los resultados pueden diferir. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general, que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 10.9 GB en disco, lo que da una cota inferior del espacio de pesos; la VRAM real depende del tamaño del backbone PaliGemma y del número de muestras best-of-N (N=4 en la configuración del paper).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: servidor de políticas de openpi (`scripts/serve_policy.py`) con `uv`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración MG-Select multiplica el coste de inferencia por N respecto a la decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mg-select-pi0-fast-simpler-widowx-joint` (este) | no disponible | no disponible | 45.1 % en SIMPLER-WidowX (N=4) | Gemma Terms of Use | Hugging Face |
| `glory-hyeok/mg-select-pi0-fast-simpler-widowx-base` | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |
| pi0-FAST base (`pi0_fast_base`) | no disponible | no disponible | no disponible | Gemma Terms of Use | openpi |

La comparativa se limita a las variantes directamente relacionadas en la información disponible; no se han proporcionado datos de otros modelos VLA comparables.

## Limitaciones y advertencias

- El checkpoint no es el utilizado en las tablas del paper; los resultados publicados (45.1 %) corresponden a este checkpoint concreto y pueden no coincidir con los del artículo.
- Los pesos son un derivado de Gemma y están sujetos a los Gemma Terms of Use; el uso comercial requiere revisar dichos términos. El código del proyecto es Apache-2.0, pero la licencia de los pesos es la de Gemma.
- Modelo especializado en robótica y en el dominio SIMPLER-WidowX/BridgeData V2; no está pensado para generación de texto general ni para otros dominios visuales.
- La evaluación se realizó con una única semilla de entorno (7) y un conjunto acotado de tareas (4 tareas x 24 configuraciones), por lo que la generalización fuera de ese entorno no está garantizada.
- El muestreo best-of-N multiplica el coste computacional por N y añade hiperparámetros sensibles (temperatura, referencia de estado, temperatura de referencia).
- No se dispone de información sobre sesgos, tasas de alucinación, idiomas soportados ni cuantizaciones validadas.
- El autor indica que el checkpoint se entrenó con el código liberado para la publicación del código, no necesariamente con el pipeline exacto del paper.

## Enlaces

- Hugging Face: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-simpler-widowx-joint
- Variante base: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-simpler-widowx-base
- Paper (arXiv): https://arxiv.org/abs/2510.05681
- Paper (OpenReview): https://openreview.net/forum?id=UD4Rw8MOEK
- Código: https://github.com/suhyeok-jang/MG-Select
- Página del proyecto: https://suhyeok-jang.github.io/MG-Select/
- Dataset: https://huggingface.co/datasets/IPEC-COMMUNITY/bridge_orig_lerobot
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
