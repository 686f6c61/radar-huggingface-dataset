# Kalarislabs/Bujji-FP8

## Resumen

Bujji-FP8 es la versión cuantizada en MXFP8 de Bujji-26B-A4B-BF16, un modelo de decisión de pesos abiertos desarrollado por Kalaris Labs. A diferencia de un modelo generativo convencional, Bujji recibe un contexto, una pregunta y una lista de opciones, y devuelve la opción seleccionada junto con una probabilidad calibrada para cada alternativa en un único pase hacia delante, sin generar texto. Está pensado para actuar como router, puerta de control o clasificador delante de una aplicación, con probabilidades lo bastante fiables como para fijar un umbral y derivar los casos inciertos a un modelo mayor o a una persona.

El modelo se construye sobre una arquitectura Gemma 4 con mezcla de expertos (MoE) de 25.805.936.206 parámetros totales según los pesos en safetensors, y se distribuye como exportación solo de pesos con escalado por bloques. La cuantización mantiene 863 tensores (router y normas) en BF16 y cuantiza 150 pesos, con un error relativo máximo de dequantización de 0,0277 frente a una tolerancia de 0,08. Según el autor, la precisión en su suite de 12 conjuntos (2.260 ítems) es de 81,59 %, ligeramente superior al BF16 (81,42 %), con un tamaño en disco de 29 GB frente a 52 GB.

La relevancia actual del modelo está en su enfoque: separa la toma de decisiones rápida y calibrada (lo que el autor llama "system-1") de la generación de texto, lo que permite latencias de decenas de milisegundos y umbrales de confianza utilizables en producción. Está publicado bajo licencia Gemma y solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Gemma 4 |
| Parametros totales | 25.805.936.206 (según safetensors) |
| Parametros activos | 4B (según el sufijo A4B del checkpoint base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (e4m3fn, tamaño de bloque 32), solo pesos; existen variantes BF16 y NVFP4 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (11 shards, 26,98 GiB / 29 GB) |

## Arquitectura y entrenamiento

Bujji se basa en una arquitectura transformer con mezcla de expertos de tipo Gemma 4, con 25,8 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, según la nomenclatura del checkpoint base (26B-A4B). La versión FP8 es una exportación solo de pesos con cuantización MXFP8 de bloque 32: se cuantizan 150 pesos y se mantienen en BF16 863 tensores, incluidos el router y las normas. El informe de paridad (`quant_parity_report.json`) declara un error relativo máximo de dequantización de 0,0277 frente a una tolerancia de 0,08, y una huella SHA-256 de los pesos de `5eeb9b5e0a0a1e814a60bd4d652311d35b7f27e73e870b1d264834575dc02795`.

El entrenamiento se organiza en etapas: un ajuste supervisado (dataset `Kalarislabs/Bujji-Stage1-SFT`), una etapa de calibración (`Kalarislabs/Bujji-Stage1_5-Calibration`) y una etapa posterior con GRPO, de la que existe el checkpoint intermedio `Bujji-SFT-BF16`. La calibración de probabilidades proviene del propio entrenamiento: en el conjunto de retención, el error de calibración esperado (ECE) baja de 0,206 en el checkpoint inicial sin ajustar a 0,057, y en la suite de 12 conjuntos la versión FP8 alcanza 0,0827. La temperatura ajustada es T* = 0,981511, almacenada en `temperature_calibration.json`, y cambia la log-verosimilitud negativa solo un 0,02 %. El autor publica un informe técnico con el método y los resultados, incluidos los hallazgos desfavorables.

## Capacidades

- Toma de decisiones sobre un conjunto cerrado de opciones: devuelve la opción elegida y una probabilidad calibrada por opción en un único pase hacia delante, sin generación de texto.
- Clasificación y enrutamiento: puede actuar como router o puerta de control delante de una aplicación, con umbrales de confianza utilizables.
- Detección de inyección de prompts: 95,69 % de precisión en `deepset/prompt-injections` según el autor.
- Abstención en uso de herramientas: 78,5 % de precisión en el conjunto When2Call (formato de elección múltiple).
- Juicio de preferencias: 92,0 % de precisión en RewardBench.
- Evaluación como juez (llm-as-jev, según las etiquetas del autor) y calibración de probabilidades.
- Capacidades multimodales de entrada: las etiquetas incluyen `image-text-to-text`, aunque la model card no detalla su alcance.
- Soporte de tool calling y guardrails a nivel de decisión, según las etiquetas del autor.
- Idiomas: solo inglés declarado.

## Casos de uso

- Enrutamiento de consultas en producción: el modelo recibe la consulta y una lista de rutas posibles y devuelve la ruta con probabilidad calibrada; si la confianza queda por debajo del umbral, la consulta se deriva a un modelo mayor. Es adecuado por su latencia de 22,25 ms en mediana con vLLM FP8.
- Puerta de seguridad y guardrails: clasifica si una entrada contiene un intento de inyección de prompts (95,69 % de precisión declarada) antes de pasarla al modelo generativo, con la ventaja de no generar texto y ser barato de ejecutar en cada petición.
- Decisión de invocar herramientas: decide si procede llamar a una herramienta o abstenerse (78,5 % en When2Call), lo que permite filtrar llamadas innecesarias en agentes y reducir coste y latencia.
- Clasificación de tickets y correos: dado un mensaje y un conjunto de categorías, devuelve la categoría y su probabilidad, lo que permite priorizar y derivar casos ambiguos a revisión humana.
- Evaluación automática de respuestas: como juez de preferencias (92,0 % en RewardBench), puede puntuar pares de respuestas en pipelines de evaluación o de RLHF sin generar texto.
- Filtrado previo en pipelines de datos: clasifica pares contexto-pregunta-opciones a gran escala para etiquetar o descartar ejemplos antes de un entrenamiento, con un coste por ítem muy inferior al de un modelo generativo.
- Control de calidad con umbral de confianza: en cualquier flujo donde haya que aceptar o rechazar automáticamente una decisión, las probabilidades calibradas (ECE 0,0827 en la suite de 12 conjuntos) permiten fijar el umbral y medir la tasa de derivación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Toma de decisiones | DecideBench (258 items) | Item accuracy | 88,76 % |
| Toma de decisiones | OpenDecisions | Accuracy | 97,5 % |
| Abstencion en uso de herramientas | When2Call (mcq) | Accuracy | 78,5 % |
| Deteccion de inyeccion de prompts | deepset/prompt-injections | Accuracy | 95,69 % |
| Juicio de preferencias | RewardBench | Accuracy | 92,0 % |

Comparativa interna de versiones publicada por el autor (suite de 12 conjuntos, 2.260 ítems):

| Version | Formato | Pesos | Precision 12 suites | Flip-rate | ECE |
|---|---|---:|---:|---:|---:|
| Bujji-FP8 | MXFP8 | 29 GB | 81,59 % | 3,33 % | 0,0827 |
| Bujji-26B-A4B-BF16 | BF16 | 52 GB | 81,42 % | 5,83 % | 0,0867 |
| Bujji-NVFP4 | NVFP4 | 18 GB | 80,58 % | 5,00 % | 0,0909 |
| Bujji-SFT-BF16 | BF16 | 52 GB | no ejecutado | no ejecutado | no ejecutado |

Latencia declarada en una RTX PRO 6000: 22,25 ms de mediana por petición individual con vLLM FP8 y 33,48 ms con BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 29 GB de pesos en FP8, más overhead de activaciones y caché KV; la variante NVFP4 ocupa 18 GB y la BF16, 52 GB.
- GPU recomendadas: RTX PRO 6000 (mediciones del autor), A100 80 GB, H100 80 GB, L40S 48 GB.
- Cabe en GPU de consumo de gama alta con 32 GB o más (por ejemplo, RTX 5090) en FP8; en 24 GB no cabe la variante FP8 completa y habría que recurrir a NVFP4 o a descarga parcial de capas.
- Opciones de despliegue: vLLM (soporte FP8 citado por el autor), transformers con safetensors; no se mencionan GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,25 ms de mediana por petición con vLLM FP8 en una RTX PRO 6000; el autor no publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision 12 suites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bujji-FP8 | 25,8B totales / ~4B activos | no disponible | 81,59 % | gemma | Hugging Face |
| Bujji-26B-A4B-BF16 | 25,8B totales / ~4B activos | no disponible | 81,42 % | gemma | Hugging Face |
| Bujji-NVFP4 | 25,8B totales / ~4B activos | no disponible | 80,58 % | gemma | Hugging Face |

No se dispone de datos en la información proporcionada para comparar con modelos de decisión o routers de otros desarrolladores.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no está publicada, lo que impide planificar casos con contextos largos.
- No es un modelo generativo: no produce texto libre, solo selecciona entre opciones dadas y devuelve probabilidades; usarlo fuera de ese formato no es su propósito.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- La abstención en uso de herramientas es el punto más débil de la tabla publicada (78,5 %), por lo que conviene validar ese umbral con datos propios antes de confiar en él.
- Riesgo de alucinación en el sentido de elegir una opción con alta confianza cuando ninguna es correcta; la calibración mitiga pero no elimina este caso, y conviene mantener un umbral de derivación.
- Licencia Gemma: revisar sus términos antes de uso comercial, ya que impone condiciones específicas de redistribución y uso aceptable.
- El checkpoint está cuantizado solo en pesos; el router y las normas permanecen en BF16, lo que exige soporte de MXFP8 con escalado por bloques en el runtime de inferencia.
- La fecha de creación del repositorio (2026-12-03) y las descargas (57) indican un modelo muy reciente y con poca adopción, por lo que la evidencia externa es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-FP8
- Checkpoint base BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Variante NVFP4: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Checkpoint SFT: https://huggingface.co/Kalarislabs/Bujji-SFT-BF16
- Model hub de Bujji: https://huggingface.co/Kalarislabs/Bujji
- Informe técnico: https://huggingface.co/Kalarislabs/Bujji/blob/main/Bujji_Technical_Report.pdf
- Repositorio GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Sitio de Kalaris Labs: https://kalarislabs.com
- Dataset SFT: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1-SFT
- Dataset de calibración: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1_5-Calibration
- Dataset de evaluación: https://huggingface.co/datasets/Kalarislabs/Bujji-LiveEval-2026
- DecideBench: https://huggingface.co/datasets/choyiny/decidebench
- OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
- RewardBench: https://huggingface.co/datasets/allenai/reward-bench
