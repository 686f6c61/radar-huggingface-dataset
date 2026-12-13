# esatapedico/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de solo pesos (weight-only) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario esatapedico. No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto derivado en el que las 40 pilas de expertos enrutados del modelo base se comprimen a NVFP4 (FP4 E2M1 con escalas de bloque FP8-E4M3 y escala global), mientras que el resto de los pesos permanece en BF16. El objetivo es reducir el espacio en disco y los requisitos de memoria para inferencia sin recalibrar el modelo, algo relevante para desplegar un MoE de gran tamano en hardware Blackwell con soporte nativo de FP4.

El modelo base es un MoE de Qwen con arquitectura `qwen4_moe`, capacidades image-text-to-text y un total de 56.823.261.843 parametros reales en safetensors (pese a la denominacion comercial "35B-A3B", que indica 35B totales y 3B activos en el modelo original; el conteo real del checkpoint cuantizado difiere). Incluye componentes poco habituales: atención con GDN y QSA, SSM, hyper-connections, una tabla PLE (n-gram) y una cabeza MTP (multi-token prediction). La cuantización preserva la tabla PLE y la cabeza MTP byte a byte respecto al checkpoint fuente.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantización NVFP4A16 reproducible sobre un MoE moderno; por otro, es el artefacto padre del que deriva la familia GGUF del repositorio hermano `-GGUF`. La licencia es Apache-2.0, idéntica al modelo original. El repo ocupa 69,1 GB y acumula 73 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con atención GDN + QSA, SSM, hyper-connections, tabla PLE y cabeza MTP) |
| Parametros totales | 56.823.261.843 (conteo real en safetensors) |
| Parametros activos | no disponible (el nombre del modelo base indica 3B activos, no verificado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16: expertos enrutados en NVFP4 (FP4 E2M1 + escalas de bloque FP8-E4M3 + escala global); resto en BF16. Etiqueta del repo: 8-bit, compressed-tensors |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards + model_mtp.safetensors + index.json); GGUF disponible en repo hermano `-GGUF` |

## Arquitectura y entrenamiento

El checkpoint no ha sido entrenado ni fine-tuneado: es una cuantización de solo pesos del modelo Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un MoE (`qwen4_moe`) que combina atención con GDN y QSA, capas SSM, hyper-connections, una tabla PLE (n-gram) y una cabeza MTP para predicción multi-token. El pipeline de cuantización es secuencial y sin calibración, dirigido a módulos `Linear`, ignorando embeddings, norms, routers, atención (GDN + QSA), SSM, hyper-connections, la tabla PLE y la cabeza MTP. Se cuantizaron 30.720 lineales de expertos enrutados, que se expanden a triples empaquetados/escalas por experto.

El control de calidad se basó en puertas de igualdad byte a byte, no en una evaluación separada de perplejidad: censo de nombres contra el mapa de pesos fuente, PLE 128/128 shards y MTP 31/31 tensores idénticos al checkpoint original. La model card indica que la perplejidad del GGUF derivado sobre un payload de texto diverso es 4,11, aunque aclara que es una primera observación y no debe tratarse como una afirmación validada. El 12 de diciembre de 2026 se actualizó `model_mtp.safetensors` para incorporar los pesos MTP revisados por Qwen el 7 de diciembre, verificados bit a bit contra la fuente actualizada; el resto de shards permanecen idénticos a la conversión del 5 de diciembre.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B (no verificadas de forma independiente en esta ficha).
- Procesamiento image-text-to-text: el pipeline del modelo base incluye entrada de imagen y texto.
- Predicción multi-token (MTP): cabeza dedicada preservada en BF16, útil para decodificación especulativa o aceleración de generación.
- Tabla PLE (n-gram): preservada byte a byte, orientada a modelado de secuencias largas o recuperación de patrones.
- Soporte multilingüe: etiquetado como `multilingual`, con inglés como idioma principal declarado.
- Tool calling y agentes: no disponible en la información proporcionada; depende de las capacidades del modelo base.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Blackwell con FP4 nativo: el formato NVFP4 está pensado para GPUs con soporte de FP4 (serie Blackwell); usar este checkpoint permite aprovechar las instrucciones de cuantización FP4 del hardware para reducir memoria y aumentar throughput en inferencia de un MoE grande.
- Servicio de inferencia de un MoE de gran tamano con presupuesto de VRAM ajustado: al mantener solo los expertos enrutados en NVFP4 y el resto en BF16, se reduce el peso en disco (69,1 GB) frente a un checkpoint íntegramente BF16, lo que facilita alojar el modelo en nodos con memoria limitada.
- Generación de código y texto asistida: el modelo base es de propósito general; este artefacto sirve para integrarlo en pipelines de generación con `transformers>=5.26` y `trust_remote_code=True`.
- Conversión a GGUF para despliegue en llama.cpp: es el artefacto padre de la familia GGUF del repo hermano `-GGUF`, por lo que sirve como punto de partida para generar cuantizaciones GGUF con arquitectura `qwen4exp`.
- Investigación en cuantización: útil para estudiar el impacto de NVFP4A16 en un MoE con componentes sensibles (PLE, MTP, SSM) preservados en BF16, y para reproducir el pipeline secuencial sin calibración.
- Evaluación de decodificación especulativa: la cabeza MTP en BF16 permite experimentar con predicción multi-token como mecanismo de aceleración sobre el modelo cuantizado.
- Prototipado multimodal: al conservar la capacidad image-text-to-text del modelo base, puede emplearse en tareas de descripción de imágenes o VQA en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una perplejidad de 4,11 para el GGUF derivado sobre un payload de texto diverso, señalada explícitamente como primera observación y no como afirmación validada. No se aportan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 69,1 GB; la inferencia requiere al menos esa cantidad de memoria más overhead de activaciones y KV cache. No se dispone de cifras oficiales de VRAM en la información proporcionada.
- GPU recomendadas: hardware con soporte nativo de FP4, es decir, GPUs Blackwell (por ejemplo, B200 o RTX 50). El tag `blackwell` del repo confirma este objetivo.
- ¿Cabe en GPU de consumo? No disponible de forma concluyente; con 69,1 GB de pesos, no cabe en GPUs de consumo con menos de 80 GB de VRAM. Las RTX 4090 (24 GB) y RTX 5090 (32 GB) no son suficientes para el checkpoint completo en una sola unidad.
- Opciones de despliegue: `transformers>=5.26` con `Qwen4MoeForConditionalGeneration` y `trust_remote_code=True`; conversión a GGUF con llama.cpp compatible con Qwen4 (arquitectura `qwen4exp`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B reales en safetensors | no disponible | NVFP4A16 (expertos NVFP4, resto BF16) | Apache-2.0 | Hugging Face, 73 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | BF16 (original) | Apache-2.0 | Hugging Face |
| Familia GGUF del repo hermano `-GGUF` | derivada del mismo base | no disponible | GGUF (varias) | Apache-2.0 (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Alucinación: no se han publicado evaluaciones de fidelidad; el riesgo es el del modelo base, no mitigado por la cuantización.
- Sesgos: no documentados en la información proporcionada; heredados del modelo base.
- Idiomas: el etiquetado declara `en` y `multilingual`, pero no se detalla la cobertura real por idioma; el castellano no está confirmado explícitamente.
- Contexto: la longitud de contexto no está disponible en la información, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero "Qwen" es marca registrada de Alibaba; este repositorio no está afiliado ni respaldado por Alibaba.
- Validación: la cuantización se validó por igualdad byte a byte de PLE y MTP, no por una evaluación de perplejidad independiente; la cifra de 4,11 corresponde al GGUF derivado y el autor la califica de observación preliminar.
- Requisito de hardware: el formato NVFP4 depende de GPUs Blackwell; en hardware sin soporte FP4 puede degradarse el rendimiento o requerir conversión.
- Dependencia de `trust_remote_code=True`: implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- Actualización del 12 de diciembre: si se descargó la versión anterior, la cabeza MTP puede no coincidir con la fuente actualizada; conviene verificar hashes.
- Model card generada por IA: el propio autor advierte de posibles errores en la documentación; verificar hashes, tamanos y comandos contra los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
- Repositorio GGUF hermano: no disponible la URL exacta en la información proporcionada (referenciado como `-GGUF` del mismo autor).
