# Harsha001/flint-v1.1-ROCmFPX

## Resumen

Flint v1.1 en formato ROCmFPX es una cuantización GGUF del modelo base RecursiveSI/flint-v1.1, un modelo de mezcla de expertos (MoE) de 39.785.323.895 parámetros totales y aproximadamente 2,5B parámetros activos por token, desarrollado por Recursive para tareas de agentes de programación. Esta versión, publicada por el usuario Harsha001, adapta los pesos para el fork de llama.cpp denominado ROCmFPX, que añade tipos de peso de baja precisión optimizados para GPU AMD mediante Vulkan y HIP/ROCm.

El modelo emplea 256 expertos con 6 activos por token, una arquitectura que reduce el coste computacional por inferencia manteniendo una capacidad de representación propia de un modelo denso de casi 40B. El repositorio incluye dos ficheros principales: una cuantización Q8_0_ROCMFPX de 41,1 GB y una Q4_0_ROCMFP4_Q8BASE de 23,3 GB, esta última pensada para máquinas con 32-64 GB de memoria.

La relevancia de esta publicación radica en que permite ejecutar un modelo MoE de casi 40B en hardware AMD de consumo y en plataformas como Strix Halo, con métricas de divergencia KL y perplejidad documentadas frente al modelo en BF16. No obstante, el autor advierte de que los ficheros solo se han verificado en CPU y aún no se han probado en GPU AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 256 expertos con 6 activos por token |
| Parametros totales | 39.785.323.895 |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q4_0_ROCMFP4_Q8BASE (Q6_K_ROCMFPX retirado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

Flint v1.1 es un transformer de tipo mezcla de expertos con 256 expertos enrutados, de los cuales se activan 6 por token, lo que da lugar a unos 2,5B parámetros activos sobre un total de 39,8B. Los expertos enrutados concentran aproximadamente el 95% de los pesos; el resto (atención, experto compartido, dos capas densas iniciales y capa de salida) es pequeño pero sensible a la cuantización, por lo que todas las versiones publicadas lo mantienen en 8 bits. La model card indica que el código, la configuración y la plantilla de chat de la versión 1.1 son idénticos a los de la versión 1.0.

El proceso de cuantización partió de una conversión a BF16 con `convert_hf_to_gguf.py` sobre la revisión `db1fdc0f`, seguida de la construcción de una matriz de importancia con 64 fragmentos de 2048 tokens de conversaciones de tipo agente y tool calling renderizadas con la plantilla de chat del propio modelo, y finalmente `llama-quantize --imatrix`. Se aplicó `LLAMA_ROCMFPX_TENSOR_SCALE=1` para compensar que los pesos de Flint son muy pequeños y que el paso mínimo fijo de la escala de bloque de ROCmFPX destruiría precisión sin ese ajuste. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional con modo de pensamiento previo a la respuesta (etiquetas think).
- Programación: el autor verificó respuestas correctas a una función Python `merge_sorted(a, b)` y a un one-liner de bash para contar líneas de ficheros `.py`.
- Uso como agente y tool calling: la matriz de importancia se construyó específicamente con chats agenticos y de llamada a herramientas.
- Razonamiento multi-paso orientado a tareas de agente.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles en esta versión (la model card menciona visión y MTP para otro modelo distinto del mismo autor).

## Casos de uso

- Agentes de programación en local: el modelo está diseñado para coding agents y su tamaño activo de 2,5B permite ejecutarlo en máquinas de 32-64 GB con la cuantización Q4, integrándolo en flujos de edición de código y ejecución de herramientas.
- Asistente de terminal y automatización de shell: la verificación del autor incluye un one-liner de bash, lo que indica aptitud para generar comandos y scripts de sistema.
- Tool calling en pipelines internos: al haberse construido la matriz de importancia con conversaciones de llamada a herramientas, el modelo es adecuado para orquestar funciones en aplicaciones propias.
- Despliegue en hardware AMD de consumo: con el fork ROCmFPX y compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`, puede servir como backend de generación de texto en GPU AMD (por ejemplo gfx1151 en Strix Halo o gfx1100 en RX 7900).
- Servidor de inferencia con llama-server: el autor documenta el arranque con `llama-server -m ... -ngl 999 -fa on --jinja --temp 1.0 --top-p 0.95 --top-k 20`, lo que permite exponer el modelo como API compatible con endpoints.
- Prototipado de agentes con contexto de chat: la plantilla de chat propia del modelo y el soporte de modo de pensamiento facilitan la evaluación de flujos conversacionales multi-turno.
- Experimentación con cuantización de baja precisión: el repositorio publica métricas de KL y perplejidad frente a BF16, útil para investigar el impacto de ROCmFP4 en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de calidad de cuantización medidas sobre 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF en BF16 (perplejidad BF16 de 84,70):

| Fichero | Tamano | Divergencia KL vs BF16 | Mismo token top que BF16 | Perplejidad |
|---|---:|---:|---:|---:|
| `flint-v1.1-Q8_0_ROCMFPX.gguf` | 41,1 GB | 0,256 | 88,0% | 84,87 |
| `flint-v1.1-Q6_K_ROCMFPX.gguf` (retirado) | 32,8 GB | 0,338 | 85,8% | 85,69 |
| `flint-v1.1-Q4_0_ROCMFP4_Q8BASE.gguf` | 23,3 GB | 0,568 | 79,5% | 85,73 |
| Referencia stock `Q8_0` (no subido) | 42,4 GB | 0,282 | 87,1% | no disponible |
| Referencia stock `Q4_K_M` (no subido) | 24,2 GB | 0,752 | 74,8% | no disponible |

El autor señala que la perplejidad de Flint 1.1 en texto enciclopédico es alta (84,7 frente a 19,1 en Flint 1.0) y que la divergencia KL crece con esa incertidumbre, por lo que recomienda comparar filas dentro de esta tabla y no con la del modelo anterior.

## Requisitos de hardware

- VRAM estimada: unos 41,1 GB para la cuantización Q8 y unos 23,3 GB para la Q4, más el overhead de contexto y el runtime.
- GPU recomendadas: el fork ROCmFPX está orientado a GPU AMD (Vulkan y HIP/ROCm), con destinos documentados gfx1151 (Strix Halo) y gfx1100 (RX 7900).
- Cabe en GPU de consumo: la Q4 de 23,3 GB está pensada para máquinas de 32-64 GB, lo que incluye configuraciones de memoria unificada como Strix Halo con 128 GB.
- Opciones de despliegue: fork HV3002/ROCmFPX de llama.cpp con `llama-server`; no son compatibles llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles para este modelo; la model card cita unos 21 tokens por segundo en un Strix Halo de 128 GB para un modelo distinto del mismo autor.
- Advertencia: los ficheros se comprobaron únicamente en CPU y no se han probado todavía en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint v1.1 ROCmFPX (Q4) | 39,8B totales, ~2,5B activos | no disponible | KL 0,568 vs BF16 | Apache-2.0 | GGUF para fork ROCmFPX |
| Flint v1.1 ROCmFPX (Q8) | 39,8B totales, ~2,5B activos | no disponible | KL 0,256 vs BF16 | Apache-2.0 | GGUF para fork ROCmFPX |
| Flint v1.1 stock llama.cpp Q4_K_M | 39,8B totales, ~2,5B activos | no disponible | KL 0,752 vs BF16 | Apache-2.0 | GGUF estándar |
| Flint v1.0 (archivado) | no disponible | no disponible | perplejidad 19,1 en WikiText-2 | no disponible | GGUF ROCmFPX |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~40B orientados a agentes de código) en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros requieren la rama `main` de HV3002/ROCmFPX del 19 de diciembre de 2026 o posterior; la rama antigua `qwen4` se mantiene como alternativa. llama.cpp estándar, LM Studio y Ollama no pueden cargarlos.
- No se han probado en GPU AMD: solo se verificaron en CPU.
- La perplejidad en texto enciclopédico es alta (84,7), lo que indica menor confianza del modelo en dominios generales y mayor sensibilidad a la cuantización.
- La cuantización Q4 reduce la coincidencia de token top con BF16 al 79,5%, frente al 88,0% de la Q8.
- No es una publicación oficial de Recursive; el crédito del modelo corresponde a sus autores.
- No hay información sobre sesgos, idiomas soportados ni restricciones adicionales de uso más allá de la licencia Apache-2.0.
- Riesgo de alucinación: no evaluado en la información disponible; el modo de pensamiento previo no garantiza corrección factual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/flint-v1.1-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Versión anterior archivada: https://huggingface.co/Harsha001/flint-ROCmFPX
- Modelo del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
