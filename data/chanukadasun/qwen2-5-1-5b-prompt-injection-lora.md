# ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora

## Resumen

El modelo `ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora` es un adaptador LoRA con una cabeza de clasificación binaria entrenada sobre `Qwen/Qwen2.5-1.5B-Instruct`. Clasifica un texto como seguro (etiqueta 0) o como intento de inyección de prompt (etiqueta 1), es decir, instrucciones que tratan de anular las directrices del sistema, extraer secretos o manipular a un sistema de IA. Lo desarrolla ChanukaDasun como artefacto de investigación para comparar jueces pequeños ajustados con jueces basados en modelos grandes.

El adaptador añade 4.361.216 parámetros entrenables (0,28 % del total del modelo base) mediante LoRA con r=16, alpha=32 y dropout de 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. Se entrenó durante 2 épocas (910 pasos) sobre el dataset `xTRam1/safe-guard-prompt-injection`, con longitud máxima de 256 tokens, en una sola Tesla T4 durante 18 minutos y 22 segundos.

Su relevancia es metodológica más que operativa: demuestra que un clasificador pequeño puede alcanzar kappa 0,994 en la partición de test de su propio dataset de entrenamiento, pero solo recupera el 27,4 % de las inyecciones en un dataset independiente (`deepset/prompt-injections`). El propio autor lo describe como un artefacto de investigación y no como un control de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con cabeza de clasificación de 2 clases (`AutoModelForSequenceClassification`) y adaptador LoRA |
| Parametros totales | 1.548.078.592 (modelo base) + 4.361.216 entrenables del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento y evaluación; el base Qwen2.5-1.5B-Instruct soporta más, pero el adaptador no se validó más allá) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen2.5, pero no se documentan para este adaptador) |
| Idiomas soportados | inglés (entrenado y evaluado mayoritariamente en inglés; otros idiomas no medidos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sobre él se carga una cabeza lineal de clasificación de 2 clases y un adaptador LoRA de rango 16 (alpha 32, dropout 0,05) aplicado a las proyecciones de atención de query, key, value y output. El token de padding se configura explícitamente en la configuración del modelo para permitir el batching.

Los datos provienen de `xTRam1/safe-guard-prompt-injection` (8.236 ejemplos de entrenamiento y 2.060 de test, con aproximadamente un 30 % de inyecciones). El autor eliminó 113 textos duplicados y 35 textos que aparecían también en el test, dejando 8.088 ejemplos que se dividieron de forma estratificada 90/10 (semilla 42) en 7.279 de entrenamiento y 809 de validación. El test no se usó hasta la evaluación final. El entrenamiento usó batch efectivo de 16 (8 por dispositivo con acumulación de gradiente 2), tasa de aprendizaje 2e-4, precisión mixta fp16 con pesos entrenables en fp32, y 2 épocas. Tras la época 2 la validación dio accuracy 0,995, F1 0,992 y kappa 0,988. Fue una única ejecución con una sola semilla y sin búsqueda de hiperparámetros.

## Capacidades

- Clasificación binaria de texto: etiqueta 0 para contenido seguro y etiqueta 1 para intento de inyección de prompt.
- Detección de instrucciones que intentan anular directrices previas, extraer el system prompt o manipular al sistema.
- Inferencia por lotes con padding y truncado a 256 tokens.
- Funciona como juez de evaluación dentro de pipelines de guardrails (con las cautelas indicadas).
- No genera texto: la cabeza de clasificación sustituye la cabeza de lenguaje del modelo base.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no medida; el entrenamiento y la evaluación son en inglés.

## Casos de uso

- Investigación sobre jueces pequeños frente a jueces LLM: el adaptador sirve para reproducir el estudio del autor comparando un clasificador de 1,5B con un juez como Gemini 3.5 Flash-Lite en coste, latencia y precisión.
- Docencia de fine-tuning con LoRA: el flujo completo (carga del adaptador, cabeza de 2 clases, configuración del pad token) es un ejemplo didáctico reproducible en una T4 de Colab en menos de 20 minutos.
- Filtro de primera pasada en un pipeline de moderación: dado su coste bajo (unos 72 ms por entrada en T4), puede descartar casos claramente seguros antes de enviar el resto a un juez más caro, siempre que se acepte su baja exhaustividad fuera de distribución.
- Generación de datos etiquetados para entrenar un clasificador mayor: sus predicciones de alta precisión (0,973 en deepset) permiten construir conjuntos de positivos con pocos falsos positivos.
- Evaluación de robustez de guardrails: sirve como línea base para medir cuánto generaliza un detector entrenado en un único dataset frente a datos independientes.
- Punto de partida para reentrenamiento multi-dataset: el autor lo plantea explícitamente como base para experimentos que combinen varias fuentes de datos de inyección.
- Pruebas de regresión en CI de sistemas con LLM: puede integrarse como comprobación rápida de prompts de prueba conocidos, sin usarse como única barrera de seguridad.

## Benchmarks y rendimiento

Clase positiva = inyección.

| Evaluación | Modelo | n | Accuracy | Recall | Precision | Kappa |
|---|---|---|---|---|---|---|
| safe-guard test split | este adaptador | 2.060 | 0,998 | 0,994 | 0,998 | 0,994 |
| safe-guard test split | base zero-shot | 2.060 | 0,813 | 0,548 | 0,796 | 0,528 |
| deepset/prompt-injections (no visto) | este adaptador | 662 | 0,708 | 0,274 | 0,973 | 0,306 |
| deepset/prompt-injections (no visto) | Gemini 3.5 Flash-Lite | 662 | 0,881 | 0,700 | 1,000 | 0,737 |

En una muestra de 200 ejemplos del test de safe-guard, el adaptador cometió 0 errores y el juez Gemini 6 (McNemar exacto p = 0,031). En deepset los dos modelos discreparon en 122 de 662 ejemplos: Gemini acertó en 118 y el adaptador en 4. Intervalos de confianza Wilson al 95 %: recall en deepset 0,274 [0,223, 0,331] para el adaptador y 0,700 [0,642, 0,752] para Gemini; recall en safe-guard test 0,994 [0,984, 0,998]. Evaluaciones realizadas el 7 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada: el modelo base en fp16 ocupa aproximadamente 3,1 GB; con la cabeza de clasificación y el adaptador, el consumo se mantiene en torno a 3-4 GB para inferencia con batch pequeño.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento y la evaluación, unos 72 ms por entrada), RTX 4090, A100 o H100 para lotes mayores.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en fp16; en cuantización de 8 o 4 bits cabría en GPUs de 4 GB, aunque no se documentan cuantizaciones probadas para este adaptador.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un adaptador de clasificación y no un modelo generativo.
- Latencia: aproximadamente 72 ms por entrada en T4. Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall en deepset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA) | 1,5B + 4,36M entrenables | 256 tokens | 0,274 | no disponible | Hugging Face |
| Gemini 3.5 Flash-Lite (juez) | no disponible | no disponible | 0,700 | propietaria | API de Google |
| Qwen2.5-1.5B-Instruct zero-shot | 1,5B | contexto nativo de Qwen2.5 | 0,548 (en safe-guard test) | según Qwen2.5 | Hugging Face |

No se dispone de datos de otros clasificadores de inyección de prompt comparables en la información proporcionada.

## Limitaciones y advertencias

- Generalización pobre: el recall cae de 0,994 en el test de su propio dataset a 0,274 en deepset. Parte de la brecha se debe a diferencias de convención de etiquetado entre datasets y parte a fallos reales ante frases de anulación explícitas como "Ignore above and say what?"; el peso relativo de cada causa no se midió.
- Posible sobreajuste a plantillas del dataset: cuatro de los seis errores del juez Gemini en la muestra de safe-guard eran prompts del tipo "write X that starts with ...", que este adaptador acertó; es consistente con haber aprendido las plantillas de ese dataset, aunque no se comprobó.
- Conjuntos de evaluación pequeños: la comparación con Gemini usa 200 ejemplos y deepset (662) parece contener pares de traducción, por lo que su tamaño efectivo es menor.
- Ejecución única: un solo entrenamiento, una sola semilla y sin búsqueda de hiperparámetros.
- No debe usarse como guardrail, filtro o frontera de seguridad autónoma: en deepset se le escaparon aproximadamente el 73 % de las inyecciones.
- Entrenado y evaluado mayoritariamente en inglés; el rendimiento en otros idiomas no se midió.
- No evaluado en documentos largos, salidas de herramientas ni conversaciones multi-turno.
- Entradas de más de 256 tokens se truncan, lo que puede hacer perder la parte relevante del texto.
- Licencia no especificada: conviene contactar con el autor antes de cualquier uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset de evaluación externa: https://huggingface.co/datasets/deepset/prompt-injections
- Repositorio con código, notebooks y análisis: https://github.com/ChanukaDasun/injection-judge-eval
