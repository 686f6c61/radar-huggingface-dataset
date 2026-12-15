# hermitdave/Qwen4-35B-A3B-RCO-3.5bpw

## Resumen

Qwen4-35B-A3B-RCO-3.5bpw es una cuantizacion mixta de precision del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave en Hugging Face. Se trata de una variante de 3,5 bits por peso (bpw) nominales obtenida mediante el metodo RCO (mixed-precision affine con group_size 64, refit LSQ ponderado por imatrix), pensada para ejecutarse en Apple Silicon a traves de oMLX (runtime VLM con MTP Lightning) o de mlx-lm en su ruta de texto.

El modelo base es un VLM MoE de 35.000 millones de parametros totales con unos 3.000 millones activos (256 expertos enrutados, top-8) y una cabeza MTP de una capa, disenado para generacion de texto e imagen-texto-a-texto. Esta cuantizacion reduce el checkpoint a 31,3 GB y habilita su despliegue en equipos con 16-48 GB de memoria unificada segun el nivel de offload a SSD, algo relevante para desarrolladores que quieren probar un MoE multimodal grande en hardware de consumo Apple.

La relevancia actual radica en que demuestra una via practica de inferencia local de modelos MoE multimodales de 35B en Mac, con offload selectivo de tablas PLE (n-gram) y de expertos enrutados, manteniendo una fidelidad medida aceptable (WikiText-2 PPL 7,7326; KL 0,2709 frente al profesor BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp VLM (qwen4_moe conditional generation), transformer MoE con hyper-connections y cabeza MTP de 1 capa |
| Parametros totales | 35B (segun model card del autor; recuento sin verificar por Hugging Face) |
| Parametros activos | ~3B (256 expertos enrutados, top-8) |
| Longitud de contexto | no disponible (las estimaciones de RAM asumen <=32k tokens) |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit; 3,5 bpw nominal (expertos uniformes a 3 bits; shared expert, hyper-connections y lm_head a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed affine en layout runtime de oMLX; safetensors; 31,3 GB de checkpoint |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas mas una capa MTP, con hidden size de 2048 y 256 expertos enrutados (top-8 por token). Incluye hyper-connections, un shared expert de lenguaje, tablas PLE (n-gram embeddings) de 12,8 GB y un vision tower para entrada imagen-texto. La cabeza MTP (multi-token prediction) permite decodificacion especulativa con profundidad fija 1, segun la model card.

Esta publicacion no entrena un modelo nuevo: cuantiza el checkpoint oficial con el metodo RCO, que aplica un patron de asignacion de bits diferenciado (expertos uniformes a 3 bits, modulos no-expertos con sensibilidad reforzada, refit LSQ ponderado por imatrix) y almacena escalas en BF16 para habilitar rutas fusionadas (hc_fused). El checkpoint se convierte al layout runtime de oMLX (renombrado de capas, shards PLE en forma runtime, hyper-connections divididas en down + block_inject_weight, proyecciones de atencion requantizadas a 8 bits/g64). La model card no detalla datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas del modelo original).
- Procesamiento multimodal imagen-texto-a-texto: el pipeline declarado es image-text-to-text y se incluye Qwen4VLProcessor (processing_qwen4.py) para peticiones con partes image_url en /v1/chat/completions.
- Decodificacion especulativa mediante cabeza MTP (profundidad fija 1 medida), que acelera la generacion en oMLX.
- Ejecucion en Apple Silicon con memoria unificada, incluyendo offload selectivo de tablas PLE y de expertos a SSD.
- Soporte en oMLX 0.8.5+ como VLM y en mlx-lm (linea del PR #2140) como modelo de texto.
- Capacidades de tool calling, agentes, multilingueismo o thinking mode: no disponibles en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Inferencia local multimodal en Mac: cargar el checkpoint en oMLX con model_type_override vlm y mtp_enabled true para consultas imagen-texto en un equipo Apple Silicon con 32-48 GB de memoria unificada, aprovechando el vision tower y el procesador Qwen4VL incluidos.
- Prototipado de asistentes de vision por computador en local: usar el modelo para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin enviar datos a la nube, gracias al pipeline image-text-to-text.
- Evaluacion de tecnicas de cuantizacion: servir como referencia reproducible para comparar el impacto de RCO a 3,5 bpw frente al 4,5 bpw del mismo autor, usando las metricas de fidelidad publicadas (WikiText-2 PPL, KL frente al profesor BF16, zero-shot).
- Despliegue en equipos con RAM limitada: activar PLE SSD offload (18,2 GB residentes, minimo estimado de 32 GB) o PLE + expert offload con 25% de expertos residentes (7,2 GB residentes, minimo estimado de 16 GB) para ejecutar el modelo en Mac de gama media a costa de latencia.
- Generacion de texto en pipelines mlx-lm: integrar el modelo en scripts Python con mlx_lm.load y trust_remote_code para tareas de generacion de texto en local, siempre que se use una build con soporte Qwen4 MoE (PR #2140).
- Experimentacion con decodificacion especulativa: usar la cabeza MTP incluida para medir el impacto en throughput de la prediccion multi-token en oMLX con profundidad 1.
- Banco de pruebas para investigadores: analizar el comportamiento de un MoE de 35B/3B activos con offload por capas en almacenamiento NVMe, midiendo el cuello de botella de lectura de expertos (~0,34 GB por token antes de aciertos de cache de pagina).

## Benchmarks y rendimiento

Datos de fidelidad medidos por el autor de la cuantizacion (no son benchmarks del modelo base):

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (corpus completo) | 7,7326 |
| KL frente a profesor BF16 | 0,2709 |
| Top-1 frente a profesor BF16 | 78,48% (8 filas de 510 tokens) |
| PPL profesor BF16 vs cuantizado | 9,3727 vs 10,2166 |
| Arc Challenge (zero-shot, limite 400) | 0,5775 |
| Arc Easy (zero-shot, limite 400) | 0,8200 |
| Hellaswag (zero-shot, limite 400) | 0,5050 |
| Winogrande (zero-shot, limite 400) | 0,5675 |
| MMLU (zero-shot, limite 400) | no disponible (el dato aparece truncado en la model card) |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada (Apple Silicon, memoria unificada; incluye ~6 GB de margen para KV cache <=32k y workspace): 48 GB en modo totalmente residente (31,3 GB de pesos), 32 GB con PLE SSD offload (18,2 GB residentes) y 16 GB con PLE + expert offload al 25% (7,2 GB residentes). Son estimaciones del autor, no minimos medidos.
- GPU recomendadas: exclusivamente Apple Silicon (mlx-lm/oMLX); no hay soporte CUDA documentado para este formato MLX packed affine.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior segun el nivel de offload; no aplica a RTX 4090, A100 o H100 por el formato MLX.
- Opciones de despliegue: oMLX 0.8.5+ (ruta VLM con MTP) y mlx-lm con build que incluya el PR #2140 (ruta texto). vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato.
- Latencia y throughput: no medidos de forma oficial. El autor estima una penalizacion de decodificacion <10-20% con PLE SSD offload y cache de pagina caliente, y un rendimiento de un solo digito a decenas bajas de tok/s con expert offload (limitado por almacenamiento en NVMe interno). Las cifras de throughput de la model card son anteriores a las actualizaciones del 7 y 14 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-3.5bpw | 35B totales, ~3B activos | no disponible | RCO 3,5 bpw, MLX | apache-2.0 | Hugging Face, 584 descargas |
| hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw | 35B totales, ~3B activos | no disponible | RCO 4,5 bpw, MLX | apache-2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | BF16 original | apache-2.0 | Hugging Face (modelo base) |

La variante 4,5 bpw del mismo autor ofrece mayor fidelidad a costa de un checkpoint mayor; el modelo base BF16 es la referencia de maxima calidad pero no cabe en equipos de consumo. No se dispone de datos suficientes para comparar con modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado por Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir del campo de parametros.
- La cuantizacion a 3,5 bpw introduce perdida de fidelidad medible: KL de 0,2709 y PPL de 10,2166 frente a 9,3727 del profesor BF16 en la prueba de 8 filas de 510 tokens; los resultados zero-shot (Hellaswag 0,5050, Winogrande 0,5675) son modestos.
- Requiere confiar en codigo remoto (trust_remote_code) tanto para el modelo como para el tokenizador, lo que implica ejecutar codigo no auditado.
- Dependencia de versiones concretas: oMLX 0.8.5+ o una build de mlx-lm con el PR #2140; otras herramientas (vLLM, llama.cpp, Ollama) no cargan este formato.
- El offload de expertos convierte la decodificacion en un cuello de botella de almacenamiento (~0,34 GB de lecturas por token antes de aciertos de cache); el rendimiento en discos externos sera sensiblemente peor.
- Las estimaciones de RAM y throughput son del autor y no estan medidas; el contexto maximo no esta documentado y las cifras de rendimiento son anteriores a las actualizaciones de pesos de diciembre de 2026.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- No hay informacion sobre idiomas soportados ni sobre sesgos del modelo base en la informacion proporcionada.
- El dato de MMLU aparece truncado en la model card; no debe citarse como resultado completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4,5 bpw del mismo autor: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Repositorio mlx-lm (PR #2140, soporte Qwen4 MoE): https://github.com/ml-explore/mlx-lm
