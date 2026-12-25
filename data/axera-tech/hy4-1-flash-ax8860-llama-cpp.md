# AXERA-TECH/Hy4.1-flash-AX8860-llama.cpp

## Resumen

Hy4.1-flash-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH para ejecutar el modelo Tencent Hy4.1-flash-INT4 (218,94B parámetros totales) en la placa de desarrollo AX8860P mediante llama.cpp con el backend NPU `ggml-axera`. No es un modelo nuevo: es una distribución de binarios compilados para ARM64, scripts de conversión de safetensors a GGUF y utilidades de arranque y benchmark que permiten correr el modelo sin compilación offline de `.axmodel`.

El modelo subyacente es un MoE con 1024 expertos y enrutamiento top-16, 42 capas con atención híbrida SWA/MLA-DSA y una tabla Engram de vocabulario de 118 GiB que se lee en streaming desde NVMe SSD. La relevancia de este repositorio es demostrar inferencia de un modelo de 218,94B en una sola placa con 112 GiB de CMM, con 100% de recuperación en pruebas NIAH de 16K y 128K tokens.

El repositorio (0,1 GB) no incluye los pesos: el GGUF resultante ocupa unos 204 GiB y debe generarse localmente a partir de los safetensors oficiales de `tencent/Hy4.1-flash-INT4`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas, atención híbrida SWA / MLA-DSA, enrutamiento latente top-16 sobre 1024 expertos |
| Parámetros totales | 218,94B |
| Parámetros activos | No disponible (top-16 de 1024 expertos; no se indica el número exacto de parámetros activos) |
| Longitud de contexto | 128K tokens (16K por defecto en `run.sh`; 131072 con `CTX=131072`) |
| Tipos de cuantización | Q4_0 (expertos enrutados, reempaquetado sin pérdida desde INT4) y Q8_0 (capas lineales FP8 y tabla Engram) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (generado desde safetensors `compressed-tensors` INT4 del modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 218,94B parámetros con 1024 expertos y activación top-16 mediante enrutamiento en espacio latente. Consta de 42 capas con un esquema de atención híbrido que combina ventana deslizante (SWA) y MLA-DSA dispersa. Incluye una tabla Engram de vocabulario de 118,02 GiB (`per_layer_token_embd.weight`) que se lee por token en tiempo real desde NVMe SSD mediante `io_uring` y `O_DIRECT`, lo que permite mantener el modelo en 112 GiB de CMM sin cargar la tabla completa en memoria.

El repositorio de AXERA-TECH aporta el backend `ggml-axera` para NPU, con aceleración de las 42 capas MLA mediante copia cero de `k_cache` y recorte de ventanas causal/SWA. El script de conversión (`conversion/hy_v4_flash.py`) reempaqueta los expertos INT4 `compressed-tensors` a Q4_0 sin descompresión y recompresión, evitando pérdida de precisión, y convierte las capas lineales FP8 y la tabla Engram a Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento de largo alcance con ventana de hasta 128K tokens; validado con 100% de recuperación en pruebas NIAH a 16K y 128K.
- Ejecución de MoE con 1024 expertos y activación top-16 por token.
- Servidor compatible con la API de OpenAI (`llama-server`) para integración en aplicaciones.
- Inferencia por línea de comandos (`llama-cli`, `llama-completion`) y evaluación de perplejidad (`llama-perplexity`).
- Benchmark integrado (`llama-bench`, `bench.sh`) para medir prefill y decode.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Procesamiento de documentos largos en dispositivo: el modelo mantiene 128K tokens de contexto con 100% de recuperación NIAH, adecuado para resumir o consultar contratos, informes o expedientes que no deben salir de la placa.
- Asistente local en chino e inglés: el servidor OpenAI-compatible permite desplegar un chatbot multi-turno en la AX8860P sin conexión a la nube, con 16K de contexto por defecto.
- Análisis de código y texto técnico en entornos aislados: la ventana de 128K permite cargar repositorios o documentación extensa y hacer preguntas sobre ellos en local.
- Evaluación de modelos MoE en hardware NPU: el paquete incluye `bench.sh` para reproducir `pp512`, `pp2048` y `tg32`, útil para caracterizar el rendimiento de `ggml-axera` frente a otras configuraciones.
- Prototipado de pipelines de conversión: los scripts `convert/` permiten reproducir la conversión INT4/FP8 a GGUF Q4_0/Q8_0 y validar el flujo antes de escalar a otros modelos.
- Inferencia en el borde con requisitos de privacidad: al ejecutarse íntegramente en la placa con almacenamiento NVMe local, encaja en escenarios donde los datos no pueden enviarse a servicios externos.
- Investigación en decodificación especulativa: el README documenta resultados con `ngram-mod` (49,5% de aceptación) y sirve como base para experimentar con MTP draft head cuando esté disponible.

## Benchmarks y rendimiento

| Escenario | Resultado | Notas |
|---|---|---|
| Prefill `pp512` (`-b 512 -ub 512`) | 291,96 ± 1,98 t/s | 342 t/s en NPU puro en caliente, con ~206 ms de lectura Engram desde NVMe |
| Prefill `pp2048` (`-b 1024 -ub 1024`) | 313,25 ± 0,14 t/s | 42 capas MLA en NPU con copia cero de `k_cache` |
| Prefill `pp2048` (`-b 2048 -ub 2048`) | 370,35 ± 5,43 t/s | Configuración recomendada; 433,9 t/s en NPU puro en caliente |
| Decode (contexto corto en caliente, `llama-server`) | 18,96 t/s | 1024 expertos top-16 + 42 capas MLA + streaming Engram |
| NIAH 16K (15.975 tokens) | 100% de acierto | `pp` 83,99 t/s / `tg` 9,19 t/s |
| NIAH 128K (127.372 tokens) | 100% de acierto | `graph reallocs = 0`; 20,3 GiB de CMM libres |
| Decodificación especulativa `ngram-mod` | 2,0–4,1 t/s | Aceptación 49,5% (54/109); más lenta que decode normal |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Placa AX8860P con 112 GiB de CMM configurados mediante `ax-config`.
- Almacenamiento NVMe SSD obligatorio para el GGUF de ~204 GiB (118,02 GiB corresponden a la tabla Engram); no usar eMMC.
- Variable de entorno `AXERA_PLE_CMM=0` obligatoria para evitar intentar cargar la tabla Engram en CMM.
- Memoria LPDDR5X con ~188,5 GB/s de ancho de banda en la plataforma medida.
- No cabe en GPU de consumo: el modelo completo requiere 112 GiB de memoria más streaming desde SSD.
- Despliegue mediante binarios ARM64 estáticos de `llama.cpp` incluidos en `bin/` (`llama-server`, `llama-cli`, `llama-completion`, `llama-bench`, `llama-perplexity`).
- La conversión a GGUF se realiza en un host x86 con Python 3.10+, PyTorch, NumPy, safetensors y sentencepiece/transformers, con al menos 240 GB de disco libre.
- Throughput medido: prefill hasta 370,35 t/s en `pp2048` con `ubatch=2048` y decode de 18,96 t/s en contexto corto en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-AX8860-llama.cpp (este) | 218,94B totales, MoE top-16 de 1024 expertos | 128K | other | Binarios y scripts en Hugging Face; GGUF de ~204 GiB generado localmente |
| tencent/Hy4.1-flash-INT4 (modelo base) | 218,94B totales, MoE top-16 de 1024 expertos | No disponible | other | Safetensors en Hugging Face y ModelScope |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos GGUF: es necesario descargar los safetensors oficiales (varios cientos de GB) y convertirlos localmente, con al menos 240 GB de disco libre en el host de conversión.
- El despliegue está acoplado al hardware AX8860P y a los binarios ARM64 de `ggml-axera`; no es portable a GPU convencional ni a otras NPU sin recompilación.
- La licencia es "other": deben revisarse los términos del modelo base `tencent/Hy4.1-flash-INT4` antes de cualquier uso comercial.
- Idiomas soportados limitados a chino e inglés; el rendimiento en castellano no está documentado.
- La decodificación especulativa con `ngram-mod` degrada el rendimiento (2,0–4,1 t/s frente a 18,96 t/s) por el aumento de expertos activados por paso; debe permanecer desactivada hasta que haya soporte de MTP draft head.
- El decode en contexto corto es de 18,96 t/s y baja a 9,19 t/s en NIAH de 16K, lo que limita su uso interactivo en contextos largos.
- La tabla Engram se lee desde SSD en cada token; un almacenamiento lento o saturado degrada gravemente la latencia.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) para este modelo en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.
- Riesgo de alucinación y sesgos: no disponible en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Hy4.1-flash-AX8860-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo base en ModelScope: https://www.modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash-INT4
- Código fuente de llama.cpp con backend AXERA: https://github.com/AXERA-TECH/llama.cpp-axera
