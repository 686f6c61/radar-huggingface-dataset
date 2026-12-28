# heresy-org/Qwen3.8-27B-SCA-heresy-LoRA

## Resumen

`heresy-org/Qwen3.8-27B-SCA-heresy-LoRA` es un ajuste fino derivado de `Qwen/Qwen3.8-27B` en el que se ha aplicado una tecnica de "abliteracion" denominada Sparse Column Abliteration (SCA) mediante la herramienta Heretic v2.2.0.dev0, con el objetivo de eliminar el comportamiento de rechazo (censura) del modelo original. Lo publica la organizacion `heresy-org` y se distribuye con licencia Apache 2.0. Aunque el nombre indica "LoRA", el repositorio aparece catalogado como el modelo base ajustado (`base_model:finetune`) en formato transformers/safetensors.

El modelo base Qwen3.8-27B es un modelo denso de 27.000 millones de parametros con arquitectura causal de lenguaje y codificador de vision, con 64 capas y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. La ficha del autor del modelo base destaca mejoras en programacion, tareas profesionales, investigacion y tareas agenticas de largo alcance, asi como soporte nativo de comprension de imagen y video.

La relevancia de esta variante en particular radica en que reduce los rechazos de 101/101 (modelo original) a 2/101, con una divergencia KL de 0,0461 respecto al modelo original, segun los datos aportados por el autor. Es, por tanto, un modelo orientado a casos de uso donde el filtrado de contenido del modelo alineado resulta limitante, a costa de una perdida de fidelidad mesurable frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; layout hibrido Gated DeltaNet (atencion lineal) y Gated Attention; MTP (Multi-Token Prediction) entrenado en multiples pasos |
| Parametros totales | 27B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativa; extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible (el repositorio no publica variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Parametros estructurales adicionales del modelo base: dimension oculta 5120; embeddings de tokens 248.320 (con padding); 64 capas; FFN con dimension intermedia 17.408; Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimension de cabeza 128); Gated Attention con 24 cabezas Q y 4 KV (dimension de cabeza 256, RoPE de dimension 64).

## Arquitectura y entrenamiento

El modelo base combina atencion lineal (Gated DeltaNet) con atencion clasica con compuertas (Gated Attention) en un patron repetido de 16 bloques: `3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)`. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo la calidad atencional, y se complementa con entrenamiento en prediccion multi-token (MTP). Ademas incorpora un codificador de vision para entrada de imagen y video, por lo que la tarea declarada es `image-text-to-text`.

Sobre esta base, la variante de `heresy-org` aplica Sparse Column Abliteration con los parametros declarados: policy `benign-aware`, `window_lo` 0,38, `window_hi` 1,00, `fraction` 0,0103, `alpha` 21,26, `window_start` 24, `window_end` 64, `column_budget` 15.551 y `columns_selected` 10.297. Se trata, por tanto, de una modificacion selectiva de columnas en un rango de capas concretas (24 a 64) y no de un reentrenamiento completo. No se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento (etiquetas think) activado por defecto y desactivable por peticion.
- Control ajustable de profundidad de razonamiento mediante `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking`.
- Programacion y tareas tecnicas: el autor declara mejoras en codigo, trabajo profesional e investigacion.
- Comprension nativa de imagen y video, incluidos diagramas STEM, documentos y videos de duracion de horas.
- Ejecucion agentica con planificacion autonoma y gestion de feedback del entorno, orientada a completar tareas de extremo a extremo.
- Compatibilidad con distintos harness y herramientas de desarrollo populares.
- Comportamiento "decensored": reduccion muy fuerte de rechazos ante peticiones (2/101 rechazos frente a 101/101 del modelo original).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Procesos agenticos de largo alcance: con 262.144 tokens de contexto nativo y capacidad de seguir feedback del entorno, el modelo puede encadenar decenas de pasos sobre repositorios, documentos o entornos de ejecucion sin perder el hilo.
- Analisis de documentos y videos extensos: la ventana de contexto y el codificador de vision permiten procesar informes, diagramas y videos de larga duracion en una sola pasada, util en auditoria tecnica o investigacion.
- Generacion y refactorizacion de codigo en pipelines internos: el modelo base esta orientado a programacion y puede integrarse en flujos de CI/CD o asistentes de IDE donde no se desee filtrado de contenido por politicas del modelo original.
- Redaccion creativa y de ficcion sin restricciones: la supresion del comportamiento de rechazo lo hace adecuado para narrativa, guion o contenido sensible donde el modelo original bloquearia peticiones legitimas.
- Investigacion en seguridad y alineacion: como variante "abliterated" con metricas de rechazo y divergencia KL publicadas, sirve para estudiar efectos de la ablacion selectiva sobre el comportamiento y el rendimiento.
- Evaluacion comparativa de tecnicas de des-censura: los parametros SCA documentados permiten reproducir experimentalmente la intervencion y medir su impacto en benchmarks.
- Asistentes tecnicos en dominios regulados internos: en entornos corporativos con politicas propias de uso, puede desplegarse como modelo local sin depender de APIs externas.

## Benchmarks y rendimiento

Metricas declaradas por el autor (variante frente al modelo original):

| Metrica | Este modelo | Qwen/Qwen3.8-27B |
|---|---|---|
| Rechazos | 2/101 | 101/101 |
| Divergencia KL | 0,0461 | 0 (por definicion) |

La model card del modelo base incluye tablas comparativas frente a Qwen3.6-27B, Qwen3.7-Plus y Muse Glimmer-30B, pero los valores concretos de MMLU, HumanEval, GSM8K u otros benchmarks no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en inferencia con pesos en bf16/fp16: aproximadamente 54-60 GB solo para pesos, mas overhead de KV cache y activaciones; con cuantizacion a 8 bits baja a unos 27-30 GB y a 4 bits a unos 14-16 GB (estimaciones basadas en el tamano de 27B; no publicadas por el autor).
- La ventana de contexto de 262.144 tokens incrementa de forma muy significativa el consumo de KV cache, por lo que el contexto largo exige GPU de clase servidor.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o B200 para bf16 con contexto largo; configuraciones multi-GPU o cuantizacion para contextos intermedios.
- GPU de consumo: no cabe en bf16 en RTX 4090 (24 GB); con cuantizacion 4 bits y contextos reducidos puede ser viable en RTX 4090, RTX 5090 o A6000 48 GB.
- Opciones de despliegue: los artefactos se declaran compatibles con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se menciona soporte GGUF/llama.cpp para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `heresy-org/Qwen3.8-27B-SCA-heresy-LoRA` | 27B densos | 262.144 (hasta 1.000.000) | 2/101 rechazos; KL 0,0461 frente al original | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.8-27B` | 27B densos | 262.144 (hasta 1.000.000) | 101/101 rechazos; rendimiento base | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen3.6-27B | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ablacion reduce los rechazos pero introduce una divergencia KL de 0,0461 frente al original, lo que implica cambios no nulos en la distribucion de salida y, en principio, degradacion potencial en tareas alineadas (no medida en los datos proporcionados).
- Un comportamiento "uncensored" implica que el modelo puede generar contenido que los modelos alineados rechazan; la responsabilidad de filtrado y de cumplimiento normativo recae en quien despliega el modelo.
- No se dispone de datos de idiomas soportados ni de evaluacion especifica en castellano, por lo que el rendimiento multilingue debe verificarse en caso de uso real.
- No se han publicado variantes cuantizadas (GGUF, AWQ, GPTQ) para esta variante concreta, lo que complica el despliegue en hardware de consumo.
- El repositorio figura con 0 descargas, 0 likes y un tamano declarado de 0,0 GB, lo que sugiere que el contenido puede no estar completamente subido o que la variante no ha sido validada por la comunidad; conviene verificar la integridad de los archivos antes de usarla en produccion.
- El nombre del repositorio menciona LoRA, pero el pipeline y la etiqueta de modelo base apuntan a un modelo ajustado completo; no se detalla en la informacion disponible si existen pesos de adaptador separados ni como cargarlos.
- No se proporcionan datos sobre sesgos, evaluaciones de seguridad independientes ni latencias medidas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto Heretic (herramienta de ablacion): https://heretic-project.org
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Resultados de busqueda web: los resultados obtenidos corresponden a articulos enciclopedicos sobre el termino "heresy" (Wikipedia, Britannica, Larousse) y a una marca de ropa con ese nombre, sin relacion tecnica con el modelo.
