# ke1rro/qwen3-4b-uk-gec-lora

## Resumen

El adaptador `ke1rro/qwen3-4b-uk-gec-lora` es un LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` para correccion gramatical de documentos completos en ucraniano (Ukrainian Grammatical Error Correction, tarea UCU NLP 2026). Lo publica el usuario `ke1rro` en Hugging Face bajo licencia Apache 2.0, con un tamano de repositorio de 0,1 GB y 33.030.144 parametros entrenables sobre los 4.055.498.240 del modelo base (un 0,8145 %).

El modelo resuelve un problema concreto: detectar y corregir errores gramaticales, ortograficos y de estilo en textos ucranianos de longitud de documento, generando ediciones a nivel de token que se evaluan con la metrica oficial de micro-F1 a nivel de edicion. Su relevancia radica en que parte de un modelo instructivo moderno de 4B parametros con etiquetas think, lo que permite aplicar tecnicas de razonamiento ligero al proceso de correccion sin necesidad de entrenar un modelo desde cero.

Al ser un adaptador LoRA, no es un modelo autonomo: requiere cargar el base `Qwen3-4B-Instruct-2507` (revision `cdbee75f17c01a7cc42f958dc650907174af0554`) y aplicar el adaptador mediante `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) + adaptador LoRA PEFT |
| Parametros totales | 4.055.498.240 en el modelo base; 33.030.144 entrenables en el adaptador (0,8145 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento filtro ejemplos a `max_tokens=4096`) |
| Tipos de cuantizacion | no disponible (entrenado en `bfloat16`; el adaptador admite cuantizacion del base, pero no se documenta) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Apache 2.0 (datos derivados de UA-GEC bajo CC BY 4.0) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4B parametros con modo instructivo y etiquetas think. La configuracion LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `bias="none"`, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, atencion completa y capas MLP del bloque transformer.

El entrenamiento se realizo sobre un split de 1.290 documentos de entrenamiento y 128 de validacion (`seed=42`) extraido del conjunto `ua_gec_only` de 1.418 documentos (1.167 ejemplos retenidos dentro de `max_tokens=4096`). Se ejecuto en una NVIDIA A100-SXM4-40GB durante 2 epocas (292 pasos de optimizador), con tamano de batch efectivo 8 (`per_device_train_batch_size=2`, `gradient_accumulation_steps=4`), `learning_rate=1e-4`, scheduler coseno con `warmup_ratio=0.03`, `adamw_torch`, `weight_decay=0.01`, `max_grad_norm=1.0` y `group_by_length=True`. El checkpoint seleccionado es `checkpoint-292` (final de la epoca 2). No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares de texto con errores y texto corregido.

## Capacidades

- Correccion gramatical de documentos completos en ucraniano (GEC), con ediciones a nivel de token evaluadas mediante micro-F1 de edicion.
- Generacion de texto conversacional y modo instructivo heredados del base Qwen3-4B-Instruct-2507.
- Razonamiento con etiquetas think (modo thinking del modelo base), aprovechable para tareas de correccion que requieren analisis previo.
- Soporte de tool calling y function calling heredado del base (no verificado de forma especifica en el adaptador).
- Capacidades multilingues limitadas al ucraniano en la tarea objetivo; el base soporta mas idiomas, pero el adaptador esta especializado en `uk`.
- No se documentan capacidades de vision, audio ni agentes multi-paso especificas del adaptador.

## Casos de uso

- Correccion editorial de articulos y noticias en ucraniano: el modelo procesa documentos completos de hasta ~4.096 tokens y devuelve el texto corregido, adecuado para redacciones que publican contenido en ucraniano y necesitan revision ortografica y gramatical automatizada antes de publicar.
- Revision de tesis y trabajos academicos: el adaptador puede aplicarse a capitulos completos para detectar errores de concordancia, puntuacion y estilo en textos largos, gracias a que el entrenamiento se filtro a `max_tokens=4096`.
- Preprocesado de corpus para entrenamiento de modelos: en pipelines de NLP en ucraniano, el adaptador normaliza textos ruidosos (comentarios, foros, transcripciones) antes de alimentar un corpus de entrenamiento.
- Localizacion de contenido: empresas que traducen o generan contenido en ucraniano pueden pasar la salida por el adaptador para corregir errores introducidos en el proceso de generacion o traduccion automatica.
- Moderacion y limpieza de contenido generado por usuarios: foros y plataformas ucranianas pueden corregir automaticamente publicaciones antes de mostrarlas, reduciendo errores visibles sin intervencion humana.
- Evaluacion comparativa de sistemas GEC: el adaptador sirve como linea base reproducible (F1 de edicion 0,5585 en validacion con beam 2) para comparar con otros sistemas de correccion gramatical en ucraniano.
- Integracion en editores y correctores: mediante `transformers` + `peft`, puede embeberse en un servicio de correccion bajo demanda para editores de texto o extensiones de navegador orientadas al ucraniano.

## Benchmarks y rendimiento

Resultados de validacion sobre 128 documentos con la metrica oficial de micro-F1 a nivel de edicion:

| Experimento | Edit F1 | Precision | Recall | TP | FP | FN |
|---|---:|---:|---:|---:|---:|---:|
| Pretrained (greedy) | 0,3775 | 0,3909 | 0,3649 | 643 | 1002 | 1119 |
| LoRA Epoca 1 (greedy) | 0,5254 | 0,7031 | 0,4194 | 739 | 312 | 1023 |
| LoRA Epoca 2 (greedy) | 0,5493 | 0,6950 | 0,4540 | 800 | 351 | 962 |
| LoRA Epoca 2 (beam 2) | 0,5585 | 0,7253 | 0,4540 | 800 | 303 | 962 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 4.055.498.240 parametros en `bfloat16`, lo que implica aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache. El adaptador anade 33 millones de parametros (unos 66 MB en `bfloat16`).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA A100-SXM4-40GB; para inferencia en `bfloat16` se recomienda una GPU con al menos 10-12 GB de VRAM (RTX 3080 12 GB, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en `bfloat16`; con cuantizacion del base (no documentada en la ficha) cabria en GPUs de 8 GB.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), y en principio vLLM, TGI o llama.cpp si se fusiona el adaptador con el base y se convierte a GGUF, aunque no se documenta ningun flujo de despliegue alternativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El script de inferencia documentado usa `batch-size 4` y estrategia `beam_2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GEC ucraniano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ke1rro/qwen3-4b-uk-gec-lora` | 4B (base) + 33M LoRA | no disponible (~4.096 en entrenamiento) | Edit F1 0,5585 (beam 2) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (base sin adaptador) | 4B | no disponible | Edit F1 0,3775 (greedy, pretrained) | Apache 2.0 | Hugging Face |
| Otros sistemas GEC para ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros adaptadores GEC en ucraniano en la informacion proporcionada. La unica comparacion directa es con el modelo base sin adaptador, donde el LoRA mejora el Edit F1 de 0,3775 a 0,5585 (ganancia de +0,181).

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para ucraniano; su uso en otros idiomas puede degradar la calidad respecto al base.
- El conjunto de entrenamiento es pequeno (1.290 documentos, 1.167 ejemplos retenidos), por lo que el modelo puede no generalizar bien a dominios o estilos muy distintos de UA-GEC.
- Riesgo de alucinacion: como cualquier modelo generativo, puede introducir cambios no solicitados o inventar texto al corregir; conviene validar la salida en produccion.
- La evaluacion se limita a un split de validacion de 128 documentos; no hay datos de test publico ni comparativa con sistemas externos.
- El Recall es bajo (0,4540), lo que indica que el modelo deja sin corregir mas de la mitad de las ediciones necesarias; la precision es mayor (0,7253), por lo que tiende a ser conservador.
- Requiere cargar el modelo base de 4B parametros, por lo que no es un modelo autonomo y consume los recursos del base.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivados de UA-GEC estan bajo CC BY 4.0, lo que exige atribucion.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ke1rro/qwen3-4b-uk-gec-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`)
- Dataset UA-GEC (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Repositorio del proyecto con `inference.py` (referenciado en la model card, sin URL directa en la informacion proporcionada)
