# Harsha001/DaisyRose-27B-ROCmFPX

## Resumen

DaisyRose-27B-ROCmFPX es una coleccion de cuantizaciones GGUF de peso reducido del modelo RadixArk/DaisyRose-27B, un fine-tune por refuerzo (RL) de Qwen3.8-27B de tipo denso con 27.320.697.863 parametros, 64 capas y capacidad de entrada de imagen. El autor, Harsha001, publica estas versiones en formatos ROCmFPX, un conjunto de formatos de pesos orientados a GPUs AMD mediante Vulkan y ROCm, con especial atencion a equipos Strix Halo y tarjetas de 8 a 32 GB de VRAM.

La relevancia practica del repositorio no esta en el modelo base, sino en la disponibilidad de pesos de 27B en tamanos que van de 7,7 GB a 28,3 GB, con metricas de divergencia KL frente a BF16 publicadas para cada archivo. Esto permite desplegar un modelo denso de 27B con vision en hardware de consumo AMD, algo que las cuantizaciones estandar de llama.cpp no cubren con estos formatos y kernels especificos.

El repositorio ocupa 78,7 GB e incluye cinco archivos GGUF (cuatro de pesos y un codificador de vision en F16), con 5234 descargas y 1 like en el momento de la consulta. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas, gated delta net con atencion completa cada cuarta capa, capa de prediccion multi-token (MTP) conservada en todos los archivos |
| Parametros totales | 27.320.697.863 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma oficial; la model card muestra ejemplos de ejecucion con `-c 32768` y `-c 8192`/`-c 4096` en GPUs de 8 GB |
| Tipos de cuantizacion | Q8_0 ROCmFPX, Q6_K ROCmFPX, ROCmFP4 con capas de atencion/delta net/salida en 8-bit ROCmFPX, IQ2_XXS (con capa MTP en ROCmFPX 2-bit), codificador de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formatos ROCmFPX con escalas por tensor almacenadas como `.scale`); requiere el fork ROCmFPX de llama.cpp |

## Arquitectura y entrenamiento

El modelo base es DaisyRose-27B de RadixArk, descrito como un fine-tune de aprendizaje por refuerzo sobre Qwen3.8-27B. La arquitectura es densa, de 64 capas, con gated delta net y atencion completa cada cuarta capa, y admite entrada de imagen (pipeline `image-text-to-text`). Se conserva la capa de prediccion multi-token (MTP) del modelo original en todos los archivos publicados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RL (por ejemplo, si se uso DPO, PPO u otra variante).

El proceso de cuantizacion parte de la conversion a BF16 con `convert_hf_to_gguf.py` y continua con `llama-quantize` activando escalas de tensor ROCmFPX (una escala potencia de dos por tensor, almacenada como `.scale`). Se genera una matriz de importancia con `calibration_datav3` sobre los pesos BF16. Segun el autor, las pruebas se han realizado solo en CPU; Vulkan y ROCm no se han probado aun con este modelo.

## Capacidades

- Generacion de texto conversacional y razonamiento, con plantilla de chat de Qwen3.8 y modo de razonamiento activado por defecto (etiquetas think).
- Entrada de imagen mediante el archivo `mmproj-DaisyRose-27B-F16.gguf` (codificador de vision en F16, 0,9 GB).
- Prediccion multi-token (MTP) conservada en todos los archivos, lo que habilita decodificacion especulativa a nivel de modelo.
- Capacidad multilingue: no disponible (no se especifican idiomas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento de Qwen3.8 sugiere capacidad de cadena de pensamiento, pero no hay confirmacion en la model card.
- Capacidades especiales: vision por imagen y modo de razonamiento (thinking).

## Casos de uso

- Inferencia local en equipos Strix Halo: el archivo Q8_0 ROCmFPX (28,3 GB) cabe en un Strix Halo con memoria unificada y permite ejecutar un modelo denso de 27B con vision a precision casi BF16 (KL 0,00025).
- Despliegue en GPUs AMD de 24 GB: el archivo ROCmFP4 (19,2 GB) o el Q6_K (22,5 GB con contexto corto) permiten servir el modelo en tarjetas de 24 GB usando kernels ROCmFP4, con una perdida de calidad moderada (KL 0,019 en el caso de 4 bits).
- Asistente multimodal con imagen en GPUs de 32 GB: combinando Q8_0 o Q6_K con el `mmproj` F16 se obtiene un asistente capaz de responder sobre imagenes y texto con contexto de hasta 32K tokens.
- Prototipado en GPUs de 8 GB: el archivo IQ2_XXS (7,7 GB, con unos 7,0 GB en GPU) permite probar el modelo en tarjetas de gama baja con contexto de unos 8K tokens, a costa de una calidad notablemente inferior (perplejidad 8,409 frente a 5,941 de BF16).
- Evaluacion comparativa de formatos de cuantizacion: el repositorio publica perplejidad, KL y coincidencia de token top para cada archivo, lo que sirve como referencia para investigar el compromiso entre tamano y fidelidad en cuantizacion de modelos densos de 27B.
- Integracion en pipelines con llama-server: el autor documenta comandos de `llama-server` con `-ngl 99`, `--jinja` y `-fa on`, lo que facilita su uso como backend compatible con endpoints en aplicaciones de chat y agentes.
- Decodificacion especulativa: al conservar la capa MTP en todos los archivos, el modelo puede aprovecharse en configuraciones de generacion acelerada dentro del fork ROCmFPX de llama.cpp.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion publicadas por el autor (divergencia KL frente a BF16, 40 fragmentos de 512 tokens de wikitext-2; menor es mejor):

| Build | Tamano | Perplejidad | KL a BF16 | Mismo token top |
|---|---:|---:|---:|---:|
| BF16 (referencia, no publicado) | 54,6 GB | 5,941 | - | - |
| Q8_0_ROCMFPX | 28,3 GB | 5,946 | 0,00025 | 99,3% |
| Q6_K_ROCMFPX | 22,5 GB | 5,947 | 0,0020 | 98,0% |
| Q4_0_ROCMFP4_STRIX_O8 | 19,2 GB | 5,998 | 0,019 | 94,0% |
| IQ2_XXS-8GB | 7,7 GB | 8,409 | 0,42 | 72,6% |
| stock Q8_0 (comparacion, no subido) | 29,0 GB | 5,946 | 0,00037 | 99,2% |
| stock Q6_K (comparacion, no subido) | 22,4 GB | 5,940 | 0,0018 | 97,9% |
| stock Q4_K_M (comparacion, no subido) | 16,8 GB | 5,942 | 0,014 | 94,6% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que todos los archivos superaron una comprobacion de chat greedy ("What is the capital of France?" devuelve "Paris").

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,0 GB en GPU (archivo IQ2_XXS, con embedding en memoria del sistema) y 28,3 GB (Q8_0 ROCmFPX). El archivo Q6_K ocupa 22,5 GB y el ROCmFP4 19,2 GB.
- GPU recomendadas: Strix Halo (memoria unificada, apto para Q8_0 y Q6_K), GPUs AMD de 32 GB, GPUs AMD de 24 GB (ROCmFP4 o Q6_K con contexto corto) y GPUs de 8 GB (IQ2_XXS).
- Cabe en GPU de consumo: si, en tarjetas AMD de 8 GB con el archivo IQ2_XXS (contexto aproximado de 8K tokens) y en tarjetas de 24 GB con ROCmFP4 o Q6_K con contexto reducido. No hay datos para GPUs NVIDIA porque los formatos ROCmFPX requieren el fork de llama.cpp con soporte ROCmFPX.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (compilado con Vulkan o ROCm/HIP), mediante `llama-server` con parametros `-ngl 99`, `-c`, `--jinja` y `-fa on`. Los formatos ROCmFPX no se cargan en llama.cpp estandar.
- Latencia y throughput estimados: no disponibles para este modelo. El autor solo ha probado en CPU; no hay mediciones de Vulkan ni ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-ROCmFPX (Q8_0) | 27,3B denso | no disponible | KL 0,00025, 99,3% token top | Apache-2.0 | GGUF ROCmFPX, 28,3 GB |
| Qwen3.8-27B (base) | 27B denso | no disponible | BF16 de referencia | no disponible | Hugging Face |
| RadixArk/DaisyRose-27B (BF16) | 27,3B denso | no disponible | Referencia (perplejidad 5,941) | Apache-2.0 | Hugging Face, 54,6 GB |
| Cuantizaciones stock de llama.cpp (Q8_0, Q6_K, Q4_K_M) | 27,3B denso | no disponible | KL 0,00037 / 0,0018 / 0,014 | Apache-2.0 | GGUF estandar |

La comparativa directa con otros modelos de 27B de la misma categoria (por ejemplo, Llama o Mistral de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los formatos ROCmFPX requieren el fork ROCmFPX de llama.cpp; llama.cpp estandar no puede cargar estos archivos aunque el nombre empiece por Q8_0, Q6_K o Q4_0.
- El archivo de 8 GB (IQ2_XXS) presenta una degradacion de calidad considerable: perplejidad 8,409 frente a 5,941 de BF16, KL 0,42 y solo 72,6% de coincidencia de token top. Es una opcion de ultimo recurso para GPUs de 8 GB.
- El archivo ROCmFP4 es mas grande y menos fiel a BF16 que el stock Q4_K_M (19,2 GB y KL 0,019 frente a 16,8 GB y KL 0,014); su ventaja potencial es el uso de kernels ROCmFP4, cuya velocidad no se ha medido.
- Las pruebas se han realizado solo en CPU; el comportamiento en Vulkan y ROCm no esta verificado por el autor.
- El modo de razonamiento de la plantilla de chat de Qwen3.8 esta activado por defecto, lo que puede aumentar la longitud de las respuestas y el consumo de tokens.
- No se especifican idiomas soportados ni datos de sesgo o alucinacion; al ser un fine-tune por RL del que no se detalla el dataset, no se puede evaluar el riesgo de sesgo ni de alucinacion a partir de la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar.
- El autor indica que no es un lanzamiento oficial y que el credito del modelo corresponde a RadixArk y al equipo de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DaisyRose-27B-ROCmFPX
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo relacionado mencionado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
