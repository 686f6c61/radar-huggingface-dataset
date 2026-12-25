# Levier-IA/Qwen4-35B-A3B-XENO-v7e4

## Resumen

Qwen4-35B-A3B-XENO-v7e4 es un paquete de despliegue listo para GPU derivado del modelo base Qwen/Qwen4-35B-A3B, publicado por Levier-IA el 21 de diciembre de 2026. No es un ajuste fino de pesos: el repositorio redistribuye los pesos originales comprimidos sin pérdida en 33 ficheros `.safetensors.xnt` (formato XNT1 modo 3, 75,45 GB frente a 113,65 GB en BF16 bruto) y los envía junto con una pila de ejecución (TensorFold 1.3.8, cargador CUDA `libxeno_xnt_cuda.so`, banco de sidecars y adaptador OpenAI API) pensada para NVIDIA DGX Spark con GPU GB10 (`sm_121`).

El problema que resuelve es operativo: desplegar un MoE de 35B de parámetros con 512K de contexto en un equipo con 121 GiB de memoria unificada sin desempaquetar ningún `.safetensors` en disco. Según las mediciones certificadas del autor, el arranque en frío baja a 40,3 s (11,37× sobre decodificación XNT1 en CPU NEON y 1,43× sobre BF16 sin comprimir) y el servicio alcanza 448,75 tok/s agregados con concurrencia x8 y 524.288 tokens de ventana.

Es relevante por su enfoque de compresión exacta y por el componente `SELFWRITE`, un injerto de adaptadores de bajo rango exportables que permite intercambiar el factor `alpha` en caliente sin recargar el modelo base. La licencia Apache-2.0 y la ausencia de pesos copiados fuera de formato permiten integrarlo en pipelines internos con las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador de arquitectura `qwen4_moe`; capacidades de vision referenciadas en la pila) |
| Parametros totales | 35B (según el identificador del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (según el identificador A3B del modelo base) |
| Longitud de contexto | 524.288 tokens (512K), configurado con `MAX_CONTEXT_LEN=524288` |
| Tipos de cuantizacion | No es cuantizacion con perdida: compresion sin perdida XNT1 modo 3 (modos 0/1/2/3 en decodificador), base en BF16 exacto y cuantizacion E4M3 de 128×128 fusionada en la ruta CUDA |
| Idiomas soportados | Inglés, francés y chino (etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | 33 shards `.safetensors.xnt` (75,45 GB); 0 ficheros `.safetensors` desempaquetados en disco; exportación de sidecars en `.safetensors` alineados a 256 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 35.000 millones de parámetros con 3.000 millones activos por token, etiquetado como `qwen4_moe` y distribuido originalmente como Qwen/Qwen4-35B-A3B. El repositorio XENO no documenta regimen de entrenamiento ni datos de preentrenamiento, ajuste instruccional o preferencias (RLHF/DPO): no hay información disponible al respecto en la model card.

La innovación del paquete está en la ruta de carga y ejecución. Los 1.466 tensores (de ellos 978 en BF16) se empaquetan en 3.468.182 bloques que se reparten en modo 3 (3.468.128 bloques), modo 2 (54), modo 1 (0) y modo 0 (0), con verificación SHA-256 que reporta 0 discrepancias de 1.466; es decir, la compresión es bit-exacta frente al BF16 original. El cargador CUDA para `sm_121` decodifica los cuatro modos y fusiona una cuantizacion IEEE-754 E4M3 de bloques 128×128 directamente en buffers de GPU, con `memcmp == 0` frente a la referencia en CPU y sin uso de pila (`0 B` stack/spill). Sobre eso se apoya TensorFold 1.3.8 con caché LRU real, `max_released_xnt=36` y expertos enrutados representados como huecos dispersos en `memfd`, de modo que los 33 shards se liberan al terminar la capa 40 y la memoria compartida estable se queda en 75 MiB. La reserva total del modelo es de 37,84 GiB sobre 121 GiB unificados.

## Capacidades

- Generación de texto autoregresiva con ventana de 524.288 tokens, suficiente para libros completos, bases de código extensas o historiales largos de conversación.
- Razonamiento y matemáticas en el nivel propio del modelo base Qwen4-35B-A3B; no se aportan benchmarks específicos del paquete XENO.
- Generación de código y asistencia de programación mediante el mismo modelo base; la pila compila bibliotecas de gramática (`libtfgrammar.so`) que sugieren decodificación restringida.
- Soporte de vision mencionado en la descripción de compilación de la imagen (`vision libs`), sin especificaciones detalladas en la model card.
- Endpoint compatible con OpenAI en `http://0.0.0.0:8888/v1`, que habilita tool calling y agentes en la medida en que lo permita el servidor y el modelo base; no se documenta el detalle de function calling.
- Servicio concurrente con `PARALLEL=8` y `DECODE_GRAPH=1`, con métricas de TTFT y TPOT por nivel de concurrencia.
- Panel opcional SparkDash en el puerto 5555 para supervisión de la instancia.
- Adaptadores de bajo rango de `SELFWRITE` con ortogonalización Gram-Schmidt en FP64 (error menor que 1e-12), banco de 4 ranuras en GPU, tap de captura `TFCAP01` e intercambio en caliente de `alpha` sin recargar el modelo base.

## Casos de uso

- Atención al cliente automatizada: el servidor expone 524.288 tokens de contexto con 8 hilos de concurrencia, lo que permite mantener conversaciones multi-turno con historiales de soporte muy largos sin truncar. La latencia medida es de 191,5 ms de TTFT y 17,15 ms por token con 8 peticiones simultáneas.
- Análisis de repositorios completos: con 512K de ventana se puede inyectar una base de código mediana junto con su documentación y trazas de fallos en una sola petición, útil para triaje de errores y propuestas de parche.
- Servicio interno de generación de código sobre una DGX Spark: el endpoint compatible con OpenAI permite sustituir una API remota por una instancia local con 448,75 tok/s agregados en el mismo hardware, manteniendo el código dentro de la red corporativa.
- Ajuste ligero sin reentrenar: el injerto `SELFWRITE` captura activaciones con `TFCAP01`, entrena adaptadores de bajo rango y permite variar `alpha` en caliente para medir el efecto de un adaptador sin nuevos arranques del modelo.
- Despliegue en entornos con disco limitado: la huella de 75,45 GB en `safetensors.xnt`, un 33,6 % menor que los 113,65 GB en BF16, reduce el tiempo de aprovisionamiento y el espacio en repositorios de artefactos.
- Investigación sobre cuantizacion y compresión de MoE: los 3.468.182 bloques con verificación SHA-256 y la ruta de cuantizacion E4M3 fusionada sirven como referencia reproducible para validar decodificadores sin pérdida en Blackwell.
- Multilingüe EN/FR/ZH: generación y resumen de documentos en inglés, francés y chino con una única instancia, aplicable a equipos de documentación técnica en esos tres idiomas.

## Benchmarks y rendimiento

Los datos siguientes proceden de `benchmarks/results/certified_live_bench.json` del repositorio del autor, medidos en DGX Spark GB10 con contexto de 524.288 tokens, `PARALLEL=8`, `MEMORY_RESERVE_GIB=2`, `DFLASH=0` y `DECODE_GRAPH=1`. No son benchmarks de calidad (no hay MMLU, HumanEval ni GSM8K publicados en la información disponible), sino de arranque y servicio.

| Configuración | Arranque en frío | Aceleración vs CPU NEON XNT1 | Huella en disco |
|---|---:|---:|---:|
| CPU NEON XNT1 | 458,3 s | 1,00× | 75,38 GB |
| Hybrid FP8 PLE de referencia | 166,3 s | 2,76× | no disponible |
| XNT1 modo 3 (pre-LRU) | 63,0 s | 7,27× | 75,45 GB |
| BF16 sin comprimir (CPU, 16 hilos) | 57,6 s | 7,96× | 113,65 GB |
| XNT1 modo 3 GPU fusionado (certificado) | 40,3 s (40,77 s wall) | 11,37× (1,43× vs BF16) | 75,45 GB |

| Concurrencia | tok/s salida a 512K | TTFT mediano | TPOT mediano | tok/s a 262K |
|---|---:|---:|---:|---:|
| x1 | 73,96 | 42,5 ms | 13,41 ms | 83,09 |
| x2 | 142,64 | 61,6 ms | 13,83 ms | 174,69 |
| x4 | 256,84 | 109,5 ms | 15,21 ms | 327,87 |
| x8 | 448,75 (+5,0 %) | 191,5 ms | 17,15 ms | 427,54 |

Respecto a la capacidad de KV, la model card indica 47,4 GiB de pool libre tras una reserva de 2,0 GiB (8.717 páginas / 31,55 GiB con 524.288 tokens) y 72,63 GiB de RAM de host disponibles de los 121 GiB unificados.

## Requisitos de hardware

- GPU: NVIDIA DGX Spark con GB10 y arquitectura `sm_121` (Blackwell). El cargador CUDA `libxeno_xnt_cuda.so` se compila específicamente para ese objetivo.
- Memoria: 121 GiB unificados en el equipo de referencia, con 37,84 GiB asignados al modelo, 2,0 GiB de reserva y 47,4 GiB para el pool de KV a 512K de contexto. El repositorio ocupa 75,5 GB en disco.
- No hay datos de ejecución en GPU de consumo (RTX 4090 y similares) ni en aceleradores A100 o H100: el paquete está certificado únicamente sobre GB10.
- Despliegue: imagen Docker `tensorfold:levier-xeno-v1` construida desde `TensorFold/Dockerfile`, con `tensorfold-native`, `libtfgrammar.so`, bibliotecas de vision y `libxeno_xnt_cuda.so`. El arranque se orquesta con `./start.sh` (con opciones `DRY_RUN=1`, `UPGRADE_FROM_MODE1=1`, `SIDECAR_PATH`, `SIDECAR_ALPHA`) y `./stop.sh`.
- Servidor: endpoint compatible con OpenAI en el puerto 8888, panel SparkDash opcional en el 5555.
- Latencia y rendimiento medidos: 448,75 tok/s agregados a x8, TTFT mediano de 191,5 ms y TPOT mediano de 17,15 ms en esas condiciones; a x1, 73,96 tok/s con TTFT de 42,5 ms.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI: la pila de ejecución es el propio TensorFold.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XENO-v7e4 | 35B totales / 3B activos | 524.288 tokens | 448,75 tok/s a x8 en GB10; arranque 40,3 s | Apache-2.0 | Hugging Face (33 shards `.safetensors.xnt`) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible (512K efectivos según el paquete derivado) | no disponible | no disponible en la información proporcionada | Hugging Face |
| XNT1 modo 1 (`ichibanm/Qwen4-35B-A3B-XENO`) | 35B totales / 3B activos | no disponible | decodificación en CPU NEON: 458,3 s de arranque | no disponible | Hugging Face; actualizable a modo 3 con `UPGRADE_FROM_MODE1=1` |
| BF16 sin comprimir de referencia | 35B totales / 3B activos | no disponible | arranque 57,6 s en CPU de 16 hilos; 113,65 GB en disco | no disponible | espacio de pesos estándar |

## Limitaciones y advertencias

- El paquete está certificado solo sobre GB10 (`sm_121`). El cargador CUDA no tiene ruta documentada para otras arquitecturas, por lo que el rendimiento de 448,75 tok/s y 40,3 s de arranque no es portable.
- La model card documenta rendimiento de sistema, no calidad del modelo: no hay MMLU, HumanEval, GSM8K ni evaluaciones de seguridad publicadas, y los tokens/s no informan sobre la precisión de las respuestas.
- Al ser pesos redistribuidos sin ajuste fino, hereda los sesgos, el riesgo de alucinación y las limitaciones idiomáticas del modelo base Qwen4-35B-A3B, no documentados aquí.
- Idiomas declarados únicamente inglés, francés y chino; el castellano no figura entre los idiomas soportados por el autor.
- El repositorio pesa 75,5 GB y exige descargar 33 shards mediante `huggingface_hub` + `hf_transfer`; el arranque en frío requiere además compilar la imagen Docker si no está presente localmente.
- El modelo carga 37,84 GiB en memoria: con 121 GiB unificados el margen es amplio en GB10, pero no cabe en GPU de consumo con 24 GB, que además carecerían de la arquitectura compilada.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones licencia del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial, ya que la model card de XENO no las reproduce.
- El injerto `SELFWRITE` y el tap `TFCAP01` modifican activaciones en servicio; el intercambio en caliente de `alpha` debe validarse en pruebas antes de usarlo en producción.
- Con 8 peticiones concurrentes el TPOT sube de 13,41 ms a 17,15 ms y el TTFT de 42,5 ms a 191,5 ms; los acuerdos de nivel de servicio deben dimensionarse con esos valores.

## Enlaces

- Hugging Face: https://huggingface.co/Levier-IA/Qwen4-35B-A3B-XENO-v7e4
- Repositorio de despliegue: https://github.com/Levier-IA/Qwen4-35B-XENO-DGX-Spark
- Integración continua del repositorio: https://github.com/Levier-IA/Qwen4-35B-XENO-DGX-Spark/actions/workflows/ci.yml
- Licencia en el repositorio: https://github.com/Levier-IA/Qwen4-35B-XENO-DGX-Spark/blob/main/LICENSE
- Resultados de benchmarks: `benchmarks/results/certified_live_bench.json` y `benchmarks/results/hero_boot_and_throughput_gb10.png` en el repositorio anterior
- Modelo base: Qwen/Qwen4-35B-A3B (enlace no proporcionado en la información disponible)
- Directorio de origen XNT1 modo 1 citado en la model card: `ichibanm/Qwen4-35B-A3B-XENO` (URL no proporcionada)
