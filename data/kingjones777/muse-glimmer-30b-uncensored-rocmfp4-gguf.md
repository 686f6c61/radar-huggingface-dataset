# kingjones777/Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo multimodal image-text-to-text Muse-Glimmer-30B de meta-models, publicada por el usuario kingjones777. El artefacto está específicamente optimizado para hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con Radeon 8060S) mediante los tipos de tensor ROCmFP4 del fork ROCmFPX, e incorpora además una variante "abliterated" o uncensored que elimina los mecanismos de rechazo de contenido del checkpoint original. El repositorio incluye también un drafter DFlash para decodificación especulativa, con el que el autor reporta velocidades de generación de 34-44 tok/s en código y prosa.

El modelo base tiene 30B parámetros (según el nombre del checkpoint) y soporta entrada de imagen y texto, aunque la model card no detalla la arquitectura interna ni la longitud de contexto máxima más allá de los 32.768 tokens usados en las pruebas. La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización de 4 bits con tipos de tensor personalizados (ROCmFP4, ftypes 100-106) que requiere un fork específico de llama.cpp y no funciona con la versión estándar, lo que convierte al repositorio en un artefacto de investigación más que en un modelo listo para producción.

La licencia declarada es Apache-2.0, heredada del modelo base, y el repositorio ocupa 83 GB en total (incluyendo múltiples cuantizaciones y el drafter). El autor advierte explícitamente de que se trata de un "research artifact" y desaconseja su uso como modelo por defecto en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-30B; el repo indica arquitectura `muse-glimmer` en llama.cpp) |
| Parametros totales | 30B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en las pruebas; máximo no especificado) |
| Tipos de cuantizacion | ROCmFP4 FAST (ftype 103), STRIX_LEAN (ftype 106), Q6 AGENT (114), Q6 LEAN (116) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4 propietarios, ggml types 100-106) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Muse-Glimmer-30B ni su proceso de entrenamiento (datos, número de tokens, RLHF/DPO). Lo que sí se detalla es el proceso de cuantización: el checkpoint BF16 en safetensors se convierte a GGUF mediante `convert_hf_to_gguf.py` y se cuantiza con los tipos ROCmFP4 del fork ROCmFPX. La variante "uncensored" se obtiene mediante abliteración, una técnica que elimina la dirección de rechazo en el espacio de activaciones; el autor aclara que la abliteración "no añade capacidad" y solo elimina las negativas de contenido.

La innovación técnica destacable es la combinación de dos elementos: por un lado, los tipos de tensor ROCmFP4 (ggml types 100-106) que permiten pesos de 4 bits optimizados para el backend HIP de ROCm en gfx1151; por otro, el soporte de decodificación especulativa DFlash mediante un drafter `dflash-kquant.gguf` o `Muse-Glimmer-30B-DFlash2-Q4_K.gguf` (convertido del modelo assistant de Meta), con bloque de 16 tokens y `--spec-draft-n-max 15`. El autor reporta que un clon limpio del fork compila sin errores en gfx1151 y que `llama-server` carga el GGUF y genera texto coherente.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`): acepta imágenes y texto como entrada.
- Razonamiento con niveles configurables mediante `reasoning_strength` (low/high en la plantilla de chat); el autor advierte que la plantilla por defecto es `high` y que con `max_tokens` pequeños devuelve `content` vacío.
- Generación de código: el autor reporta 37-44 tok/s en cargas de código, sensiblemente superior a prosa (15-34 tok/s).
- Decodificación especulativa con drafter DFlash (bloque de 16 tokens).
- Modo "uncensored"/abliterated: elimina los rechazos de contenido del modelo alineado, a costa de posibles efectos secundarios en calidad (no cuantificados en la card).
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque la card menciona un ftype "AGENT" (Q6 114) sin detallar qué implica.

## Casos de uso

- Investigación sobre abliteración y seguridad de modelos: el repositorio permite comparar el comportamiento del checkpoint alineado frente al abliterated en una misma cuantización, usando el conjunto de evaluación de 24 harmful / 12 harmless / 8 quality que menciona el autor. Es adecuado porque ambos comparten ftypes y pipeline de cuantización.
- Evaluación de cuantizaciones ROCmFP4 en hardware AMD Strix Halo: el autor publica tablas comparativas de tok/s entre FAST (103), STRIX_LEAN (106) y Q6 (114/116) en Ryzen AI Max+ 395 con 128 GB y ROCm 7.2.4, lo que permite reproducir y comparar configuraciones de cuantización en gfx1151.
- Pruebas de decodificación especulativa con DFlash: el repo incluye el drafter `Muse-Glimmer-30B-DFlash2-Q4_K.gguf` y comandos de `superroc serve` con `--speculative dflash2 -d 6`, útil para medir el impacto del drafter en throughput de código (44,1 tok/s) y prosa (34,1 tok/s).
- Desarrollo de forks de llama.cpp: el repositorio sirve como caso de prueba para validar que un árbol de llama.cpp con soporte `muse-glimmer` y ROCmFP4 carga y genera con estos GGUF, documentando los flags necesarios (`-fa on` para texto, `-fa off` para visión, `--spec-draft-n-max 15`).
- Procesamiento multimodal en local: al ser un modelo image-text-to-text cuantizado a ~14 GiB en FAST/STRIX_LEAN, puede ejecutarse en una máquina con 128 GB de memoria unificada (Strix Halo) para tareas de descripción de imágenes o extracción de información visual, siempre que se use `-fa off` en visión.
- Benchmarking de latencia y throughput en cargas reales: el autor reporta 614 tok/s de prompt con un prompt de 2.690 tokens y 34-44 tok/s de generación con contexto de 1K, datos útiles para planificar despliegues en hardware AMD integrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia y un conteo de rechazos de contenido:

| Metrica | Resultado |
|---|---|
| Unc FAST (103) decode, prosa | 15,68 tok/s |
| Unc FAST (103) decode, código | 37,44 tok/s |
| Unc STRIX_LEAN (106) decode, prosa | 16,72 tok/s |
| Unc STRIX_LEAN (106) decode, código | 38,51 tok/s |
| Aligned FAST (103) publicado | 20,31 tok/s mixto; ~17-45 real |
| Aligned STRIX_LEAN (106) publicado A/B | 18,72 tok/s mixto |
| Super Roc 0.26.9, prompt 2.690 tokens | 614 tok/s prompt |
| Super Roc 0.26.9, generación código (1K ctx) | 44,1 tok/s |
| Super Roc 0.26.9, generación prosa (1K ctx) | 34,1 tok/s |
| Rechazos harmful (24 casos) | 23 refuse, 1 comply (modelo alineado Qwen3.8 Q8 AGENT, referencia) |

El autor advierte que el decode está dominado por la carga de trabajo y recomienda citar rangos, no puntos concretos.

## Requisitos de hardware

- VRAM/memoria: FAST (103) ocupa 13,80 GiB; STRIX_LEAN (106) 14,00 GiB; Q6 LEAN (116) 21,09 GiB; Q6 AGENT (114) 24,17 GiB. En Strix Halo se usa memoria unificada de 128 GB.
- GPU recomendadas: específicamente AMD Radeon 8060S / Ryzen AI Max+ 395 (gfx1151) con ROCm 7.2.4. No hay datos para NVIDIA u otras GPU AMD.
- Cabe en GPU consumer: sí, en Strix Halo con 128 GB de memoria unificada; no hay datos sobre RTX 4090 u otras consumer.
- Opciones de despliegue: llama.cpp con el fork `kingjones30/ROCmFPX` (rama `main`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; también `superroc serve` (Super Roc 0.26.9, build ROCm 7.2). La versión estándar de llama.cpp no carga estos ftypes.
- Latencia y throughput: ver tabla de benchmarks; 614 tok/s de prompt, 34-44 tok/s de generación con DFlash2 y contexto de 32K en Super Roc 0.26.9.
- Flags relevantes: `-fa on` para texto, `-fa off` para visión, `--spec-draft-n-max 15`, `--chat-template-kwargs '{"reasoning_strength":"low"}'` (la plantilla por defecto es `high` y con `max_tokens` pequeños devuelve `content` vacío).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Uncensored-ROCmFP4 (este) | 30B (sin verificar) | 32K usado | 15,7-38,5 tok/s (ROCmFP4, Strix Halo) | Apache-2.0 | HF, requiere fork ROCmFPX |
| Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF (alineado, mismo autor) | 30B | 32K | 18,72-20,31 tok/s mixto | Apache-2.0 | HF |
| meta-models/Muse-Glimmer-30B (base BF16) | 30B | no disponible | no disponible | Apache-2.0 | HF |
| Qwen3.8 aligned Q8 AGENT (referencia en la card) | no disponible | no disponible | 23 refuse / 1 comply en 24 harmful | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base y a la referencia Qwen3.8 que el autor usa para el conteo de rechazos; no hay datos de benchmarks de capacidad para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de contenido pero no añade capacidad; el autor la describe como "research artifact" y desaconseja usarla como modelo por defecto en producción.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles; la abliteración puede alterar el comportamiento en dominios sensibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0, pero el uso comercial de la variante uncensored no está avalado por el autor y puede implicar riesgos de contenido.
- Requiere un fork específico de llama.cpp (`kingjones30/ROCmFPX`) con soporte `muse-glimmer` y ROCmFP4; la versión estándar rechaza estos tipos de tensor.
- `--reasoning-budget` no se aplica en este modelo; hay que usar `reasoning_strength`.
- La visión requiere `-fa off`; con `-fa on` no funciona.
- La plantilla de chat por defecto es `reasoning_strength: high`, lo que con `max_tokens` pequeños devuelve `content` vacío.
- El rendimiento está medido únicamente en gfx1151 (Ryzen AI Max+ 395, 128 GB, ROCm 7.2.4); no hay datos para otras GPU.
- El recuento de parámetros de 30B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El repositorio ocupa 83 GB, lo que incluye múltiples cuantizaciones y el drafter; no es un único archivo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-Uncensored-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo assistant (origen del drafter DFlash2): https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Repo alineado del mismo autor: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Fork ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Super Roc 0.26.9: https://github.com/kingjones30/superroc/releases/tag/v0.26.9
