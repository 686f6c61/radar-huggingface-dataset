# maximuspowers/muat-study47-qwen2.5-32b-dense-a

## Resumen

`muat-study47-qwen2.5-32b-dense-a` es un checkpoint derivado de Qwen2.5-32B publicado por el usuario `maximuspowers` en Hugging Face. Segun la model card, se trata de un "behavioral edit checkpoint" de forma identica al modelo base ("same-shape dense"), es decir, una modificacion de pesos que conserva la arquitectura y las dimensiones originales del Qwen2.5-32B en lugar de anadir capas o modulos adicionales. El checkpoint pertenece al "Study 47" del repositorio `maximus-powers/muat`, un proyecto de investigacion sobre edicion de comportamiento en modelos.

El modelo no es un lanzamiento nuevo de Qwen ni un fine-tuning convencional documentado con dataset y receta: es un artefacto experimental de investigacion. La model card es minima (dos lineas y un enlace al repositorio), por lo que no hay informacion sobre datos de entrenamiento, hiperparametros, evaluaciones ni licencia especifica. Su relevancia es acotada: sirve como muestra reproducible de una tecnica de edicion conductual sobre un modelo denso de 32.700 millones de parametros, no como modelo listo para produccion.

La ficha se redacta con la informacion disponible en el Hub y la model card; todo dato ausente se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-32B soporta 131.072 tokens, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 65,5 GB (21 archivos, 61,04 GiB segun la model card) |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2 en su variante densa de 32B, segun el tag `qwen2` y el recuento de 32.763.876.352 parametros. El checkpoint se describe como "same-shape dense behavioral edit": la edicion no altera la forma de los tensores ni introduce modulos nuevos, por lo que el grafo de computo es identico al del modelo base y los pesos son intercambiables a nivel de arquitectura.

No se dispone de informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO, SFT o cualquier otra etapa. El unico contexto es la referencia al repositorio `maximus-powers/muat` y a un "Study 47", que sugiere un experimento numerado dentro de una linea de investigacion sobre edicion de comportamiento. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-32B.
- Razonamiento y matematicas: capacidades esperables del base, pero no verificadas en este checkpoint.
- Generacion de codigo: esperable del base, no verificada.
- Tool calling / function calling: no documentado en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el base Qwen2.5 cubre varios idiomas, pero no hay confirmacion.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible; el tag `qwen2` apunta a un modelo de texto.

Advertencia: al ser un checkpoint de edicion conductual, el comportamiento puede diferir del Qwen2.5-32B original de formas no documentadas.

## Casos de uso

- Reproduccion de experimentos de edicion conductual: el checkpoint permite comparar la salida del modelo editado frente al Qwen2.5-32B original con la misma arquitectura, aislando el efecto de la edicion sin cambios de forma.
- Investigacion sobre alineacion y control de comportamiento: util como punto de partida para estudiar como una modificacion de pesos "same-shape" altera respuestas sin cambiar el numero de parametros.
- Evaluacion de tecnicas de edicion de modelos: sirve de sujeto de prueba en pipelines que miden deriva de capacidades tras una edicion.
- Analisis de artefactos de investigacion: permite inspeccionar diferencias de pesos frente al base para caracterizar la magnitud de la edicion.
- Docencia y divulgacion: ejemplo concreto de checkpoint derivado de un modelo denso de 32B con estructura de repo y metadatos publicos.
- Base para experimentos propios: al conservar la forma del Qwen2.5-32B, puede cargarse con las mismas herramientas que el base y servir de punto de partida para nuevas ediciones.

No se recomienda su uso en produccion, atencion al cliente ni generacion de codigo en entornos reales sin una evaluacion previa: no hay datos de calidad, seguridad ni licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 65,5 GB de pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 2 GPU de 80 GB o una GPU de 80 GB con cuantizacion.
- Cuantizacion a 8 bits: ~33 GB de pesos, cabe en una A100 40GB o H100 80GB con margen.
- Cuantizacion a 4 bits: ~16-18 GB de pesos, cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado.
- GPU recomendadas: H100 80GB, A100 80GB, A100 40GB (con cuantizacion), 2x RTX 4090 (con tensor parallelism o cuantizacion).
- Consumer GPU: si, en RTX 4090/3090 con cuantizacion 4 bits y contextos cortos; no en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI y llama.cpp (si se convierte a GGUF, no incluido en el repo); transformers con `device_map="auto"` y offload.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| muat-study47-qwen2.5-32b-dense-a | 32,8 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-32B (base) | 32,8 B | 131.072 tokens | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| Qwen2.5-32B-Instruct | 32,8 B | 131.072 tokens | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| Llama 3.1 70B | 70 B | 131.072 tokens | Llama 3.1 Community License | Ampliamente disponible |

La comparativa con el Qwen2.5-32B original es la mas relevante: misma forma y mismo numero de parametros, pero sin documentacion de cambios ni evaluaciones. La licencia del checkpoint derivado no esta declarada, lo que impide asumir la licencia Apache 2.0 del base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar el repositorio del autor antes de cualquier despliegue.
- Sin evaluaciones: no hay benchmarks ni pruebas de seguridad publicadas; el efecto de la edicion conductual es desconocido.
- Riesgo de alucinacion: no cuantificado; al ser un checkpoint editado, puede degradar capacidades del base de forma no documentada.
- Idiomas y contexto: no confirmados en este checkpoint; no asumir las capacidades del Qwen2.5-32B sin verificar.
- Artefacto de investigacion: 0 descargas y 0 likes; sin comunidad que lo valide.
- Model card minima: no hay receta de entrenamiento, datos ni hiperparametros, lo que impide reproducir la edicion.
- Repositorio de 65,5 GB: requiere almacenamiento y ancho de banda considerables para descargar y evaluar.
- No incluye formatos cuantizados ni GGUF; cualquier despliegue en consumer GPU exige conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/maximuspowers/muat-study47-qwen2.5-32b-dense-a
- Repositorio del proyecto: https://github.com/maximus-powers/muat
