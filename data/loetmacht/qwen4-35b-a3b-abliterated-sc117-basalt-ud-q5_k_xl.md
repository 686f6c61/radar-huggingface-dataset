# loetmacht/Qwen4-35B-A3B-abliterated-SC117-Basalt-UD-Q5_K_XL

## Resumen

Este repositorio contiene un empaquetado en un único fichero `.basalt` del modelo Qwen4-35B-A3B en su variante "abliterated" publicada por SC117, en el nivel de cuantización UD-Q5_K_XL. Lo distribuye el usuario loetmacht como repack comunitario: no entrena pesos nuevos, sino que reorganiza en un contenedor único el backbone GGUF de SC117 junto con un drafter MTP, un drafter de bloques DFlash 2 de RadixArk y un proyector de visión heredado de Qwen3-VL. El objetivo es que el modelo se pueda servir con la herramienta Basalt (versión 0.7.0 o superior) sin parchear el loader ni configurar backends MoE adicionales.

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados y 8 activos por token, identificada en el GGUF como `qwen4exp`. El nombre del modelo indica 35B de parámetros totales y 3B activos por token, aunque la model card no desglosa cifras oficiales. El pack pesa 48,32 GiB (51.879.176.784 bytes) repartidos en 19 secciones, con un SHA-256 publicado para verificación.

Su relevancia es doble: por un lado, la variante abliterated elimina el comportamiento de rechazo del checkpoint original, algo que interesa a quienes investigan alineación, evaluación de salvaguardas o generación sin filtros; por otro, el formato `.basalt` demuestra un patrón de despliegue que agrupa pesos, drafters de decodificación especulativa y proyector multimodal en un solo artefacto. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arch `qwen4exp`), 40 capas, 256 expertos enrutados × 8 activos |
| Parametros totales | 35B (según nomenclatura del modelo; no disponible desglose oficial) |
| Parametros activos | 3B (según nomenclatura del modelo; no disponible desglose oficial) |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de servicio (`--max-context 262144`); no se especifica el máximo nativo del checkpoint |
| Tipos de cuantizacion | UD-Q5_K_XL (escala Unsloth): expertos enrutados en bloques Q5_K/Q6_K, proyecciones densas Q8_0, tabla Engram/n-gram Q8_0 (20,27 GiB); proyector de visión y proyecciones del drafter DFlash 2 en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor único de 19 secciones, 48,32 GiB); origen GGUF en 2 shards |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de 40 capas con 256 expertos enrutados y 8 activos por token, según la cabecera del GGUF (`qwen4exp`). La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base Qwen4-35B-A3B y no se reproduce aquí. La modificación "abliterated" de SC117 sí implica una intervención sobre los pesos orientada a suprimir la dirección de rechazo, pero el repositorio no detalla la metodología empleada.

Lo técnicamente destacable de este pack es la composición de secciones: incorpora un drafter MTP (`mtp/dense`, `mtp/experts`, `mtp/draft_vocab`) copiado byte a byte de un pack Qwen4-35B-A3B publicado, es decir, los pesos `mtp.*` del checkpoint original sin re-abliterar, lo que puede reducir la tasa de aceptación del draft respecto al modelo objetivo. Añade además un drafter de bloques DFlash 2 de RadixArk sobre 5 capas del target (19, 23, 27, 31, 35) con bloque de 8, y un proyector de visión (`vision/mmproj`) de tipo merger Qwen3-VL. La cuantización sigue la escala UD de Unsloth, con expertos enrutados en Q5_K/Q6_K y proyecciones densas en Q8_0.

## Capacidades

- Generación de texto y razonamiento general, heredados del backbone Qwen4-35B-A3B.
- Capacidad multimodal de visión a través del proyector `vision/mmproj` (merger Qwen3-VL) y un `vision/text_vocab` reconstruido desde el tokenizer del pack.
- Decodificación especulativa con dos drafters: MTP y DFlash 2 (bloques de 8 sobre 5 capas del target).
- Comportamiento sin rechazo (abliterated): el modelo no aplica las salvaguardas conversacionales del checkpoint original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y salvaguardas: la variante abliterated permite estudiar qué comportamientos se eliminan al suprimir la dirección de rechazo, comparando respuestas contra el checkpoint original de Qwen4-35B-A3B en el mismo conjunto de prompts.
- Evaluación de decodificación especulativa: el pack incluye dos drafters (MTP y DFlash 2) y permite medir tasas de aceptación y ganancia de throughput en una GPU de consumo, un escenario útil para validar técnicas de aceleración antes de adoptarlas en producción.
- Despliegue multimodal ligero en una sola GPU: con el proyector de visión integrado y cuantización Q5_K_XL, se puede servir un modelo de 35B con entrada de imagen en hardware de 16 GB usando Basalt, útil para prototipos de descripción de imágenes o extracción de datos de documentos.
- Procesamiento de documentos largos: el ejemplo de servicio admite `--max-context 262144`, lo que habilita tareas de resumen o extracción sobre contratos, informes o expedientes extensos en una sola pasada.
- Generación de texto sin filtros para investigación creativa: escritura de ficción o guiones donde las salvaguardas del modelo base interrumpen el flujo, siempre dentro de un marco de uso responsable y con revisión humana.
- Banco de pruebas de herramientas de inferencia: al ser un contenedor `.basalt` reproducible (con comando `convert.py` documentado y hash SHA-256), sirve para validar la compatibilidad de Basalt ≥ 0.7.0 con arquitecturas MoE, MTP y visión en pipelines de CI.
- Repack y experimentación con cuantizaciones: el flujo de conversión documentado permite a otros usuarios generar variantes del pack con distintos drafters o proyectores, útil para grupos que investigan formatos de empaquetado de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento medido es de throughput en inferencia: 259 tok/s de decodificación con `--drafter mtp` sobre una RTX 5070 Ti de 16 GB.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 48,32 GiB en disco; con KV cache en int8 y `--ple-io ram` (según el ejemplo de servicio), parte de los pesos se descargan a RAM del sistema, lo que permite ejecutarlo en una GPU de 16 GB. No se especifica el consumo exacto de VRAM.
- GPU recomendadas: RTX 5070 Ti 16 GB es la única configuración con rendimiento medido (259 tok/s). Para evitar descargas a RAM y usar contexto completo, se necesitan GPUs con 48 GB o más (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: sí, al menos en la RTX 5070 Ti 16 GB con la configuración documentada (`--kv int8 --ple-io ram`); no se confirma su funcionamiento en GPUs con menos VRAM.
- Opciones de despliegue: Basalt ≥ 0.7.0 mediante `basalt serve PACK`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato `.basalt`.
- Latencia y throughput: 259 tok/s de decodificación con drafter MTP en RTX 5070 Ti 16 GB. No se publican datos de latencia de primer token ni de throughput con el drafter DFlash 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B abliterated, UD-Q5_K_XL) | 35B totales / 3B activos | hasta 262.144 en servicio | Apache-2.0 | `.basalt` | Incluye drafters MTP y DFlash 2 y proyector de visión; 259 tok/s en RTX 5070 Ti |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (modelo base) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF (2 shards) | Mismo backbone sin empaquetar; requiere loader compatible con GGUF |
| Qwen4-35B-A3B (checkpoint original de Qwen) | 35B totales / 3B activos | no disponible | Apache-2.0 (según el pack) | no disponible | Con salvaguardas intactas; sin drafters ni visión empaquetados en este formato |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Solo el drafter de bloques DFlash 2, no un modelo completo |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo original; esto puede producir contenido dañino, sesgado o inapropiado sin aviso. No es apto para aplicaciones de cara al público sin capas adicionales de moderación.
- El drafter MTP procede del checkpoint original sin re-abliterar, por lo que la tasa de aceptación del draft puede ser inferior a la del modelo objetivo, según advierte la propia model card.
- El proyector de visión y el vocabulario de texto de visión se copiaron de un pack donante; la model card no documenta evaluación de calidad multimodal de esta combinación concreta.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares para este pack, por lo que no se puede verificar su calidad frente al modelo base.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día (10 de diciembre de 2026): no hay evidencia de uso comunitario ni de validación independiente.
- El formato `.basalt` solo es compatible con Basalt ≥ 0.7.0; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El contexto de 262.144 tokens es el valor del ejemplo de servicio, no necesariamente el máximo nativo del checkpoint; superar el máximo real puede degradar la calidad o fallar.
- No se especifican los idiomas soportados; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 se declara "throughout" para los pesos base, la cuantización y el drafter, pero la model card aclara que la abliteración pertenece a SC117 y que este es un repack comunitario, no una release oficial; conviene verificar la procedencia de cada componente antes de un uso comercial.
- El tamaño de 48,32 GiB exige almacenamiento considerable y, en GPUs de 16 GB, descarga de pesos a RAM del sistema, lo que puede aumentar la latencia y depender del ancho de banda de la memoria principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loetmacht/Qwen4-35B-A3B-abliterated-SC117-Basalt-UD-Q5_K_XL
- Modelo base (GGUF de SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Herramienta Basalt (referencia de la model card): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
