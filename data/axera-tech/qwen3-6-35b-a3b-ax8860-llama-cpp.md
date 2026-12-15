# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp es una distribución cuantizada en formato GGUF (NVFP4) del modelo Qwen/Qwen3.6-35B-A3B, preparada por AXERA-TECH para ejecutarse sobre la NPU AX8860 mediante llama.cpp con el backend ggml-axera. El modelo base es un transformer de arquitectura MoE con 35B parámetros totales y 3B activos por token, con soporte de entrada de texto e imagen y una ventana de contexto de hasta 262.144 tokens.

La relevancia de esta ficha reside en que demuestra la viabilidad de servir un modelo MoE de 35B en hardware de borde (edge) con memoria LPDDR5X-7500 y un ancho de banda teórico de 240 GB/s, alcanzando 75–76 tokens/s en decodificación simple y hasta 164,8 tokens/s agregados con concurrencia y decodificación especulativa DFlash2. Incluye además MTP adaptativo, servidor compatible con la API de OpenAI y soporte multimodal de imagen.

El repositorio ocupa 23,5 GB y acumula 3.460 descargas. La licencia y los idiomas no están declarados en los metadatos de Hugging Face, por lo que deben verificarse en el modelo base antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con codificador de visión para entrada de imagen |
| Parametros totales | 35B (según el nombre del modelo; no verificado en el repositorio) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (formato GGUF cuantizado) |
| Idiomas soportados | No disponible (la model card incluye ejemplos en chino e inglés) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp / ggml-axera) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Mixture of Experts con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La distribución de AXERA-TECH mantiene esta arquitectura y añade un codificador de visión para entrada de imagen, con resolución configurable (por ejemplo, 640×480 mediante la variable `VIT`).

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Las innovaciones técnicas destacadas en esta distribución son de inferencia, no de entrenamiento: decodificación especulativa por difusión de bloques DFlash2, MTP (multi-token prediction) adaptativo según el contenido, decodificación especulativa con borrador (draft) y servicio multi-concurrencia con hasta 8 slots (`-np 1..8`) y KV cache unificada (`--kv-unified`).

## Capacidades

- Generación de texto en chino e inglés, con ejemplos de razonamiento matemático, código Python y C++, JSON estructurado y conversación.
- Entrada multimodal de imagen: descripción de imágenes mediante el codificador de visión integrado.
- Decodificación especulativa DFlash2 con retroceso automático a decodificación simple cuando la aceptación es baja (por ejemplo, en preguntas y respuestas en chino).
- MTP adaptativo que ajusta la especulación según el tipo de contenido (código, matemáticas, tablas, traducción).
- Servicio compatible con la API de OpenAI mediante `run.sh -s <puerto>`.
- Multi-concurrencia de hasta 8 peticiones simultáneas con KV cache unificada.
- Contexto largo de hasta 256K tokens con prefill y decodificación medidos.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada en dispositivo: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentación de producto en la misma ventana sin truncar.
- Generación de código en pipelines de integración: con 120 tokens/s en decodificación DFlash2 para código Python y 112 tokens/s para C++, es adecuado para autocompletado y generación de fragmentos en herramientas de desarrollo locales sobre NPU.
- Procesamiento de documentos largos en el borde: la ventana de 256K tokens y un prefill de 1.152 tokens/s a 254.851 tokens permiten resumir o extraer información de contratos, informes o expedientes sin enviar datos a la nube.
- Descripción y análisis de imágenes: el codificador de visión integrado permite generar descripciones de imágenes en dispositivos con NPU AX8860, útil en inspección visual o accesibilidad.
- Servicio multi-usuario en hardware embebido: con `-np 8` y DFlash2 se obtienen 164,8 tokens/s agregados con 4 usuarios y 162,3 tokens/s con 8, suficiente para un asistente interno compartido en una oficina o planta.
- Generación de JSON estructurado para integración con sistemas: DFlash2 alcanza 150 tokens/s en salida JSON, el mejor caso medido, lo que lo hace adecuado para extracción de campos y respuesta a APIs internas.
- Razonamiento matemático asistido: 140,9 tokens/s en matemáticas en chino y 123,3 tokens/s en matemáticas en inglés con DFlash2, útil para tutores o calculadoras razonadas locales.

## Benchmarks y rendimiento

Los datos siguientes son mediciones de inferencia publicadas por el autor en la model card, sobre AX8860 con LPDDR5X-7500 (240 GB/s), decodificación greedy y media de 3 rondas. No son benchmarks de calidad (MMLU, HumanEval, GSM8K), sino de rendimiento.

| Escenario (N = 1, n_predict = 256) | Plain decode (tok/s) | DFlash2 decode (tok/s) | Aceleración | TTFT (ms) |
|---|---:|---:|---:|---:|
| Matemáticas en chino | 75,5 | 140,9 | 1,87× | 275,6 |
| Razonamiento matemático en inglés | 75,6 | 123,3 | 1,63× | 267,2 |
| JSON estructurado | 75,5 | 150,0 | 1,99× | 281,9 |
| Código Python | 75,6 | 120,0 | 1,59× | 274,3 |
| Algoritmo C++ | 75,5 | 112,1 | 1,48× | 264,6 |
| Preguntas y respuestas en chino | 75,6 | 66,6 (retroceso automático) | 0,88× | 265,5 |
| Media de 6 categorías | 75,5 | 118,8 | 1,57× | 274,8 |

| Concurrencia (`-np 8`) | TTFT Plain → Opt (ms) | Decode por usuario (tok/s) | Decode agregado (tok/s) | E2E (tok/s) |
|---|---:|---:|---:|---:|
| N = 1 (DFlash2 1×8) | 211 → 200 | 113,1 | 113,8 | 80,4 |
| N = 2 (DFlash2 2×8) | 438 → 269 (1,63×) | 65,8 | 121,9 | 98,2 |
| N = 4 (DFlash2 4×8) | 896 → 355 (2,53×) | 47,2 | 164,8 | 138,6 |
| N = 8 (Auto-Plain b8) | 1799 → 685 (2,63×) | 23,4 | 162,3 | 138,0 |

| Contexto (N = 1) | Prefill Plain (tok/s) | Prefill DFlash2 (tok/s) | Decode Plain (tok/s) | Decode DFlash2 (tok/s) | Aceleración decode |
|---|---:|---:|---:|---:|---:|
| 4K (3.942 tok) | 4801,9 | 4292,8 | 69,8 | 104,0 | 1,49× |
| 8K (7.843 tok) | 4332,9 | 3909,6 | 67,3 | 95,0 | 1,41× |
| 16K (15.645 tok) | 4148,1 | 3830,9 | 61,2 | 93,0 | 1,52× |
| 128K (129.936 tok) | 1880,0 | 1847,7 | 26,3 | 65,7 | 2,50× |
| 256K (254.851 tok) | 1162,0 | 1152,0 | 16,1 | 43,2 | 2,68× |

MTP adaptativo (`DFLASH=0`): 86,8 tok/s en código (aceptación 0,752), 84,1 en matemáticas (0,699), 83,1 en tablas Markdown (0,646); en traducción y textos en prosa la aceleración es 1,00×. Forzando MTP se alcanzan 96,9 tok/s en código, con caídas en prosa (61,0 y 60,4 tok/s).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU AXERA AX8860 con SDK V0.5.1 o superior. El modelo no está pensado para GPU convencional; requiere el backend ggml-axera.
- Memoria: el repositorio ocupa 23,5 GB; la NPU AX8860 usa LPDDR5X-7500 con 240 GB/s de ancho de banda teórico. No se detalla la VRAM o memoria mínima exacta, pero el tamaño del repo y la ventana de 256K con KV cache unificada implican varios GB adicionales de memoria para el contexto.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) mediante esta distribución, ya que depende del backend ggml-axera para AX8860.
- Opciones de despliegue: llama.cpp con ggml-axera, servidor compatible con OpenAI (`run.sh -s <puerto>`), modo chat por línea de comandos (`run.sh -c`) y scripts `run.sh` / `bench.sh` incluidos.
- Latencia y throughput medidos: TTFT de 200–282 ms con DFlash2 en N = 1; hasta 685 ms con 8 usuarios; 75,5 tok/s en decodificación simple y 164,8 tok/s agregados con 4 usuarios.
- Nota: los ficheros descargados de Hugging Face no tienen permisos de ejecución; deben invocarse con `sh`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la información proporcionada. La comparación cuantitativa con alternativas de la misma categoría (otros MoE de ~35B con 3B activos o distribuciones GGUF para NPU) queda como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp | 35B totales / 3B activos | 262.144 | No disponible | GGUF para AX8860 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | No disponible en la información | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo funciona en NPU AX8860 con SDK V0.5.1+; no es portable a GPU o CPU sin otra distribución.
- La decodificación DFlash2 puede degradar el rendimiento (0,88× en preguntas y respuestas en chino) y depende de un retroceso automático que no siempre es óptimo.
- MTP forzado reduce el rendimiento en prosa y textos largos (hasta 60,4 tok/s frente a 76,3 en decodificación simple).
- Licencia no declarada en el repositorio: debe verificarse en Qwen/Qwen3.6-35B-A3B antes de uso comercial.
- Idiomas no declarados oficialmente; los ejemplos y mediciones se centran en chino e inglés.
- Riesgo de alucinación no evaluado: no hay benchmarks de calidad publicados en la información disponible.
- El contexto de 256K con 8 usuarios simultáneos reduce el contexto por slot a 32K (`NP=8 CTX=262144`).
- Los parámetros del modelo base no están verificados en el repositorio (el recuento aparece sin verificar en los metadatos).
- El tamaño del repo (23,5 GB) y la KV cache para 256K exigen planificar la memoria de la NPU con margen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
