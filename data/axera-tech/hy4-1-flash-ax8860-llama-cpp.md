# AXERA-TECH/Hy4.1-flash-AX8860-llama.cpp

## Resumen

Hy4.1-flash-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH para ejecutar el modelo Tencent Hy4.1-flash-INT4 (218,94B parámetros totales) sobre la NPU AX8860P mediante llama.cpp con el backend ggml-axera. El modelo base es un transformer MoE con 1024 expertos y enrutamiento top-16, 42 capas con atención híbrida (SWA local y MLA-DSA dispersa) y una tabla Engram de vocabulario de 118 GiB que se lee en streaming desde NVMe SSD.

El repositorio no contiene los pesos GGUF (unos 204 GiB), sino los binarios ARM64 estáticamente compilados, los scripts de conversión de safetensors a GGUF y los scripts de arranque y benchmark. La relevancia de esta ficha reside en que documenta un caso real de inferencia de un MoE de más de 200B parámetros en un dispositivo de borde con 112 GiB de CMM, sin compilación offline a `.axmodel`, con resultados medidos de hasta 370 t/s en prefill y 18,96 t/s en decode, y con 100% de acierto en pruebas NIAH de 16K y 128K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas, atención híbrida SWA local / MLA-DSA dispersa, más tabla Engram de vocabulario en NVMe |
| Parametros totales | 218,94B |
| Parametros activos | Top-16 de 1024 expertos enrutados |
| Longitud de contexto | Hasta 131.072 tokens (128K) en configuración verificada; 16K por defecto en `run.sh` |
| Tipos de cuantizacion | Q4_0 para expertos enrutados (reempaquetado sin pérdida desde INT4 compressed-tensors), Q8_0 para capas lineales FP8 y tabla Engram |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | other |
| Formato de pesos | Safetensors (origen, tencent/Hy4.1-flash-INT4) y GGUF (generado por el script de conversión, ~204 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 218,94B parámetros con 1024 expertos y activación top-16 por token, distribuido en 42 capas que combinan atención de ventana deslizante local (SWA) con atención MLA-DSA dispersa. Incluye una tabla Engram de vocabulario de 118,02 GiB (`per_layer_token_embd.weight`) que en el despliegue en AX8860P se lee token a token desde NVMe SSD mediante `io_uring + O_DIRECT`, en lugar de residir en memoria. El paquete de AXERA no modifica los pesos del modelo base: el script `convert/convert_hf_to_gguf.py` (con `conversion/hy_v4_flash.py`) reempaqueta los expertos INT4 de `compressed-tensors` a Q4_0 sin descompresión y recompresión, y convierte las lineales FP8 y la tabla Engram a Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base `tencent/Hy4.1-flash-INT4`, que no se incluye en la información proporcionada. Como innovación de despliegue, el backend ggml-axera ejecuta la totalidad de las 42 capas MLA en la NPU y cachea el grafo compilado en `AXERA_CACHE_DIR` para reutilizarlo en arranques posteriores. La decodificación especulativa con `ngram-mod` se descarta por ahora: aunque alcanza una tasa de aceptación del 49,5% (54/109), la verificación de varios tokens multiplica los expertos activados por paso y reduce el rendimiento a 2,0–4,1 t/s frente a 18,96 t/s en decodificación normal.

## Capacidades

- Generación de texto en chino e inglés con contexto largo (hasta 128K tokens verificados).
- Razonamiento y recuperación de información en contexto extenso: 100% de acierto en pruebas NIAH de 16K (15.975 tokens) y 128K (127.372 tokens) con profundidad aleatoria del 50%.
- Servidor compatible con la API de OpenAI (`llama-server`, puerto 8080), lo que permite integrarlo en clientes y frameworks que hablen el protocolo OpenAI.
- Ejecución en modo CLI (`llama-cli`, `llama-completion`) para inferencia puntual y en `llama-bench` / `llama-perplexity` para evaluación.
- Enrutamiento MoE con 1024 expertos y activación top-16 por token, con ejecución de las capas MLA en la NPU.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de documentación técnica bilingüe chino-inglés en dispositivo de borde: el modelo puede mantener conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite cargar manuales completos o bases de conocimiento extensas sin recuperación externa, aprovechando el 100% de acierto en NIAH a 128K.
- Análisis de contratos o informes largos en local: con 128K de ventana y 20,3 GiB de CMM libres tras cargar el contexto, es viable procesar documentos de decenas de miles de tokens en un equipo sin conexión a la nube.
- Servicio interno de generación de texto con API OpenAI: `llama-server` expone un endpoint compatible con OpenAI en el puerto 8080, de modo que aplicaciones existentes pueden apuntar a la placa AX8860P sin cambiar el código cliente.
- Evaluación de calidad y perplejidad en modelos MoE de gran escala: `llama-perplexity` y `llama-bench` incluidos en `bin/` permiten medir perplejidad y throughput (prefill y decode) sobre el mismo hardware antes de desplegar.
- Prototipado de asistentes en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en la placa con pesos en NVMe local, los datos no salen del dispositivo, lo que encaja en escenarios con restricciones de confidencialidad.
- Investigación sobre inferencia de MoE con tablas de vocabulario en almacenamiento secundario: el paquete documenta el patrón de streaming `io_uring + O_DIRECT` de la tabla Engram de 118 GiB, útil como referencia para reproducir despliegues similares en otros aceleradores.
- Generación de resúmenes y extracción de información en pipelines por lotes: con 291–370 t/s de prefill en `pp512`/`pp2048`, es adecuado para procesar lotes de documentos cortos y medianos donde el cuello de botella es la fase de prefill.

## Benchmarks y rendimiento

Datos medidos en AX8860P con 112 GiB de CMM, NVMe SSD, `AXERA_PLE_CMM=0` y `AXERA_ASYNC_STREAM=0`:

| Escenario / metrica | Resultado | Notas |
|---|---|---|
| Prefill `pp512` (`-b 512 -ub 512`) | 291,96 ± 1,98 t/s | 342 t/s en cálculo puro de NPU en caliente, con ~206 ms de lectura de Engram desde NVMe |
| Prefill `pp2048` (`-b 1024 -ub 1024`) | 313,25 ± 0,14 t/s | 42 capas MLA ejecutadas íntegramente en NPU |
| Prefill `pp2048` (`-b 2048 -ub 2048`) | 370,35 ± 5,43 t/s | Configuración recomendada; 433,9 t/s en cálculo puro de NPU en caliente |
| Decode en contexto corto (`llama-server`) | 18,96 t/s | 1024 expertos top-16, 42 capas MLA y lectura streaming de Engram |
| NIAH 16K (15.975 tokens) | 100% de acierto | `pp` 83,99 t/s / `tg` 9,19 t/s |
| NIAH 128K (127.372 tokens) | 100% de acierto | `graph reallocs = 0`; 20,3 GiB de CMM libres |
| Decodificación especulativa `ngram-mod` | 2,0–4,1 t/s | Tasa de aceptación 49,5% (54/109), pero peor que decodificación normal |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Placa objetivo: AX8860P con 112 GiB de CMM configurados (ajustable con `ax-config`).
- Almacenamiento: NVMe SSD obligatorio en la práctica; el GGUF ocupa ~204 GiB, de los cuales 118,02 GiB corresponden a la tabla Engram. No se recomienda eMMC.
- Variable de entorno obligatoria: `AXERA_PLE_CMM=0` para evitar intentar cargar la tabla Engram en CMM.
- Conversión a GGUF: se realiza en un host x86 con Python 3.10+, PyTorch, NumPy, safetensors y sentencepiece/transformers; se recomienda disponer de al menos 240 GB de disco.
- Despliegue: binarios ARM64 estáticamente compilados en `bin/` (`llama-server`, `llama-cli`, `llama-completion`, `llama-bench`, `llama-perplexity`) y scripts `run.sh` y `bench.sh`.
- No cabe en GPU de consumo: el modelo completo requiere ~204 GiB de pesos más el streaming de la tabla Engram, por lo que no es viable en RTX 4090 ni en GPUs de 24–80 GB.
- Latencia y throughput: ver la tabla de benchmarks; el prefill escala de 291,96 t/s (`pp512`) a 370,35 t/s (`pp2048 -ub 2048`) y el decode se sitúa en 18,96 t/s en contexto corto y 9,19 t/s en 16K.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-INT4 (base) | 218,94B (MoE, top-16 de 1024) | Hasta 128K verificado en este despliegue | other | Safetensors en HF y ModelScope |
| Hy4.1-flash-AX8860-llama.cpp (este paquete) | Mismo modelo base | Hasta 128K verificado | other | Binarios y scripts en HF; GGUF pendiente de subida |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye los pesos GGUF (~204 GiB); es necesario descargar los safetensors oficiales de `tencent/Hy4.1-flash-INT4` y ejecutar la conversión en un host x86 con al menos 240 GB de disco.
- La licencia es `other`: no se detallan en la información disponible los términos de uso comercial, por lo que deben consultarse en la model card del modelo base antes de un despliegue en producción.
- Idiomas soportados únicamente chino e inglés; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación no cuantificado: no se publican resultados de benchmarks de conocimiento o razonamiento (MMLU, GSM8K, HumanEval) en la información disponible.
- La decodificación especulativa con `ngram-mod` degrada el rendimiento (2,0–4,1 t/s frente a 18,96 t/s) y debe mantenerse desactivada hasta que se soporte el draft head MTP.
- El rendimiento depende críticamente del almacenamiento: la tabla Engram de 118,02 GiB se lee en streaming desde NVMe; usar eMMC o un SSD lento degradará el decode y el prefill.
- El contexto de 128K consume gran parte de la CMM: tras cargar 127.372 tokens quedan 20,3 GiB libres, lo que limita el margen para otras cargas en la placa.
- Los binarios están compilados estáticamente para ARM64 en AX8860P; no son portables a otras plataformas sin recompilación.
- El primer arranque compila el grafo de NPU y lo cachea en `AXERA_CACHE_DIR`; sin esa caché en NVMe, el arranque inicial es más lento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Hy4.1-flash-AX8860-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo base en ModelScope: https://www.modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash-INT4
