# Harsha001/DaisyRose-27B-ROCmFPX

## Resumen

DaisyRose-27B-ROCmFPX es un conjunto de cuantizaciones GGUF de 27.320.697.863 parametros (dense) generadas por Harsha001 a partir de RadixArk/DaisyRose-27B, un fine-tune por refuerzo de Qwen3.8-27B. Su proposito es ofrecer pesos optimizados para GPUs AMD (Vulkan y ROCm), incluyendo el APU Strix Halo, mediante los formatos de peso ROCmFPX en lugar de las cuantizaciones estandar de llama.cpp.

El modelo base es un transformer denso de 64 capas que combina gated delta net con atencion completa cada cuarta capa, admite entrada de imagen y conserva la capa de prediccion multi-token (MTP) del original. El repositorio publica cinco archivos: cuatro variantes de cuantizacion (Q8_0, Q6_K, Q4_0 ROCmFP4 e IQ2_XXS de 8 GB) mas un codificador de vision en F16 (mmproj).

Es relevante ahora porque reduce la barrera de ejecucion de un modelo de 27B en hardware AMD de consumo: el archivo Q4_0 de 19,2 GB cabe en GPUs de 24 GB y el IQ2_XXS de 7,7 GB permite inferencia en tarjetas de 8 GB, con metricas publicadas de divergencia KL frente a BF16. No es una publicacion oficial de RadixArk ni del equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con gated delta net y atencion completa cada cuarta capa; 64 capas; capa MTP conservada; entrada de imagen |
| Parametros totales | 27.320.697.863 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan 32.768 tokens (y 8.192 o 4.096 en GPU de 8 GB) |
| Tipos de cuantizacion | Q8_0 ROCmFPX, Q6_K ROCmFPX, Q4_0 ROCmFP4 con capas de salida en 8 bits ROCmFPX, IQ2_XXS con salida Q3_K y embeddings Q4_K; codificador de vision F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX y llama.cpp); 78,7 GB de repositorio total |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B es un fine-tune mediante aprendizaje por refuerzo de Qwen3.8-27B, un transformer denso de 64 capas que alterna gated delta net (atencion lineal) con atencion completa cada cuarta capa, y que incluye una capa de prediccion multi-token que se mantiene en todos los archivos publicados. El pipeline del repositorio es `image-text-to-text`, con un codificador de vision separado en `mmproj-DaisyRose-27B-F16.gguf` (0,9 GB). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el detalle del proceso de RL del modelo base.

Las cuantizaciones se generaron convirtiendo primero a BF16 con `convert_hf_to_gguf.py` y aplicando despues `llama-quantize` con escalas por tensor ROCmFPX activadas (escala potencia de dos por tensor, almacenada como `.scale`). Se uso una matriz de importancia (imatrix) derivada de `calibration_datav3` sobre los pesos BF16. Los nombres de archivo empiezan por un tipo estandar (`Q8_0`, `Q6_K`, `Q4_0`) solo para ordenar por ancho de bits en la lista de Hugging Face; esos pesos son formatos ROCmFPX y requieren el fork ROCmFPX de llama.cpp, no la version estandar. El autor indica que las pruebas se realizaron solo en CPU; Vulkan y ROCm no se habian probado con este modelo en el momento de publicar la model card.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen3.8 (modo thinking activado por defecto).
- Entrada de imagen a traves del codificador de vision F16 (`mmproj`), con pipeline image-text-to-text.
- Razonamiento de multiples pasos y decodificacion con capa de prediccion multi-token (MTP).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU AMD de 24 GB: el archivo Q4_0 ROCmFP4 (19,2 GB) permite servir un modelo de 27B con contexto moderado en tarjetas como RX 7900 XTX, usando llama-server con `-ngl 99` y `--jinja`.
- Despliegue en Strix Halo (128 GB de memoria unificada): los archivos Q8_0 (28,3 GB) y Q6_K (22,5 GB) caben en el APU y permiten contexto largo, por ejemplo 32.768 tokens con `-c 32768`.
- Analisis de imagenes en local: combinando cualquiera de los archivos con `mmproj-DaisyRose-27B-F16.gguf` se obtiene un asistente multimodal para descripcion de imagenes, extraccion de texto o preguntas sobre capturas, sin salida a la nube.
- Inferencia en GPU de 8 GB: el archivo IQ2_XXS (7,7 GB, 7,0 GB en GPU) permite ejecutar el modelo con contexto de unos 8K tokens, adecuado para prototipos y pruebas en tarjetas de gama baja.
- Evaluacion comparativa de formatos de cuantizacion: los datos de KL frente a BF16 publicados permiten medir el compromiso calidad/tamano de ROCmFPX frente a cuantizaciones estandar en un mismo backend.
- Chat con razonamiento activado por defecto: la plantilla de Qwen3.8 con thinking habilitado sirve para tareas de analisis y resolucion de problemas donde se quiere una traza de razonamiento, a costa de mayor latencia y tokens generados.
- Integracion en pipelines con endpoints compatibles: el tag `endpoints_compatible` facilita exponer el modelo mediante una API HTTP con llama-server para aplicaciones internas.

## Benchmarks y rendimiento

Calidad de cuantizacion medida como divergencia KL frente a los pesos BF16, sobre 40 fragmentos de 512 tokens de wikitext-2 en ingles; cada archivo se expandio a F16 y se evaluo en el mismo backend que la referencia. Menor es mejor.

| Build | Tamano | Perplejidad | KL a BF16 | Mismo token top |
|---|---:|---:|---:|---:|
| BF16 (referencia, no publicada) | 54,6 GB | 5,941 | - | - |
| Q8_0_ROCMFPX | 28,3 GB | 5,946 | 0,00025 | 99,3% |
| Q6_K_ROCMFPX | 22,5 GB | 5,947 | 0,0020 | 98,0% |
| Q4_0_ROCMFP4_STRIX_O8 | 19,2 GB | 5,998 | 0,019 | 94,0% |
| IQ2_XXS-8GB | 7,7 GB | 8,409 | 0,42 | 72,6% |
| Q8_0 estandar (comparacion, no subido) | 29,0 GB | 5,946 | 0,00037 | 99,2% |
| Q6_K estandar (comparacion, no subido) | 22,4 GB | 5,940 | 0,0018 | 97,9% |
| Q4_K_M estandar (comparacion, no subido) | 16,8 GB | 5,942 | 0,014 | 94,6% |

A 8 bits, ROCmFPX es mas pequeno que Q8_0 estandar y queda mas cerca de BF16; a 6 bits ambos formatos estan practicamente empatados; a 4 bits, Q4_K_M estandar es mas pequeno y mas fiel que el archivo ROCmFP4, que esta optimizado para los kernels ROCmFP4 de AMD. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 28,3 GB (Q8_0), 22,5 GB (Q6_K), 19,2 GB (Q4_0 ROCmFP4), 7,7 GB (IQ2_XXS, con unos 7,0 GB en GPU) mas 0,9 GB del codificador de vision si se usa entrada de imagen.
- GPUs recomendadas: Strix Halo (memoria unificada, 128 GB), GPUs AMD de 32 GB y de 24 GB; el archivo IQ2_XXS esta pensado para GPUs de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas AMD de 24 GB con Q4_0 ROCmFP4, y en tarjetas de 8 GB con IQ2_XXS y contexto corto.
- Opciones de despliegue: llama.cpp en el fork ROCmFPX (compilado con Vulkan o ROCm/HIP), mediante `llama-server` o `llama-quantize`; no es compatible con llama.cpp estandar para los archivos ROCmFPX.
- Ejemplo de ejecucion: `llama-server -m DaisyRose-27B-Q6_K_ROCMFPX.gguf --mmproj mmproj-DaisyRose-27B-F16.gguf -ngl 99 -c 32768 --jinja`.
- En 8 GB: `llama-server -m DaisyRose-27B-IQ2_XXS-8GB.gguf -ngl 99 -c 8192 -fa on --jinja`, o con vision en CPU anadiendo `--mmproj` y `--no-mmproj-offload` con `-c 4096`.
- Latencia y throughput: no disponibles; el autor solo verifico el funcionamiento en CPU y no ha publicado mediciones en Vulkan ni en ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-ROCmFPX (Q8_0) | 27,3B denso | No disponible | KL 0,00025 frente a BF16 | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| DaisyRose-27B en Q8_0 estandar | 27,3B denso | No disponible | KL 0,00037 frente a BF16 | Apache-2.0 | GGUF llama.cpp estandar |
| DaisyRose-27B en Q4_K_M estandar | 27,3B denso | No disponible | KL 0,014 frente a BF16, 16,8 GB | Apache-2.0 | GGUF llama.cpp estandar |
| DaisyRose-27B-ROCmFPX IQ2_XXS | 27,3B denso | Unos 8K tokens en 8 GB | KL 0,42 frente a BF16, 7,7 GB | Apache-2.0 | GGUF, pensado para 8 GB |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye datos de modelos de otros autores. El autor menciona tambien DeepSeek-V4.1-Flash-1214 para Strix Halo (128 GB) como otro de sus repositorios, pero sin datos comparativos de calidad.

## Limitaciones y advertencias

- El archivo IQ2_XXS de 8 GB degrada claramente la calidad: perplejidad 8,409 frente a 5,941 de BF16 y solo un 72,6% de coincidencia en el token top; el autor lo describe como claramente mas debil que el archivo de 4 bits y destinado solo a quien tenga una tarjeta de 8 GB.
- Los archivos ROCmFPX no cargan en llama.cpp estandar; requieren el fork ROCmFPX, lo que limita la portabilidad frente a GGUF convencionales.
- Solo se ha verificado en CPU; no hay pruebas publicadas en Vulkan ni en ROCm, por lo que el rendimiento real en GPU AMD es desconocido.
- El modo thinking esta activado por defecto en la plantilla de chat de Qwen3.8, lo que incrementa latencia y consumo de tokens si no se desactiva.
- Los datos de calidad se midieron en ingles (wikitext-2); no hay evaluacion multilingue ni de tareas especificas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- Es una publicacion no oficial de un tercero; la licencia Apache-2.0 se hereda del modelo base, pero la responsabilidad de uso en produccion recae en quien despliega.
- El contexto maximo real no esta documentado; los valores de 4K a 32K que aparecen en los ejemplos son configuraciones de ejecucion, no especificaciones del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DaisyRose-27B-ROCmFPX
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Otro repositorio del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
