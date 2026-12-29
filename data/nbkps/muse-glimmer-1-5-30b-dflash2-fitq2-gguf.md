# nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF es un repositorio de cuantizaciones GGUF del modelo "drafter" DFlash-2 asociado a Muse-Glimmer-1.5-30B, publicado por el usuario nbKPS. No es un modelo de generacion completo, sino un componente auxiliar de decodificacion especulativa: genera candidatos de tokens que luego verifica el modelo objetivo Muse-Glimmer-1.5-30B de 30B parametros (modelo base de meta-models, con 5 capas segun la model card).

La relevancia practica del repositorio esta en el ahorro de memoria. Frente al drafter oficial en MXFP4 con KV en FP16 (3,86 GiB para 48 ranuras concurrentes), estas cuantizaciones FITQ2 reducen la huella a entre 1,00 y 1,15 GiB con una ventana de 512 tokens, liberando aproximadamente 2,71 a 2,86 GiB para la cache KV del modelo principal y con velocidades de decodificacion superiores en las mediciones del autor.

Es un artefacto muy especializado: las cuantizaciones se generaron desde los pesos originales del asistente en Rust puro con kith-incubator y solo se cargan en el motor Annul (commit c3d4946 o posterior). Las builds estandar de llama.cpp no reconocen estos overlays FTQ2, por lo que su uso en produccion queda restringido a ese runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (transformer con tap fusion, atencion K/V, MLP y convoluciones causales dinamicas); 5 capas en el modelo asistente base segun la model card |
| Parametros totales | 876.723.616 (metadatos del Hub para los pesos del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de borrador configurable: 512 (medido) o 2048 (recomendado asi por el autor, tamano de ventana del propio drafter); contexto del modelo objetivo no disponible |
| Tipos de cuantizacion | FITQ2 con bloques de 3,5 bits y 3 bits (variante 3.12 bpw) y de 3 bits y 2,5 bits (variante 2.63 bpw) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (con politica de uso upstream de Muse Glimmer incluida en el repositorio) |
| Formato de pesos | GGUF (overlays FTQ2 para Annul) |

## Arquitectura y entrenamiento

El repositorio contiene los pesos de un drafter DFlash-2 para decodificacion especulativa, no un modelo de lenguaje generativo. La model card describe la cuantizacion como "pure-stock": no hay fine-tuning ni ablacion, y los archivos son cuantizaciones FITQ2 directas de los pesos originales de Muse-Glimmer-1.5-30B-assistant (5 capas), realizadas en Rust puro con kith-incubator y sin PyTorch. La verificacion de candidatos la realiza el modelo objetivo sin modificar, con verificacion greedy exacta a temperatura 0 y rechazo por muestreo Gumbel-Max acoplado cuando la temperatura es mayor que 0.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que este artefacto es una cuantizacion de un modelo existente. Las innovaciones tecnicas destacadas son de cuantizacion y ejecucion: cuantizacion anisometrica sobre tap fusion, atencion de consulta/salida y convoluciones causales dinamicas (3,5 bits) frente a K/V y MLP (3 bits) en la variante de mayor calidad; cuantizacion de la KV del drafter en 4 bits con ventana deslizante ("tq4"); y verificacion con arbol GPU de 32 nodos con Gumbel acoplado.

## Capacidades

- Generacion de candidatos de tokens para decodificacion especulativa, verificados por el modelo objetivo Muse-Glimmer-1.5-30B.
- Aceleracion de inferencia en streaming unico: 74,12 tok/s en la variante de 3,12 bpw frente a 61,95 tok/s del drafter MXFP4 oficial; 68,24 tok/s en la variante de 2,63 bpw.
- Concurrencia multi-sesion: 272,16 tok/s con 4 usuarios (3,12 bpw) y 260,99 tok/s (2,63 bpw), frente a 241,61 tok/s del MXFP4.
- Aceleracion de generacion de JSON para tool calling: pico de 195,64 tok/s en la variante de 3,12 bpw, frente a 185,91 tok/s del MXFP4.
- Memoria reducida en despliegues concurrentes: 1,00-1,15 GiB para 48 ranuras con ventana de 512, o 1,42-1,57 GiB con ventana de 2048 (calculado, no medido).
- Compatibilidad de plantilla de chat y comportamiento de seguridad heredados estrictamente del modelo objetivo.
- No dispone de capacidades generativas propias: no es un modelo de razonamiento, codigo o vision autonomo.

## Casos de uso

- Servidores de inferencia de alta concurrencia: usar el drafter para acelerar un despliegue de Muse-Glimmer-1.5-30B-FITQ2 atendiendo decenas de usuarios simultaneos; la variante de 3,12 bpw logra 272,16 tok/s con 4 usuarios y 48 ranuras cuestan solo 1,15 GiB.
- Despliegue en GPU de 12 GB: combinar el drafter de 2,63 bpw (836 MiB) con el modelo objetivo Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf (8,90 GiB), unos 9,72 GiB de pesos en total, para asistencia de codigo local.
- Generacion de salida JSON para tool calling: el pico de 195,64 tok/s en planes de despliegue en JSON lo hace adecuado para agentes que emiten llamadas a herramientas estructuradas.
- Edicion de codigo asistida: la medicion de 110,60 tok/s en edicion de codigo con la variante de 2,63 bpw permite refactorizaciones interactivas de archivos completos.
- Entornos con contexto largo: con ventana de borrador de 2048 (recomendada por el autor sobre 512) se evita la ralentizacion que este detecto alrededor de los 32.000 tokens con el modelo Loomed emparejado.
- Evaluacion de motores de inferencia personalizados: sirve de referencia reproducible para desarrolladores que miden el coste y la aceptacion de la decodificacion especulativa en Annul con cuantizacion KV de 4 bits y verificacion en arbol GPU.

## Benchmarks y rendimiento

Medicion del autor en una AMD Radeon AI PRO R9700 de 32 GB, mismo modelo objetivo (Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf), KV TurboQuant 4 bits, verificacion con arbol GPU de 32 nodos y Gumbel acoplado. Bateria HTTP de 4 prompts de 256 tokens a temperatura 0,0.

| Configuracion de drafter | Stream unico (t=0,0) | 4 usuarios (t=0,0) | Media HTTP 4 prompts | Pico JSON tool | Huella 48 ranuras |
|---|---:|---:|---:|---:|---:|
| MXFP4 oficial DFlash-2 + KV FP16 (ventana 2048) | 61,95 tok/s (2,69 tok/paso) | 241,61 tok/s | 93,11 tok/s | 185,91 tok/s | 3,86 GiB |
| FITQ2 3.12 bpw + KV 4 bits (ventana 512) | 74,12 tok/s (+19,6 %, 3,03 tok/paso) | 272,16 tok/s (+12,6 %) | 97,54 tok/s (+4,8 %) | 195,64 tok/s | 1,15 GiB (-2,71 GiB) |
| FITQ2 2.63 bpw + KV 4 bits (ventana 512) | 68,24 tok/s (+10,2 %, 2,82 tok/paso) | 260,99 tok/s (+8,0 %) | 102,11 tok/s (+9,7 %) | no disponible | 1,00 GiB (-2,86 GiB) |

## Requisitos de hardware

- Rendimiento medido en AMD Radeon AI PRO R9700 de 32 GB; no se proporcionan mediciones en NVIDIA.
- VRAM del drafter: 991 MiB (3,12 bpw) o 836 MiB (2,63 bpw) de pesos; la huella con KV cuantizada de 4 bits es de 1,15 o 1,00 GiB para 48 ranuras con ventana de 512, o 1,57 / 1,42 GiB con ventana de 2048 (valores calculados por el autor).
- Combinacion completa en GPU de 12 GB: drafter 2,63 bpw (836 MiB) + objetivo Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf (8,90 GiB), alrededor de 9,72 GiB conjuntos.
- No hay datos de VRAM para el objetivo de 30B a mayor precision ni de latencias en hardware NVIDIA o en CPU.
- Despliegue obligado en Annul (annul_muse_serve, commit c3d4946 o posterior) con opciones como `--dflash-kv-quant tq4`, `--dflash-swa-window 2048`, `--kv-quant tq4`, `--verify-bucket 32` y `--coupled-gumbel`; llama.cpp estandar no carga estos overlays FTQ2.
- Throughput conocido: entre 68,24 y 74,12 tok/s en streaming unico a temperatura 0,0 segun variante.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Aceptacion / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash-2 MXFP4 oficial + KV FP16 | no disponible | Drafter especulativo | 61,95 tok/s, 2,69 tok/paso, 3,86 GiB a 48 ranuras | Apache 2.0 (segun este repo) | Runtime del oficial |
| FITQ2 3.12 bpw (este repo) | 876.723.616 | Drafter especulativo | 74,12 tok/s, 3,03 tok/paso, 1,15 GiB a 48 ranuras | Apache 2.0 | Solo Annul |
| FITQ2 2.63 bpw (este repo) | 876.723.616 | Drafter especulativo | 68,24 tok/s, 2,82 tok/paso, 1,00 GiB a 48 ranuras | Apache 2.0 | Solo Annul |

Los unicos datos de comparacion proporcionados son frente al drafter MXFP4 oficial; no hay cifras de drafters de otros proyectos como Eagle, Medusa ni de llama.cpp.

## Limitaciones y advertencias

- Requiere el motor Annul; las builds estandar de llama.cpp no cargan estos archivos FTQ2, lo que restringe su portabilidad.
- Su funcion es unicamente acelerar la decodificacion; no sustituye al modelo objetivo de 30B, que debe desplegarse aparte.
- Las mediciones proceden de un unico hardware (AMD Radeon AI PRO R9700, 32 GB) y un unico modelo objetivo; el rendimiento en otras GPU no esta verificado.
- Los valores de memoria con ventana de 2048 son calculos del autor, no mediciones.
- Al cargar, Annul lee unos 4,58 MiB de normas y parametros base del directorio del asistente y omite su slab MXFP4 de 1,52 GiB; depende de mantener ese directorio disponible.
- Idiomas: solo ingles (etiqueta "en"); el rendimiento en otros idiomas puede degradarse.
- El repositorio tiene 228 descargas y 0 likes, con actualizacion reciente (diciembre de 2026): no hay validacion externa publica.
- Licencia Apache 2.0, pero el repositorio incluye una politica de uso upstream de Meta que conviene revisar antes de un uso comercial.
- Como toda decodificacion especulativa, la salida depende por completo de la verificacion del modelo objetivo; sesgos y alucinaciones son los del modelo base, no disponibles en esta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizacion FITQ2 emparejada: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo Loomed: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Herramienta de cuantizacion kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
