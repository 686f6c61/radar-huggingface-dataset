# AXERA-TECH/Hy4.1-flash-AX8860-llama.cpp

## Resumen

Este repositorio, publicado por AXERA-TECH, no es un modelo entrenado desde cero, sino un paquete de despliegue para ejecutar el modelo Tencent Hy4.1-flash-INT4 (218,94 mil millones de parámetros totales) sobre la placa de desarrollo AX8860P de Aixin, con 112 GiB de memoria CMM. El paquete incluye binarios ARM64 de llama.cpp con el backend NPU `ggml-axera`, scripts de conversión de safetensors a GGUF y utilidades de arranque y benchmark.

El modelo subyacente es un MoE de 512 expertos con activación top-16 y enrutamiento en espacio latente, formado por 42 capas con atención híbrida entre ventana deslizante local (SWA) y MLA-DSA dispersa. Una peculiaridad relevante es la tabla Engram `per_layer_token_embd.weight`, de 118,02 GiB, que se transmite directamente desde NVMe SSD: el sistema mantiene en CMM y RAM un prefijo de unos 29–32 GiB y lee el resto mediante `io_uring` con `O_DIRECT`.

La relevancia práctica es la ejecución local de un modelo de aproximadamente 219B de parámetros en hardware de borde con NPU y sin GPU de datacenter, con servicio compatible con la API de OpenAI y 100 % de acierto en pruebas NIAH de hasta 128K de contexto en una sola placa. El repositorio descargable pesa solo 0,2 GB porque no incluye los pesos: el GGUF resultante ronda los 204 GiB y debe generarse en un host x86 a partir de los safetensors oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida SWA y MLA-DSA dispersa (42 capas), más tabla Engram en SSD |
| Parametros totales | 218,94B (218,9B en la documentación) |
| Parametros activos | No disponible (MoE con 512 expertos y activación top-16 por token) |
| Longitud de contexto | Hasta 131.072 tokens (128K); configuración por defecto del servicio: 16K |
| Tipos de cuantizacion | GGUF Q4_0 para expertos enrutados, Q8_0 para capas lineales FP8 y tabla Engram; conversión sin pérdida desde INT4/FP8 (`--outtype q8_0`) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | other (licencia personalizada, ver repositorio original) |
| Formato de pesos | Safetensors oficiales (compressed-tensors INT4) convertibles a GGUF; binarios y scripts en el repo |

## Arquitectura y entrenamiento

Hy4.1-flash-INT4 es una mezcla de expertos de 218,94B parámetros con 512 expertos enrutados y top-16 activo por token, con enrutamiento en espacio latente. Consta de 42 capas que combinan atención de ventana deslizante local (SWA) con atención MLA-DSA dispersa, lo que permite procesar contextos muy largos con coste de atención reducido. La tabla Engram `per_layer_token_embd.weight` ocupa 118,02 GiB y se almacena en NVMe SSD, leyéndose bajo demanda junto a un prefijo residente en memoria.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO. Tampoco se documenta en esta ficha el uso de decodificación especulativa activa: el autor indica que la variante `ngram-mod` obtiene una tasa de aceptación del 49,5 % (54/109), pero la verificación multipartita multi-token dispara el número de expertos activados por paso (de 16 a decenas o centenares), por lo que la decodificación especulativa está desactivada por defecto a la espera de soporte del cabezal draft MTP.

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Contexto largo: pruebas NIAH con 100 % de acierto en 8K, 16K, 32K y 128K.
- Razonamiento y generación de código se asumen por la categoría del modelo, pero no se aportan benchmarks ni pruebas específicas en la información disponible.
- Servicio compatible con la API de OpenAI (`llama-server` en el puerto 8080), lo que habilita integraciones cliente estándar.
- Soporte multilingüe declarado: chino e inglés.
- Despliegue en NPU: backend `ggml-axera` con 4 núcleos NPU a 1,0 GHz, compilación y caché automática de grafos NPU.
- Ejecución en memoria jerárquica: prefijo Engram residente en CMM+RAM y streaming `io_uring` + `O_DIRECT` para el resto de la tabla.
- Series de herramientas de llama.cpp incluidas: `llama-server`, `llama-cli`, `llama-completion`, `llama-bench` y `llama-perplexity`.

## Casos de uso

- Servicio de chat local en dispositivo de borde: `run.sh -s 8080` levanta un servidor compatible con OpenAI con 16K de contexto por defecto, adecuado para desplegar asistentes en placas AX8860P sin GPU de servidor y sin variables de entorno adicionales.
- Procesamiento de documentos extensos en el propio dispositivo: con `CTX=131072` y `AXERA_PLE_CMM=0` se abre una ventana de 128K que permite resumen y extracción sobre contratos, informes o logs largos isegún la documentación, con el único coste de reservar unos 20,3 GiB de CMM para KV.
- Recuperación de información sobre corpus privado: el 100 % de acierto en NIAH hasta 128K avala el uso en búsqueda y respuesta sobre archivos extensos almacenados en el NVMe del equipo, sin salir del dispositivo.
- Análisis de registros y trazas de producción: el modo de prefill acepta bloques de 8K a 565,6 t/s (térmico) con 544,5–553,0 t/s en 16K y 486,0 t/s en 32K, por lo que ingerir registros largos es viable en una sola pasada.
- Evaluación e integración con pipelines existentes: la conversión desde safetensors a GGUF es reproducible y permite versionar pesos y scripts junto al código de despliegue.
- Aplicaciones offline en entornos con conectividad restringida: el modelo se ejecuta íntegramente en la placa y solo requiere descargar los pesos una vez, lo que encaja en escenarios industriales o de investigación con red limitada.
- Investigación sobre cuantización y streaming de memoria: el caso de 118 GiB de tabla Engram en SSD con prefijo residente sirve de referencia para experimentos de inferencia out-of-core en hardware de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se aportan mediciones de sistema en AX8860P:

| Escenario | Resultado |
|---|---|
| Carga en frío Q4_0 (77,84 GiB) | ~270–297 s hasta servicio listo |
| Prefill primer bloque 2K (0→2K) | 798–801 t/s (2,56 s) |
| Prefill bloque 3 (6K→8K) | 626–640 t/s (3,20 s) |
| Prefill pp8192 (térmico) | 565,6 t/s |
| Prefill pp16384 (térmico) | 544,5–553,0 t/s (29,5 s) |
| Prefill pp32768 (térmico) | 486,0 t/s (68,1 s) |
| Decode tg128 (contexto corto, térmico) | 15,04–15,19 t/s |
| NIAH 8K / 16K / 32K / 128K | 100 % de acierto |

## Requisitos de hardware

- Placa de desarrollo AX8860P con 112 GiB de CMM (la relación CMM/OS se ajusta con `ax-config`).
- 4 núcleos NPU a 1,0 GHz dentro del SDK V0.13.3 como entorno probado.
- NVMe SSD obligatorio en la práctica: el GGUF pesa unos 204 GiB, de los cuales 118,02 GiB corresponden a la tabla Engram; no debe usarse eMMC.
- Host x86 para la conversión con Python 3.10 o superior, PyTorch, NumPy, safetensors y sentencepiece/transformers, y al menos 240 GB de espacio libre.
- Opciones de despliegue: `llama-server`, `llama-cli`, `llama-completion`, `llama-bench` y `llama-perplexity` compilados para ARM64 con `ggml-axera`, más los scripts `run.sh` y `bench.sh`.
- Latencia y carga: la primera ejecución compila los grafos NPU y los cachea en `AXERA_CACHE_DIR`; con caché caliente el arranque reutiliza los grafos.
- Estimación de VRAM: no aplica porque el despliegue objetivo no usa GPU; el requisito es la combinación de CMM de la placa y NVMe SSD.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos objetivos sobre alternativas comparables (mismo tamaño, misma tarea o mismo hardware) con los que tabular parámetros, contexto, rendimiento y licencia. La única referencia directa es el modelo base `tencent/Hy4.1-flash-INT4`, que es el origen de la conversión y al que se remite el repositorio.

## Limitaciones y advertencias

- Licencia `other`: es imprescindible revisar los términos del repositorio original antes de cualquier uso comercial.
- Idiomas declarados limitados a chino e inglés; no se acredita soporte para castellano ni otros idiomas.
- El repositorio no incluye los pesos: sin la conversión previa en un host x86 con unos 240 GB libres y el almacenamiento en NVMe SSD, no hay modelo ejecutable.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad, veracidad ni seguridad publicados.
- Sesgos conocidos no documentados en esta información.
- La decodificación especulativa está desactivada por defecto porque degradationa el throughput en esta arquitectura MoE; no esperar aceleraciones por esa vía.
- Con contexto de 128K hay que fijar `AXERA_PLE_CMM=0`: el sistema queda con 20,3 GiB de CMM libres, por lo que márgenes adicionales de memoria son escasos.
- Los resultados de rendimiento provienen de una configuración concreta (SDK V0.13.3, 112 GiB CMM, NVMe SSD, placa AX8860P); no son extrapolables a otras plataformas.
- En la model card se mencionan etiquetas think en el contexto de soporte de Hy4.1-flash; no se detalla su comportamiento en esta conversión.
- Los scripts descargados de Hugging Face no traen permisos de ejecución: se recomienda invocarlos con `sh`.

## Enlaces

- Hugging Face del repositorio de despliegue: https://huggingface.co/AXERA-TECH/Hy4.1-flash-AX8860-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo base en ModelScope: https://www.modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash-INT4
