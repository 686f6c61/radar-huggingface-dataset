# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario kingjones777 y optimizada especificamente para el formato ROCmFP4 en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, Strix Halo). El modelo cuenta con aproximadamente 176.900 millones de parametros en sus pesos completos y un repositorio de 221,6 GB, y esta disenado para ejecutarse en hardware AMD con 128 GiB de memoria unificada.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una cuantizacion especializada que requiere un fork concreto de llama.cpp (ROCmFPX) para funcionar, ya que el llama.cpp estandar no puede cargar estos archivos. Incluye parches para decodificacion especulativa mediante un cabezal MTP (multi-token prediction) y ofrece rendimientos medidos de hasta 2.171 tok/s en procesamiento de prompt y 86,5 tok/s en generacion sobre Strix Halo.

El modelo base emplea una arquitectura denominada `qwen4exp` con soporte de contexto largo y etiquetas think, y se distribuye bajo licencia qwen-community-1.0 con restricciones de uso comercial que deben revisarse antes de su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura `qwen4exp` (según runtime ROCmFPX) |
| Parametros totales | 176.943.899.520 (~176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas con prompts de hasta 22.200 tokens y configuracion `-c 32768`) |
| Tipos de cuantizacion | ROCmFP4 (formato propietario del fork ROCmFPX); receta STRIX_LEAN con imatrix (hcq8, ssmf32) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (multi-shard, repositorio de 221,6 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base se identifica en la model card como `qwen4exp`, un tipo de grafo que requiere soporte especifico en el runtime. El modelo incluye un cabezal de prediccion multi-token (MTP) que permite decodificacion especulativa, y se menciona el uso de "hyper-connection streams" en el grafo MTP, lo que sugiere mecanismos de conexiones residuales avanzadas. La cuantizacion emplea una receta denominada STRIX_LEAN con imatrix y tipos de tensor hcq8 y ssmf32, orientada a maximizar el rendimiento en GPUs AMD gfx1151.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card se centra exclusivamente en los aspectos de cuantizacion, runtime y rendimiento en hardware AMD, sin detallar el proceso de entrenamiento original. El modelo base Qwen3.8-Flash-Next es referenciado como origen, pero sus detalles de entrenamiento no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de multiples pasos, evidenciado por los benchmarks de "reasoning" en la tabla de decodificacion especulativa.
- Generacion de codigo, con benchmark especifico de "code" en las mediciones de MTP.
- Generacion de salida JSON estructurada, con benchmark dedicado.
- Resumen de documentos largos, con benchmark de "long-document summary".
- Soporte de contexto largo (tag long-context; pruebas con prompts de hasta 22.200 tokens).
- Decodificacion especulativa mediante cabezal MTP externo (requiere el repositorio Qwen3.8-Flash-Next-MTP-Heads-GGUF).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: el modelo esta optimizado para ejecutarse en Strix Halo con 128 GiB de memoria unificada, alcanzando 86,5 tok/s de generacion en Lemonade. Es adecuado para desarrolladores que quieran ejecutar un modelo de ~177B parametros en hardware AMD de escritorio sin GPU dedicada de datacenter.
- Razonamiento en local con contexto largo: con prompts de 14.400 a 22.200 tokens procesados a 1.909 tok/s, el modelo sirve para analisis de documentos extensos, resumenes de informes y conversaciones multi-turno con historial amplio en un equipo de sobremesa.
- Generacion de codigo asistida en IDE local: el modelo mantiene 26,80 tok/s con decodificacion especulativa en tareas de codigo, lo que permite integrarlo en asistentes de programacion locales sin depender de APIs en la nube.
- Salida JSON estructurada para pipelines: el benchmark de JSON output (27,24 tok/s con `--spec-draft-n-max 1`) lo hace viable para extraccion de datos estructurados y generacion de respuestas parseables en flujos automatizados.
- Resumen de documentos largos en entorno privado: la combinacion de contexto largo y ejecucion local permite procesar documentacion sensible sin enviar datos a terceros, con un rendimiento de 24,14 tok/s en tareas de resumen.
- Experimentacion con decodificacion especulativa MTP: el repositorio incluye parches y cabezales MTP para investigadores que quieran medir y ajustar aceptacion de draft tokens en arquitecturas AMD, con datos de referencia de aceptacion 0,94 y +27,7% de mejora.
- Despliegue via llama-server con API compatible: el tag endpoints_compatible y el servidor `llama-server` permiten exponer el modelo como endpoint HTTP para integracion en aplicaciones existentes.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (gfx1151, 128 GiB):

| Metrica | Valor | Condiciones |
|---|---|---|
| Procesamiento de prompt | 2.171 tok/s | Prompt de 8.192 tokens, release 0.22.8, engine benchmark |
| Procesamiento de prompt | 2.063 tok/s | Prompt de 2.048 tokens, mismo benchmark |
| Procesamiento de prompt | 1.909 tok/s | Prompts de 14.400 a 22.200 tokens, Lemonade |
| Generacion | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de 3 peticiones en frio |

Decodificacion especulativa MTP (mediana de 3 por celda, greedy, `cache_prompt:false`, 256 tokens generados, `-c 2048`, cabezal Q8_0, pesos Uncensored STRIX_LEAN-imatrix, gfx1151 / ROCm 7.2.4):

| Carga de trabajo | Plain (tok/s) | `--spec-draft-n-max 4` | `--spec-draft-n-max 1` |
|---|---|---|---|
| Razonamiento | 23,91 | 30,94 (+29%, acc 0,680) | 31,94 (+34%, acc 0,945) |
| Salida JSON | 23,99 | 28,31 (+18%, acc 0,597) | 27,24 (+14%, acc 0,758) |
| Codigo | 24,09 | 21,56 (−10%, acc 0,422) | 26,80 (+11%, acc 0,711) |
| Resumen de documento largo | 23,80 | 20,36 (−14%, acc 0,352) | 24,14 (+1%, acc 0,641) |

Nota sobre ROCm: con ROCm 10.2 el procesamiento de prompt es aproximadamente un 8% inferior (1.909 vs 2.062 tok/s en Lemonade, 2026-12-20); se recomienda usar builds con ROCm 7.13 hasta que se corrija.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 221,6 GB en disco; la inferencia requiere memoria suficiente para los pesos cuantizados en ROCmFP4, y la model card indica que en GPUs con menos memoria que el modelo se pueden mantener algunas capas en memoria del sistema a menor velocidad. No se especifica la huella exacta en VRAM.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada.
- GPUs AMD adicionales (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante AMD Preview 1. No hay velocidades publicadas para estos chips.
- GPUs NVIDIA: no soportadas, ya que el formato ROCmFP4 y el fork ROCmFPX son especificos de AMD.
- Despliegue: llama.cpp con el fork kingjones30/ROCmFPX (compilacion con `GGML_HIP=ON`, `GPU_TARGETS=gfx1151`), y Lemonade (Super Roc 0.26.6) para el rendimiento medido. El llama.cpp estandar no puede cargar estos archivos.
- Decodificacion especulativa: requiere el cabezal MTP de kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF y los parches `qwen4exp-mtp-graph.patch` y `qwen4exp-qsa-checkpoint-fix.patch`.
- Latencia y throughput: ver seccion de benchmarks (86,5 tok/s de generacion, 2.171 tok/s de prompt processing).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (cuantizaciones GGUF de modelos Qwen de ~177B para GPUs AMD, u otras cuantizaciones del mismo modelo base). La model card menciona otros builds de la misma familia (Uncensored FAST imatrix, STRIX_LEAN imatrix) y cabezales MTP, pero no ofrece comparativas con modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF | ~176,9B | no disponible | 86,5 tok/s gen (Strix Halo) | qwen-community-1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (kingjones30/ROCmFPX) con soporte de la arquitectura `qwen4exp` y los tipos de tensor ROCmFP4; el llama.cpp estandar no carga estos archivos.
- Es necesario aplicar los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph.patch` (si se usa decodificacion especulativa) antes de compilar; el parche MTP se actualizo el 2026-09-17 porque la version anterior no compilaba.
- Con ROCm 10.2 el procesamiento de prompt es aproximadamente un 8% inferior; se recomienda ROCm 7.13 hasta que se corrija.
- El rendimiento publicado corresponde a Strix Halo (gfx1151); en otras GPUs AMD (RDNA 3, RDNA 4) el soporte es preview y no hay velocidades publicadas. En GPUs con menos memoria que el modelo, parte de las capas se descargan a memoria del sistema con perdida de velocidad.
- La decodificacion especulativa con `--spec-draft-n-max 4` degrada el rendimiento en codigo (−10%) y resumen de documento largo (−14%) con baja aceptacion; se recomienda `--spec-draft-n-max 1`.
- `-np 1` es obligatorio con `draft-mtp`.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse antes de desplegar en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la informacion proporcionada.
- El modelo base es Qwen3.8-Flash-Next; cualquier limitacion de ese modelo aplica a esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork ROCmFPX (runtime requerido): https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Cabezales MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- AMD Preview 1 (otras GPUs AMD): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
