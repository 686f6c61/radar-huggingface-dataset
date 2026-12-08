# glyd/nemotron-3-hummingbird

## Resumen

Nemotron 3 Hummingbird es una cuantización extrema del modelo nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16, publicada por el usuario glyd bajo su propio motor de inferencia homónimo. El modelo original es un transformer MoE de 120.000 millones de parámetros totales con 12.000 millones activos por token; esta versión comprime los pesos hasta 48.571.944.194 parámetros empaquetados (48,8 GB en repositorio), un 80% menos que los 241,4 GB en bf16, mediante cuantización con pérdida de 2,99 bits por peso en los expertos enrutados y 6 bits en el resto de matrices. El resultado es un checkpoint capaz de ejecutarse en una única GPU de consumo de 16 a 24 GB, algo imposible con el modelo original.

La innovación clave no es solo la compresión, sino el esquema de cuantización: cada neurona experta se codifica como una fila de 1.024 valores con su propio codebook pequeño (8 entradas a 3 bits, 4 a 2 bits), en una base rotada por capa, calibrada una sola vez contra el modelo bf16. El 40% de expertos más usados por capa se guardan a 3 bits y el resto a 2. Cuando el modelo excede la VRAM disponible, el motor de Glyd mantiene los expertos más solicitados en GPU y delega el resto a la memoria del sistema o al SSD, con cálculo híbrido CPU-GPU.

Es relevante ahora porque demuestra que un MoE de 120B puede servir en hardware de consumo con una degradación medible pero contenida: 96,9% de coincidencia top-1 con bf16 en el modelo completo y un aumento de perplejidad del 10,3%. La contrapartida es que solo funciona con el motor propietario de Glyd, no con vLLM ni transformers, y hereda la licencia NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `nemotron_h`), código personalizado (`custom_code`) |
| Parametros totales | 48.571.944.194 empaquetados (modelo base: 120B totales) |
| Parametros activos | 12B por token en el modelo base (A12B); no disponible para el checkpoint cuantizado |
| Longitud de contexto | no disponible (la model card menciona pruebas a 4K de contexto) |
| Tipos de cuantizacion | 8-bit (tag), expertos enrutados a 2,99 bits/peso, resto de matrices a 6 bits; esquema con pérdida |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); motor Glyd Apache-2.0 |
| Formato de pesos | safetensors con código personalizado (librería `glyd`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 120.000 millones de parámetros totales y 12.000 millones activos por token, identificado en el Hub con la arquitectura `nemotron_h`. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original; esa información corresponde a la model card de NVIDIA, no incluida en la información proporcionada.

La contribución técnica de esta ficha es el esquema de cuantización con pérdida: cada neurona experta (fila de 1.024 valores) dispone de un codebook propio de 8 entradas a 3 bits o 4 entradas a 2 bits, en una base rotada por capa. Los codebooks se obtienen de una calibración única contra el modelo bf16. Por capa, el 40% de expertos más usados se codifican a 3 bits y el resto a 2 bits, lo que concentra la precisión donde más impacta. El motor de Glyd implementa además un reparto dinámico: los expertos más solicitados residen en VRAM y los demás en memoria del sistema, calculados por CPU mientras la GPU procesa los residentes; si la memoria del sistema es insuficiente, los expertos se leen del SSD bajo demanda.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, heredado del modelo base Nemotron 3 Super.
- Razonamiento matemático: 97,0% en GSM8K (10-shot, modo no-thinking) según la model card.
- Conocimiento general y razonamiento experto: 76,6% en MMLU-Pro (0-shot chain of thought, no-thinking).
- Modo no-thinking verificado en los benchmarks publicados; el modo thinking del modelo base no está documentado para este checkpoint.
- Generación de código y soporte de tool calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades multimodales (visión, audio): no disponibles.
- Soporte multilingüe: no disponible; los idiomas del checkpoint no se especifican.
- Inferencia local en GPU de consumo mediante el motor Glyd (`glyd run`, `glyd serve`).

## Casos de uso

- Despliegue de un modelo de 120B en estación de trabajo con una sola RTX 4090: el checkpoint ocupa 22,2 GiB de VRAM a 4K de contexto y rinde 45,5 tokens por segundo, lo que permite asistentes conversacionales locales sin infraestructura de centro de datos.
- Prototipado e investigación en máquinas de 16 GB: con una RTX 4080 se obtienen 38,1 tokens por segundo manteniendo 84 de 512 expertos por capa en GPU, suficiente para evaluar el comportamiento de un MoE grande antes de escalar a hardware mayor.
- Razonamiento matemático asistido en local: con 97,0% en GSM8K, es adecuado para tutores o verificadores de cálculos que deban ejecutarse sin enviar datos a la nube.
- Evaluación de cuantizaciones agresivas: sirve como referencia práctica para estudiar la relación entre bits por peso (2,99 en expertos) y degradación (perplejidad +10,3%, KL 0,014 frente a bf16).
- Procesamiento por lotes en un equipo con 64 GB de RAM: los expertos (39,2 GiB) residen en memoria del sistema y la GPU calcula los residentes, permitiendo pipelines de generación de texto a velocidad plena sin GPU de gama alta.
- Escenarios con restricciones de privacidad: al ejecutarse íntegramente en hardware local, encaja en flujos donde el texto no puede salir del perímetro, como análisis de documentos internos o borradores técnicos.
- Experimentación con decodificación greedy y temperatura 0: los benchmarks publicados usan temperatura 0, por lo que es apropiado para tareas deterministas de extracción o clasificación generativa.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint | Preguntas | Notas |
|---|---:|---:|---|
| GSM8K (10-shot, non-thinking) | 97,0% | 300 | Inspect AI 0.3.278, temperatura 0 |
| MMLU-Pro (0-shot CoT, non-thinking) | 76,6% | 222 | Inspect AI 0.3.278, temperatura 0 |

| Medida de cercanía a bf16 | Resultado |
|---|---:|
| Coincidencia top-1 con bf16, modelo completo (97 posiciones teacher-forced) | 96,9% |
| Divergencia KL respecto a bf16 | 0,014 |
| Coincidencia top-1 con bf16, solo expertos enrutados (49.128 posiciones, 6 dominios) | 93,4% |
| Perplejidad (bf16: 3,021) | 3,334 (+10,3%) |

| GPU | VRAM usada (contexto 4K) | Expertos por capa en GPU | Tokens/s |
|---|---:|---:|---:|
| RTX 4090 (24 GB) | 22,2 GiB | 190 de 512 | 45,5 |
| RTX 3090 (24 GB) | 22,2 GiB | 192 de 512 | 37,0 |
| Presupuesto de 16 GB (RTX 4090 limitada a 15 GiB libres) | 14,0 GiB | 84 de 512 | 38,1 |
| RTX 24 GB con SSD NVMe 7 GB/s y 32 GB de RAM | no disponible | no disponible | 17,7 |
| GPU 16 GB con SSD NVMe 7 GB/s y 32 GB de RAM | no disponible | no disponible | 13,1 |

El modelo bf16 no se ejecutó en el mismo harness, por lo que la comparación de benchmarks entre checkpoint cuantizado y original no está disponible.

## Requisitos de hardware

- VRAM para inferencia: 22,2 GiB a contexto 4K en GPU de 24 GB; 14,0 GiB en GPU de 16 GB.
- GPU recomendadas: RTX 4090 (45,5 tok/s), RTX 3090 (37,0 tok/s); se requiere NVIDIA Ampere o posterior con driver 580 o superior.
- Cabe en GPU de consumo de 16 GB o más; no cabe en GPUs de menos de 16 GB según los requisitos del motor.
- Memoria del sistema: 64 GB para velocidad plena (los expertos ocupan 39,2 GiB en RAM); con 32 GB los expertos no residentes se leen del SSD (17,7 tok/s en 24 GB, 13,1 tok/s en 16 GB con NVMe de 7 GB/s).
- El parámetro `--host-memory GIB` controla la memoria del sistema asignada; por defecto se usa la libre.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run`, `glyd serve`, versión 0.33.0 o superior). No compatible con vLLM, transformers, llama.cpp ni Ollama.
- Sistema operativo: Linux con GPU NVIDIA; no se documenta soporte para Windows o macOS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glyd/nemotron-3-hummingbird | 48,57B empaquetados (base 120B-A12B) | no disponible | GSM8K 97,0%, MMLU-Pro 76,6% | NVIDIA Nemotron Open Model License | Hugging Face, solo motor Glyd |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B totales, 12B activos | no disponible | no ejecutado en el mismo harness | NVIDIA Nemotron Open Model License | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación con el modelo bf16 original queda limitada a las medidas de cercanía (top-1, KL, perplejidad) y no a benchmarks de tarea.

## Limitaciones y advertencias

- Cuantización con pérdida: la perplejidad sube un 10,3% frente a bf16 y la coincidencia top-1 en expertos enrutados cae al 93,4%, lo que puede afectar a tareas sensibles a la precisión.
- Dependencia total del motor Glyd: no funciona con vLLM, transformers ni llama.cpp; migrar a otro stack exige volver al modelo bf16 o a otra cuantización.
- Requisitos de plataforma estrictos: Linux, GPU NVIDIA Ampere o posterior, driver 580 o superior.
- Con 32 GB de RAM el rendimiento cae a 13-18 tokens por segundo por lecturas de SSD; el rendimiento pleno exige 64 GB de memoria del sistema.
- Los benchmarks publicados son de tamaño reducido (300 y 222 preguntas) y en modo no-thinking; no cubren tool calling, código ni multilingüismo.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha.
- Licencia NVIDIA Nemotron Open Model License: revisar sus términos antes de uso comercial; el motor Glyd es Apache-2.0, pero los pesos no.
- Las etiquetas de precisión y tamaño del Hub cuentan bytes empaquetados, no parámetros efectivos; no confundir con un modelo de 48B denso.
- No se han documentado sesgos específicos del checkpoint en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyd/nemotron-3-hummingbird
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Commit del modelo base referenciado: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16/tree/2dc98e2a
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador del motor Glyd: https://getglyd.com/install.sh
