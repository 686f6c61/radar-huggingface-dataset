# loetmacht/Qwen4-35B-A3B-abliterated-SC117-Basalt-UD-Q5_K_XL

## Resumen

Qwen4-35B-A3B-abliterated-SC117-Basalt-UD-Q5_K_XL es un empaquetado comunitario de un solo fichero en formato `.basalt` del modelo Qwen4-35B-A3B en su variante "abliterated" publicada por SC117. Lo distribuye el usuario loetmacht y no constituye una release oficial de SC117 ni de Qwen: se trata de un repack que combina los pesos cuantizados del backbone con componentes adicionales (drafters de decodificacion especulativa y proyector de vision) extraidos de otros packs publicados.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con arquitectura `qwen4exp`, 40 capas y 256 expertos enrutados de los cuales 8 estan activos por token, con un total de 35.000 millones de parametros y aproximadamente 3.000 millones activos (de ahi el sufijo A3B). Incorpora ademas capacidad de vision mediante un proyector multimodal heredado de Qwen3-VL y soporte de decodificacion especulativa mediante un drafter MTP y un drafter de bloques DFlash 2.

Su relevancia practica es doble: por un lado ofrece una via de despliegue de un solo fichero en el runtime Basalt (version 0.7.0 o superior), sin parcheo de loaders ni configuracion de backend MoE; por otro, la variante abliterated elimina los mecanismos de rechazo del modelo original, lo que interesa a quienes investigan alineacion, red teaming o necesitan un modelo sin filtros restrictivos. El pack ocupa 48,32 GiB (51.879.176.784 bytes) repartidos en 19 secciones y esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, arch `qwen4exp`, 40 capas, 256 expertos enrutados x 8 activos, con vision (proyector Qwen3-VL) y drafters especulativos (MTP y DFlash 2) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (8 de 256 expertos por token) |
| Longitud de contexto | 262.144 tokens (configurado en el comando de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | UD-Q5_K_XL: expertos enrutados en bloques Q5_K/Q6_K, proyecciones densas Q8_0, tabla Engram/n-gram Q8_0 (20,27 GiB), proyecciones de drafter DFlash 2 redondeadas a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero, 19 secciones, 48,32 GiB); pesos de origen en GGUF (2 shards) |

## Arquitectura y entrenamiento

El backbone es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados, de los que se activan 8 por token, lo que da un ratio de activacion de aproximadamente el 8,6 % de los parametros totales. La cuantizacion UD-Q5_K_XL de Unsloth aplica bloques Q5_K/Q6_K a los expertos enrutados y Q8_0 a las proyecciones densas y a la tabla Engram/n-gram, que por si sola ocupa 20,27 GiB. El pack anade un proyector de vision `vision/mmproj` (merger de Qwen3-VL) con un vocabulario de texto reconstruido a partir del tokenizer del propio pack.

Sobre el entrenamiento original no hay informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta el autor es la cadena de derivacion: los pesos base son de Qwen, la cuantizacion es de Unsloth y la abliteration pertenece a SC117. El pack incorpora dos mecanismos de decodificacion especulativa: un drafter MTP (`mtp/dense`, `mtp/experts`, `mtp/draft_vocab`) copiado byte a byte de otro pack publicado de Qwen4-35B-A3B, y un drafter de bloques DFlash 2 de RadixArk que observa 5 capas objetivo (19, 23, 27, 31 y 35) con bloque de tamano 8.

## Capacidades

- Generacion de texto y razonamiento con 35B parametros totales y ~3B activos por token.
- Capacidad multimodal de vision mediante el proyector `vision/mmproj` heredado de Qwen3-VL.
- Decodificacion especulativa con drafter MTP y drafter de bloques DFlash 2, orientada a reducir la latencia de generacion.
- Contexto largo de hasta 262.144 tokens segun la configuracion de ejemplo del autor.
- Variante abliterated: los mecanismos de rechazo del modelo original estan suprimidos por diseno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion y red teaming: la variante abliterated permite estudiar el comportamiento del modelo sin los filtros de rechazo del checkpoint original, util para analizar que representaciones internas codifican las negativas y como se distribuyen.
- Despliegue de un solo fichero con Basalt: el pack se sirve con `basalt serve PACK` sin parchear el loader ni configurar `--moe-backend`, lo que simplifica el arranque en entornos donde no se quiere mantener una cadena de conversion propia.
- Inferencia de baja latencia en hardware de consumo: con un drafter MTP y cuantizacion Q5_K_XL, el autor reporta 259 tok/s de decodificacion en una RTX 5070 Ti con 64 GB de RAM, un regimen adecuado para asistentes interactivos locales.
- Procesamiento de documentos largos con vision: la combinacion de contexto de 262.144 tokens y proyector multimodal permite ingerir documentos extensos con imagenes intercaladas en un unico pase.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: al incluir simultaneamente drafter MTP y drafter DFlash 2, el pack sirve para medir la tasa de aceptacion de cada estrategia sobre un mismo backbone.
- Reproduccion y auditoria de packs `.basalt`: el autor documenta los comandos exactos de `convert.py` y los hashes SHA-256 de cada seccion, lo que facilita verificar la integridad del artefacto y reconstruirlo.
- Experimentacion con mezclas de expertos en produccion: el ratio de activacion de ~3B sobre 35B totales reduce el coste computacional por token frente a un modelo denso del mismo tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido que aporta el autor es el throughput de decodificacion: 259 tok/s con `--drafter mtp` sobre una RTX 5070 Ti con 64 GB de RAM.

## Requisitos de hardware

- VRAM/RAM: el pack ocupa 48,32 GiB, de los cuales 20,27 GiB corresponden solo a la tabla Engram/n-gram en Q8_0. El comando de ejemplo usa `--ple-io ram`, lo que sugiere que parte de esas estructuras se descargan a memoria del sistema.
- Configuracion de referencia del autor: RTX 5070 Ti con 64 GB de RAM, alcanzando 259 tok/s de decodificacion con drafter MTP.
- GPU recomendadas: no disponible en la informacion proporcionada mas alla del caso medido. Por volumen de pesos, un despliegue integro en VRAM requeriria del orden de 48 GiB, lo que apunta a GPU de 48-80 GB (A100 80GB, H100, L40S) o a configuraciones con offload a RAM del sistema.
- GPU de consumo: el caso medido demuestra que es viable en una RTX 5070 Ti con 64 GB de RAM del sistema, presumiblemente con parte de los pesos fuera de VRAM; no se detalla el reparto exacto.
- Opciones de despliegue: runtime Basalt 0.7.0 o superior (`basalt serve PACK`). El formato `.basalt` es especifico de este runtime; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este fichero. Los pesos de origen estan en GGUF y podrian servir como punto de partida para otras rutas, pero no se documenta.
- Latencia y throughput: 259 tok/s de decodificacion en la configuracion indicada. No se aportan datos de prefill ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-SC117-Basalt-UD-Q5_K_XL | 35B | ~3B | 262.144 | Apache-2.0 | `.basalt` | Repack comunitario con vision y doble drafter |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B | ~3B | no disponible | Apache-2.0 (segun modelo base) | GGUF (2 shards) | Modelo base directo de este pack, sin empaquetado Basalt ni drafters anadidos |
| Qwen4-35B-A3B (checkpoint original) | 35B | ~3B | no disponible | Apache-2.0 | no disponible | Modelo sin abliterar; conserva los mecanismos de rechazo |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B | ~3B | no disponible | no disponible | no disponible | Origen del drafter de bloques DFlash 2 incluido en este pack |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas.

## Limitaciones y advertencias

- La abliteration suprime los mecanismos de rechazo del modelo original: el modelo puede generar contenido que el checkpoint base rechazaria. Es responsabilidad del desplegador aplicar filtros externos si el caso de uso lo requiere.
- El drafter MTP incluido son los pesos `mtp.*` del checkpoint original, no re-abliterados. El propio autor advierte que la tasa de aceptacion del drafter sobre un modelo abliterated puede quedar por debajo de la del modelo objetivo, lo que reduciria la ganancia real de la decodificacion especulativa.
- Es un repack comunitario, no una release de SC117 ni de Qwen: no hay garantia de soporte, mantenimiento ni validacion por parte de los autores originales.
- El formato `.basalt` ata el artefacto al runtime Basalt 0.7.0 o superior; no se documenta compatibilidad con otros motores de inferencia.
- El repositorio registra 0 likes y 1.002 descargas en el momento de la consulta, con fecha de creacion y actualizacion del 10 de diciembre de 2026: se trata de un artefacto muy reciente y con poca validacion por parte de la comunidad.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la documentacion disponible.
- La licencia Apache-2.0 se declara para todo el pack, pero conviene verificar las condiciones de cada componente por separado (pesos Qwen, cuantizacion Unsloth, drafter RadixArk) antes de un uso comercial.
- El desglose de memoria en produccion es critico: 20,27 GiB corresponden solo a la tabla Engram/n-gram, lo que condiciona el diseno del despliegue y el uso de `--ple-io ram`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loetmacht/Qwen4-35B-A3B-abliterated-SC117-Basalt-UD-Q5_K_XL
- Modelo base (GGUF abliterated de SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Runtime Basalt (referencia citada en la model card): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
