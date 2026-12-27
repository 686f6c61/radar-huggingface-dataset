# kingjones777/Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF

## Resumen
Muse-Glimmer-30B Uncensored ROCmFP4 GGUF es una cuantizacion comunitaria del modelo multimodal meta-models/Muse-Glimmer-30B, publicada por el usuario kingjones777. Se trata de un checkpoint "abliterated" (sin mecanismos de rechazo de contenido) convertido a formatos GGUF propietarios de ROCmFPX, pensados especificamente para ejecutarse en GPUs AMD integradas del chip Ryzen AI Max+ 395 (Radeon 8060S, arquitectura gfx1151, popularmente conocida como Strix Halo).

El modelo conserva la naturaleza image-text-to-text del modelo base, con arquitectura muse-glimmer y un tamano nominal de 30B parametros, y anade soporte de decodificacion especulativa mediante un drafter DFlash (dflash-kquant y DFlash2-Q4_K). Su relevancia radica en que permite ejecutar un modelo de 30B en un equipo de consumo con 128 GB de memoria unificada y aproximadamente 14 GB de pesos efectivos, a velocidades de entre 15 y 44 tokens por segundo segun carga, algo imposible con cuantizaciones tradicionales en ese hardware.

Se distribuye bajo licencia Apache 2.0, aunque el propio autor la etiqueta explicitamente como artefacto de investigacion y desaconseja su uso como modelo por defecto en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse-glimmer (multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 30B nominales (recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (contexto de referencia en las pruebas publicadas) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits), ROCmFPX 6 bits, ROCmFPX mixto 6/8 bits, Q4_K, Q6_K, BF16 (en archivos auxiliares) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base como origen) |

## Arquitectura y entrenamiento
El modelo deriva de meta-models/Muse-Glimmer-30B, convertido de safetensors BF16 a GGUF mediante `convert_hf_to_gguf.py`. La arquitectura exacta (tipo de transformer, atencion, composicion del dataset) no se detalla en la informacion disponible; la etiqueta `muse-glimmer` corresponde a una arquitectura propia reconocida por el fork de llama.cpp usado, y el pipeline es image-text-to-text, lo que implica capacidad multimodal de entrada de imagen y texto.

La modificacion principal respecto al modelo base es la abliteration: se eliminan las direcciones latentes asociadas al rechazo de peticiones, de modo que el modelo no se niega a responder sobre ciertos temas. El autor advierte que este proceso no anade capacidad al modelo, solo elimina la censura. La cuantizacion se realiza con un pipeline ROCmFPX que almacena normas y escalas en FP32, manteniendo precision completa en esos tensores mientras comprime las capas feed-forward, atencion, cabezal de salida y embeddings a 4,25-4,5 bits por peso en los archivos FAST y STRIX_LEAN.

El despliegue requiere un fork especifico de llama.cpp (kingjones30/ROCmFPX) que incluye tanto la arquitectura muse-glimmer como los tipos de tensor ROCmFP4; llama.cpp estandar no puede cargar estos archivos. Se complementa con decodificacion especulativa DFlash: el drafter `dflash-kquant.gguf` o `Muse-Glimmer-30B-DFlash2-Q4_K.gguf` (1,56-1,62 GB) acelera la generacion con hasta 15 tokens propuestos.

## Capacidades
- Generacion de texto multimodal (imagen y texto como entrada), segun el pipeline image-text-to-text.
- Razonamiento con modo de esfuerzo configurable (`--reasoning-effort low` en las pruebas publicadas).
- Generacion de codigo: las pruebas muestran velocidades diferenciadas para codigo y prosa.
- Capacidades de extraccion de caracteristicas (tag feature-extraction en Hugging Face).
- Respuestas sin rechazo de contenido gracias a la abliteration (comportamiento no censurado, con los riesgos que implica).
- Decodificacion especulativa compatible con drafters DFlash.
- Soporte de tool calling / agentes: no confirmado en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso
- Inferencia local en equipos AMD Strix Halo: el modelo cabe en 14-15 GB de pesos y se ejecuta con llama-server compilado para gfx1151 sobre Ryzen AI Max+ 395, ofreciendo un modelo de 30B multimodal en un portatil o mini-PC sin GPU dedicada.
- Generacion de codigo asistida en local: con 37-44 tok/s en tareas de codigo y contexto de 32K, es viable usarlo como asistente de programacion en entornos sin conexion o con requisitos de privacidad.
- Investigacion sobre alineacion y censura: el checkpoint abliterated permite estudiar experimentalmente la diferencia entre modelos alineados y no alineados, comparando con el repo original alineado del mismo autor.
- Prototipado multimodal: al aceptar imagen y texto, sirve para experimentar con tareas de descripcion de imagenes o extraccion de informacion visual en fase de investigacion.
- Evaluacion de cuantizaciones ROCmFP4: el repo incluye cuatro variantes (FAST, STRIX_LEAN, Q6 AGENT, Q6 LEAN) con tamanos y bits por peso documentados, util para medir el compromiso calidad-velocidad en GPUs AMD.
- Benchmarking de decodificacion especulativa: con los drafters DFlash incluidos y parametros documentados (`--spec-draft-n-max 15`, `-fa on`), sirve para evaluar el impacto de la especulacion en throughput.
- Uso como modelo auxiliar en pipelines de generacion de datos sinteticos donde no se desea filtrado de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (ROCm 7.2.4, contexto 32.768, batch 1, DFlash con `--spec-draft-n-max 15`, `-fa on`):

| Build | ftype | Tamano | Prosa (tok/s) | Codigo (tok/s) |
|---|---|---|---|---|
| Unc FAST | 103 | 13,80 GiB | 15,68 | 37,44 |
| Unc STRIX_LEAN | 106 | 14,00 GiB | 16,72 | 38,51 |
| Unc Q6 AGENT | 114 | 24,17 GiB | no disponible | no disponible |
| Unc Q6 LEAN | 116 | 21,09 GiB | no disponible | no disponible |
| Alineado FAST (publicado) | 103 | 13,80 GiB | ~15 | ~39 |
| Alineado STRIX_LEAN (publicado) | 106 | 14,00 GiB | 18,72 (mixto) | no disponible |

Medicion con Super Roc 0.26.9 (2026-12-21) sobre Unc FAST con drafter DFlash2-Q4_K, 6 tokens borrador, contexto 32.768, reasoning effort low, mediana de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| Prompt (2.690 tokens) | 614 tok/s |
| Generacion en codigo (contexto 1K) | 44,1 tok/s |
| Generacion en prosa (contexto 1K) | 34,1 tok/s |

El autor indica que el decode depende fuertemente de la carga, por lo que recomienda citar rangos en lugar de valores puntuales.

## Requisitos de hardware
- VRAM (memoria unificada en Strix Halo): 13,80 GiB para FAST, 14,00 GiB para STRIX_LEAN, 21,09 GiB para Q6 LEAN y 24,17 GiB para Q6 AGENT, mas el drafter (1,56-1,62 GB) y el mmproj (1,4 GB) para multimodal.
- Hardware validado: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB de memoria y ROCm 7.2.4.
- GPUs dedicadas: no hay datos de ejecucion en A100, H100 o RTX 4090; el formato ROCmFP4 esta disenado para GPUs AMD y no es compatible con llama.cpp estandar.
- GPU de consumo: viable en iGPU Strix Halo; no cabe en GPUs de consumo con menos de 16 GB de VRAM en las variantes de 4 bits.
- Despliegue: llama-server y llama-quantize del fork kingjones30/ROCmFPX compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; Super Roc 0.26.9 como servidor alternativo; Ollama, vLLM y TGI no soportan estos formatos segun la informacion disponible.
- Latencia y throughput: 15,68-16,72 tok/s en prosa y 37,44-38,51 tok/s en codigo en los builds de 4 bits; hasta 44,1 tok/s en codigo con Super Roc y contexto 1K; prompt a 614 tok/s con 2.690 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B Uncensored ROCmFP4 (este) | 30B | 32.768 (pruebas) | 15,68-16,72 tok/s prosa; 37,44-38,51 tok/s codigo (Strix Halo) | Apache 2.0 | GGUF para ROCmFPX |
| Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF (alineado, mismo autor) | 30B | 32.768 | 20,31 tok/s FAST; 18,72 tok/s STRIX_LEAN (mixto) | Apache 2.0 | GGUF para ROCmFPX |
| meta-models/Muse-Glimmer-30B (base) | 30B | no disponible | no disponible | no disponible | safetensors BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina el rechazo de contenido, por lo que el modelo puede generar material nocivo, ofensivo o ilegal segun la jurisdiccion; el autor lo califica de artefacto de investigacion y desaconseja usarlo como modelo por defecto en produccion.
- La abliteration no anade capacidad y puede degradar la coherencia y la utilidad general respecto al checkpoint alineado.
- Riesgo de alucinacion: no hay evaluaciones publicadas que midan la tasa de alucinacion en este checkpoint concreto.
- Requiere un fork especifico de llama.cpp; llama.cpp estandar no carga los archivos.
- Hardware validado limitado a gfx1151 (Strix Halo) con ROCm 7.2.4; sin datos de soporte en otras GPUs AMD o NVIDIA.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva responsabilidad legal y reputacional sobre el contenido generado.
- El recuento de parametros de 30B no esta verificado segun la propia plataforma.
- El rendimiento en produccion depende de la carga; el propio autor recomienda citar rangos en lugar de valores puntuales.

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo asistente (drafter): https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Repo alineado del mismo autor: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Fork ROCmFPX con soporte muse-glimmer: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Super Roc 0.26.9: https://github.com/kingjones30/superroc/releases/tag/v0.26.9
