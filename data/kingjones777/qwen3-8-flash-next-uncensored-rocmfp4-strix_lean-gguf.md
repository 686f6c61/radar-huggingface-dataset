# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo Qwen3.8-Flash-Next en su variante sin censura (Uncensored), publicada por el usuario kingjones777. El modelo base es Qwen/Qwen3.8-Flash-Next, sobre el que se aplicó un proceso de "uncensoring" (orcarouter/Qwen3.8-Flash-Next-Uncensored) y posteriormente una receta de cuantización denominada STRIX_LEAN con tipos de tensor ROCmFP4, orientada específicamente a la arquitectura AMD gfx1151 (Ryzen AI Max+ 395, Strix Halo).

El paquete incluye 176.943.899.520 parámetros en pesos completos y un repositorio de 106,7 GB. Su relevancia radica en que demuestra inferencia de un modelo de gran tamaño en hardware AMD de consumo/estación (Ryzen AI Max+ 395 con 128 GiB de memoria unificada), alcanzando 2.171 tok/s de prompt processing y 86,5 tok/s de generación según las mediciones del autor, además de soportar decodificación especulativa mediante cabezas MTP (multi-token prediction).

La arquitectura del modelo base se identifica en los parches como `qwen4exp`, con soporte de attention con query-sharing (QSA) y MTP, aunque la model card no detalla la arquitectura interna completa ni el número de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer con QSA y cabezas MTP; detalles internos no disponibles) |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplos de uso con -c 32768 y prompts de hasta 22.200 tokens) |
| Tipos de cuantizacion | ROCmFP4 (receta STRIX_LEAN, con hcq8 y ssmf32 según la card) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (multi-shard, llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3.8-Flash-Next sin censura. La arquitectura identificada en el código de llama.cpp es `qwen4exp`, que requiere un fork específico del runtime (kingjones30/ROCmFPX) con soporte simultáneo para la arquitectura `qwen4exp` y los tipos de tensor ROCmFP4. La model card menciona componentes como QSA (query-sharing attention), cabezas MTP para decodificación especulativa y una receta de cuantización STRIX_LEAN con parámetros hcq8 y ssmf32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. El proceso de "uncensoring" aplicado por orcarouter no está documentado en la información proporcionada. La innovación técnica destacable es el soporte de decodificación especulativa mediante cabezas MTP externas (kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF), con aceptación medida de 0,94 y una mejora del 27,7 % en velocidad de generación a contexto corto.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, etiqueta conversational).
- Razonamiento multi-paso: la card reporta benchmarks de "reasoning" con decodificación especulativa.
- Generación de código: incluida como carga de trabajo medida en los benchmarks de MTP.
- Salida estructurada en JSON: carga de trabajo medida en los benchmarks de MTP.
- Resumen de documentos largos: carga de trabajo medida con prompts de 14.400 a 22.200 tokens.
- Decodificación especulativa con cabezas MTP (draft-mtp), que acelera la generación sin alterar la salida.
- Modo "uncensored": el modelo base ha sido modificado para reducir rechazos, orientado a investigación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: no disponibles (idiomas no especificados).

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de modelos sin las capas de rechazo habituales, útil para analizar sesgos y mecanismos de seguridad en entornos controlados.
- Inferencia local en Ryzen AI Max+ 395: con 128 GiB de memoria unificada y el runtime ROCmFPX, se puede ejecutar un modelo de ~177.000 millones de parámetros en un equipo de escritorio, alcanzando 86,5 tok/s de generación.
- Asistentes conversacionales de contexto largo: los prompts de hasta 22.200 tokens medidos a 1.909 tok/s permiten procesar documentos extensos y mantener conversaciones multi-turno con contexto amplio.
- Generación de código asistida: la carga de trabajo de código medida con MTP (+11 % con draft-mtp n-max 1) lo hace adecuado para autocompletado y generación de fragmentos en entornos de desarrollo local.
- Producción de salida JSON estructurada: el modelo se ha evaluado específicamente en tareas de salida JSON, útil para pipelines que requieren respuestas parseables.
- Resumen de documentos largos: con contexto de decenas de miles de tokens, puede resumir informes, artículos o expedientes extensos en local sin enviar datos a la nube.
- Experimentación con decodificación especulativa: sirve como banco de pruebas para medir aceptación de borradores MTP en distintos tipos de carga (razonamiento, código, JSON).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del autor en gfx1151 (Ryzen AI Max+ 395):

| Metrica | Valor | Condiciones |
|---|---|---|
| Prompt processing | 2.171 tok/s | Prompt de 8.192 tokens, release 0.22.8 |
| Prompt processing | 2.063 tok/s | Prompt de 2.048 tokens |
| Prompt processing | 1.909 tok/s | Prompts de 14.400 a 22.200 tokens, Lemonade |
| Generacion | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de 3 peticiones |
| MTP aceptacion | 0,94 | Contexto corto (-c 2048), cabeza Q8_0 |

Rendimiento con decodificación especulativa (mediana de 3 por celda, greedy, 256 tokens generados, -c 2048, gfx1151 / ROCm 7.2.4):

| Carga | Sin draft (tok/s) | draft-mtp n-max 4 (tok/s) | draft-mtp n-max 1 (tok/s) |
|---|---|---|---|
| Razonamiento | 23,91 | 30,94 (+29 %, acc 0,680) | 31,94 (+34 %, acc 0,945) |
| Salida JSON | 23,99 | 28,31 (+18 %, acc 0,597) | 27,24 (+14 %, acc 0,758) |
| Codigo | 24,09 | 21,56 (−10 %, acc 0,422) | 26,80 (+11 %, acc 0,711) |
| Resumen de documento largo | 23,80 | 20,36 (−14 %, acc 0,352) | 24,14 (+1 %) |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 106,7 GB en disco; el modelo requiere memoria suficiente para los pesos ROCmFP4 (entorno a 100 GB) más el contexto. En Strix Halo se ejecuta con 128 GiB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el único con velocidades publicadas.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU consumer NVIDIA: no disponible; el formato ROCmFP4 y la arquitectura qwen4exp requieren el fork ROCmFPX con soporte HIP.
- Despliegue: llama-server del fork kingjones30/ROCmFPX (compilado con GGML_HIP=ON y GPU_TARGETS=gfx1151), Lemonade (Super Roc 0.26.6). llama.cpp estándar no carga el archivo.
- Latencia y throughput: 86,5 tok/s de generación y 2.171 tok/s de prompt processing en gfx1151; con MTP y draft-mtp n-max 1 se alcanzan 31,94 tok/s en razonamiento a contexto corto.
- Nota de versión: con ROCm 10.2 el prompt processing cae aproximadamente un 8 % respecto a ROCm 7.13; se recomienda compilar con ROCm 7.13.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card únicamente referencia otras builds de la misma familia Qwen3.8-Flash-Next (Uncensored FAST imatrix, cabezas MTP Q8_0/Q6_K/Q4) y no ofrece comparaciones con modelos de otros desarrolladores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF | 176.943.899.520 | no disponible | qwen-community-1.0 | GGUF, requiere fork ROCmFPX |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored" y orientado a investigación; puede producir contenido que los modelos alineados rechazarían. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Requiere un runtime no estándar: llama.cpp estándar no carga el archivo. Es necesario compilar el fork kingjones30/ROCmFPX con soporte para qwen4exp y ROCmFP4, y aplicar los parches incluidos (qwen4exp-qsa-checkpoint-fix.patch y, para MTP, qwen4exp-mtp-graph.patch o qwen4exp-mtp-graph-fork.patch).
- El parche MTP se actualizó el 2026-09-17 porque la versión anterior no compilaba; hay que volver a descargarlo si se obtuvo antes.
- La decodificación especulativa con draft-mtp requiere -np 1 y puede degradar el rendimiento en código y resumen de documentos largos con n-max 4 (−10 % y −14 % respectivamente).
- ROCm 10.2 reduce el prompt processing aproximadamente un 8 %; se recomienda ROCm 7.13.
- No hay datos publicados de benchmarks académicos, sesgos, alucinación ni idiomas soportados.
- La licencia qwen-community-1.0 puede imponer restricciones de uso comercial; no se detallan en la información disponible.
- Las velocidades publicadas corresponden únicamente a gfx1151; en otras GPU AMD el rendimiento es desconocido y puede requerir descargar capas a memoria del sistema.
- El proceso de "uncensoring" no está documentado, por lo que se desconoce qué datos o métodos se emplearon y qué efectos colaterales puede tener sobre la calidad o la seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cabezas MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
