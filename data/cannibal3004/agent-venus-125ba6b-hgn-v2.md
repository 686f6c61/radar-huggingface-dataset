# Cannibal3004/Agent-Venus-125BA6B-HGN-v2

## Resumen

Agent-Venus-125BA6B-HGN-v2 es una cuantizacion en formato Halogen HGN nativo v2 del modelo multimodal inclusionAI/Agent-Venus-125BA6B, un fine-tune de Qwen/Qwen3.8-Flash-Next con arquitectura MoE de 125.000 millones de parametros totales y 6.000 millones activos. El checkpoint ha sido generado por el usuario Cannibal3004 y reempaqueta el modelo original en tres ficheros `model.hgn`, `qwen38-flash-next-ngram.hgn` y `qwen38-flash-next-vision.hgn`, con un total de 118,79 GB.

El modelo resuelve tareas de razonamiento multimodal con uso de herramientas (tool use), combinando entrada de imagen y texto mediante una torre de vision separada y un cabezal de borrador (draft head) embebido que permite decodificacion especulativa a profundidad 2. La relevancia de esta publicacion radica en que demuestra un flujo de cuantizacion reproducible desde el snapshot BF16 de safetensors a un formato propietario orientado a inferencia en hardware AMD Strix Halo (gfx1151), con KV pool reservado para 925.184 posiciones y contexto nativo de 262.144 tokens por peticion.

Es importante senalar que este checkpoint solo es cargable por el motor Halogen: no es compatible con vLLM, llama.cpp, Ollama ni Transformers, lo que restringe su uso a despliegues con el servidor `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal con torre de vision y draft head MTP |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | 6.000 millones (6B) |
| Longitud de contexto | 262.144 tokens nativos; KV pool de 925.184 posiciones con 4 slots |
| Tipos de cuantizacion | Formatos Halogen: HT4, Q6G64, Q4C-P, I4R, Q8G64, BF16, F16, I64; tabla n-grama FP8G |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Halogen HGN v2 (`model.hgn`, `qwen38-flash-next-ngram.hgn`, `qwen38-flash-next-vision.hgn`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente Agent-Venus-125BA6B es un fine-tune de Qwen3.8-Flash-Next con arquitectura Mixture of Experts de 125B totales y 6B activos, orientado a razonamiento multimodal con tool use. Incluye una torre de vision independiente (333 tensores BF16 en el fichero `qwen38-flash-next-vision.hgn`) y un draft head MTP embebido en `model.hgn` que permite decodificacion especulativa a profundidad 2. El checkpoint HGN contiene 2.015 tensores distribuidos entre HT (313), Q6G64 (290, mixers de hiper-conexion), Q4C-P (124, embeddings y expertos enrutados del MTP), I4R (96, expertos enrutados), Q8G64 (18, matrices densas del MTP), BF16 (353, gates y norms), F16 (818, signos de rotacion y escalas HT) e I64 (3, vectores hash PLE).

La cuantizacion se realizo con la herramienta `Quat3rnion/bf16-to-hgn` version 0.1.0 (perfil v2, seed 0, un worker HT, beam 128) a partir del snapshot BF16 de safetensors del modelo original en la revision `828b875dd47e297239e270d345e760f31ff36b6c` (163 shards, 1.658 tensores, 359.999.963.128 bytes de payload). La politica de cuantizacion se registra como `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1` y la codificacion se efectuo en HIP sobre gfx1151 con ROCm 7.2 contra la especificacion `hgn-spec 1.1.0`. No existe conjunto de calibracion ni codebook aprendido: los pesos se recodifican directamente desde BF16. La herramienta `halogen quant` de la imagen 0.25.0 rechaza este fine-tune porque 581 tensores de hiper-conexion quedan fuera de su codificador delta.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes mediante torre de vision integrada.
- Tool calling y function calling, segun la orientacion del fine-tune Agent-Venus.
- Razonamiento multi-paso para agentes.
- Capacidad de decodificacion especulativa con draft head MTP embebido (profundidad 2).
- Soporte de tabla n-grama externa (`qwen38-flash-next-ngram.hgn`) para lookup de decodificacion.
- Multilingue limitado a ingles y chino.
- Contexto largo nativo de hasta 262.144 tokens por peticion.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas y ventana de 262.144 tokens, adecuado para historiales largos y soporte con capturas de pantalla.
- Automatizacion de agentes con tool calling: util en orquestadores agenticos donde el modelo alterna entre razonamiento, llamadas a funciones y procesamiento de imagenes.
- Analisis de documentos visuales: extraccion de informacion de facturas, tablas o capturas funcionando en modo image-text-to-text con contexto largo.
- Asistentes de codigo con soporte visual: generacion de codigo a partir de diagramas o capturas de errores, integrado en pipelines con uso de herramientas.
- Inferencia local en hardware AMD Strix Halo: despliegue en equipos gfx1151 con el servidor Halogen y cuantizacion Q4/HG4 que cabe en 62,11 GiB de pesos bloqueados.
- Procesamiento batch de alto rendimiento con 4 slots simultaneos y decodificacion especulativa MTP para reducir latencia por token.
- Prototipado con idiomas en/zh: tareas bilingues de soporte interno o traduccion asistida dentro de esas dos lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es una comprobacion de carga: una peticion greedy con 19 tokens de prompt devolvio "pong", sin cifras de perplejidad ni de benchmark agentico.

## Requisitos de hardware

- VRAM estimada en inferencia: 62,11 GiB de pesos bloqueados (incluyendo 0,84 GiB de la torre de vision) mas el KV pool (925.184 posiciones y 4 slots) y la tabla n-grama de 47,7 GiB leida a traves de la cache de fichero, no bloqueada.
- GPU recomendadas: probado en AMD Strix Halo (gfx1151) con Linux nativo y ROCm 7.2. No consta soporte para A100, H100, RTX 4090 u otras GPU.
- Tamano del repositorio en disco: 118,8 GB.
- Despliegue: exclusivamente con `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` en Docker con acceso a `/dev/kfd` y `/dev/dri`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP a profundidad 2 esta habilitada, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad de motores |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-HGN-v2 | 125B total / 6B activos | 262.144 | Halogen HGN v2 | Qwen Community 1.0 | Solo Halogen |
| inclusionAI/Agent-Venus-125BA6B | 125B total / 6B activos | no disponible | safetensors BF16 | Qwen Community 1.0 | Motores estandar (BF16) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community 1.0 | no disponible |

## Limitaciones y advertencias

- No hay cifras publicadas de benchmarks: el unico test realizado es una comprobacion de carga con 19 tokens y salida "pong", insuficiente para evaluar calidad.
- Riesgo de alucinacion no medido; la cuantizacion sin calibracion puede degradar la precision respecto al BF16 original.
- Sesgos conocidos no documentados en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Qwen Community License 1.0 impone atribucion para productos comerciales con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales, y requiere licencia separada para servicios Model-as-a-Service o AI Work Assistant.
- El modelo solo es cargable por el motor Halogen 0.25.0; no funciona en vLLM, llama.cpp, Ollama ni Transformers, lo que impide integraciones estandar.
- `halogen quant` 0.25.0 rechaza este checkpoint por 581 tensores de hiper-conexion fuera del codificador delta de la herramienta, por lo que no puede re-cuantizarse con el flujo estandar.
- La tabla n-grama de 47,7 GiB se lee por cache de fichero: el rendimiento dependera del almacenamiento local.
- Checkpoint subido por un usuario comunitario (Cannibal3004) con 0 descargas y 0 likes en el momento de la consulta; no es la publicacion oficial del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Cannibal3004/Agent-Venus-125BA6B-HGN-v2
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo origen Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Converter `bf16-to-hgn`: https://github.com/Quat3rnion/bf16-to-hgn
- Especificacion HGN: https://github.com/jtsylve/hgn-spec/tree/79e75fd4ae7642478823525b0a3212951f584af5
- Informe tecnico Agent-Venus (referencia arXiv): https://arxiv.org/pdf/2612.39625
- Motor Halogen (imagen Docker): `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`
- Licencia: `LICENSE` en el repositorio de Hugging Face (Qwen Community License 1.0)
