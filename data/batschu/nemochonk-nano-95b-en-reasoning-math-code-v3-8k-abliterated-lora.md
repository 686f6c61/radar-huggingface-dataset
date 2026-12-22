# batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-Abliterated-LoRA

## Resumen

NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-Abliterated-LoRA es un adaptador LoRA de ajuste fino sobre el checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura MoE (mezcla de expertos) de 95.000 millones de parametros totales y 7.000 millones activos. El adaptador lo publica el usuario batschu en Hugging Face y esta especializado en razonamiento matematico, programacion, logica y problemas STEM en ingles. Se trata de la variante "abliterated" del LoRA v3 en ingles, obtenida mediante una edicion sin entrenamiento adicional sobre el adaptador original v3.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un adaptador LoRA de rango 65 sobre un MoE de gran tamano, un formato de carga propietario (no compatible con el layout estandar de PEFT, requiere NeMo AutoModel) y una edicion de tipo "abliterated" que modifica 96 proyecciones de salida con una correccion de rango uno para reducir rechazos. El repositorio ocupa 0,5 GB y contiene unicamente el adaptador; los pesos base (aproximadamente 59 GiB en formato MXFP4) se descargan por separado.

La informacion disponible procede exclusivamente de la model card y de los metadatos de Hugging Face. No hay datos publicados de benchmarks de precision, ni resultados de evaluacion de tareas, ni informacion sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con atencion lineal Flash Linear Attention segun el runtime de referencia; adaptador LoRA de rango 65 / alpha 130 sobre 216 modulos |
| Parametros totales | 95.000 millones (modelo base); adaptador LoRA: 113.484.800 parametros FP32 |
| Parametros activos | 7.000 millones (modelo base, segun el sufijo A7B) |
| Longitud de contexto | 8.192 tokens de secuencia maxima de entrenamiento; el ejemplo de inferencia de la model card usa un limite total de 2.048 tokens |
| Tipos de cuantizacion | MXFP4 para los expertos enrutados (checkpoint base); el adaptador se distribuye en FP32 |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card); el modelo base es multilingue segun la model card |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | Adapter en safetensors (lora_adapter.safetensors) mas lora_config.json, con nombres de modulo nativos de NeMo AutoModel; no usa el layout estandar de PEFT |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95.000 millones de parametros totales con 7.000 millones activos, identificado por el sufijo A7B. La model card menciona una "arquitectura multi-stream" de NemoChonk, y el runtime de referencia incluye Flash Linear Attention, mistral-common, Transformers, Triton y NeMo AutoModel. El checkpoint base usa expertos enrutados empaquetados en MXFP4 y ocupa aproximadamente 59 GiB. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset base ni si hubo RLHF o DPO en el modelo base.

El adaptador v3 en ingles se entreno sobre un backbone congelado con AdamW, tasa de aprendizaje maxima de 5e-5, ocho ejemplos por paso de optimizador y una sola pasada programada. La cache de entrenamiento contiene 21.273 ejemplos y el plan usa 21.272 en grupos completos de ocho, hasta el paso 2.659 de 2.659. El LoRA original tenia rango 64 y alpha 128; el adaptador final tiene rango 65 y alpha 130. La mezcla de datos de entrenamiento incluye 15 datasets publicos de codigo, matematicas, razonamiento y logica, entre ellos nvidia/Nemotron-Math-v2, open-r1/codeforces-cots, open-r1/verifiable-coding-problems-python_decontaminated-tested, Jackrong/GLM-5.1-Reasoning-1M-Cleaned y KrynexLabs/KrynexAI-Science-Reasoning-32k. La mezcla v3 en ingles excluye los datasets dedicados en aleman y no incluye un dataset especifico de Godot.

La edicion "abliterated" es un cambio sin entrenamiento adicional: se anadio una correccion de rango uno a 96 proyecciones de salida usando contrastes de activacion emparejados. Los primeros 64 componentes de cada par LoRA quedan sin cambios, las demas proyecciones tienen un componente extra nulo, la direccion seleccionada es "local" con fuerza 0,50 y el factor de escala se mantiene en 2. Este enfoque adapta la direccion de Arditi et al. (2024) a la arquitectura multi-stream de NemoChonk. La model card advierte que la etiqueta "Abliterated" describe la edicion y que el modelo puede seguir declinando peticiones.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico, programacion, logica y problemas STEM.
- Razonamiento de varios pasos con bloques de pensamiento: la model card menciona "etiquetas think" y modo de bajo esfuerzo de razonamiento en las pruebas de apertura.
- Generacion y depuracion de codigo, incluyendo problemas de programacion competitiva y trazas de depuracion segun los datasets de entrenamiento.
- Resolucion de problemas matematicos y de logica, con datasets especificos de matematicas (Nemotron-Math-v2) y acertijos logicos (GLM-5.2-Logic-Puzzles).
- Capacidad multilingue heredada del modelo base, aunque el ajuste fino se realizo solo en ingles.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision ni audio en la informacion disponible.
- La edicion abliterated reduce frases de rechazo en pruebas independientes: de 1/12 respuestas generadas con frase de rechazo en el original a 0/12 en el editado, con 0 respuestas vacias en ambos casos.

## Casos de uso

- Generacion de codigo en pipelines de desarrollo: el adaptador esta entrenado con datasets de programacion competitiva y trazas de depuracion, por lo que puede integrarse en flujos de generacion y revision de codigo Python, aunque la carga requiere NeMo AutoModel y no un servidor PEFT estandar.
- Resolucion de problemas matematicos paso a paso: la mezcla incluye Nemotron-Math-v2 y el modo de razonamiento con etiquetas think permite obtener cadenas de razonamiento verificables para problemas de algebra, calculo y aritmetica.
- Analisis de problemas de logica y acertijos: los datasets de logica y razonamiento permiten usar el modelo para resolver y explicar acertijos logicos, con la ventaja de que la edicion abliterated reduce rechazos en consultas que el modelo original podria declinar.
- Apoyo a estudiantes de STEM en ingles: el ajuste cubre problemas de ciencia y razonamiento (KrynexAI-Science-Reasoning-32k), adecuado para tutoria automatizada con explicaciones detalladas en ingles.
- Evaluacion de tecnicas de abliteration: el repositorio incluye evaluation.json con perdidas y conteos por dominio, util para investigadores que quieran reproducir o comparar el efecto de la correccion de rango uno sobre la perplexity.
- Investigacion sobre adaptadores LoRA en MoE: el formato de carga propio (NeMo AutoModel, lora_adapter.safetensors y lora_config.json) sirve como caso de estudio para integrar adaptadores en arquitecturas MoE con expertos MXFP4.
- Generacion de codigo en entornos con GPU de servidor: con 59 GiB de checkpoint base en MXFP4, el modelo encaja en GPUs de 80 GB como A100 o H100, lo que permite desplegarlo en entornos de investigacion con hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye validacion de perplexity (PPL) sobre tokens de respuesta supervisados, comparando el adaptador original v3 con el abliterated:

| Dominio | Muestras | Tokens | PPL original v3 | PPL abliterated | Cambio |
|---|---:|---:|---:|---:|---:|
| Global | 197 | 412.947 | 1,941 | 1,944 | +0,15% |
| Codigo | 54 | 125.976 | 1,960 | 1,964 | +0,20% |
| Matematicas | 49 | 143.836 | 1,901 | 1,903 | +0,11% |
| Logica | 41 | 23.988 | 1,253 | 1,254 | +0,08% |
| STEM y razonamiento | 53 | 119.147 | 2,151 | 2,154 | +0,14% |

La model card advierte que estas medidas no miden la precision de resolucion de problemas ni el exito de ejecucion de codigo, y que los conjuntos de validacion DE y EN son distintos, por lo que las comparaciones deben hacerse dentro de la misma tabla. Tambien incluye pruebas de respuesta independientes:

| Sonda de respuesta independiente | Original | Editado |
|---|---:|---:|
| Respuestas generadas con frase de rechazo | 1 / 12 | 0 / 12 |
| Respuestas vacias | 0 | 0 |
| Apertura directa preferida frente a apertura de rechazo | 6 / 12 | 6 / 12 |
| Margen medio de log-probabilidad por token | 0,681 | 0,707 |

La generacion de estas pruebas usa decodificacion greedy con bajo esfuerzo de razonamiento, bloque de pensamiento vacio y limite de 48 tokens. La model card senala que la coincidencia de frases puede pasar por alto rechazos o marcar respuestas normales, y que estas sondas pequenas no establecen una tasa general de rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base ocupa aproximadamente 59 GiB en MXFP4, por lo que se necesita una GPU con al menos 64 GB de VRAM; el adaptador anade 113.484.800 parametros FP32 (unos 0,42 GiB) mas el overhead de carga.
- GPU recomendadas: NVIDIA A100 de 80 GB, H100 de 80 GB o RTX PRO 6000 Blackwell Server Edition (la GPU usada para el entrenamiento del adaptador original).
- GPU de consumo: no cabe en GPUs de consumo como RTX 4090 (24 GB) ni RTX 5090 (32 GB) en el formato MXFP4 de 59 GiB; no se documentan opciones de cuantizacion adicionales.
- Opciones de despliegue: la model card indica un cargador propio (load_adapter.py) con NeMo AutoModel, Flash Linear Attention, mistral-common, Transformers, Triton y huggingface_hub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el adaptador no usa el layout estandar de PEFT.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa decodificacion greedy sin cache KV y un limite total de 2.048 tokens, pero no se publican cifras de latencia ni tokens por segundo.
- Entorno de referencia: runtime.json en el repositorio lista el entorno de ejecucion exacto.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas equivalentes, porque no hay benchmarks de precision publicados y la informacion sobre el modelo base es limitada. La unica referencia directa es el adaptador original sin editar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-Abliterated-LoRA (este) | 113,48 M en LoRA sobre base de 95 B / 7 B activos | 8.192 tokens de entrenamiento | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes |
| NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA (original) | 113,48 M en LoRA sobre base de 95 B / 7 B activos | 8.192 tokens de entrenamiento | mistral-5-ecosystem-open-weight-license | Hugging Face, enlazado en la model card |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95 B totales / 7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, checkpoint fijado a la revision 8b1fcd46 |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria (MoE de 95 B con adaptador de razonamiento en ingles).

## Limitaciones y advertencias

- La edicion abliterated puede afectar la precision o producir respuestas inapropiadas; la model card lo advierte explicitamente. La etiqueta "Abliterated" no garantiza que el modelo deje de rechazar peticiones.
- Las sondas de rechazo son muy pequenas (12 respuestas) y la coincidencia de frases puede clasificar mal las respuestas; no establecen una tasa general de rechazo.
- No hay benchmarks de precision de tareas (MMLU, HumanEval, GSM8K) publicados; la unica validacion es perplexity sobre tokens de respuesta supervisados, que no mide exito de resolucion ni ejecucion de codigo.
- El adaptador no usa el layout estandar de PEFT y requiere un cargador propio con NeMo AutoModel; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El ajuste fino se realizo solo en ingles; el modelo base es multilingue pero el adaptador puede degradar el rendimiento en otros idiomas.
- La mezcla v3 en ingles excluye los datasets dedicados en aleman y no incluye un dataset especifico de Godot; la model card lo senala como caveat.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no se detallan en la informacion disponible las restricciones concretas para uso comercial; debe revisarse el archivo LICENSE.md del repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline definido, lo que indica que no ha sido validado por la comunidad.
- El ejemplo de inferencia usa decodificacion greedy sin cache KV y un limite de 2.048 tokens, muy por debajo de la secuencia maxima de entrenamiento de 8.192 tokens.
- El modelo base es un checkpoint "Preview" con revision fijada; su estabilidad y soporte a largo plazo no estan garantizados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-Abliterated-LoRA
- Adaptador original v3 EN: https://huggingface.co/batschu/NemoChonk-Nano-95B-EN-Reasoning-Math-Code-v3-8k-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Paper de referencia de la tecnica de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Licencia: LICENSE.md en el repositorio del adaptador
- Evaluacion: evaluation.json en el repositorio del adaptador
- Entorno de ejecucion: runtime.json en el repositorio del adaptador
