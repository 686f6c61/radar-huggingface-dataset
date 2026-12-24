# Arko007/Zenyx-V3-Base

## Resumen

Zenyx V3 Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 1.500 millones de parámetros, desarrollado por el usuario Arko007 y publicado en Hugging Face bajo licencia Apache 2.0. Está implementado desde cero en JAX/Flax y entrenado sobre TPU v5e-8, con el objetivo declarado de ofrecer inferencia de baja latencia y alto rendimiento en un tamaño reducido.

Se trata de un modelo base (pretrained), no ajustado por instrucciones: completa texto a partir de un prefijo en lugar de seguir peticiones conversacionales. El entrenamiento continúa en curso; el último checkpoint evaluado es el step 123.800 (98.400 millones de tokens vistos), y el autor indica que publicará variantes con SFT y formato chat más adelante.

Su relevancia actual reside en su carácter experimental y en su implementación nativa en JAX/Flax, poco habitual en modelos abiertos de este tamaño, además de incorporar un router MoE con 12 expertos enrutados y 1 compartido, y una torre de visión experimental en los checkpoints recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts disperso (12 expertos enrutados + 1 compartido, top-2 por token), implementado en JAX/Flax |
| Parametros totales | 1.500 millones (según la model card) |
| Parametros activos | 2 expertos enrutados activos por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (las evaluaciones se hicieron en fp16 y bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Flax/JAX (`params`, incluido `params["vision"]` en los checkpoints recientes); no se mencionan GGUF ni safetensors |
| Tamaño del repositorio | 673,7 GB |
| Biblioteca | JAX / Flax (`library_name: jax`) |
| Pipeline | text-generation |
| Hardware de entrenamiento | TPU v5e-8 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa con 12 expertos enrutados más 1 experto compartido, activando exactamente 2 expertos enrutados por token. El router es una compuerta softmax top-2 con ruido gaussiano de exploración durante el entrenamiento (desviación estándar 0,1), factor de capacidad de experto de 1,5 y pérdidas de balanceo de carga y z-loss del router. En las pruebas más recientes se usó un factor de capacidad de 6,0 para evitar que el router descartase tokens.

El entrenamiento se realizó sobre TPU v5e-8 y sigue en progreso: el checkpoint más reciente evaluado corresponde al step 123.800, con 98.400 millones de tokens vistos; las tablas completas de benchmarks se midieron en el step 107.200 (81.000 millones de tokens). Los checkpoints recientes incluyen además una torre de visión experimental (`params["vision"]`) entrenada junto al modelo de texto, aunque `modeling_zenyx_v3.py` solo ejecuta el modelo de texto y la torre de visión no ha sido evaluada. No se menciona el uso de RLHF ni DPO; al ser un modelo base, no hay fase de alineación reportada.

## Capacidades

- Generación de texto por continuación de prefijo (modelo base, no sigue instrucciones).
- Evaluado en tareas de conocimiento y razonamiento en formato de elección múltiple y probabilidad de log-verosimilitud: SciQ, ARC-Easy, ARC-Challenge, LAMBADA y un conjunto interno Zenyx-Fact1000.
- Capacidad aritmética muy limitada y reportada como inestable entre checkpoints.
- Modelado de lenguaje evaluado en 22 dominios del Pile (bits per byte).
- Torre de visión experimental presente en los parámetros, sin evaluación publicada.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no disponible (al ser un modelo base sin SFT).
- Capacidades multilingües: solo inglés.
- No se mencionan capacidades de audio ni de decodificación especulativa.

## Casos de uso

- Investigación sobre arquitecturas MoE en JAX/Flax: el modelo, con su router top-2 y configuración de capacidad de experto documentada, sirve como banco de pruebas reproducible para estudiar balanceo de carga y estabilidad del router, en particular por los cambios de factor de capacidad entre 1,5 y 6,0.
- Experimentos de continuación de texto controlada: al ser un modelo base, es adecuado para generar continuaciones de prefijos en tareas de evaluación probabilística (scoring por log-verosimilitud), como los benchmarks ARC, SciQ o LAMBADA que reporta el autor.
- Punto de partida para fine-tuning (SFT): al publicarse con licencia Apache 2.0 y pesos Flax, equipos que trabajen en el ecosistema JAX pueden aplicarle SFT propio para instrucciones o dominios concretos sin restricciones de licencia comercial.
- Modelado de lenguaje en dominios del Pile: con 0,9782 bits per byte en 22 dominios en el step 123.800, puede emplearse como referencia interna para medir mejoras de entrenamiento continuo, comparando checkpoints con la misma metodología.
- Investigación multimodal experimental: la torre de visión presente en los params permite explorar prototipos que combinen el modelo de texto con entrada visual, aunque sin métricas publicadas que respalden su calidad.
- Evaluación de escalado de tráfico con MoE: la configuración top-2 con 12 expertos enrutados y un compartido permite estudiar compromisos latencia-rendimiento en despliegues que necesiten inferencia de baja latencia en modelos de 1,5B.
- Referencia para replicabilidad: la model card documenta con detalle los protocolos de evaluación (varios conjuntos de ajustes, intervalos de confianza y sets completos como LAMBADA con 5.153 elementos), lo que facilita reproducir y auditar resultados.

## Benchmarks y rendimiento

Los resultados publicados corresponden a distintas versiones del protocolo y el autor advierte explícitamente de que no deben compararse entre tablas. Se muestran a continuación los dos conjuntos más recientes.

Tabla de evaluación core en el step 123.800 (un T4, conjuntos de validación en SciQ y ARC, factor de capacidad 6,0):

| Benchmark | step 123.000 | step 123.400 | step 123.800 | n |
|---|---|---|---|---|
| SciQ (`acc` / `acc_norm`) | 84,2 / 79,3 | 83,8 / 80,0 | 82,6 / 78,8 | 1.000 |
| ARC-Easy (`acc` / `acc_norm`) | 52,8 / 42,1 | 54,6 / 43,7 | 51,2 / 41,2 | 570 |
| ARC-Challenge (`acc` / `acc_norm`) | 25,1 / 27,8 | 21,7 / 25,1 | 23,4 / 27,4 | 299 |
| Zenyx-Fact1000 (sin ítems aritméticos) | 83,0 (80,9) | 85,1 (82,8) | 85,0 (82,7) | 1.000 |
| LAMBADA accuracy | 33,09 | 32,95 | 32,25 | 5.153 |
| Pile, bits per byte (22 dominios, menor es mejor) | 0,9834 | no ejecutado | 0,9782 | - |

El error estándar aproximado es de 1,2 puntos en SciQ y Fact1000, 2,1 en ARC-Easy, 2,4 en ARC-Challenge y 0,65 en LAMBADA.

Tabla de evaluación core en el step 112.000, protocolo 0-shot con conjuntos completos (T4 de Colab):

| Benchmark | step 112.000 | step 111.200 | step 107.200 | n |
|---|---|---|---|---|
| ARC-Easy (`acc` / `acc_norm`) | 51,73 % ± 1,03 / 47,01 % | 50,84 % / 46,21 % | 52,15 % / 46,89 % | 2.376 |
| ARC-Challenge (`acc` / `acc_norm`) | 23,98 % ± 1,25 / 27,90 % | 23,04 % / 26,02 % | 22,78 % / 26,28 % | 1.172 |
| SciQ (`acc` / `acc_norm`) | 79,70 % ± 1,27 / 71,70 % | 80,00 % / 71,30 % | 80,30 % / 72,50 % | 1.000 |
| Zenyx-Fact1000 | 80,2 % (IC 95 %: 77,6–82,6) | 79,3 % (76,7–81,7) | 81,1 % (78,6–83,4) | 1.000 |
| Aritmética, 14.000 problemas generados | 2,18 % | 3,54 % | 5,31 % | 14.000 |

En el step 112.000, el desglose aritmético por operación fue: suma de 2 dígitos 4,20 %, resta de 2 dígitos 9,35 %, multiplicación de 2 dígitos 1,70 % y 0,00 % en todas las operaciones de 3, 4 y 5 dígitos. El autor señala que la aritmética es inestable entre checkpoints (0,12 % en el step 96.800, 5,31 % en el 107.200, 3,54 % en el 111.200 y 2,18 % en el 112.000) y que con tres ejemplos resueltos en el prompt sube hasta el 15,86 % en el step 111.200.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) fuera de los conjuntos citados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,5B parámetros totales, en fp16 rondaría los 3 GB de pesos, pero el tamaño del repositorio (673,7 GB) indica que este incluye múltiples checkpoints.
- Las evaluaciones publicadas se ejecutaron en GPU T4 (Kaggle y Google Colab) en fp16; el autor también menciona bf16 nativo.
- GPU recomendadas: no especificadas. Por tamaño, el modelo debería caber en GPU de consumo actuales, aunque no hay datos oficiales de requisitos de memoria ni de compatibilidad.
- Opciones de despliegue: la model card solo menciona la librería JAX/Flax y `modeling_zenyx_v3.py` para el modelo de texto; no se reporta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Zenyx V3 Base | 1,5B (MoE, top-2 de 12+1 expertos) | no disponible | Apache 2.0 | Base, entrenamiento en curso |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada; la comparativa queda pendiente de datos de terceros.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue órdenes ni mantiene conversaciones; debe usarse con prefijos de continuación.
- El entrenamiento está en progreso: las métricas fluctúan entre checkpoints (por ejemplo, la aritmética oscila entre 0,12 % y 5,31 %) y el autor recomienda no comparar tablas medidas con protocolos distintos.
- El rendimiento aritmético es muy bajo en formatos de prompt simples (2,18 % en el step 112.000), con 0,00 % en operaciones de 3 a 5 dígitos.
- Los resultados en LAMBADA (32,25 % de accuracy en el step 123.800) y ARC-Challenge (23,4 % de `acc`) son bajos y sugieren capacidades de razonamiento limitadas.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La torre de visión incluida en los parámetros no está evaluada y `modeling_zenyx_v3.py` no la ejecuta; no debe asumirse soporte visual funcional.
- El repositorio ocupa 673,7 GB, lo que implica descargas muy pesadas si solo se necesita un checkpoint.
- Licencia Apache 2.0: permite uso comercial, siempre que se respeten sus condiciones de atribución y avisos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base pequeño y en entrenamiento, debe tratarse con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Arko007/Zenyx-V3-Base
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
