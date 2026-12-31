# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-Flash-Next en su variante sin censura (Uncensored), publicada por el usuario kingjones777 y optimizada de forma especifica para el SoC AMD Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151). El repositorio contiene 176.943.899.520 parametros (segun metadatos del Hub) almacenados en un total de 106,7 GB, con una receta de cuantizacion mixta propietaria que combina tipos ROCmFP4 de 4 bits para expertos, atencion y capas recurrentes con embeddings Q5_1/Q5_K y cabezal de salida Q6_K, promediando 4,78 bits por peso.

El modelo base es la arquitectura `qwen4exp` de Qwen, con atencion, capas recurrentes y expertos, y publica un cabezal de prediccion multi-token (MTP) para decodificacion especulativa. La relevancia de esta ficha reside en que el archivo no carga en `llama.cpp` estandar: requiere un fork concreto (kingjones30/ROCmFPX) que mezcla la arquitectura `qwen4exp` con los tipos de tensor ROCmFP4, ademas de parches especificos antes de compilar.

Es un artefacto de investigacion y despliegue local orientado a hardware AMD, con velocidades medidas en el chip objetivo: 2.171 tok/s de procesamiento de prompt sobre 8.192 tokens y 86,5 tok/s de generacion en Lemonade. Qwen3.8-Flash-Next-Uncensored es un MoE de gran tamano con capacidad de vision documentada mediante el archivo `mmproj` BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer con capas recurrentes, atencion y expertos MoE segun la model card) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; en los comandos de ejemplo se usa `-c 32768` |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), Q5_1, Q5_K, Q6_K, FP32 en routers y capas recurrentes; media de 4,78 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (varios shards) + mmproj BF16 para vision |

## Arquitectura y entrenamiento

La model card describe una arquitectura `qwen4exp` compuesta por expertos (MoE), capas de atencion, capas recurrentes, capas feed-forward y expertos compartidos (shared experts), lo que apunta a un modelo hibrido con componentes recurrentes compatibles con la atencion. Los routers que seleccionan expertos y las capas recurrentes se almacenan en FP32, mientras que el resto de pesos principales usan ROCmFP4. El repositorio incluye un archivo `mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf` de 0,91 GB, lo que confirma soporte de entrada visual (vision).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El modelo es una cuantizacion de `orcarouter/Qwen3.8-Flash-Next-Uncensored`, que a su vez parte de `Qwen/Qwen3.8-Flash-Next`; el termino "Uncensored" indica que se ha eliminado o reducido el filtrado de respuestas del modelo original, aunque no se documenta la metodologia empleada para ello. La innovacion tecnica destacable del repositorio es la receta STRIX_LEAN, un esquema de cuantizacion mixta disenado para maximizar el rendimiento en la memoria y el ancho de banda de Strix Halo, junto con la integracion de decodificacion especulativa mediante MTP (`--spec-type draft-mtp`).

## Capacidades

- Generacion de texto conversacional (pipeline tag: text-generation, tag conversational).
- Razonamiento y generacion de codigo, inferidos por la categoria del modelo base (no detallados en la informacion disponible).
- Capacidad de entrada multimodal (vision) mediante el archivo `mmproj` BF16 incluido en el repositorio.
- Decodificacion especulativa con cabezal MTP externo (`--spec-type draft-mtp`), con tasa de aceptacion medida de 0,94 en contexto corto.
- Funcionamiento sin filtrado de contenido (variante Uncensored).
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Tool calling y function calling: no documentado en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395 (Strix Halo): el modelo esta cuantizado especificamente para gfx1151 con ROCmFP4 y la receta STRIX_LEAN, logrando 2.171 tok/s de prompt processing y 86,5 tok/s de generacion en una maquina de escritorio con 128 GiB de memoria unificada. Es el caso de uso principal del repositorio.
- Asistentes conversacionales de contexto largo en local: el ejemplo de despliegue usa `-c 32768`, lo que permite mantener conversaciones multi-turno extensas o analizar documentos largos sin salir del equipo.
- Investigacion sobre cuantizacion ROCmFP4: el repositorio sirve como referencia practica para evaluar la precision y velocidad de los tipos ROCmFP4 (4,25 y 4,5 bits/peso) frente a formatos estandar de llama.cpp en GPUs AMD.
- Evaluacion de decodificacion especulativa MTP: combinado con el cabezal `mtp-Qwen3.8-Flash-Next-Q8_0.gguf`, permite medir el impacto de `draft-mtp` en latencia, con una mejora reportada del 27,7% en contexto corto (31,80 tok/s frente a 24,9 tok/s).
- Analisis de imagenes en local: gracias al `mmproj` BF16, el modelo puede procesar imagenes junto a texto, util para prototipos de vision por computador en hardware AMD domestico.
- Estudio academico de variantes "uncensored": los investigadores pueden analizar el comportamiento de un modelo de gran escala sin filtrado de seguridad respecto al modelo original Qwen3.8-Flash-Next.
- Despliegue de servidor HTTP con llama-server: el repositorio documenta un comando completo `llama-server` con `-ngl 999 -fa on -np 1 --jinja`, adecuado para montar un endpoint compatible con la API de chat en la propia estacion de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican datos de rendimiento de inferencia en hardware Strix Halo (Ryzen AI Max+ 395, gfx1151, 128 GiB):

| Metrica | Valor | Entorno |
|---|---|---|
| Prompt processing | 2.171 tok/s | Prompt de 8.192 tokens, Super Roc 0.22.8, ROCm 7.13 |
| Prompt processing | 2.063 tok/s | Prompt de 2.048 tokens, mismo entorno |
| Prompt processing | 1.909 tok/s | Prompts de 14.400 a 22.200 tokens, Lemonade (ROCm 10.2) |
| Generacion | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de tres peticiones, sin cache de prompt |
| Ganancia con MTP (draft-mtp) | +27,7% (31,80 frente a 24,9 tok/s) | Contexto 2.048, cabezal Q8_0, aceptacion 0,94 |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 106,7 GB (105,74 GB de pesos); con la memoria unificada de 128 GiB del Ryzen AI Max+ 395 cabe integro. En GPUs con menos memoria, la model card indica que parte de las capas permanece en memoria del sistema a menor velocidad.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo).
- GPUs adicionales en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la release "AMD Preview 1" de Super Roc, sin velocidades publicadas.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, etc.) sin offload a RAM del sistema; no hay datos publicados de funcionamiento en NVIDIA.
- Software de despliegue: fork `kingjones30/ROCmFPX` de llama.cpp (obligatorio, llama.cpp de serie no carga el archivo), motor Super Roc 0.22.8 y Lemonade 0.26.6. No es compatible con vLLM, Ollama ni TGI en este formato.
- Requisitos de compilacion: `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`, y aplicar los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (para MTP) antes de `cmake`.
- Version de ROCm: se recomienda ROCm 7.13; con ROCm 10.2 el prompt processing baja aproximadamente un 8% (1.909 frente a 2.062 tok/s en Lemonade).
- Latencia y throughput: ver la tabla de benchmarks; 86,5 tok/s de generacion y 2.171 tok/s de prompt processing medidos en el chip objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (original) | no disponible | no disponible | BF16 / estandar | qwen-community-1.0 | llama.cpp, vLLM, etc. |
| Qwen3.8-Flash-Next-Uncensored (base de la cuantizacion) | 176,9 B (mismo origen) | no disponible | safetensors u otros | qwen-community-1.0 | segun formato |
| Este repositorio (ROCmFP4 STRIX_LEAN GGUF) | 176,9 B | no disponible (ejemplo: 32k) | ROCmFP4 mixto, 4,78 bits/peso | qwen-community-1.0 | solo fork ROCmFPX de llama.cpp, GPUs AMD |

No se dispone de otros modelos comparables de la misma familia con cuantizacion ROCmFP4 en la informacion proporcionada. Frente al modelo original, este repositorio reduce el peso a 105,74 GB y habilita la ejecucion en un SoC AMD con memoria unificada, a cambio de depender de un fork no oficial de llama.cpp y de parches manuales.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (`kingjones30/ROCmFPX`); llama.cpp de serie no carga el archivo, y olvidar los parches `qwen4exp-qsa-checkpoint-fix.patch` o `qwen4exp-mtp-graph-fork.patch` provoca errores de compilacion o de carga.
- El parche `qwen4exp-mtp-graph.patch` se actualizo el 2026-09-17; quien lo descargase antes debe volver a descargarlo, ya que la version anterior fallaba al compilar (`'graph_mtp' was not declared in this scope`).
- El soporte en GPUs AMD distintas de gfx1151 esta en estado de preview y sin velocidades publicadas.
- La variante Uncensored elimina o reduce los filtros de seguridad del modelo original; no se documenta la metodologia ni sus efectos, y no es adecuada para despliegues en produccion de cara al publico sin evaluacion de riesgos.
- Los tipos ROCmFP4 no son reconocidos por Hugging Face, por lo que la etiqueta de precision del Hub puede no reflejar el contenido real de los archivos.
- Con ROCm 10.2 el rendimiento de prompt processing baja un 8% respecto a ROCm 7.13; conviene usar ROCm 7.13 hasta que se corrija.
- La licencia qwen-community-1.0 impone condiciones de uso comunitarias; deben revisarse antes de cualquier uso comercial.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni resultados de benchmarks de calidad; cualquier evaluacion en produccion requerira medirlos directamente.
- La cuantizacion a 4,78 bits/peso introduce perdida de precision frente al modelo original, no cuantificada en la model card.
- Con decodificacion especulativa MTP es obligatorio `-np 1`; la velocidad MTP de esta receta STRIX_LEAN concreta no se ha medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cabezales MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork de llama.cpp con ROCmFP4 y qwen4exp: https://github.com/kingjones30/ROCmFPX
- Fork upstream de ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Release "AMD Preview 1" para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad con otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Video de rendimiento: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
