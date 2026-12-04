# Harsha001/Ornith-1.5-122B-ROCmFPX

## Resumen

Ornith-1.5-122B-ROCmFPX es una cuantizacion de 4 bits del modelo base ornith-ai/Ornith-1.5-122B, publicada por el usuario Harsha001. No es un modelo nuevo, sino una distribucion en formato GGUF pensada especificamente para hardware AMD, empleando los tipos de peso de baja precision Q4_0_ROCMFP4 y Q4_0_ROCMFP4_STRIX definidos por el fork ROCmFPX de llama.cpp, orientado a Vulkan y HIP/ROCm. El modelo base es un transformer de tipo MoE con 122.111.526.912 parametros totales y capacidad multimodal de imagen, segun se deduce de la presencia de un proyector de vision incluido.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 122B en una maquina con memoria unificada de 128 GB, concretamente un AMD Strix Halo (Ryzen AI Max, gfx1151), algo inviable con los pesos BF16 originales de 228 GB. Se ofrecen dos variantes: una equilibrada de 80 GB, mas fiel al modelo original, y otra optimizada para velocidad en Strix Halo de 65 GB, algo menos exacta.

La licencia es MIT, heredada del modelo base. El repositorio ocupa 146,1 GB porque contiene ambas variantes, pero el autor indica que solo debe descargarse una. La cuantizacion resulta especialmente sensible: incluso el Q4_K_M de referencia se aleja del BF16 mas de lo habitual en este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun tag `moe`; detalles internos no disponibles) |
| Parametros totales | 122.111.526.912 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona que ambas variantes caben "con espacio para contexto" con 96 GB asignados) |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (balanced) y Q4_0_ROCMFP4_STRIX (Strix Halo); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en partes de menos de 50 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 122B parametros, con capacidad de entrada de imagen mediante un proyector de vision independiente. No se dispone de informacion sobre el numero de parametros activos, la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion esta documentado con detalle. Se convirtio el modelo a GGUF BF16 con `convert_hf_to_gguf.py --no-mtp`, descartando la cabeza de prediccion multi-token porque el fork ROCmFPX no la usa para decodificacion. Se empleo la importance matrix de bartowski (573 fragmentos de 512 tokens de su set de calibracion v6) y se cuantizo con `llama-quantize --imatrix` del fork (commit `fb08d7c`), una ejecucion por tipo. Las mediciones de perplejidad y divergencia KL se hicieron en backend CPU porque los kernels CUDA del fork para estos tipos no son correctos en NVIDIA. Cada archivo se valido con un prompt de chat y otro de imagen antes de subirlo.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagenes de entrada mediante el proyector de vision F16 incluido (`--mmproj`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere soporte de servidor tipo API.
- Razonamiento y codigo: presumibles por el tamano del modelo base, aunque no documentados en la informacion disponible.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Cobertura multilingue: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en estaciones AMD Strix Halo: con 96 GB de memoria unificada asignada a la GPU, cualquiera de las dos variantes se carga con contexto util, lo que permite desplegar un modelo de 122B en un equipo de escritorio sin GPU discreta.
- Asistente conversacional con vision: el proyector F16 permite pasar imagenes junto al texto, util para tareas de descripcion de capturas, extraccion de datos de documentos escaneados o soporte tecnico con imagenes.
- Prototipado de aplicaciones sobre llama-server: el binario `llama-server` del fork expone una API compatible con el ecosistema OpenAI, lo que facilita integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (PPL, KLD, same top) permiten medir el coste de precision de cada variante y elegir la adecuada segun el presupuesto de memoria.
- Investigacion sobre cuantizacion de baja precision en AMD: el repositorio sirve como referencia reproducible del pipeline completo (conversion, importance matrix, cuantizacion, validacion) para estudiar el comportamiento de tipos de 4 bits en hardware ROCm.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en local con licencia MIT, encaja en escenarios donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

Mediciones del autor sobre WikiText-2 test, 12 fragmentos de 512 tokens, backend CPU. KLD es la divergencia KL media respecto a BF16 (menor es mejor); "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16.

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original, 228 GB) | 4,8585 | 0 | 100% |
| Q4_0_ROCMFP4 (balanced, 80 GB) | 5,2165 | 0,1769 | 84,41% |
| Q4_0_ROCMFP4_STRIX (Strix, 65 GB) | 5,3642 | 0,2406 | 81,57% |
| Q4_K_M (referencia, 70 GB) | 5,1149 | 0,1564 | 84,58% |

El autor advierte que doce fragmentos son una muestra pequena y que el margen de error en KLD es de aproximadamente ±0,01. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 80 GB para la variante balanced y 65 GB para la Strix, mas 0,9 GB del proyector de vision.
- En un Strix Halo de 128 GB hay que asignar 96 GB a la GPU (BIOS en Windows o limite GTT/TTM en Linux); con un reparto 64/64 ninguna variante cabe con contexto util (la Strix dejaria unos 3 GB).
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max, gfx1151) es el objetivo declarado. No hay datos de rendimiento en otras GPU AMD ni NVIDIA.
- GPU de consumo: no cabe en tarjetas con 24 GB o menos; requiere memoria unificada de gran capacidad o multi-GPU.
- Despliegue: exclusivamente el fork ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. Stock llama.cpp, LM Studio y Ollama no reconocen estos tipos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-ROCmFPX (balanced) | 122B | no disponible | GGUF 4 bits ROCmFPX | MIT | Hugging Face, requiere fork |
| Ornith-1.5-122B-ROCmFPX (Strix) | 122B | no disponible | GGUF 4 bits ROCmFPX | MIT | Hugging Face, requiere fork |
| Ornith-1.5-122B GGUF de bartowski (Q4_K_M) | 122B | no disponible | GGUF Q4_K_M | MIT | Hugging Face, llama.cpp estandar |
| Ornith-1.5-122B BF16 | 122B | no disponible | safetensors BF16 | MIT | Hugging Face |

La diferencia clave frente a las alternativas es la compatibilidad de hardware: los GGUF convencionales funcionan en llama.cpp estandar y en NVIDIA, mientras que estas variantes solo cargan en el fork ROCmFPX y estan pensadas para AMD. No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el fork ROCmFPX; no carga en llama.cpp estandar, LM Studio ni Ollama.
- Los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, segun el propio autor, por lo que no hay aceleracion fiable en GPU NVIDIA.
- Perdida de fidelidad medible: la variante balanced acierta el mismo token que BF16 el 84,41% de las veces y la Strix el 81,57%; la KLD de 0,1769 y 0,2406 respectivamente indica una desviacion apreciable de la distribucion original.
- El modelo base es mas sensible a la cuantizacion de 4 bits de lo habitual: incluso Q4_K_M se aleja claramente del BF16.
- Las metricas se calcularon en CPU con solo 12 fragmentos de 512 tokens (±0,01 en KLD), por lo que son orientativas y no representan el rendimiento en GPU.
- La cabeza de prediccion multi-token se descarto en la conversion, de modo que cualquier capacidad asociada a ella no esta disponible.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limitaciones de contexto del modelo base en la informacion disponible.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre la cuantizacion; el credito del modelo corresponde a Ornith AI.
- El repositorio de 146,1 GB contiene ambas variantes; descargar el repo completo duplica el espacio necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ornith-1.5-122B-ROCmFPX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- GGUF de referencia de bartowski (importance matrix): https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
