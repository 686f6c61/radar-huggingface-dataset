# Drop-by-Drop/Mistral-7B-v0.3-DbyD-35W-3to5

## Resumen

Mistral-7B-v0.3-DbyD-35W-3to5 es una cuantizacion "any-precision" del modelo base mistralai/Mistral-7B-v0.3, desarrollada por Drop-by-Drop (autoria del paper: Liza Babaoglu, Shuangyi Chen y Ashish Khisti). Su particularidad es que un unico checkpoint puede ejecutarse a 3, 4 o 5 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar pesos.

El metodo, denominado Drop-by-Drop (DbyD), emplea cuantizacion aditiva con 5 codebooks y codigos de 8 bits sobre grupos de 8 pesos, combinada con una rotacion Block-Hadamard (bloque 256, signos aleatorios). El modelo esta pensado para escenarios en los que se necesita ajustar el compromiso entre memoria y calidad de forma dinamica, por ejemplo en despliegues con VRAM limitada o en serving con presupuestos variables de latencia.

El checkpoint ocupa 4,9 GB en el Hub y contiene 4.635.693.056 parametros en sus metadatos. Se publica bajo licencia Apache 2.0, la misma del modelo base, y acompana al paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3), cuantizada con codebooks aditivos DbyD |
| Parametros totales | 4.635.693.056 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion indicado en la model card) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso en un mismo checkpoint (any-precision); 5 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; requiere codigo de carga propio `load_dbyd`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3, un transformer decoder-only de 7.000 millones de parametros con atencion por ventanas deslizantes y contexto de 4096 tokens. Sobre ese modelo base, Drop-by-Drop aplica una cuantizacion post-entrenamiento de tipo aditivo: cada grupo de 8 pesos se representa como suma de contribuciones procedentes de hasta 5 codebooks, con codigos de 8 bits. La rotacion Block-Hadamard (bloque de 256 con signos aleatorios) se aplica antes de la cuantizacion para reducir valores atipicos y mejorar la distribucion de los pesos.

La calibracion se realiza exclusivamente capa a capa (layer-wise) sobre el conjunto de entrenamiento de WikiText-2, con 1024 secuencias de 4096 tokens. No hay fine-tuning end-to-end ni ajuste posterior con RLHF o DPO; el proceso es puramente de cuantizacion del modelo base. La innovacion principal es la propiedad de prefijo entre bitwidths: al cargar el checkpoint con `max_bits=5` se pueden activar 3 o 4 bits mediante `model.set_bits(n)` sin recargar pesos, lo que permite adaptar la precision en caliente.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados de Mistral-7B-v0.3 (la model card no detalla la lista de idiomas).
- Razonamiento y comprension de lenguaje general, con calidad degradada de forma controlada segun el bitwidth elegido (3, 4 o 5 bits).
- Generacion de codigo y matematicas basicas, heredadas del modelo base.
- Cambio dinamico de precision en tiempo de ejecucion (3, 4 o 5 bits) sin recuantizar ni recargar el checkpoint.
- Compatibilidad con el pipeline `text-generation` de transformers y con `text-generation-inference` (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Serving con presupuesto variable de VRAM: el mismo checkpoint puede arrancar a 5 bits en una GPU con holgura y bajar a 3 bits bajo presion de memoria o para atender mas peticiones concurrentes, sin descargar ni recuantizar pesos.
- Despliegue en GPU de consumo: a 3 bits el modelo cabe en GPUs de 8-12 GB, lo que permite ejecutar un 7B en equipos de gama media para prototipado y demos locales.
- Evaluacion comparativa de metodos de cuantizacion: al ofrecer 3, 4 y 5 bits en un unico artefacto, facilita medir la curva calidad-memoria (perplejidad frente a bits por peso) con un solo modelo descargado.
- Investigacion en cuantizacion any-precision: util como referencia reproducible del metodo DbyD descrito en el paper, con calibracion y configuracion documentadas.
- Generacion de texto en entornos con memoria restringida: tareas de resumen, redaccion o clasificacion donde 3 bits (perplejidad WikiText-2 de 5,61) es un compromiso aceptable frente a FP16 (4,95).
- Integracion en pipelines de transformers/TGI: el checkpoint es compatible con `text-generation-inference` y con el pipeline estandar, lo que permite sustituir el modelo base por esta version cuantizada manteniendo la interfaz de inferencia.
- Ajuste fino de latencia en produccion: seleccionar 4 bits como punto de equilibrio (perplejidad 5,13 en WikiText-2) para reducir huella de memoria sin la perdida adicional de 3 bits.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, valores mas bajos son mejores; una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4,95 | 7,48 |
| 5 bits | 5,01 | 4,98 | 7,54 |
| 4 bits | 4,01 | 5,13 | 7,71 |
| 3 bits | 3,01 | 5,61 | 8,32 |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K para este checkpoint. El autor remite al paper para varianza entre ejecuciones, metricas adicionales y comparaciones con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB solo para pesos en el repo; a 5 bits el peso efectivo ronda los 2,9 GB, a 4 bits unos 2,3 GB y a 3 bits unos 1,7 GB, a los que hay que sumar cache KV y overhead del runtime (no cuantificado en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para serving de alta concurrencia; RTX 4090 o A6000 para inferencia de baja latencia en un solo usuario.
- GPU de consumo: si, el modelo a 3 o 4 bits cabe en GPUs de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) una vez anadido el overhead de cache KV y runtime.
- Opciones de despliegue: transformers con el codigo `load_dbyd` del repositorio GitHub del autor; el tag `endpoints_compatible` y `text-generation-inference` sugieren compatibilidad con TGI, aunque la carga requiere el wrapper DbyD. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-DbyD-35W-3to5 | 4,64 B | 4096 | 3/4/5 bits en un checkpoint | Apache 2.0 | Perplejidad WikiText-2: 5,61 / 5,13 / 4,98 |
| mistralai/Mistral-7B-v0.3 (base) | 7,25 B | 32768 (segun model card oficial) | FP16/BF16 | Apache 2.0 | Referencia sin cuantizar; perplejidad WikiText-2 4,95 en la evaluacion del autor |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32768 | FP16/BF16 | Apache 2.0 | Version instruida del base, orientada a chat y tool calling |
| Otras cuantizaciones de Mistral-7B (GPTQ/AWQ 4 bits) | 7,25 B | 32768 | 4 bits fijos | Apache 2.0 | No disponibles en la informacion proporcionada; no comparables numericamente aqui |

La ventaja diferencial de DbyD frente a cuantizaciones de precision fija es la capacidad de cambiar de bitwidth sin recargar; la contrapartida es que la evaluacion publicada se limita a perplejidad y a contexto 4096.

## Limitaciones y advertencias

- La evaluacion publicada se reduce a perplejidad en WikiText-2 y C4 con una sola ejecucion; no hay datos de tareas downstream (razonamiento, codigo, matematicas) ni de varianza entre ejecuciones en la informacion disponible.
- La cuantizacion a 3 bits incrementa la perplejidad de forma notable (5,61 frente a 4,95 en FP16), lo que puede degradar tareas sensibles a la precision.
- La carga no es estandar: requiere el codigo `load_dbyd` del repositorio GitHub del autor; no se documenta soporte en llama.cpp, Ollama ni vLLM.
- El contexto evaluado es 4096 tokens; no se confirma en la informacion disponible si se mantiene el contexto extendido de Mistral-7B-v0.3.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; hereda los del modelo base, no evaluados aqui.
- La lista de idiomas soportados no esta disponible en la model card.
- Licencia Apache 2.0: permite uso comercial, pero los pesos han sido modificados por cuantizacion y el autor no ofrece garantias sobre el rendimiento en produccion.
- El checkpoint tiene 101 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Mistral-7B-v0.3-DbyD-35W-3to5
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
