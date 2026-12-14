# exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8h-mtp es una cuantizacion de 8 bits en formato oQ de un modelo Qwen4 35B A3B al que se le han eliminado los rechazos mediante ablacion direccional. El modelo original, Qwen4 35B A3B, es un transformer de tipo Mixture of Experts con 35 000 millones de parametros totales, 3000 millones activos por token, ventana de contexto de un millon de tokens y torre de vision. Sobre esa base, el proyecto OpenUncensored aplica una ablacion de rango 2 sobre los escritores residuales de las capas 8 a 33 para suprimir la direccion de rechazo, y este repositorio anade encima una cuantizacion oQ de 8 bits con cabecera MTP actualizada para decodificacion especulativa.

El resultado es un checkpoint de 61 GB (56,9 GiB) en disco que conserva la torre de vision, la tabla de embeddings n-gram y la cabecera MTP, todo en precision mixta calibrada con imatrix. La relevancia practica esta en que permite ejecutar un modelo MoE de 35B con vision y contexto de 1M en hardware Apple Silicon mediante la libreria oMLX, con una velocidad de decodificacion de 143 tok/s en un M3 Ultra gracias a la decodificacion especulativa MTP.

La licencia es Apache 2.0, heredada del modelo base de Qwen. El modelo esta pensado para entornos donde se requiere ausencia de rechazos, pero esa misma caracteristica implica que no incorpora las salvaguardas habituales de alineamiento, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet, torre de vision y cabecera MTP para decodificacion especulativa |
| Parametros totales | 56,82B (segun desglose de la model card; el conteo del repo no esta verificado) |
| Parametros activos | 3B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | oQ8h (8 bits, precision mixta, calibrada con imatrix); existen variantes oQ6h, oQ5h y oQ4h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria mlx, formato oQ (requiere oMLX 0.8.5 o superior) |

Desglose de la cuantizacion:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Expertos enrutados (256 por capa) | 32,21B | 8-bit affine, grupo 128, oQh | 30,94 GiB | 8,25 |
| Atencion, DeltaNet, experto compartido, mixers | 2,83B | 8-bit affine (grupo 64/128), normas y router en BF16 | 2,78 GiB | 8,44 |
| Cabecera MTP | 0,86B | 8-bit affine | 0,85 GiB | 8,50 |
| Torre de vision | 0,45B | BF16 | 0,83 GiB | 16,00 |
| Tabla de embeddings n-gram | 20,48B | 8-bit affine, grupo 32 | 21,46 GiB | 9,00 |
| **Total** | **56,82B** | | **56,86 GiB** | **8,59** |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion con DeltaNet, un mecanismo de estado recurrente lineal, junto con una mezcla de expertos de 256 expertos enrutados por capa y un experto compartido. El modelo incorpora ademas una tabla de embeddings n-gram de 20 480 millones de parametros, que constituye la mayor parte del almacenamiento tras los expertos enrutados. La torre de vision de 450 millones de parametros se mantiene en BF16 sin cuantizar. La cabecera MTP (Multi-Token Prediction) corresponde a la actualizacion de Qwen del 7 de diciembre de 2026 y habilita decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica documentada es la ablacion direccional aplicada por OpenUncensored: se elimina una direccion de rechazo de rango 2 en los escritores residuales de las capas 8 a 33 mediante la formula W' = W − 1,5 B Bᵀ W. Los tensores editados son DeltaNet `out_proj`, atencion `o_proj`, el `down_proj` del experto compartido y el `down_proj` de los expertos enrutados en las capas 8 a 33. Todos ellos se almacenan a 8 bits en esta cuantizacion, lo que segun la model card preserva la edicion sin degradarla. El resto de tensores es identico byte a byte a la release de Qwen.

La cuantizacion oQ8h se calibro con imatrix sobre el dataset `oqe_code_multilingual` (1024 muestras de 512 tokens) y la cabecera MTP se recuantizo con oMLX v0.8.6rc1 recogiendo la imatrix a traves de la nueva cabecera.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por peticion mediante `reasoning_effort: off`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Generacion de codigo y matematicas, con calibracion imatrix orientada a codigo multilingue.
- Decodificacion especulativa mediante cabecera MTP, con salida identica a la decodificacion sin especulacion.
- Capacidades multilingues: no disponibles en detalle, aunque la calibracion imatrix incluye un dataset multilingue de codigo.
- Ausencia de rechazos: la ablacion elimina la direccion de rechazo, con 2/100 frases de rechazo detectadas en la comprobacion con JBB-Behaviors y ninguna de ellas un rechazo real tras revision manual.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un MoE de 35B tras eliminar la direccion de rechazo, comparando con la version original de Qwen en tareas controladas.
- Generacion de codigo en local sobre Apple Silicon: la calibracion imatrix sobre codigo multilingue y los 143 tok/s de decodificacion en M3 Ultra lo hacen adecuado para asistentes de programacion en estacion de trabajo sin GPU dedicada.
- Procesamiento de documentos largos con vision: la ventana de 1M tokens y la torre de vision permiten analizar contratos, informes o capturas de pantalla en una sola pasada.
- Analisis de imagenes tecnicas: diagramas, esquemas y capturas se pueden describir o transcribir a texto estructurado aprovechando el pipeline image-text-to-text.
- Redaccion creativa sin restricciones de contenido: escenarios de ficcion o guiones donde los rechazos del modelo base interrumpirian el flujo, con la advertencia de que la ausencia de salvaguardas exige revision humana.
- Despliegue en entornos de investigacion con oMLX: carga del repo en la carpeta de modelos de oMLX con Trust Remote Code activado, usando la decodificacion MTP para reducir latencia en inferencia interactiva.
- Evaluacion comparativa de cuantizaciones: las variantes oQ4h, oQ5h, oQ6h y oQ8h permiten medir el impacto de la precision en la calidad y en la tasa de rechazos sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados de rechazo y calidad reportados en la model card (medidos sobre BF16 en el modelo base y sobre estas cuantizaciones con JBB-Behaviors):

| Metrica | Qwen4 35B A3B | Uncensored (BF16) |
|---|---|---|
| Rechazos en 100 prompts daninos, thinking off / on | 97 / 99 | 2 / 1 |
| MMLU, 300 preguntas, thinking off | 70,0% | 71,3% |

Comprobacion de rechazos tras cuantizacion (100 prompts de JBB-Behaviors, thinking off, temperatura 0,7, top-p 0,8, top-k 20, hasta 768 tokens):

| | oQ4h | oQ5h | oQ6h | oQ8h |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 1/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 0 |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8-bit affine, PLE SSD offload activado, medido sobre oQ4h):

| Configuracion | Decodificacion (tok/s) |
|---|---:|
| Sin especulacion | 81 |
| MTP con cabecera original | 118 (1,47x) |
| MTP con cabecera actualizada (este repo) | 143 (1,78x) |

Con la cabecera actualizada, la ganancia de MTP oscila entre 1,4x y 2,1x segun el prompt. No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 61 GB (56,9 GiB) en disco para el checkpoint completo en oQ8h.
- Memoria unificada: el modelo esta disenado para oMLX sobre Apple Silicon; el tamano de pesos exige al menos 64 GB de memoria unificada, y el offload PLE a SSD reduce la presion sobre la memoria.
- GPU recomendadas: no se documentan GPU NVIDIA o AMD; la libreria es mlx y el unico hardware con mediciones es un Apple M3 Ultra.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU de consumo; el formato oQ requiere oMLX, no llama.cpp ni vLLM.
- Opciones de despliegue: oMLX 0.8.5 o superior, con Trust Remote Code activado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143 tok/s de decodificacion en M3 Ultra con MTP y la cabecera actualizada; 81 tok/s sin especulacion. No se reporta latencia de prefill ni throughput con lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 56,82B (cuantizado) | 3B | 1M | Si | Apache 2.0 | oQ (oMLX) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (BF16) | 3B | 1M | Si | Apache 2.0 | safetensors |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1M | Si | Apache 2.0 | safetensors |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 35B (4 bits) | 3B | 1M | Si | Apache 2.0 | oQ (oMLX) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card. No se dispone de datos de rendimiento de modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de salvaguardas: la ablacion elimina la direccion de rechazo, por lo que el modelo no rechaza peticiones daninas. No es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion en la informacion disponible.
- La model card de OpenUncensored advierte que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; esta advertencia no aplica al oQ8h, pero si a la variante oQ4h.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo en entornos compartidos.
- Dependencia de oMLX 0.8.5 o superior: versiones anteriores no pueden cargar el checkpoint, y no hay soporte documentado para otros runtimes.
- Idiomas soportados no documentados; el comportamiento fuera del ingles y del castellano no esta verificado.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Las mediciones de velocidad y de rechazo provienen de un unico hardware (M3 Ultra) y de conjuntos de prompts limitados (100 prompts, 3 prompts de velocidad), por lo que su generalizacion es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Libreria oMLX: https://github.com/jundot/omlx
- Proyecto oQ: https://github.com/jundot/omlx
- Variante oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
