# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo Qwen3.8-Flash-Next (en su variante sin censura de orcarouter), publicada por el usuario kingjones777 y optimizada específicamente para hardware AMD Ryzen AI Max+ 395 con GPU integrada gfx1151 (arquitectura Strix Halo). Se trata de un modelo de generación de texto de gran tamaño (unos 177.000 millones de parámetros según los metadatos del Hub) que combina la arquitectura `qwen4exp` con tipos de tensor ROCmFP4 propios, lo que exige un fork específico de llama.cpp (ROCmFPX) para cargarse.

El modelo es relevante para desarrolladores que trabajan en inferencia local sobre aceleradores AMD, un nicho tradicionalmente desatendido frente a CUDA. El repositorio incluye parches, instrucciones de compilación y mediciones reales en Ryzen AI Max+ 395 con 128 GB de memoria unificada: 1446 tok/s de procesamiento de prompt y unos 33,7 tok/s de generación, además de soporte de visión mediante un proyector multimodal separado y decodificación especulativa mediante cabezas MTP (hasta +27,7 % de velocidad medida).

La variante "Uncensored" elimina las restricciones de contenido del modelo base, lo que la orienta a investigación y entornos controlados. La licencia es `qwen-community-1.0`, con términos comunitarios que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con arquitectura `qwen4exp` (requiere soporte específico en llama.cpp) |
| Parametros totales | 176.943.899.520 (≈177 B, según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado y verificado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0-ROCmFP4-FAST, en 3 shards) y proyector multimodal BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (shards: `...-00001-of-00003.gguf` a `-00003-of-00003.gguf`) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento desde cero. El modelo base es Qwen/Qwen3.8-Flash-Next, sobre el que se ha aplicado una variante "Uncensored" (orcarouter/Qwen3.8-Flash-Next-Uncensored) y posteriormente una cuantización a ROCmFP4 con imatrix (variante FAST). La arquitectura interna se identifica en el repositorio como `qwen4exp`, un tipo de grafo que el llama.cpp estándar no reconoce; requiere el fork ROCmFPX de kingjones30, que añade tanto los tipos de tensor ROCmFP4 como la arquitectura `qwen4exp`.

El repositorio incluye dos parches relevantes: `qwen4exp-qsa-checkpoint-fix.patch` (obligatorio antes de compilar) y `qwen4exp-mtp-graph.patch`, que corrige un combinador defectuoso en el grafo MTP (que hacía mean-pooling de los flujos de hiperconexión, dejando la aceptación en ~0,36). Con el parche aplicado y una cabeza MTP Q8_0 del repositorio hermano `kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF`, la aceptación sube a 0,94 y se obtiene un +27,7 % de velocidad a contexto corto. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Generación de código: medido a 32,9 tok/s en dos prompts de código.
- Soporte de tool calling / function calling: 7/8 en modo required y 7/8 en modo auto según las mediciones del autor.
- Capacidades de visión: el repositorio incluye un proyector multimodal (`mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf`) y la prueba de visión figura como "pass".
- Decodificación especulativa mediante cabezas MTP externas (`--spec-type draft-mtp`).
- Modo sin censura (variante Uncensored), orientado a investigación.
- Caché de prompt eficiente: 6961 de 6986 tokens cacheados en el segundo turno.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395 (Strix Halo): el modelo está cuantizado específicamente para gfx1151 con ROCmFP4, lo que permite ejecutar un modelo de ~177 B en 128 GB de memoria unificada con 33,7 tok/s de generación, algo inviable en GPUs de consumo convencionales.
- Asistentes conversacionales de contexto largo: los 131.072 tokens de ventana permiten mantener conversaciones extensas o procesar documentos completos sin truncamiento, con caché de prompt que reutiliza casi todos los tokens en turnos sucesivos.
- Generación de código asistida en local: con 32,9 tok/s en prompts de código y soporte de tool calling (7/8 en modo auto), puede integrarse en flujos de edición de código o agentes de desarrollo que no salgan de la máquina.
- Investigación sobre modelos sin censura: la variante Uncensored permite estudiar comportamientos del modelo sin las restricciones del ajuste original, en entornos controlados y con revisión ética.
- Procesamiento multimodal local: el proyector BF16 incluido habilita tareas de visión (descripción de imágenes, preguntas sobre capturas) en el mismo equipo AMD.
- Aceleración de inferencia con MTP: combinado con las cabezas MTP Q8_0 del repositorio hermano, se obtiene hasta +27,7 % de velocidad a contexto corto (aceptación 0,94), útil en aplicaciones interactivas sensibles a la latencia.
- Servidores de inferencia compatibles con endpoints: el tag `endpoints_compatible` y el uso de `llama-server` con `--jinja` permiten exponer el modelo como API OpenAI-compatible en red local.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, una petición a la vez (2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 18 s |
| Prompt tok/s (p1k) | 1446,2 |
| Prompt tok/s (p8k) | 1567,1 |
| Generación tok/s (p1k) | 33,76 |
| Generación tok/s (p8k) | 33,35 |
| Generación de código tok/s | 32,9 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6961 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | off |

Comparativa de decodificación especulativa MTP (mediana de 3 por celda, greedy, 256 tokens generados, `-c 2048`, cabeza Q8_0, gfx1151 / ROCm 7.2.4, 2026-09-17):

| Carga de trabajo | Sin drafter | `--spec-draft-n-max 4` | `--spec-draft-n-max 1` |
|---|---|---|---|
| Razonamiento | 23,91 tok/s | 30,94 (+29 %, acc 0,680) | 31,94 (+34 %, acc 0,945) |
| Salida JSON | 23,99 tok/s | 28,31 (+18 %, acc 0,597) | 27,24 (+14 %, acc 0,758) |
| Código | 24,09 tok/s | 21,56 (−10 %) | No disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 95,3 GB; el modelo necesita aproximadamente esa cifra de memoria unificada o VRAM para cargar los tres shards ROCmFP4 más el proyector BF16.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada. Verificado en esa plataforma con ROCm 7.2.4.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere el entorno de memoria unificada de Strix Halo o GPUs de centro de datos con ≥96 GB (por ejemplo, MI300X), aunque estas últimas no están verificadas en la ficha.
- Despliegue: llama.cpp con el fork `kingjones30/ROCmFPX` (rama `main`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; también mediante Super Roc 0.20.2 (motor local para Strix Halo) y Lemonade (`lemonade pull Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST`).
- Latencia y throughput: 18 s de carga; 1446–1567 tok/s de prompt; 33,3–33,8 tok/s de generación; 31,9 tok/s con MTP a contexto corto en razonamiento.
- Requisito de concurrencia: `-np 1` obligatorio cuando se usa `draft-mtp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST (este) | ≈177 B | 131.072 | qwen-community-1.0 | GGUF ROCmFP4, solo gfx1151 | Requiere fork ROCmFPX; 33,7 tok/s en Strix Halo |
| Qwen/Qwen3.8-Flash-Next (base) | ≈177 B | No disponible | qwen-community-1.0 | Pesos originales | Sin cuantización ROCmFP4; sin variante uncensored |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ≈177 B | No disponible | No disponible | Pesos sin cuantizar | Modelo intermedio antes de la cuantización |
| kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF | Cabezas MTP | No aplica | No disponible | GGUF Q8_0/Q6_K/Q4 | Complemento para decodificación especulativa, no alternativa |

No se dispone de datos de otros modelos comparables de la misma categoría (cuantizaciones ROCmFP4 para Strix Halo) en la información proporcionada.

## Limitaciones y advertencias

- El archivo no carga en llama.cpp estándar: requiere el fork ROCmFPX con soporte de `qwen4exp` y ROCmFP4, y aplicar los parches antes de compilar. Sin ellos, la carga falla.
- Plataforma muy restringida: solo verificado en gfx1151 (Ryzen AI Max+ 395). No hay pruebas en otras GPU AMD ni en NVIDIA.
- La variante Uncensored elimina filtros de contenido; no es adecuada para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks de fidelidad ni de tasas de error.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Licencia `qwen-community-1.0`: conviene revisar los términos comunitarios antes de uso comercial; el Hub la etiqueta como `other`.
- El rendimiento con MTP depende de cabezas externas (repositorio separado) y de parámetros concretos (`--spec-draft-n-max 1`); en código, `--spec-draft-n-max 4` degrada un 10 %.
- El parche MTP se actualizó el 2026-09-17; descargas anteriores pueden fallar al compilar (`'graph_mtp' was not declared in this scope`).
- El tamaño del repo (95,3 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- La fecha de creación (2026-08-27) y actualización (2026-12-14) indican un proyecto reciente con posible inestabilidad en el ecosistema de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cabezas MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
