# Kalarislabs/Bujji-NVFP4

## Resumen

Bujji-NVFP4 es la versión cuantizada en NVFP4 de Bujji, un modelo de decisión de pesos abiertos desarrollado por Kalaris Labs. A diferencia de un LLM generativo al uso, Bujji recibe un contexto, una pregunta y una lista de opciones, y devuelve la opción elegida junto con una probabilidad calibrada para cada alternativa, todo ello en un único forward pass y sin generar texto. Está pensado para actuar como router, puerta de control (gate) o clasificador delante de una aplicación, con latencias lo bastante bajas como para integrarse en línea.

El modelo se construye sobre una arquitectura de mezcla de expertos (MoE) de tipo Gemma 4, con 26 000 millones de parámetros totales y 4 000 millones activos (según la nomenclatura A4B del checkpoint base Bujji-26B-A4B-BF16). Esta exportación NVFP4 conserva únicamente los pesos cuantizados en formato e2m1 con bloques de 16, dejando en BF16 el router, las normas y otros 863 tensores, y ocupa 16,78 GiB en disco (18 GB) repartidos en 11 shards.

La relevancia de esta versión concreta es doble: por un lado, reduce el peso del checkpoint BF16 (52 GB) a 18 GB con una pérdida de precisión de solo 0,84 puntos porcentuales en el benchmark interno de 12 suites (2 260 ítems); por otro, mantiene la calibración de probabilidades que es la seña de identidad del modelo, con un ECE de 0,0909 en esta variante. Está publicada bajo licencia Gemma y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Gemma 4, transformer con router |
| Parametros totales | 14 119 310 926 (segun safetensors); el autor declara 26B en la model card |
| Parametros activos | 4B (nomenclatura A4B del checkpoint base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (e2m1, block size 16, weights-only); router, normas y 863 tensores en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (11 shards, 16,78 GiB en disco) |

## Arquitectura y entrenamiento

Bujji es un modelo de decisión construido sobre un backbone MoE de la familia Gemma 4. En lugar de generar texto token a token, expone una cabeza de decisión que puntúa cada opción propuesta en el prompt y produce una distribución de probabilidad calibrada sobre ellas en un solo forward pass. El checkpoint base es Bujji-26B-A4B-BF16, con 26 000 millones de parámetros totales y 4 000 millones activos, entrenado en dos etapas: un SFT inicial (dataset Bujji-Stage1-SFT) seguido de una etapa de calibración (Bujji-Stage1_5-Calibration) y, según la model card, un ajuste con GRPO tras el SFT. Existe además un checkpoint intermedio, Bujji-SFT-BF16, que corresponde solo a la etapa supervisada.

La innovación principal es la calibración obtenida durante el entrenamiento: en el conjunto de validación, el error de calibración esperado (ECE) baja de 0,206 en el checkpoint inicial sin ajustar a 0,057 tras el entrenamiento. La temperatura ajustada T* = 0,981511 (en `temperature_calibration.json`) está muy cerca de 1 y solo altera la log-verosimilitud negativa en un 0,02 %. Esta versión NVFP4 aplica cuantización por bloques de tamaño 16 en formato e2m1 sobre 150 pesos, manteniendo en BF16 el router y las normas; el informe de paridad (`quant_parity_report.json`) declara un error relativo máximo de desquantización de 0,0957 frente a una tolerancia de 0,25, y una fingerprint SHA-256 de los pesos: `9b5690dfcd8ca355a98c1e62435b6db80116092562c78d9de3815db0c6fd9374`.

## Capacidades

- Clasificación y decisión entre opciones: devuelve la opción elegida y una probabilidad calibrada por opción en un único forward pass, sin generación de texto.
- Calibración de probabilidades: permite fijar umbrales de confianza y derivar casos inciertos a un modelo mayor o a revisión humana.
- Routing y gating: pensado para enrutar peticiones, activar guardarraíles o decidir si se invoca una herramienta.
- Detección de inyección de prompt (prompt-injection).
- Abstención en uso de herramientas (tool-use abstention): decide cuándo no llamar a una herramienta.
- Juicio de preferencias (preference judgement), útil para evaluar respuestas.
- Procesamiento de imagen y texto: los tags incluyen `image-text-to-text`, aunque la model card no detalla las capacidades multimodales.
- No se declara soporte de tool calling generativo, agentes multi-paso ni modo thinking; su rol es de decisión, no de generación.

## Casos de uso

- Router de peticiones en producción: dado un contexto y un conjunto de rutas posibles (por ejemplo, modelos o endpoints), el modelo elige la ruta y devuelve la probabilidad asociada; con umbrales calibrados se pueden derivar los casos dudosos a un LLM mayor.
- Guardarraíl de entrada: clasificar prompts como seguros o sospechosos de inyección antes de pasarlos al modelo principal, aprovechando su accuracy de 94,83 % en deepset/prompt-injections.
- Decisión de invocación de herramientas: determinar si una consulta requiere llamar a una API o puede responderse sin herramienta, usando la métrica de abstención en When2Call (75 %).
- Evaluación automática de respuestas: juicio de preferencias entre dos salidas candidatas para pipelines de evaluación o RLHF, con la ventaja de que la probabilidad calibrada permite ponderar la confianza del juicio.
- Triaje de atención al cliente: clasificar tickets en categorías o decidir si escalan a un humano, con probabilidades que permiten fijar el umbral de escalado.
- Moderación y filtrado por lotes: al no generar texto y ejecutarse en un solo forward pass, es adecuado para clasificar grandes volúmenes de peticiones con baja latencia (22,25 ms de mediana con vLLM FP8 en una RTX PRO 6000 según el autor).
- Enrutamiento en sistemas multiagente: seleccionar qué agente o herramienta debe atender una consulta dentro de un orquestador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Decision making | DecideBench (258 items) | Item accuracy | 85,66 % |
| Decision making | OpenDecisions | Accuracy | 97,00 % |
| Tool-use abstention | When2Call (mcq) | Accuracy | 75,00 % |
| Prompt-injection detection | deepset/prompt-injections | Accuracy | 94,83 % |
| Preference judgement | RewardBench | Accuracy | 90,50 % |

Comparativa interna de versiones del propio modelo (benchmark de 12 suites, 2 260 ítems; menor es mejor en flip-rate y ECE):

| Version | Formato | Pesos | Accuracy 12 suites | Flip-rate | ECE |
|---|---|---:|---:|---:|---:|
| Bujji-FP8 | MXFP8 | 29 GB | 81,59 % | 3,33 % | 0,0827 |
| Bujji-26B-A4B-BF16 | BF16 | 52 GB | 81,42 % | 5,83 % | 0,0867 |
| Bujji-NVFP4 | NVFP4 | 18 GB | 80,58 % | 5,00 % | 0,0909 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 16,78 GiB en disco; en inferencia conviene prever al menos 18-20 GB de VRAM para pesos y buffers, aunque la cifra exacta depende del motor y del tamaño de lote.
- GPU recomendadas: el autor reporta latencias en una RTX PRO 6000; por memoria, cabe en GPUs de 24 GB o más (RTX 4090, L40S, A10G de 24 GB, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más; en 16 GB no es viable sin cuantización adicional.
- Despliegue: el tag `vllm` y la mención a serving FP8 sugieren soporte en vLLM; también es compatible con transformers. No se documenta soporte de llama.cpp ni Ollama para este formato NVFP4.
- Latencia: 22,25 ms de mediana por petición con vLLM FP8 y 33,48 ms con BF16 en una RTX PRO 6000 (datos del autor). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bujji-NVFP4 | 26B totales / 4B activos | no disponible | NVFP4 | gemma | Version mas pequena (18 GB), accuracy 80,58 % en 12 suites |
| Bujji-FP8 | 26B totales / 4B activos | no disponible | MXFP8 | gemma | 29 GB, accuracy 81,59 %, ECE 0,0827 |
| Bujji-26B-A4B-BF16 | 26B totales / 4B activos | no disponible | BF16 | gemma | 52 GB, referencia y fine-tuning, accuracy 81,42 % |

No se dispone de datos de benchmarks frente a modelos de decisión o clasificadores de terceros en la información proporcionada; la comparativa se limita a las variantes del propio Bujji.

## Limitaciones y advertencias

- Solo declara inglés; no hay evidencia de rendimiento multilingüe.
- Es un modelo de decisión, no un generador: no produce texto libre ni se documenta soporte de agentes multi-paso o tool calling generativo.
- Riesgo de alucinación en el sentido de asignar alta probabilidad a opciones incorrectas; la calibración mitiga pero no elimina este riesgo, y el ECE de esta variante (0,0909) es peor que el de FP8 (0,0827) y BF16 (0,0867).
- La cuantización NVFP4 introduce una pérdida de 0,84 puntos de accuracy frente a BF16 y un error máximo de desquantización de 0,0957; conviene validar en el dominio propio antes de producción.
- Licencia Gemma: sujeta a los términos de uso de Gemma, que imponen restricciones y obligaciones específicas para uso comercial; revisar antes de desplegar.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Discrepancia entre los parámetros declarados en la model card (26B) y los del safetensors (14,1B); conviene contrastar con el checkpoint base antes de dimensionar infraestructura.
- No se documenta la longitud de contexto soportada, lo que limita la planificación de casos con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Model hub de Bujji: https://huggingface.co/Kalarislabs/Bujji
- Checkpoint base BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Version FP8: https://huggingface.co/Kalarislabs/Bujji-FP8
- Checkpoint SFT: https://huggingface.co/Kalarislabs/Bujji-SFT-BF16
- Informe tecnico: https://huggingface.co/Kalarislabs/Bujji/blob/main/Bujji_Technical_Report.pdf
- GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Web de Kalaris Labs: https://kalarislabs.com
