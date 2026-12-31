# EfestoAI/Qwen4-35B-A3B-H8-FP8-DFlash2

## Resumen

Qwen4-35B-A3B-H8-FP8-DFlash2 es un checkpoint cuantizado y empaquetado por EfestoAI a partir del modelo base Qwen/Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE (image-text-to-text) con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activados por token. El paquete no es un repositorio de Safetensors convencional: es un unico fichero nativo H8 (`qwen.h8`, 73,32 GiB) con formato propietario que integra los pesos FP8 E4M3, los componentes de vision en BF16, la tabla de embeddings PLE y un drafter DFlash2 de decodificacion especulativa.

El objetivo del paquete es eliminar cualquier conversion o reempaquetado en el despliegue: se carga directamente en el motor de inferencia Perence (`perence-h100`), un motor en Rust con CUDA personalizado para una sola GPU NVIDIA H100 (`sm_90a`), con soporte de decodificacion especulativa, cache de prefijos y CUDA graphs. Resulta relevante para equipos que quieran ejecutar localmente un MoE multimodal de ~35B con contexto de 1.048.576 tokens en una unica H100 de 96 GB sin pasar por vLLM, TGI ni llama.cpp y sin descargar el checkpoint BF16 original.

EfestoAI no es el autor del modelo original, ni del drafter DFlash2, ni del motor Perence: solo realiza la integracion, el empaquetado, la distribucion y la reproducibilidad del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`: modelo de lenguaje MoE + encoder de vision (ViT) |
| Parametros totales | ~35.000 millones (~20.000 millones corresponden a embeddings PLE n-gram en BF16) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (la pool de posiciones del motor tambien es de 1.048.576, compartida entre conversaciones) |
| Tipos de cuantizacion | FP8 E4M3 por fila de salida con escalas FP32 por fila (331 matrices de proyeccion); resto de componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete nativo H8 (magia `PRCH8F01`), no Safetensors; un fichero `qwen.h8` de 78.725.283.840 bytes (78,73 GB / 73,32 GiB) |
| MoE | 40 capas, 256 expertos con enrutado top-8, hidden size 2048, intermediate size de MoE 512, experto compartido |
| Atencion | Hibrida lineal/completa (atencion completa cada 4 capas) |
| Otras caracteristicas | PLE n-gram embeddings, MTP (las 2B capas MTP no estan en el paquete, sustituidas por el drafter) |
| Drafter especulativo | DFlash2 (RadixArk), BF16, 395.158.784 parametros, 81 tensores, integrado en el paquete; bloque de verificacion de 8 tokens (1 ancla + 7 propuestas) |
| Componentes de vision | ViT en BF16, 27 capas, hidden size 1152, patch 16, 333 tensores |
| Hardware objetivo | NVIDIA H100 NVL / SXM / PCIe (`sm_90a`); probado en 1x H100 NVL 96 GB con driver 580.178.04 |
| Motor de inferencia | Perence (`perence-h100`), revision `a2c1e654cbb68da42ed0721670a873b5ea37ed44` |
| Revision del modelo base | `c93e56b88723044caa5fb44d752795e41f7a0cc8` |
| Ficheros externos requeridos | `tokenizer/tiktoken.model` y `tokenizer/tokenizer_config.json` (~4,8 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 40 capas con 256 expertos y enrutado top-8, hidden size de 2048 y tamano intermedio de MoE de 512, complementado con un experto compartido. La atencion es hibrida: combina capas de atencion lineal con capas de atencion completa cada 4 capas. Ademas incorpora PLE n-gram embeddings (una tabla `[160003584, 128]` en BF16 que ocupa 38,15 GiB) y MTP. El encoder de vision es un ViT de 27 capas, hidden size 1152 y patch de 16.

El empaquetado aplica cuantizacion FP8 E4M3 por fila de salida sobre 331 matrices de proyeccion (expertos `gate_up_proj`/`down_proj`, experto compartido gate/up/down, `q/k/v/o_proj`, `in_proj_qkv`/`in_proj_z`/`out_proj` de atencion lineal y `lm_head`), con una escala FP32 por fila calculada como `max(peak / 448, 1 ulp)`. Se mantienen en BF16 los embeddings, normas, routers y gates, convoluciones y estados de atencion, la torre de vision, la tabla PLE y el drafter DFlash2 (que es byte a byte identico al checkpoint original, con 81 de 81 tensores verificados). El paquete contiene 1.720 tensores en total: 331 matrices FP8 E4M3 (31,78 GiB), 331 escalas FP32 (0,12 GiB), la tabla PLE (38,15 GiB), el embedding de tokens (0,95 GiB), el drafter (0,74 GiB), la torre de vision (0,83 GiB), 154 normas BF16 y 485 tensores BF16 de routers, gates, convoluciones y estados.

La decodificacion especulativa la aporta el drafter DFlash2 integrado, con bloque de verificacion de 8 tokens (un ancla y 7 propuestas) y control mediante `--draft` (auto por defecto, con 3 a 7 propuestas; seleccionable de 0 a 7). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base; la model card del paquete no los documenta.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 1.048.576 tokens.
- Entrada de imagen (pipeline `image-text-to-text`) mediante ViT integrado en el paquete.
- Razonamiento y enrutado por expertos con activacion dispersa (~3B parametros activos de ~35B totales).
- Decodificacion especulativa integrada (DFlash2) para reducir la latencia de generacion.
- Cache de prefijos y CUDA graphs gestionados por el motor Perence.
- Cache KV en FP8 E4M3 por defecto, con BF16 como opcion.
- Reanudacion de sesion cifrada (funcionalidad del motor Perence).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Modo de pensamiento (thinking) y entrada de audio: no disponibles.

## Casos de uso

- Despliegue de un asistente multimodal local en una unica H100: el paquete se carga tal cual (`qwen.h8` mas dos ficheros de tokenizer) en `perence-h100`, lo que evita convertir pesos, descargar el checkpoint BF16 de 33 shards o montar un servidor adicional. Adecuado para entornos con requisitos de privacidad donde el modelo no sale de la infraestructura propia.
- Analisis de documentos extensos con imagenes: la ventana de 1.048.576 tokens permite procesar manuales, informes o expedientes completos junto con capturas y diagramas en una sola pasada, sin trocear el contexto manualmente.
- Copiloto de atencion al cliente con historial largo: la pool de 1.048.576 posiciones compartida entre conversaciones del motor Perence permite mantener sesiones multi-turno muy largas con coste de preprocesado reducido gracias a la cache de prefijos.
- Procesamiento por lotes en la propia GPU: la decodificacion especulativa con 3 a 7 propuestas seleccionables (`--draft`) y los CUDA graphs reducen el coste por token en tareas de generacion masiva, como clasificacion de tickets, resumenes o extraccion de informacion.
- Investigacion de cuantizacion FP8 en MoE: al incluir las escalas FP32 por fila y mantener en BF16 la tabla PLE y los routers, sirve como referencia reproducible para estudiar el impacto de cuantizar las proyecciones del MoE y no el resto de componentes.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 es identico byte a byte al checkpoint original, por lo que el paquete permite medir el factor de aceleracion del bloque de verificacion de 8 tokens de forma aislada respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Solo se documentan datos de eficiencia asociados al formato y al motor: bloque de verificacion de 8 tokens (1 ancla + 7 propuestas) en decodificacion especulativa, 331 matrices cuantizadas a FP8 E4M3 con escalas FP32 por fila, y deduplicacion de pesos evitando descargar el checkpoint BF16 original. No hay cifras de latencia ni throughput publicadas.

## Requisitos de hardware

- GPU: obligatoriamente NVIDIA H100 (Hopper, `sm_90a`) en variantes NVL, SXM o PCIe; el binario `perence-h100` esta compilado para esa arquitectura.
- Pruebas realizadas: 1x H100 NVL de 96 GB con driver 580.178.04. Las variantes SXM y PCIe se apuntan como objetivo del mismo binario `sm_90a`, pero no se han probado por separado en esta publicacion.
- VRAM: el fichero de pesos mide 73,32 GiB (78,73 GB); debe anadirse la cache KV en FP8 E4M3 o BF16. La tabla PLE (38,15 GiB) es residente en host, no en GPU, lo que reduce la presion de memoria del acelerador.
- GPU de consumo (RTX 4090, 3090, etc.): no soportadas; el paquete y el motor estan restringidos a `sm_90a` y H100.
- Opciones de despliegue: Perence (`perence-h100`) exclusivamente. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el formato H8 no es un formato estandar.
- Ficheros auxiliares: `tokenizer/tiktoken.model` y `tokenizer/tokenizer_config.json` (~4,8 MB). La plantilla de chat esta compilada dentro del motor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-H8-FP8-DFlash2 (este paquete) | ~35B totales, ~3B activos | 1.048.576 tokens | imagen + texto | Apache-2.0 | Formato H8, solo motor Perence y H100 |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B totales, ~3B activos | 1.048.576 tokens | imagen + texto | Apache-2.0 | BF16 en 33 shards Safetensors, motor generico |
| DFlash2 (RadixArk) | 395.158.784 parametros (drafter) | no disponible | drafter de decodificacion especulativa | no disponible | Integrado en este paquete; tambien en su propio repo |

No se dispone de datos de benchmarks para comparar el rendimiento frente al modelo base BF16 ni frente a otras cuantizaciones FP8.

## Limitaciones y advertencias

- El formato H8 (`PRCH8F01`) no es Safetensors ni GGUF: solo lo lee el motor Perence (`perence-h100`). No es cargable en vLLM, llama.cpp, Ollama ni TGI sin repacking.
- El motor y el empaquetado estan restringidos a NVIDIA H100 (`sm_90a`); no hay version para Ada, Ampere ni GPU de consumo.
- El fichero de pesos ocupa 73,32 GiB y la tabla PLE de 38,15 GiB es residente en host: hay que provisionar RAM de host suficiente ademas de la VRAM.
- Las variantes SXM y PCIe de H100 no se han probado; solo la NVL de 96 GB.
- La cuantizacion FP8 E4M3 sobre las 331 matrices de proyeccion, incluida `lm_head`, puede introducir degradacion de calidad frente al BF16 original; no se han publicado evaluaciones que lo cuantifiquen.
- Las etiquetas que describen el formato (H8, FP8) no implican precision uniforme: los embeddings, el drafter, la torre de vision, los routers y la tabla PLE siguen en BF16.
- Riesgo de alucinacion inherente a un modelo de lenguaje generativo, no evaluado en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponibles; el repositorio no lista idiomas.
- Licencia Apache-2.0, que permite uso comercial con atribucion y sin copyleft, siempre que se conserve el aviso de licencia y el fichero NOTICE.
- EfestoAI no es el autor del modelo, del drafter ni del motor: los problemas atribuibles a estos deben revisarse en sus repositorios de origen.
- El paquete no incluye las capas MTP del modelo base (2B parametros).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EfestoAI/Qwen4-35B-A3B-H8-FP8-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Perence: https://github.com/PcificLtd/perence
