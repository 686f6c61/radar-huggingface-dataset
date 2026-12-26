# AXERA-TECH/D3-flash-AX8860-llama.cpp

## Resumen

D3-flash-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo multimodal `vllm-sr/d3-flash` en la NPU AX8860 de 4 nucleos mediante `llama.cpp` con el backend `ggml-axera`. No es un modelo entrenado desde cero, sino una distribucion lista para produccion que incluye binarios ARM64 estaticos, kernels `.axmodel` compilados para la NPU, pesos GGUF y scripts de arranque y verificacion.

El modelo subyacente es un decisor multimodal de una sola pasada (no generativo, `output_tokens = 0`) que procesa texto e imagen y responde a consultas estructuradas a traves de una API `/v1/systemone` compatible con TypeSafe, con tres tipos de pregunta: `choice`, `noul` y `score`. Esta orientado a tareas de enrutamiento y decision sobre contexto documental o visual, como clasificar solicitudes de soporte o extraer respuestas booleanas a partir de recibos escaneados.

Su relevancia actual radica en que demuestra inferencia multimodal de 8,87 GiB de pesos en una NPU de borde con 7,92 GiB de CMM, algo poco habitual en hardware de bajo consumo, y lo hace con una ventana de contexto de 2048 tokens paginada en bloques de 256 y soporte de hasta 768 tokens visuales por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido no causal: 32 capas `qwen35` con Full Attention bidireccional (256/2048) y GDN causal, mas codificador visual `qwen3vl_merger` de 27 capas |
| Parametros totales | No disponible (el repositorio no declara el recuento; el identificador del kernel menciona "9b" pero no se confirma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`CTX = 2048`, `PAGE_SIZE = 256`, paginacion dinamica de 1 a 8 paginas); hasta 768 tokens visuales (3072 patches) por imagen |
| Tipos de cuantizacion | Texto en `Q8_0` (GGUF) y MXFP8 en NPU; Readout FP32 disperso de 255 dimensiones; codificador visual en `BF16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`vllm-d3-flash-Q8_0.gguf`, `mmproj-vllm-d3-flash-BF16.gguf`) y kernels propietarios `.axmodel` para NPU AX8860 |

## Arquitectura y entrenamiento

El modelo base `vllm-sr/d3-flash` emplea un diseno de atencion hibrida con dos regimenes: atencion completa bidireccional sobre ventanas de 256 tokens dentro de un contexto de 2048 (kernel `qwen35_9b_d3_prefill2048_mx8_npu4.axmodel`, 8,03 MiB) y capas GDN causales. Al ser un modelo de decision de una sola pasada, no genera tokens de salida: la respuesta se obtiene mediante un cabezal de Readout disperso de 255 dimensiones en FP32 (3,98 MiB en RAM de host). El codificador visual `qwen3vl_merger` de 27 capas procesa hasta 3072 patches (768 tokens visuales) en BF16 sobre los 4 nucleos NPU (kernel `qwen35_9b_vit3072_npu4.axmodel`, 4,91 MiB).

No se dispone de informacion en la model card sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion. Si se detalla que la inferencia se ejecuta en un unico `ubatch` completo (`-c 2048 -b 2048 -ub 2048`), de modo que toda la secuencia recibe atencion bidireccional simultanea, lo que elimina la necesidad de generar token a token y reduce la latencia a una sola pasada por consulta.

## Capacidades

- Entrada multimodal: texto e imagen combinados en la misma consulta, con hasta 768 tokens visuales por imagen.
- Decision estructurada mediante API `/v1/systemone` compatible con TypeSafe, con preguntas de tipo `choice` (seleccion entre criterios definidos por el usuario), `noul` (respuesta booleana) y `score` (puntuacion numerica).
- Enrutamiento y clasificacion sobre estados textuales largos: el ejemplo oficial reparte un caso de soporte entre los equipos `returns`, `billing` y `technical`.
- Procesamiento de documentos escaneados: extraccion booleana sobre imagenes de recibos y comprobantes (el script `test/verify_board.py` incluye una imagen de recibo de 512x384).
- Contexto paginado de 2048 tokens en bloques de 256, con procesamiento de hasta 4 paginas en el test oficial.
- Modo texto puro (`--text-only`) que prescinde del codificador visual y ahorra 0,93 GiB de CMM.
- API HTTP servida por `llama-server` en el puerto 8080 (configurable) y utilidades de linea de comandos `llama-cli` y `llama-mtmd-cli`.
- No soporta generacion de texto libre ni tool calling generativo: es un modelo de decision, no un chat.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado de la conversacion y devuelve la categoria del equipo competente mediante una pregunta `choice` con criterios definidos. La inferencia en una sola pasada evita la latencia de decodificacion token a token en escenarios de alta concurrencia textual.
- Verificacion documental en kioscos o puntos de venta: a partir de la imagen de un recibo, se lanza una pregunta `noul` como "tiene el cliente el recibo" para habilitar el flujo de devolucion sin servidor en la nube.
- Clasificacion de incidencias en dispositivos de borde: al estar empaquetado para AX8860, puede desplegarse en camaras industriales o terminales que ya integran esa NPU, procesando hasta 2048 tokens de estado en bloques de 256 sin conexion externa.
- Moduracion y filtrado previo de contenido visual: con preguntas `noul` del tipo "contiene la imagen texto legible sensible", el decisor actua como primera etapa antes de un VLM generativo, consumiendo una sola pasada por imagen.
- Puntuacion de relevancia en sistemas de recuperacion: el tipo `score` permite asignar un valor numerico a pares consulta-documento de hasta 8 paginas, utiles para reordenar candidatos en pipelines RAG de baja latencia.
- Automatizacion de flujos de trabajo con `llama-cli` y `llama-mtmd-cli`: los binarios incluidos permiten evaluar el decisor en batch sobre ficheros de preguntas sin levantar el servidor, integrarlo en scripts de CI o de validacion de datos.
- Verificacion de integridad de despliegue: `bin/iojson` y `test/verify_board.py` permiten comprobar los metadatos de los `.axmodel` y ejecutar 9 preguntas de regresion contra la linea base CPU `Q8_0` antes de poner el servicio en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida objetiva que aparece en la model card es comparativa funcional: `test/verify_board.py` ejecuta 3 grupos y 9 preguntas y las contrasta frente a la linea base de referencia `Q8_0` en CPU, sin publicar las puntuaciones obtenidas.

## Requisitos de hardware

- Memoria CMM en NPU: 7,92 GiB en modo multimodal (6,65 GiB de pesos MXFP8 de texto + 0,35 GiB de espacio de trabajo + 0,93 GiB de ViT) y 7,00 GiB en modo `--text-only`.
- Host RAM adicional: 3,98 MiB para el Readout FP32 disperso de 255 dimensiones.
- Almacenamiento: el paquete completo ocupa 1,0 GB comprimido; en disco desplegado, el GGUF de texto pesa 8,87 GiB y el codificador visual 879 MiB.
- GPUs recomendadas: no aplica; el backend `ggml-axera` esta compilado para la NPU AX8860 de 4 nucleos, con binarios ARM64 estaticos. No se documenta ejecucion en A100, H100 ni RTX 4090 dentro de este repositorio.
- Cabe en hardware de consumo: no, requiere una placa AX8860 con SDK `>= V0.5.1` (recomendado `V0.13.0`).
- Opciones de despliegue: `sh run.sh` levanta `llama-server` en 0.0.0.0:8080 con los parametros fijados `-c 2048 -b 2048 -ub 2048 -np 1 -ngl 99 --image-max-tokens 768`; `sh run.sh --text-only` para modo texto; `llama-cli` y `llama-mtmd-cli` para inferencia local; no se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La arquitectura de una sola pasada implica una unica ejecucion por consulta, pero el repositorio no publica tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| D3-flash-AX8860-llama.cpp (`vllm-sr/d3-flash`) | No disponible | 2048 tokens + 768 visuales | Decision estructurada (0 tokens generados) | NPU AX8860, 4 nucleos | Apache 2.0 |
| Alternativas de clasificacion multimodal generativas (p. ej. VLMs pequenos en llama.cpp) | No disponible | No disponible | Generacion de texto libre | GPU o CPU | No disponible |
| Alternativas de enrutamiento basadas en encoder (BERT, DeBERTa) | No disponible | No disponible | Clasificacion de etiquetas fijas | CPU o GPU | No disponible |

No se dispone de datos comparativos publicados del modelo base `vllm-sr/d3-flash` ni de alternativas ejecutables en la NPU AX8860. La diferencia funcional principal frente a un VLM convencional es que este modelo no genera texto: responde solo a consultas predefinidas de tipo `choice`, `noul` o `score`.

## Limitaciones y advertencias

- Es un modelo de decision, no un asistente conversacional: no genera respuestas libres y no admite preguntas abiertas fuera del esquema `choice`/`noul`/`score`.
- Contexto maximo de 2048 tokens en paginas de 256; las conversaciones o documentos mas largos deben truncarse o trocearse.
- Maximo de 768 tokens visuales (3072 patches) por imagen; imagenes mas densas deben reescalarse o recortarse.
- La NPU AX8860 queda en exclusiva durante la ejecucion: no pueden correr otros procesos sobre los 4 nucleos NPU al mismo tiempo.
- Requiere SDK de placa `>= V0.5.1` (recomendado `V0.13.0`); versiones inferiores no estan soportadas.
- Los binarios incluidos son ARM64 estaticos y los kernels son `.axmodel` especificos del AX8860: el paquete no es portable a GPU, x86 ni a otras NPU sin recompilacion.
- No se declaran idiomas soportados ni evaluaciones de sesgo o alucinacion; el riesgo de respuesta incorrecta en preguntas booleanas o de puntuacion debe mitigarse con validacion y con la verificacion frente a la linea base que incluye `test/verify_board.py`.
- La licencia Apache 2.0 cubre el paquete publicado, pero no se detalla la licencia del modelo base `vllm-sr/d3-flash` en la informacion disponible; conviene verificarla antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y el recuento de parametros no esta verificado, por lo que el estado de mantenimiento es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/D3-flash-AX8860-llama.cpp
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- AXERA-TECH en Hugging Face: https://huggingface.co/AXERA-TECH
- `llama.cpp` (backend anfitrion): https://github.com/ggml-org/llama.cpp
