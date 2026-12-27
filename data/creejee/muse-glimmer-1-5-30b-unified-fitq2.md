# CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2

## Resumen

Muse-Glimmer-1.5-30B-Unified-FITQ2 es un repositorio unificado de checkpoints cuantizados del modelo Muse-Glimmer 1.5 30B, publicado por CreeJee el 26 de diciembre de 2026 y derivado de `wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6`. Utiliza el esquema de cuantizacion FITQ 2.0 (etiqueta `fq6`, 6.00 bits por peso) en formato `safetensors` y contenedor v2, con la libreria `trellis` indicada como dependencia. El repositorio agrupa tres variantes de comportamiento: General (alineamiento estandar), Heretic (refusals ortogonalizados) y Heretic-Cyber (orientado a ciberseguridad defensiva).

La relevancia del repositorio radica en que reempaqueta una unica base en tres perfiles de seguridad dentro de un mismo espacio Xet, compartiendo los shards no modificados mediante deduplicacion. El repo ocupa 65,9 GB en total, pero cada pista individual (carpeta de track) pesa 28,13 GB. El autor indica que la decodificacion FITQ 2.0 esta optimizada para memoria unificada de Apple Silicon mediante Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer inferido por las dimensiones de capas `layers.12..47` y proyecciones `self_attn.o_proj` y `mlp.down_proj`, sin confirmacion en la informacion) |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla la cifra exacta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 `fq6` (6.00 bpw); en repositorios hermanos: GGUF (IQ2_XXS a Q3_K_XL), MLX affine (oQ3e, oQ4e, oQ6e), NVFP4_PLANES |
| Idiomas soportados | no disponible (la pista General menciona chat multilingue) |
| Licencia | Apache-2.0 (con atribucion a FITQ de Morrowmake, Apache-2.0 / CC-BY-4.0) |
| Formato de pesos | safetensors (7 shards por pista) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. La model card solo describe la manipulacion posterior de los pesos: los shards `model-00005` a `model-00007` (9,22 GB) se copian sin modificacion desde el modelo base y se deduplican por Xet, mientras que 72 matrices de escritura (`layers.12..47.{self_attn.o_proj, mlp.down_proj}`) en los shards `00001..00004` se recodifican desde pesos continuos BF16 con un codificador `fq6` para Apple Silicon (Metal threadgroup-SRAM, top2 K=128, starts=2), conservando los `sign_in` y `out_signs` existentes y sobrescribiendo `.s_row` y `.streams` in-place.

Cada pista se valida mediante dos procesos: `fitq verify --write-sha256` de Morrowmake y el lector independiente pure-NumPy `reader2/fitq_read.py --sample 8`. Las tres pistas reportan `rel_err` medio ~0,018 y maximo ~0,019. La comprobacion round-trip sobre `L0 self_attn.o_proj` sin tocar arroja `cos=0.999999`, `rel_err=0.001583` y `gamma=1.000108`.

## Capacidades

- Generacion de texto en chat multilingue y tareas generales (funcionamiento base inferido del modelo; no detallado).
- Razonamiento con modo "thinking" controlado por etiquetas think, con una reduccion del 7,7% en tokens de razonamiento en la pista General segun el autor.
- Programacion y tareas STEM (la pista General lo indica como uso previsto).
- Escritura creativa y prompting sin restricciones en la pista Heretic (refusals ortogonalizados; 0/4 refusals de frontera en prueba con M5 Max).
- Ciberseguridad defensiva y triage en la pista Heretic-Cyber (8/8 en pruebas de cyber defensivo y tool-call segun el autor).
- Soporte de tool calling y function calling (mencionado en el perfil Heretic-Cyber).
- Capacidades de agentes y razonamiento multietapa: no disponible explicitamente.

## Casos de uso

- Programacion asistida en entornos de Apple Silicon: el modelo al cuantizarse a 6.00 bpw ocupa 28,13 GB por pista, lo que permite cargarlo en equipos con memoria unificada de 36-48 GB o superior, como Mac con chip M5 Max citada en la model card.
- Respuestas de chat multilingue sin thinking excesivo: la pista General reduce un 7,7% los tokens de razonamiento, lo que se traduce en menor latencia percibida y menor consumo de contexto por turno.
- Escritura creativa sin refusals: la pista Heretic elimina rechazos de frontera (0/4 en pruebas del autor), util para novelas, guiones y research prompts que no deberian ser rechazados por sobrefiltrado.
- Seguridad defensiva y triage: la pista Heretic-Cyber incorpora una direccion de rango 1 orientada a cyber defensivo, adecuada para clasificar alertas, analizar IOCs y generar tareas de detection engineering.
- Pipelines con tool calling en agentes: la disponibilidad de GGUF y MLX en repositorios hermanos permite integrar el modelo en LM Studio, Ollama, llama.cpp y oMLX con formato compatible con llamadas a herramientas.
- Despliegue en infraestructura Apple con Metal: el codificador y lector FITQ 2.0 estan optimizados para memoria unificada y shaders Metal, adecuado para desarrolladores que necesitan inferencia local sin GPU NVIDIA.
- Distribucion reproducible en CI: los hashes `weights_sha256` por pista y las verificaciones duales (`fitq verify` y `reader2`) permiten auditar integridad en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de evaluacion son errores de cuantizacion y pruebas de comportamiento internas:

| Pista | Mean rel_err | Max rel_err | pg_stock | pg_orig |
|---|---|---|---|---|
| General | 0.018076 | 0.019284 | 0.9971..1.0033 | n/a |
| Heretic | 0.018075 | 0.019266 | 0.9998..1.0005 | 0.9970..1.0000 |
| Heretic-Cyber | 0.018075 | 0.019270 | 0.9997..1.0004 | 0.9992..1.0001 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 36-48 GB o superior por pista (28,13 GB de pesos + margen para contexto y KV cache), segun la model card.
- GPU recomendadas: Apple Silicon con memoria unificada (se menciona M5 Max en pruebas del autor) por el uso de shaders Metal; GPU NVIDIA/AMD compatibles no especificadas.
- Cabe en GPU de consumo: si, en modelos con 48 GB o mas (por ejemplo RTX A6000 48 GB o RTX 6000 Ada), siempre que la cuantizacion FITQ 2.0 quede soportada por el runtime. Para GPUs de 24 GB no se indica compatibilidad directa; habria que recurrir a la variante GGUF (IQ2_XXS..Q3_K_XL) del repositorio hermano.
- Motores de despliegue: libreria `trellis` para FITQ 2.0; GGUF via llama.cpp, LM Studio y Ollama; MLX via oMLX; Strata 0.2.42 (packed-int4); Basalt NVFP4_PLANES.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B Unified FITQ2 | 30B | no disponible | FITQ 2.0 fq6 | Apache-2.0 | Hugging Face (Xet) |
| Muse-Glimmer 1.5 30B Unified GSQ-RCO GGUF | 30B | no disponible | GGUF (IQ2_XXS..Q3_K_XL) | Apache-2.0 | Hugging Face |
| Muse-Glimmer 1.5 30B Unified oMLX | 30B | no disponible | MLX affine oQ3e/oQ4e/oQ6e | Apache-2.0 | Hugging Face |
| Muse-Glimmer 1.5 30B Unified Basalt | 30B | no disponible | NVFP4_PLANES | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables fuera del ecosistema Muse-Glimmer 1.5 en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que no se debe ejecutar `git clone` ni `hf download` sin `--include`, porque el repositorio unificado contiene tres pistas y varias cuantizaciones (65,9 GB en total). Hay que seleccionar una pista y un tier.
- La pista Heretic elimina refusals de frontera por diseno; no es adecuada para productos donde se espera rechazo ante prompts sensibles. La pista Heretic-Cyber esta orientada a defensa, pero su comportamiento fuera de ese dominio no esta verificado.
- La cuantizacion a 6.00 bpw con un `rel_err` medio de ~0,018 introduce degradacion frente a BF16; la model card reporta solo el round-trip de una capa, no evaluaciones de calidad de generacion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (no hay evaluaciones).
- Idiomas: no se declara lista oficial de idiomas; el autor menciona chat multilingue sin detallar cobertura.
- Contexto: no disponible; no se puede planificar uso con ventanas largas sin verificacion.
- Licencia Apache-2.0 en el repositorio, pero los pesos derivados citan FITQ con Apache-2.0 / CC-BY-4.0 de Morrowmake; es necesario mantener la atribucion.
- La cuantizacion FITQ 2.0 depende de la libreria `trellis` y del codificador Metal para Apple Silicon; sin ese toolchain el modelo no se puede cargar en otros runtimes. La ruta recomendada para otros hardware es la variante GGUF u oMLX.
- El pipeline Hugging Face no esta declarado, lo que puede dificultar la integracion automatica con librerias `transformers`.
- La fecha de creacion (diciembre de 2026) y el bajo historial (0 descargas, 0 likes en el momento de redactar) implican que no hay validacion comunitaria independiente.
- La advertencia del autor sobre la direccion "Hereetic-Cyber" y las pruebas de 8/8 son autoinformadas, no verificadas externamente.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Modelo base: https://huggingface.co/wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6
- Herramienta FITQ: https://github.com/Morrowmake/fitq
- Repositorio GGUF hermano: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Repositorio MLX hermano: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Repositorio Basalt hermano: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
