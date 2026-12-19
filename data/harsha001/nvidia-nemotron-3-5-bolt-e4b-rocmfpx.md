# Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX es una cuantizacion en formato GGUF del modelo NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un modelo de lenguaje pequeno de NVIDIA obtenido mediante post-entrenamiento a partir de Google Gemma 4 E4B. Lo publica el usuario Harsha001 en Hugging Face, no NVIDIA, y emplea los tipos de peso de baja precision de ROCmFPX, un fork de llama.cpp orientado a GPU AMD (Vulkan y HIP/ROCm).

El modelo base tiene 7.518.069.290 parametros de pesos completos y el repositorio ocupa 23,1 GB, con cuatro variantes cuantizadas de entre 4,05 GB y 7,80 GB. El objetivo de esta publicacion es ofrecer pesos de 8, 6 y 4 bits ejecutables en hardware AMD, en particular en iGPU Strix Halo (gfx1151), con calidad medida frente al modelo BF16 de referencia mediante divergencia KL y coincidencia de siguiente token.

Su relevancia actual es practica: permite ejecutar un modelo conversacional de ~7,5 mil millones de parametros en GPU AMD de consumo o en APU con memoria unificada, aunque exige un fork concreto de llama.cpp (commit b130d4995 o posterior) y, segun el propio autor, los ficheros todavia no se han probado en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base derivado de Google Gemma 4 E4B, post-entrenado por NVIDIA); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (pesos ROCmFPX Q6_0_ROCMFPX, 6 bits), Q4_0_ROCMFP4_STRIX (4 bits, receta para gfx1151), Q4_0_ROCMFP4_FAST (4 bits, una escala por bloque) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub), la misma que el modelo base |
| Formato de pesos | GGUF (variantes ROCmFPX), con imatrix; modelo base en BF16 |
| Tamano de los ficheros | 7,80 GB (Q8_0), 6,21 GB (Q6_K), 5,06 GB (Q4_0 STRIX), 4,05 GB (Q4_0 FAST) |
| Tamano del repositorio | 23,1 GB |
| Libreria / pipeline | gguf / text-generation |
| Descargas / likes | 6081 descargas, 0 likes |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base. Indica que NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 es un modelo pequeno de NVIDIA post-entrenado a partir de Google Gemma 4 E4B, con pipeline de generacion de texto y pesos en BF16. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion si esta documentado: (1) conversion del BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork; (2) calculo de una importance matrix a partir del fichero BF16 sobre un texto de calibracion general (`calibration_datav3`) en fragmentos de 512 tokens; (3) cuantizacion con `llama-quantize --imatrix`, una ejecucion por tipo, usando HV3002/ROCmFPX. El autor senala que no fueron necesarias escalas por tensor porque los pesos del modelo son lo bastante grandes para las escalas de bloque de ROCmFPX. La evaluacion de calidad se hizo decodificando cada cuantizacion a F16 con el codigo CPU del fork y puntuando en la misma GPU NVIDIA donde corrio la referencia BF16, de modo que las cifras miden solo los pesos; los kernels de GPU AMD pueden dar resultados ligeramente distintos.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`, pipeline text-generation).
- Uso como modelo de chat mediante plantilla Jinja (`--jinja` en llama-server).
- Capacidad multimodal del modelo base: la model card indica que estos GGUF solo contienen el modelo de lenguaje y que, para imagenes, debe usarse el proyector de vision (`mmproj-*.gguf`) de unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF con la opcion `--mmproj`; no se ha probado con estos ficheros.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling, function calling, modo agente, razonamiento multi-paso, capacidades matematicas y cobertura multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en APU Strix Halo: con el fichero Q6_K (6,21 GB) y una ventana de 32768 tokens, el modelo cabe en la memoria unificada de una APU gfx1151 y permite mantener conversaciones largas sin depender de la nube.
- Prototipado de aplicaciones de chat en GPU AMD de consumo: el fichero Q4_0_ROCMFP4_FAST (4,05 GB) reduce el uso de memoria al minimo para pruebas rapidas de prompts e integracion con `llama-server`, aceptando una perdida de calidad mayor (KLD 0,2783, 80,25 % de coincidencia de siguiente token).
- Servidor de inferencia compatible con API de endpoints: el tag `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo como servicio HTTP para aplicaciones internas o pipelines de pruebas.
- Evaluacion de cuantizaciones de baja precision en hardware AMD: el repositorio incluye metricas KLD y "same top" frente a BF16, lo que sirve como banco de pruebas para comparar kernels Vulkan/HIP y recetas de cuantizacion en gfx1151 o RX 7900 (gfx1100).
- Flujos de generacion de texto en entornos con memoria limitada: cuando no se dispone de GPU NVIDIA ni de suficiente VRAM para el BF16, las variantes de 4 y 6 bits permiten desplegar el modelo en equipos con 6-8 GB de memoria.
- Integracion multimodal con proyector externo: combinando estos GGUF con el `mmproj` de unsloth se podria habilitar entrada de imagenes en el modelo base, aunque el autor advierte que esa combinacion no esta probada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente al BF16, medidas en WikiText-2 test, 40 fragmentos de 512 tokens:

| Fichero | Tamano | KLD | Same top | Tipo |
|---|---:|---:|---:|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-Q8_0_ROCMFPX.gguf | 7,80 GB | 0,0209 | 95,12 % | 8 bits |
| NVIDIA-Nemotron-3.5-Bolt-E4B-Q6_K_ROCMFPX.gguf | 6,21 GB | 0,0348 | 93,10 % | 6 bits (recomendado) |
| NVIDIA-Nemotron-3.5-Bolt-E4B-Q4_0_ROCMFP4_STRIX.gguf | 5,06 GB | 0,2557 | 81,17 % | 4 bits, receta Strix Halo (gfx1151) |
| NVIDIA-Nemotron-3.5-Bolt-E4B-Q4_0_ROCMFP4_FAST.gguf | 4,05 GB | 0,2783 | 80,25 % | 4 bits, una escala por bloque |

KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor) y "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token. Ademas, el autor indica que la variante Q3_0_ROCMFPX (4,21 GB, KLD 0,3582) no se publica porque es mayor que Q4_0_ROCMFP4_FAST y esta mas lejos del BF16. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente el tamano del fichero mas la cache KV; entre 4,05 GB (Q4 FAST) y 7,80 GB (Q8_0) de pesos, con margen adicional para contexto (el ejemplo usa 32768 tokens).
- GPU objetivo: AMD con Vulkan o HIP/ROCm; el autor cita explicitamente Strix Halo (gfx1151) y RX 7900 (gfx1100).
- Cabe en GPU de consumo: si, en GPU AMD con 8-12 GB de VRAM o en APU con memoria unificada; no se indica compatibilidad con GPU NVIDIA para estos ficheros.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (commit b130d4995 o posterior), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`; llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar los ficheros.
- Ejemplo de ejecucion: `llama-server -m NVIDIA-Nemotron-3.5-Bolt-E4B-Q6_K_ROCMFPX.gguf -ngl 999 -fa on --jinja -c 32768`.
- Latencia y throughput: no disponibles.
- Advertencia clave: los ficheros no se han probado en hardware AMD real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX (este) | 7,52 mil millones | no disponible | GGUF ROCmFPX 8/6/4 bits | OpenMDW-1.1 | Publicado, sin probar en AMD |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 7,52 mil millones | no disponible | BF16 | OpenMDW-1.1 | Modelo base oficial |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | 7,52 mil millones | no disponible | GGUF estandar + mmproj | OpenMDW-1.1 | Publicado, incluye vision |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; todo el credito del modelo corresponde a sus autores.
- Los ficheros requieren el fork HV3002/ROCmFPX (commit b130d4995 o posterior); llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargarlos.
- No se han probado en hardware AMD real; las metricas de calidad se obtuvieron decodificando con codigo CPU y evaluando en GPU NVIDIA.
- Solo texto: no incluye el proyector de vision; para imagenes hay que usar el `mmproj` de unsloth, combinacion no probada con estos ficheros.
- La cuantizacion de 4 bits degrada notablemente la calidad en un modelo de este tamano (KLD 0,2557-0,2783 frente a 0,0348 en 6 bits); el autor recomienda Q6_K y reservar los 4 bits para casos con memoria muy ajustada.
- El fichero Q6_K se nombra como Q6_K por conveniencia de listado, pero sus pesos son ROCmFPX Q6_0_ROCMFPX, no Q6_K estandar.
- Sesgos, riesgo de alucinacion, cobertura de idiomas y restricciones comerciales concretas: no disponibles; deben consultarse en la model card del modelo base NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 y en la licencia OpenMDW-1.1.
- La model card incluye una promocion de otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo) que no forma parte de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- GGUF con proyector de vision: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo promocionado por el autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
