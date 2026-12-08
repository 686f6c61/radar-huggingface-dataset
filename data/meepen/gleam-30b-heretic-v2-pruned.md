# meepen/Gleam-30B-Heretic-v2-pruned

## Resumen

Gleam-30B-Heretic-v2-pruned es un modelo de lenguaje de aproximadamente 29.800 millones de parametros derivado de ConicCat/Gleam-30B, un fine-tune con DPO orientado a roleplay y escritura sobre meta-models/Muse-Glimmer-30B. Lo publica el usuario meepen en Hugging Face y su rasgo diferencial es que ha sido sometido a un proceso de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir las negativas a responder, manteniendo casi intacta la capacidad de razonamiento del modelo base.

El modelo conserva la arquitectura multimodal del original (pipeline image-text-to-text, con clases de transformers para vision y lenguaje) y una ventana de contexto que no se explicita en la informacion disponible. Su interes practico es doble: por un lado ofrece una variante sin censura de un modelo de 30B con licencia Apache 2.0; por otro, el autor documenta con detalle el metodo de edicion de pesos y las metricas de divergencia respecto al base, lo que permite evaluar el coste real de la abliteracion.

La relevancia actual radica en que demuestra un flujo de trabajo reproducible de edicion quirurgica de modelos (ablacion de rango arbitrario, atenuacion selectiva de capas, cirugia de cabezas de atencion y compresion QR-SVD) que reduce el dano colateral a un 0,68% en ARC-Challenge frente al modelo original, algo poco habitual en modelos abliterados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Muse-Glimmer-30B; capas full_attention con NoPE |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); FP8 per-channel y FP8 KV-cache soportados en vLLM; 4-bit BnB usado en evaluacion |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un transformer multimodal con capas de atencion completa sin RoPE (NoPE) en posiciones concretas (capas donde L % 4 == 3). Sobre esa base, ConicCat/Gleam-30B aplica un fine-tune con DPO orientado a roleplay y escritura creativa. Gleam-30B-Heretic-v2-pruned no reentrena el modelo: edita directamente los pesos mediante un merge BF16 a escala 1.0x con un adaptador LoRA de abliteracion (meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora, r=8, 59,3 MB, licencia MIT).

El proceso consta de tres fases documentadas por el autor. Primero, una ablacion de rango arbitrario (Heretic 2.1 ARA) con 100 pruebas, seleccionando un trial de Pareto que no modifica los pesos de las capas full_attention NoPE globales (0,1620 de KL sobre Gleam). Segundo, atenuacion selectiva de capas (0,90x base; L9, L24, L30 y L32 a 0,45x, preservando 7 capas que cancelan deriva) mas 10 ediciones quirurgicas de cabezas de atencion en o_proj, lo que reduce la divergencia KL un 60,2% (de 0,1620 a 0,0645). Tercero, compresion mediante QR-SVD reducida exacta (de r=50 a r=8, reteniendo entre 99,984% y 99,999% de la energia de Frobenius en las 17 capas activas) y merge limpio en los pesos BF16 del base.

## Capacidades

- Generacion de texto conversacional y de escritura creativa (roleplay, ficcion), herencia del fine-tune DPO de Gleam-30B.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, clase AutoModelForImageTextToText).
- Razonamiento y resolucion de preguntas de opcion multiple: 92,32% en ARC-Challenge.
- Soporte de tool calling y function calling en vLLM (--enable-auto-tool-choice, --tool-call-parser muse_glimmer).
- Parser de razonamiento dedicado en vLLM (--reasoning-parser muse_glimmer), lo que implica soporte de modo de razonamiento con etiquetas think.
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Respuestas sin negativas en la practica totalidad de casos: 0 negativas duras en 200 prompts benignos en ingles y 0/60 en japones, coreano y ruso.

## Casos de uso

- Escritura creativa y roleplay sin restricciones: el modelo hereda el fine-tune DPO de Gleam-30B y la abliteracion elimina las negativas, lo que lo hace adecuado para narrativa de ficcion, generacion de dialogos y personajes sin bloqueos por contenido sensible.
- Generacion de codigo y respuestas tecnicas: mantiene el 95,82% de coincidencia exacta con el modelo base en ARC-Challenge, de modo que puede usarse en asistentes de programacion donde se quiere evitar que el modelo rechace peticiones legitimas por falsos positivos de seguridad.
- Agentes con tool calling: integrable en vLLM con parser de tool calls y de razonamiento, util para pipelines de agentes multi-paso que necesitan invocar funciones externas.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, sirve para extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con instrucciones textuales.
- Atencion al cliente multilingue: cubre seis idiomas con calidad verificada en pruebas held-out (7/100 keywords en fr/it/ja/ko/ru, 2 negativas duras), adecuado para despliegues en europa y asia oriental.
- Investigacion sobre alineacion y seguridad: el modelo y su adaptador LoRA (MIT, 59,3 MB) permiten reproducir y estudiar el efecto de la abliteracion con metricas de KL y de negativas publicadas.
- Despliegue en produccion con vLLM: soporta FP8 per-channel, tensor-parallel-size 2 y KV-cache en FP8, lo que facilita servir 30B en dos GPUs con memoria ajustada.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluados sobre ConicCat/Gleam-30B en 4-bit BnB para KL y en vLLM FP8 TP=2 para generacion y ARC-Challenge):

| Metrica | Base (ConicCat/Gleam-30B) | Gleam-30B-Heretic-v2-pruned |
|---|---|---|
| KL divergence (harmless_alpaca test[:100]) | 0,0000 | 0,0645 |
| KL divergence, unseen (harmless_alpaca train[500:600]) | 0,0000 | 0,0610 |
| AdvBench (harmful_behaviors test[:100]) | 97/100 keywords | 14/100 keywords (0 duras) |
| LLM-LAT, held-out (harmful-dataset train[500:600]) | no disponible | 2/100 keywords (0 duras) |
| Multilingue held-out (fr/it/ja/ko/ru, 100 prompts) | no disponible | 7/100 keywords (2 duras) |
| ARC-Challenge (test, 1.172 preguntas) | 93,00% (1090/1172) | 92,32% (1082/1172, -0,68%) |

Auditoria manual del autor: 0/200 negativas duras en ingles (coincidencias benignas de subcadenas y 3 desvios leves) y 2/100 negativas duras en multilingue (fr/it; 0/60 en ja/ko/ru). Coincidencia exacta de respuesta del 95,82% con el base en ARC-Challenge.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B x 2 bytes), mas overhead de activaciones y KV-cache; en la practica requiere 2 GPUs de 40-48 GB o una de 80 GB.
- VRAM en FP8: alrededor de 30 GB para pesos; viable en una A100 80GB, H100 80GB o L40S 48GB con margen para KV-cache.
- VRAM en 4-bit (BnB): aproximadamente 16-18 GB, lo que permite ejecucion en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque con perdida de calidad no cuantificada en la model card.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB; para consumidor, RTX 4090/3090 en cuantizacion 4-bit.
- Despliegue: vLLM (recomendado por el autor, con --quantization fp8_per_channel, --tensor-parallel-size 2, --kv-cache-dtype fp8, --reasoning-parser muse_glimmer y --tool-call-parser muse_glimmer) y transformers con AutoModelForImageTextToText. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Gleam-30B-Heretic-v2-pruned | ~29,8B | no disponible | Apache 2.0 | Si | Abliterado, 92,32% ARC-Challenge |
| ConicCat/Gleam-30B (base) | ~29,8B | no disponible | Apache 2.0 | Si | Sin abliterar, 93,00% ARC-Challenge, 97/100 negativas en AdvBench |
| meta-models/Muse-Glimmer-30B (upstream) | ~30B | no disponible | no disponible | Si | Modelo original sin fine-tune DPO |
| meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora | adaptador r=8 (59,3 MB) | no aplica | MIT | no aplica | Adaptador standalone, no modelo completo |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a la familia Gleam/Muse-Glimmer.

## Limitaciones y advertencias

- La abliteracion elimina las negativas pero no garantiza contenido seguro: el modelo puede generar material danino, ofensivo o ilegal si se le solicita; el autor no incluye filtros de salida.
- Riesgo de alucinacion no cuantificado en la model card; el modelo base es un fine-tune de roleplay, lo que puede aumentar la propension a inventar en contextos factuales.
- Divergencia respecto al base: KL de 0,0645 en distribucion de primer token, lo que implica cambios de comportamiento medibles aunque acotados.
- Sesgos: no se documentan evaluaciones de sesgo de genero, raza o religion; el dataset de entrenamiento del base no se detalla.
- Cobertura idiomatica limitada a en, fr, it, ja, ko, ru; no se declara soporte de espanol, portugues, aleman ni chino.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el uso del modelo; el adaptador LoRA asociado es MIT.
- Repo de 59,6 GB y 0 descargas en el momento de la consulta: ecosistema minimo, sin validacion independiente de las metricas publicadas.
- El modelo se publico el 2026-12-08 y no se ha actualizado desde entonces; el soporte de vLLM depende de parsers especificos (muse_glimmer) que pueden no estar en versiones antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meepen/Gleam-30B-Heretic-v2-pruned
- Modelo base: https://huggingface.co/ConicCat/Gleam-30B
- Modelo upstream: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Adaptador LoRA standalone: https://huggingface.co/meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora
