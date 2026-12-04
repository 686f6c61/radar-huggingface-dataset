# Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX es una cuantizacion GGUF del modelo NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 de NVIDIA, publicada por el usuario independiente Harsha001. El modelo base es un modelo pequeno post-entrenado a partir de Google Gemma 4 E4B, con 7.518.069.290 parametros totales en formato safetensors. Esta version concreta no es un modelo nuevo, sino una conversion a formatos de bajo bit (ROCmFPX y ROCmFP4) pensados especificamente para GPUs AMD mediante un fork de llama.cpp con soporte Vulkan y HIP/ROCm.

La relevancia de esta publicacion es operativa: permite ejecutar un modelo de unos 7.500 millones de parametros en hardware AMD de consumo, incluida la plataforma Strix Halo (gfx1151), con tamanos de archivo que van de 4,05 GB a 7,80 GB. El autor proporciona mediciones de calidad frente al BF16 original (KLD y coincidencia de siguiente token) sobre WikiText-2, lo que permite elegir el nivel de cuantizacion con criterio. El repositorio ocupa 23,1 GB e incluye cuatro variantes de pesos.

Es importante subrayar que se trata de una publicacion no oficial, que requiere un fork especifico de llama.cpp (commit `b130d4995` o posterior) y que, segun el propio autor, los archivos no se han probado aun en hardware AMD real. La licencia es OpenMDW-1.1, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Google Gemma 4 E4B; el tag del repo sugiere familia Gemma 4) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo del autor con `-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (6 bits, pesos ROCmFPX Q6_0_ROCMFPX), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits); Q3_0_ROCMFPX mencionado pero no publicado |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (con tipos de peso propios de ROCmFPX/ROCmFP4) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La model card indica que NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo pequeno post-entrenado a partir de Google Gemma 4 E4B, y los tags del repositorio incluyen `gemma4` y `nemotron`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta si emplea attention lineal, decodificacion especulativa u otras innovaciones.

Lo que si esta documentado es el proceso de cuantizacion, que constituye el aporte tecnico de esta ficha. Primero se convierte el BF16 a GGUF con el `convert_hf_to_gguf.py` del fork. Despues se calcula una importance matrix a partir del archivo BF16 sobre un texto de calibracion general (`calibration_datav3`) en fragmentos de 512 tokens. Finalmente se ejecuta `llama-quantize --imatrix` desde el BF16, una pasada por tipo de cuantizacion, usando el fork HarshaVardhan3002/ROCmFPX. El autor indica que no fueron necesarios tensor scales porque los pesos del modelo son suficientemente grandes para las escalas de bloque de ROCmFPX. La evaluacion de calidad se hizo decodificando cada cuantizacion con el codigo CPU del fork a F16 y puntuando en la misma GPU NVIDIA que la referencia BF16, de modo que los numeros miden unicamente los pesos; en GPU AMD los kernels pueden dar resultados ligeramente distintos por el orden de las operaciones.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y el tag `conversational` indica uso en dialogos multi-turno.
- Razonamiento y respuesta a preguntas: segun el autor, las cuatro variantes responden correctamente a una pregunta de chat sencilla.
- Capacidades de vision: los GGUF de este repositorio contienen solo el modelo de lenguaje. Para imagenes hay que usar el proyector de vision (`mmproj-*.gguf`) de unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF con `--mmproj`, combinacion no probada con estos archivos.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no documenta idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD de consumo: el modelo, con 7.518 millones de parametros y archivos de 4,05 a 7,80 GB, cabe en tarjetas graficas AMD con 8 GB o mas de VRAM usando las variantes de 4 o 6 bits, lo que permite desplegar un asistente conversacional sin depender de la nube.
- Despliegue en plataformas Strix Halo (gfx1151): la variante Q4_0_ROCMFP4_STRIX esta calibrada especificamente para esta plataforma, lo que la hace adecuada para mini-PC y portatiles con memoria unificada.
- Servidor de chat compatible con API OpenAI: el tag `endpoints_compatible` y el uso de `llama-server` con `--jinja` permiten exponer el modelo como endpoint HTTP y conectarlo a clientes existentes.
- Prototipado de asistentes conversacionales: con 32.768 tokens de contexto configurados en el comando de ejemplo, se pueden mantener conversaciones largas o procesar documentos extensos en una sola sesion.
- Evaluacion de cuantizaciones de bajo bit: las metricas KLD y coincidencia de siguiente token publicadas por el autor sirven para estudiar el impacto de la cuantizacion en modelos de ~7.500 millones de parametros antes de adoptar una variante en produccion.
- Experimentacion con vision multimodal: combinando estos GGUF con el mmproj de unsloth se puede probar entrada de imagenes, aunque el autor advierte que esa combinacion no esta validada.
- Investigacion sobre toolchains AMD: el fork ROCmFPX y estas cuantizaciones permiten medir rendimiento y calidad de kernels HIP/Vulkan en hardware AMD frente a los kernels estandar de NVIDIA.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad de cuantizacion sobre WikiText-2 (test, 40 fragmentos de 512 tokens), tomando el BF16 como referencia. KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor) y "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token.

| Archivo | Tamano | KLD | Same top | Notas |
|---|---:|---:|---:|---|
| Q8_0_ROCMFPX | 7,80 GB | 0,0209 | 95,12% | 8 bits |
| Q6_K_ROCMFPX | 6,21 GB | 0,0348 | 93,10% | Recomendado por el autor |
| Q4_0_ROCMFP4_STRIX | 5,06 GB | 0,2557 | 81,17% | Mejor 4 bits, receta para Strix Halo (gfx1151) |
| Q4_0_ROCMFP4_FAST | 4,05 GB | 0,2783 | 80,25% | 4 bits orientado a velocidad (una escala por bloque) |
| Q3_0_ROCMFPX | 4,21 GB | 0,3582 | no disponible | No publicado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,05 GB (Q4_0_ROCMFP4_FAST) y 7,80 GB (Q8_0_ROCMFPX) solo para los pesos; hay que sumar el espacio de contexto KV, que crece con los 32.768 tokens configurados.
- GPUs recomendadas: AMD con soporte ROCm o Vulkan. El autor menciona explicitamente Strix Halo (gfx1151) y RX 7900 (gfx1100) como objetivos de compilacion. No se documentan GPUs NVIDIA para estas cuantizaciones.
- Cabe en GPU de consumo: si, en tarjetas AMD con 8 GB o mas de VRAM para las variantes de 4 y 6 bits; la de 8 bits requiere algo mas de 8 GB.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX en el commit `b130d4995` o posterior, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o `gfx1100`). El autor advierte que llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Comando de referencia: `build/bin/llama-server -m <archivo>.gguf -ngl 999 -fa on --jinja -c 32768`.
- Latencia y throughput: no disponibles. El autor no ha probado los archivos en hardware AMD, por lo que no hay mediciones de rendimiento reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX (esta ficha) | 7.518.069.290 | 32.768 configurados | GGUF ROCmFPX/ROCmFP4 | OpenMDW-1.1 | Hugging Face, requiere fork |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | safetensors BF16 | OpenMDW-1.1 | Hugging Face, oficial |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | no disponible | no disponible | GGUF estandar (+ mmproj) | OpenMDW-1.1 | Hugging Face, compatible con llama.cpp estandar |

Las diferencias clave entre las tres variantes son el formato de pesos y la toolchain necesaria: la version oficial BF16 es la referencia de calidad, la de unsloth ofrece GGUF estandar con soporte de vision mediante mmproj, y la de Harsha001 prioriza bajo bit y hardware AMD a costa de requerir un fork y de no estar validada aun en GPU AMD. No se dispone de datos de rendimiento comparables entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; todo el credito del modelo corresponde a sus autores originales.
- Los archivos no se han probado en hardware AMD, segun reconoce el propio autor. El rendimiento real en ROCm o Vulkan esta sin verificar.
- Requiere un fork especifico de llama.cpp (commit `b130d4995` o posterior). llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargarlos.
- El archivo etiquetado como Q6_K_ROCMFPX no usa el tipo Q6_K de llama.cpp estandar, sino ROCmFPX Q6_0_ROCMFPX; el nombre solo sirve para que Hugging Face lo liste como 6 bits.
- La cuantizacion a 4 bits degrada notablemente la calidad: KLD de 0,2557-0,2783 y coincidencia de siguiente token de solo el 80-81%, frente al 93% del 6 bits y el 95% del 8 bits. El autor recomienda usar 4 bits solo cuando la memoria sea escasa.
- La variante Q3_0_ROCMFPX no se publica porque ocupa mas que la Q4_0_ROCMFP4_FAST y esta mas lejos del BF16.
- Solo contiene el modelo de lenguaje: no procesa imagenes por si mismo. El proyector de vision hay que tomarlo de otro repositorio y la combinacion no esta probada.
- Las metricas de calidad se obtuvieron decodificando con el codigo CPU del fork y puntuando en una GPU NVIDIA; en GPU AMD los resultados pueden diferir ligeramente.
- Riesgo de alucinacion, sesgos conocidos y limitaciones idiomaticas: no documentados en la informacion disponible.
- Licencia OpenMDW-1.1: conviene revisar los terminos en el enlace oficial antes de un uso comercial, ya que la model card remite a las condiciones del modelo base.
- El repositorio tiene 0 likes y 1.276 descargas, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- GGUF de unsloth (incluye mmproj de vision): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Fork ROCmFPX (repositorio del autor): https://github.com/HarshaVardhan3002/ROCmFPX
- ROCmFPX (repositorio referenciado en la model card): https://github.com/charlie12345/ROCmFPX
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
