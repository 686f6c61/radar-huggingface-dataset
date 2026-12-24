# gdm32569/loopwise-qwen2.5-3b

## Resumen

loopwise-qwen2.5-3b es un adaptador desarrollado por el usuario gdm32569 que convierte el modelo base Qwen/Qwen2.5-3B en un transformer con bucles ("looped transformer") mediante profundidad recurrente y compartición de pesos. En concreto, mantiene las primeras 14 capas y las últimas 12 del original y sustituye las 10 capas intermedias por un núcleo compartido de 2 capas que se ejecuta 5 veces, reduciendo el total de parámetros de 3085,9 M a 2511,0 M (un 19 % menos).

El resultado es un artefacto de investigación que prioriza la eficiencia paramétrica sobre la calidad: obtiene una perplejidad de 12,47 en WikiText-2 frente a 10,44 del original (un 19 % peor) con 5 iteraciones. El número de iteraciones (`num_iters`) es configurable en inferencia, lo que permite intercambiar calidad por velocidad. Requiere la librería `loopwise` (no carga con `peft` ni con `transformers` por sí solo) y se distribuye bajo la Qwen Research License, solo para uso no comercial.

Es relevante como ejemplo reproducible de destilación y profundidad recurrente sobre un modelo abierto, entrenado íntegramente en una única NVIDIA T4 del nivel gratuito de Kaggle, y porque cuantifica empíricamente el compromiso entre parámetros, perplejidad y latencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped): 14 capas iniciales + núcleo compartido de 2 capas ejecutado 5 veces + 12 capas finales |
| Parametros totales | 2511,0 M (frente a 3085,9 M del Qwen2.5-3B original) |
| Parametros activos | No es MoE; el núcleo de 2 capas se reutiliza en 5 iteraciones |
| Longitud de contexto | No disponible (evaluado con secuencias de 512 tokens) |
| Tipos de cuantizacion | No disponible (evaluado en fp16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License Agreement (uso no comercial: investigación o evaluación) |
| Formato de pesos | Parámetros del bucle en el repositorio (167 MB); pesos base descargados de Qwen/Qwen2.5-3B |

## Arquitectura y entrenamiento

El adaptador transforma Qwen2.5-3B en un modelo de profundidad recurrente: las 10 capas intermedias se reemplazan por un núcleo compartido de 2 capas que se aplica 5 veces. El núcleo se inicializa como la media de las capas que sustituye y permanece congelado durante el entrenamiento. Solo se entrenan los parámetros del bucle: una LoRA de rango 64 por iteración y una inyección de entrada con compuerta ("gated input injection"). El método se apoya en trabajos previos, principalmente Relaxed Recursive Transformers (arXiv:2410.20672).

El entrenamiento es una destilación desde el Qwen2.5-3B original con tres componentes de pérdida: destilación de logits, destilación de trayectoria de estados ocultos y una pérdida de modelado de lenguaje con peso 0,1. Se usó el split de entrenamiento de `wikitext-103-raw-v1` (Salesforce/wikitext), 1000 pasos con lotes de 32 secuencias de 512 tokens, en fp16 sobre una NVIDIA T4 (16 GB, nivel gratuito de Kaggle).

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-3B.
- Ajuste del número de iteraciones del bucle en inferencia (`num_iters`), lo que permite elegir entre mayor velocidad (1 iteración) o menor perplejidad (5 iteraciones).
- Es un modelo base, no un modelo de chat: no está alineado para diálogo.
- No se han evaluado capacidades de código, matemáticas, tool calling, agentes ni multilingüismo; el autor indica explícitamente que esos dominios no se han medido.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.

## Casos de uso

- Investigación sobre profundidad recurrente y compartición de pesos: sirve como referencia reproducible para estudiar el compromiso entre número de parámetros y perplejidad en transformers con bucles.
- Experimentos de destilación con LoRA por iteración: permite analizar cómo se comporta una LoRA distinta por paso del bucle sobre un núcleo congelado.
- Evaluación de eficiencia en hardware limitado: con 4,78 GB de pico de memoria en fp16 cabe en GPUs de 8 GB, lo que facilita reproducir experimentos en equipos de consumo.
- Pruebas de latencia ajustable: el parámetro `num_iters` permite medir el coste por token de cada iteración adicional (43,4 ms con 1 iteración frente a 63,1 ms con 5, medidos en T4).
- Prototipado de modelos de lenguaje en inglés sobre texto enciclopédico: el adaptador está entrenado y evaluado en Wikipedia, por lo que es adecuado para tareas de modelado de lenguaje en ese dominio.
- Base para líneas de trabajo futuras: al liberar el núcleo y las LoRAs del bucle, otros investigadores pueden partir de este adaptador para explorar variantes de entrenamiento o de número de iteraciones.

## Benchmarks y rendimiento

Perplejidad de test en WikiText-2 sobre 100k tokens, longitud de secuencia 512, fp16, medido en una NVIDIA T4 (16 GB, nivel gratuito de Kaggle). Las perplejidades se reprodujeron en una NVIDIA RTX 2070 SUPER (8 GB), también en fp16.

| Modelo | Parámetros | Perplejidad | ms por token generado | Memoria GPU pico |
|---|---|---|---|---|
| Qwen2.5-3B (original) | 3085,9 M | 10,44 | 51,6 | 5,87 GB |
| Este adaptador, 1 iteración | 2511,0 M | 13,27 | 43,4 | 4,78 GB |
| Este adaptador, 3 iteraciones | 2511,0 M | 12,63 | 53,3 | 4,78 GB |
| Este adaptador, 5 iteraciones | 2511,0 M | 12,47 | 63,1 | 4,78 GB |

No hay resultados de benchmarks downstream (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM en fp16: pico de 4,78 GB para el adaptador, frente a 5,87 GB del Qwen2.5-3B original (medido en T4).
- Cabe en GPU de consumo: verificado en NVIDIA RTX 2070 SUPER (8 GB) y en NVIDIA T4 (16 GB); también debería caber en GPUs de 8 GB o más con fp16.
- GPU recomendadas: NVIDIA T4 o RTX 2070 SUPER como mínimo verificado; no hay datos para A100, H100 o RTX 4090.
- Despliegue: requiere la librería `loopwise` (PyPI y GitHub); no carga con `peft` ni con `transformers` por sí solo. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia: 43,4 ms por token con 1 iteración, 53,3 ms con 3 y 63,1 ms con 5 (T4, fp16); el original tarda 51,6 ms por token.
- El repositorio del adaptador ocupa 0,2 GB; los pesos base se descargan aparte desde Qwen/Qwen2.5-3B.

## Comparativa con modelos similares

| Modelo | Parámetros | Perplejidad WikiText-2 | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-3B (original) | 3085,9 M | 10,44 | Qwen Research License (no comercial) | Modelo base completo, 51,6 ms/token en T4 |
| loopwise-qwen2.5-3b, 5 iteraciones | 2511,0 M | 12,47 | Qwen Research License (no comercial) | 19 % menos parámetros, 19 % más perplejidad, 63,1 ms/token |
| loopwise-qwen2.5-3b, 1 iteración | 2511,0 M | 13,27 | Qwen Research License (no comercial) | Más rápido que el original (43,4 ms/token) con 27 % más perplejidad |

No se dispone de datos de otros adaptadores looped o de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Una sola ejecución de entrenamiento: no hay estimación de la variabilidad de los resultados si se repite el entrenamiento.
- Solo perplejidad en dominio: entrenado y evaluado en texto de Wikipedia en inglés; no se han medido otros dominios, idiomas ni código.
- Es un modelo base, no de chat; hereda los sesgos y limitaciones de Qwen2.5-3B.
- No se ha realizado evaluación de seguridad.
- Licencia restrictiva: Qwen Research License, solo uso no comercial (investigación o evaluación); el uso comercial requiere licencia de Alibaba Cloud.
- El adaptador no es un producto oficial de Qwen ni de Alibaba Cloud.
- Dependencia de una librería específica (`loopwise`), no compatible con el flujo estándar de `transformers` + `peft`.
- La calidad empeora con respecto al modelo original (19 % más de perplejidad con 5 iteraciones) y la latencia es mayor en esa configuración.
- Riesgo de alucinación inherente a un modelo base de 3B sin alineación, aunque no se han publicado métricas al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdm32569/loopwise-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Librería loopwise en GitHub: https://github.com/demartinogiuseppe/loopwise
- Librería loopwise en PyPI: https://pypi.org/project/loopwise/
- Artículo Relaxed Recursive Transformers: https://arxiv.org/abs/2410.20672
- Artículo Pointer Sentinel Mixture Models (WikiText): https://arxiv.org/abs/1609.07843
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
