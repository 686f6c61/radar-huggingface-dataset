# Cheblan/ThinkingCap-Qwen4-35B-A3B-faf

## Resumen

ThinkingCap-Qwen4-35B-A3B (faf) es una release cuantizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B publicada por el usuario Cheblan en Hugging Face. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, disenado para tareas de razonamiento, codigo y flujos agenticos con eficiencia de tokens, y con pipeline declarado image-text-to-text (entrada de imagen y texto).

La relevancia de esta publicacion es que reempaqueta los pesos en el formato binario propio `.faf` del motor de inferencia faf (github.com/Cheblan/faf), optimizado para memoria unificada AMD Strix Halo (gfx1151, RDNA 3.5, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533). Incluye dos paquetes: `weights_speedy.faf` (24,24 GiB, cuantizacion GPTQ mixta con aritmetica FP64 en calibracion y ActOrder) y `weights_near_native.faf` (36,05 GiB, referencia de alta precision Q8). El modelo declara 1M de tokens de contexto nativo y soporta decodificacion especulativa mediante cabezas MTP.

Es relevante ahora porque muestra el uso de cuantizacion GPTQ ActOrder aplicada a un MoE hibrido de ultima generacion para ejecutarlo localmente en un chip de consumo/estacion de trabajo AMD con 128 GB de memoria compartida, algo poco comun frente al ecosistema habitual de GGUF y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 30 capas GDN (Gated DeltaNet) + 10 capas QSA (atención de contenido completo) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (top-8 sobre 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; calibracion con ventanas de 256 x 4.096 tokens |
| Tipos de cuantizacion | GPTQ ActOrder mixta: q5g64 (expertos), q6g64 (gdn_in/out), q8g32/q8g64 (atención, lm_head, hc), bf16 (embed); paquete alternativo Q8 (q8g64/q8g32) |
| Idiomas soportados | no disponible (corpus de calibracion: 80,5 % EN/codigo, 8,6 % multilingue, 7,8 % ruso, 3,1 % chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.faf` (faf v6), libreria `faf`; safetensors listado en tags |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida MoE de 40 capas: 30 capas GDN (Gated DeltaNet, atencion lineal recurrente) y 10 capas QSA, con 256 expertos enrutados top-8 mas un experto compartido, y una capa MTP (`mtp.layers.0`) para decodificacion especulativa. El nombre del repo sugiere herencia de la familia Qwen4 MoE, aunque la model card solo confirma el modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B`.

Esta publicacion no aporta datos sobre entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Lo que si documenta es el proceso de cuantizacion post-entrenamiento: calibracion con un corpus de 2.827 registros UTF-8 (9,77 MB, sha256 corto `9aa8e69cebdbfe58`) renderizado a 256 secuencias de 4.096 tokens (1.048.576 tokens exactos), con GPTQ en FP64 y ActOrder, damp=0,05, shrinkage de Bayes empirico con tau=384 y `static_groups=True`. Las capas GDN usan q6g64 y los expertos q5g64; no quedan tensores por debajo de q8 en RTN estatico, incluidos los expertos del bloque MTP. El paquete `weights_near_native.faf` usa q8g64 por defecto y bf16 en embeddings.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think presentes en la evaluacion de logits).
- Generacion de codigo y resolucion de problemas matematicos/STEM, segun el corpus de calibracion (code_instruct, math_stem_think).
- Soporte de tool calling / function calling, con tokens especiales de tool call evaluados en el informe de calibracion.
- Flujos agenticos multi-turno con herramientas (agentic_multiturn_tools en el corpus).
- Eficiencia de tokens declarada en los tags (`token-efficient`, `efficient-thinking`).
- Capacidad multimodal declarada por el pipeline `image-text-to-text`; sin detalles adicionales en la informacion disponible.
- Multilingue parcial: el corpus de calibracion cubre EN/codigo, multilingue, ruso y chino; la lista oficial de idiomas no esta publicada.
- Decodificacion especulativa via MTP (`mtp.layers.0`), orientada a reducir latencia en el motor faf.

## Casos de uso

- Asistentes de codigo en local: el modelo genera codigo instruccional y soporta tool calling, por lo que puede integrarse en un IDE o CLI agentica ejecutada sobre una estacion Strix Halo sin GPU dedicada.
- Agentes multi-paso con herramientas: el soporte de function calling y los tokens de tool call permiten orquestar agentes que encadenan llamadas a API, lectura de ficheros y ejecucion de comandos.
- Razonamiento STEM con ventana larga: el contexto nativo de 1M tokens permite analizar documentos tecnicos extensos, papers o repositorios completos en una sola pasada.
- Atencion al cliente y dialogo multi-turno: las capas hibridas GDN/QSA gestionan conversaciones largas con menor coste computacional que un transformer denso equivalente.
- Analisis de imagenes y texto (pipeline image-text-to-text): extraccion y descripcion de informacion de capturas, diagramas o documentos, aunque sin detalles operativos publicados.
- Cuantizacion y despliegue en hardware AMD: sirve como referencia practica para quien quiera replicar el pipeline GPTQ ActOrder sobre MoE en memoria unificada, con scripts publicados en el repo Cheblan/faf.
- Evaluacion de fidelidad de cuantizacion: el informe de KLD frente a BF16 permite usar este checkpoint como caso de estudio para medir deriva de logits en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica evaluacion de fidelidad de cuantizacion frente al BF16 de referencia:

| Suite | Brazo | Mean KLD | p50 | p95 | Top-1 | Delta PPL | BF16 PPL |
|---|---|---|---|---|---|---|---|
| WT2-4K (4.095) | v3.1 | 0,03071 | 0,00957 | 0,11181 | 92,94 % | +0,0377 | 6,2089 |
| WT2-4K (4.095) | Q8 nn | 0,01661 | 0,00483 | 0,06568 | 94,68 % | +0,0243 | 6,2089 |
| OOD-v3-4K (4.095) | v3.1 | 0,12886 | 0,00568 | 0,58302 | 91,62 % | -0,4029 | 15,6904 |
| OOD-v3-4K (4.095) | Q8 nn | 0,11138 | 0,00373 | 0,43120 | 92,80 % | -0,4156 | 15,6904 |
| S4K (297) | v3.1 | 0,02935 | 0,01411 | 0,09890 | 91,92 % | +0,0070 | 6,9557 |
| WT2-32K tail (4.095) | v3.1 | 0,02510 | 0,00997 | 0,08502 | 93,41 % | -0,0329 | 7,0375 |

Los datos muestran que v3.1 se acerca a la referencia Q8 en KLD y Top-1 en ventanas de 4K y cola de 32K, con mayor deriva en el conjunto fuera de distribucion (OOD-v3-4K).

## Requisitos de hardware

- Memoria: `weights_speedy.faf` ocupa 24,24 GiB (26.032.275.456 bytes); `weights_near_native.faf` ocupa 36,05 GiB (38.709.411.840 bytes). El repo completo ocupa 86,4 GB.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151, RDNA 3.5) con 128 GB de memoria unificada LPDDR5X-8533; el motor faf esta construido especificamente para ese entorno.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato `.faf` no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion publicada.
- Encaje en GPU de consumo: no confirmado; el paquete rapido de 24 GiB no cabe en GPUs de 16-24 GB en su forma actual.
- Despliegue: requiere el motor faf (github.com/Cheblan/faf). El repositorio incluye scripts de cuantizacion (`tools/quantize_qwen4moe_pareto_gptq.py`), conversion (`tools/convert_qwen4moe.cpp`) y calibracion.
- Latencia y throughput: no disponibles; solo se menciona el uso de decodificacion especulativa con MTP para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-faf | 35B totales / ~3B activos | 1M | Apache-2.0 | `.faf` (faf v6) | Cuantizacion GPTQ ActOrder para Strix Halo |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / ~3B activos | 1M | no disponible | safetensors originales | Modelo base BF16 de referencia |
| Otros MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para comparar |

## Limitaciones y advertencias

- Dependencia total del motor faf: el formato `.faf` no es estandar; sin ese runtime no se puede cargar el checkpoint.
- Sesgos: no documentados; el corpus de calibracion esta sesgado hacia ingles y codigo (80,5 %) con solo 8,6 % multilingue y 3,1 % chino, lo que puede degradar el rendimiento en idiomas distintos de ingles.
- Alucinacion: riesgo inherente a modelos de 35B con ~3B activos; el conjunto OOD-v3-4K muestra mayor detalle de cuantizacion (Mean KLD 0,12886 frente a 0,03071 en distribucion).
- Deriva de logits en tokens especiales: la model card publica un analisis de deriva en etiquetas think, tool call y tokens de fin de turno, con valores de hasta +0,0632 en cierres de tool call; conviene validar el comportamiento agentico en produccion.
- Contexto: aunque se declara 1M nativo, la calibracion solo cubre ventanas de 4.096 tokens con evaluacion en cola de 32K; el rendimiento real a contextos muy largos no esta verificado.
- Licencia Apache-2.0 declarada, pero la informacion sobre restricciones derivadas del modelo base no esta detallada; comprobar la licencia original.
- Varios campos de la model card aparecen truncados (tabla de deriva de logits), por lo que hay datos incompletos.
- Descargas muy bajas (55) y cero likes en el momento de la ficha: la adopcion y soporte comunitario son minimos.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/ThinkingCap-Qwen4-35B-A3B-faf
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor faf: https://github.com/Cheblan/faf
- Coleccion de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Licencia: https://huggingface.co/Cheblan/ThinkingCap-Qwen4-35B-A3B-faf/blob/main/LICENSE
