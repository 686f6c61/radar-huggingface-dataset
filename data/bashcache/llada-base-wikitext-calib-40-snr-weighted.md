# BashCache/llada-base-wikitext-calib-40-snr-weighted

## Resumen

`BashCache/llada-base-wikitext-calib-40-snr-weighted` es una variante podada estructuralmente de LLaDA-8B-Base, el modelo de difusión de texto de gran escala publicado por GSAI-ML. En concreto, el autor aplica una poda de pesos con puntuaciones K-FAC ponderadas por SNR, calibrada sobre WikiText-2, con un objetivo declarado de esparsidad del 43 %, y completa el ajuste con un adaptador LoRA entrenado sobre WikiText-2 y C4. El resultado se distribuye como pesos completos en `safetensors` con código personalizado (`custom_code`), lo que obliga a confiar en el repositorio remoto para cargar el modelo.

La relevancia de esta ficha es doble. Por un lado, muestra una técnica de compresión aplicada a un modelo de lenguaje no autorregresivo (difusión discreta), un caso menos explorado que la poda clásica sobre transformers autoregresivos. Por otro lado, el repositorio no aporta licencia, idiomas, métricas de calidad ni resultados de benchmarks, y presenta 0 descargas y 0 likes: es un artefacto experimental de autor individual, no un modelo listo para producción.

El tamaño del repositorio es de 11,1 GB y los metadatos del Hub declaran 5.534.228.480 parámetros en los pesos, dato que conviene contrastar con el objetivo de poda declarado en la model card antes de asumir una reducción efectiva del cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (difusión discreta para texto, código personalizado); procedente de GSAI-ML/LLaDA-8B-Base |
| Parametros totales | 5.534.228.480 según metadatos de pesos del Hub; la model card declara poda estructural con esparsidad objetivo del 43 % |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en `safetensors`; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors con `custom_code`; adaptador LoRA asociado en `BashCache/llada-base-wikitext-calib-40-snr-weighted-adapters` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GSAI-ML/LLaDA-8B-Base, un modelo de difusión de texto de tipo mask-predictor: en lugar de generar token a token de forma causal, corrompe secuencias con máscaras y aprende a reconstruirlas de forma iterativa en varios pasos de denoising. El repositorio se etiqueta con `custom_code`, por lo que la implementación de la capa de atención y del bucle de difusión se carga desde código remoto y no desde una clase estándar de Transformers.

Sobre el modelo base, el autor aplica una poda estructural guiada por puntuaciones K-FAC ponderadas por relación señal-ruido (SNR), usando WikiText-2 como conjunto de calibración y fijando una esparsidad objetivo del 43 %. Después, el modelo podado se ajusta con un adaptador LoRA entrenado sobre WikiText-2 y C4, publicado por separado. No se documentan el número de tokens vistos durante el ajuste, la composición exacta de los datos, ni si hubo etapas de RLHF o DPO; tampoco se detalla qué capas o canales se podaron ni cómo se recalibró la normalización tras la poda.

## Capacidades

- Generación de texto mediante muestreo iterativo de difusión con máscaras, no mediante decodificación autoregresiva clásica.
- Reconstrucción de texto enmascarado (infilling), capacidad nativa del objetivo de entrenamiento.
- Ajuste de dominio limitado a WikiText-2 y C4 según la model card, orientado a texto enciclopédico y web en inglés.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación de métodos de poda en modelos no autoregresivos: el repositorio sirve como punto de partida para reproducir la poda K-FAC ponderada por SNR sobre LLaDA-8B y medir la degradación de perplejidad frente al modelo base.
- Experimentos de infilling de texto: dado que el modelo se entrena con objetivo de reconstrucción de tokens enmascarados, puede emplearse para completar textos con huecos en tareas controladas de laboratorio, siempre que se valide la calidad antes de su uso.
- Investigación sobre la relación entre esparsidad y calidad en difusión de texto: comparar 43 % de esparsidad con otras variantes del mismo autor permite trazar curvas de compromiso, aunque sin benchmarks publicados el resultado debe medirse por cuenta propia.
- Ajuste posterior en un dominio concreto: el adaptador LoRA publicado aparte facilita añadir nuevos dominios con coste de memoria reducido sobre el modelo podado.
- Reproducción académica de la canalización de calibración con WikiText-2 como conjunto de referencia para comparar técnicas de poda (magnitud, Wanda, K-FAC).
- Integración en pipelines de investigación con librerías que soporten `trust_remote_code`, como paso previo a estudiar el rendimiento de vLLM u otros motores con soporte de difusión, no disponible por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No existen en la documentación proporcionada valores de perplejidad en WikiText-2 o C4, ni resultados en MMLU, HumanEval, GSM8K u otras tareas estándar, ni comparaciones cuantitativas frente a GSAI-ML/LLaDA-8B-Base. Tampoco se reporta el ahorro de cómputo o memoria obtenido tras la poda.

## Requisitos de hardware

- VRAM estimada para inferencia en `safetensors` `bfloat16`/`float16`: aproximadamente 11 GB para pesos de 5,53 mil millones de parámetros, más overhead de activaciones y del bucle de difusión. El tamaño del repositorio (11,1 GB) es coherente con esta estimación.
- En `float32` serían necesarios unos 22 GB solo para pesos, lo que excede las GPU de consumo con 16 GB.
- GPU recomendadas para ejecución holgada: A100 40/80 GB, H100, L40S. Para desarrollo, una RTX 4090 (24 GB) permite cargar los pesos en `bfloat16` con margen para activaciones y KV cache moderada.
- GPU de consumo: cabe en RTX 4090 con 24 GB y, con cuantización dinámica a 8 bits mediante `bitsandbytes` (si la implementación de `custom_code` lo permite), podría caber en GPU de 16 GB; no hay cuantizaciones GGUF publicadas para `llama.cpp` ni Ollama.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la ruta esperada. vLLM, TGI, llama.cpp y Ollama no están documentados para esta variante y su compatibilidad con el bucle de difusión y el código personalizado es no disponible.
- Latencia y throughput: no disponibles. La generación por difusión exige múltiples pasos de evaluación del modelo por secuencia generada, con un coste típicamente superior al de un transformer autoregresivo de tamaño comparable.
- El adaptador LoRA se distribuye por separado y reduce la memoria necesaria para ajuste fino en un orden de magnitud frente a entrenar todos los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/llada-base-wikitext-calib-40-snr-weighted | 5,53 mil millones en pesos; poda objetivo 43 % | no disponible | no publicada | no disponible | 0 descargas, 0 likes; repo de 11,1 GB |
| GSAI-ML/LLaDA-8B-Base | 8 mil millones (8B) | no disponible en la información | no disponible en la información | no disponible en la información | modelo base del que deriva esta variante |
| BashCache/llada-base-wikitext-calib-40-snr-weighted-adapters | adaptador LoRA sobre el modelo podado | no disponible | no disponible | no disponible | repositorio asociado del mismo autor |
| Modelos autoregresivos densos de ~7-8B (p. ej. familias tipo Llama/Mistral de 7B) | ~7-8 mil millones | típicamente 4-32K según variante | no aplica comparativa directa sin datos | variable | amplia, con ecosistema de cuantizaciones |

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede utilizar comercialmente sin riesgo jurídico hasta que el autor aclare la licencia y su compatibilidad con la de GSAI-ML/LLaDA-8B-Base.
- La poda estructural con esparsidad del 43 % degrada la calidad del modelo base de forma no medida; no hay benchmarks que cuantifiquen la pérdida.
- La calibración con WikiText-2 y C4 sesga el ajuste hacia inglés y hacia texto enciclopédico o web; el rendimiento en español u otros idiomas no está documentado y es probablemente deficiente.
- El ajuste se realizó con un adaptador LoRA sobre el modelo podado: si se separan los pesos del adaptador, la calidad puede caer más; hay que cargar el adaptador para usar la variante tal como fue preparada.
- Riesgo de alucinación inherente a un modelo de difusión de texto sin alineación comprobada; no consta RLHF ni DPO.
- La generación por difusión exige múltiples pasos de denoising por petición: la latencia puede ser notablemente mayor que la de un modelo autoregresivo del mismo tamaño.
- `custom_code` obliga a ejecutar código remoto del repositorio (`trust_remote_code=True`), con las implicaciones de seguridad que ello conlleva en producción.
- No existen cuantizaciones GGUF ni integración conocida con Ollama o llama.cpp, lo que limita el despliegue en entornos sin GPU de alto rango.
- El repositorio no ha recibido descargas ni likes y fue creado el 26 de diciembre de 2026: es un artefacto experimental, sin revisión de la comunidad.
- La cifra de parámetros en los metadatos del Hub (5,53 mil millones) no cuadra con un 43 % de esparsidad sobre 8 mil millones; conviene verificar la estructura real del checkpoint antes de asumir ahorros de memoria o cómputo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/llada-base-wikitext-calib-40-snr-weighted
- Adaptador LoRA asociado: https://huggingface.co/BashCache/llada-base-wikitext-calib-40-snr-weighted-adapters
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- Metodología K-FAC ponderada por SNR: no disponible en la información proporcionada
- Paper de LLaDA: no disponible en la información proporcionada
- Repositorio de código y demo: no disponible en la información proporcionada
