# jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-NVFP4-Basalt

## Resumen

`jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-NVFP4-Basalt` es un pack de inferencia en formato Basalt (19 secciones, 43,35 GiB) derivado del finetune `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced`, un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. El pack esta optimizado para GPUs NVIDIA Blackwell (sm_120 / sm_121, CUDA 13, driver R580 o superior) y utiliza cuantizacion NVFP4 para los expertos enrutados y Q8_0/BF16/F32 para proyecciones densas, atencion, embeddings y la tabla n-gram (PLE).

El problema que resuelve es el despliegue eficiente de un MoE de 35B en tarjetas de 32 GB (RTX 5090) y superiores: el pack incluye configuraciones listas para tarjetas de 12, 16, 32 y 96 GB, con los expertos residentes en VRAM en el caso de 32 GB y un tier compartido en RAM para tarjetas menores. Incorpora ademas dos drafters para decodificacion especulativa (MTP nativo del checkpoint y DFlash2 de RadixArk), torre de vision transcodificada y una ventana de contexto configurable de hasta 262.144 tokens con KV en int8.

Su relevancia ahora es doble: por un lado, demuestra un flujo de conversion reproducible desde un GGUF NVFP4 a un formato de motor propietario con verificacion byte a byte (1022/1022 colocaciones de tensores, 0 diferencias); por otro, expone con detalle los compromisos de precision introducidos al evitar el checkpoint BF16, que no existe para este finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections, MTP y torre de vision (según tags y descripcion del pack) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context 262144`, KV int8) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-38), Q8_0 (expertos capa 39 y proyecciones densas), BF16/F32 (vectores, tabla PLE), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | No disponible (no declarados en la informacion proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (pack de 19 secciones, 43,35 GiB); el modelo base se distribuye como GGUF NVFP4 |
| Tamano del repositorio | 46,6 GB |
| Libreria / motor | Basalt (`bin/basalt serve`), configuraciones para 12/16/32/96 GB |
| Hardware objetivo | NVIDIA Blackwell sm_120 / sm_121, CUDA 13, driver R580+ |
| Drafters incluidos | MTP (`blk.40`, vocabulario de draft de 24.000 tokens) y DFlash2 de RadixArk |
| Verificacion | `convert.py --verify`: 1022/1022 tensores, 0 diferencias de bytes; preflight de 227 tensores densos, PASS |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con 3B activos por token, con capas de expertos enrutados (capas 0-39), proyecciones densas, atencion, hyper-connections y una tabla n-gram (PLE) que actua como memoria de n-gramas. El checkpoint fuente incluye una capa `blk.40` de prediccion del siguiente n-gramo (MTP) que se ha extraido y convertido al formato mtp de Basalt, con vocabulario de draft de 24.000 tokens, y una torre de vision (mmproj) que segun el autor es bit-identica a la de Qwen4 stock. El finetune `HauhauCS-Balanced` es una variante "uncensored" del modelo base; no se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

La innovacion tecnica del pack esta en la conversion: los expertos enrutados de las capas 0-38 se repaquetan por experto desde el GGUF NVFP4 sin recuantizar (bloques E2M1 con escalas inline), mientras que los expertos de la capa 39 pasan a Q8_0 porque el fuente mantiene `ffn_down_exps` en F16 y el motor no tiene ruta F16/mixta. Las cuatro tensiones de proteccion contra colapso `blk.36-39.ffn_down_shexp.weight` se recuantizan directamente de F16 a Q8_0 en un unico redondeo (error maximo medido ~0,4% relativo). El motor exige que toda proyeccion densa este cuantizada, ya que las rutas de draft y verificacion leen mediante kernels mmvq nativos sin ruta BF16/F16 densa. Ademas, cada blob NVFP4 de experto debe terminar en una cola FP32 de 16 bytes `{s_gate, s_up, s_down, 0}`, que el conversor upstream no escribe; aqui las colas son exactamente 1.0, coincidiendo bit a bit con las escalas absolutas inline del GGUF. El pack carece de las secciones fast-path `dense_i8`, `head_i8` y `hc_fp8` del pack oficial `jesdga/Qwen4-35B-A3B-Basalt` (solo construibles desde un checkpoint BF16 safetensors inexistente para este finetune), por lo que el motor cae a la seccion GGUF: correcto pero con procesamiento de prompt mas lento.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con ventana de hasta 262.144 tokens (KV en int8).
- Capacidad de vision: torre mmproj de HauhauCS transcodificada (matrices BF16, vectores F32), seleccionable con `--vision dynamic`.
- Decodificacion especulativa con dos drafters: MTP nativo del checkpoint (`--drafter mtp`, el mejor alineado) y DFlash2 de RadixArk (por defecto, entrenado para Qwen4-35B-A3B stock).
- Modo "uncensored": el finetune base elimina o relaja los filtros de rechazo del modelo original (no se detalla la metodologia).
- Capacidades de codigo, matematicas y tool calling: no disponibles de forma explicita en la informacion proporcionada; son capacidades esperables de la familia Qwen4 pero no se documentan en este pack.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Despliegue local en RTX 5090 (32 GB): con la configuracion `configs/basalt_config.32gb.json` todos los expertos caben residentes en VRAM, permitiendo servir un MoE de 35B en una GPU de consumo con contexto de hasta 262.144 tokens y KV int8.
- Servicio de chat de contexto largo: la ventana de 262.144 tokens con KV int8 permite procesar documentos extensos, historiales de conversacion largos o bases de codigo completas en una sola pasada, sin troceado agresivo.
- Procesamiento de documentos con vision: la torre mmproj transcodificada habilita entrada de imagenes (`--vision dynamic`) para extraccion de informacion de capturas, PDF renderizados o diagramas combinada con el razonamiento de texto del MoE.
- Inferencia acelerada con decodificacion especulativa: usar `--drafter mtp` (alineado con el checkpoint) o DFlash2 para reducir la latencia por token en generacion autoregresiva, especialmente en tarjetas de 32 GB donde el drafter cabe junto al modelo.
- Evaluacion de finetunes "uncensored" en investigacion: el pack permite comparar el comportamiento del finetune HauhauCS-Balanced frente al Qwen4 stock bajo el mismo motor y configuracion de cuantizacion, con verificacion estructural byte a byte.
- Hosts de 96 GB (H100/H200 o Blackwell de gama alta): la configuracion de 96 GB evita el tier de expertos en RAM y el acceso a la tabla PLE desde SSD, maximizando throughput de procesamiento de prompt.
- Reproduccion de pipelines de conversion: las notas de conversion documentan los cuatro requisitos no obvios del motor (cola FP32 de 16 bytes, proyecciones densas cuantizadas, copia de rangos crudos del GGUF, `--compat-bf16`), utiles para quien convierta otros MoE NVFP4 a Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta verificaciones estructurales y de carga: `convert.py --verify` con 1022/1022 colocaciones de tensores y 0 diferencias de bytes, preflight de 227 tensores densos (PASS) y carga y generacion correctas en un host Blackwell de 32 GB. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos.

## Requisitos de hardware

- VRAM: el pack ocupa 43,35 GiB en disco (19 secciones, 46,6 GB de repo). En tarjeta de 32 GB todos los expertos caben residentes; en tarjetas menores el resto de expertos permanece en RAM en el tier compartido. La tabla PLE (BF16) se lee de SSD por defecto (`--ple-io direct`) y puede fijarse en RAM con `--ple-io ram`, lo que anade 21 GiB de consumo.
- GPU recomendadas: NVIDIA Blackwell sm_120 / sm_121 (RTX 5090 de 32 GB es el caso validado; existen configuraciones para 12, 16, 32 y 96 GB). Requiere CUDA 13 y driver R580 o superior. No hay soporte documentado para Ampere, Ada ni GPUs no NVIDIA.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con la configuracion de 32 GB; en tarjetas de 12/16 GB funciona con parte de los expertos en RAM, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: motor Basalt (`bin/basalt serve --config configs/basalt_config.32gb.json` o `bin/basalt serve hauhaucs-mtp.basalt --kv int8 --max-context 262144 --vision dynamic`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor indica que la ausencia de las secciones fast-path `dense_i8`, `head_i8` y `hc_fp8` implica procesamiento de prompt mas lento que el pack oficial, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-NVFP4-Basalt (este) | 35B totales / 3B activos | Hasta 262.144 (KV int8) | Basalt, NVFP4 + Q8_0/BF16 | Apache-2.0 | Sin secciones fast-path; PLE en BF16; drafters MTP y DFlash2 |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B / 3B | No disponible | Basalt | No disponible | Incluye `dense_i8`, `head_i8`, `hc_fp8`; calibracion con error-feedback en expertos; PLE en IQ4_NL |
| jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Genesis-NVFP4-Basalt | 35B / 3B | No disponible | Basalt, NVFP4 | Apache-2.0 | Variante de finetune Genesis del mismo autor |
| jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4 | 35B / 3B | No disponible | GGUF NVFP4 + packs strata | Apache-2.0 | GGUF a precision completa, sin motor Basalt |

## Limitaciones y advertencias

- Precision de expertos: al repaquetar sin recuantizar desde el GGUF NVFP4 en lugar de calibrar con error-feedback como el pack oficial, el autor advierte de un redondeo de expertos algo peor que en `jesdga/Qwen4-35B-A3B-Basalt`.
- Dependencia de hardware: requiere exclusivamente NVIDIA Blackwell (sm_120/sm_121), CUDA 13 y driver R580+; no es desplegable en Ampere, Ada, GPUs de datacenter anteriores ni aceleradores no NVIDIA.
- Rendimiento de prompt: la falta de secciones fast-path (`dense_i8`, `head_i8`, `hc_fp8`) degrada el procesamiento de prompt frente al pack oficial; no hay cifras de cuanto.
- Drafter DFlash2: fue entrenado para Qwen4-35B-A3B stock, por lo que su tasa de aceptacion sobre este finetune puede diferir; el autor recomienda `--drafter mtp` como mejor alineado.
- Consumo de RAM: `--ple-io ram` anade 21 GiB porque la tabla PLE esta en BF16; en hosts con poca RAM conviene el modo SSD por defecto.
- Modelo "uncensored": el finetune base relaja los filtros de rechazo; no se documenta que sesgos introduce ni como se realizo el proceso, lo que supone un riesgo para despliegues en produccion con requisitos de moderacion.
- Alucinacion y sesgos: no hay evaluaciones publicadas de sesgo ni de tasa de alucinacion en la informacion disponible.
- Idiomas: no declarados; no se puede asumir soporte multilingue mas alla del comportamiento del Qwen4 base.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base es un finetune de Qwen4 cuyas condiciones de uso originales no se detallan en la informacion proporcionada; conviene verificar la licencia de Qwen4 antes de produccion.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (17 de diciembre de 2026); el estado declarado es "load-tested and generating", sin validacion de terceros.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-NVFP4-Basalt
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Motor Basalt: https://github.com/jesdga95/basalt
- Variante Genesis: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Genesis-NVFP4-Basalt
- GGUFs NVFP4 y packs strata: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4
