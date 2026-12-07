# AntWarrior2325/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino supervisado (LoRA fusionado) del modelo `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario AntWarrior2325. No es un modelo de propósito general: está entrenado específicamente para una única tarea de compactación de contexto (context compaction) dentro de la arena `ctx_compress-3b-120k-dec` de Microtensor (Bittensor SN129). El modelo lee una sesión de agente de programación de hasta unos 120.000 tokens y produce un resumen estructurado de nueve encabezados.

La relevancia de este modelo es acotada y muy específica: sirve como artefacto de referencia para esa competición concreta, servido con el motor vLLM fijado por la arena en bf16 y decodificación voraz. Con 3.191.396.096 parámetros y un repositorio de 6,4 GB en safetensors bf16, no está pensado para chat, tool calling ni ninguna otra tarea; fuera de sesiones largas de agente de código su comportamiento es, como mucho, el del modelo base.

Arquitectura híbrida heredada del base (etiqueta `granitemoehybrid`), con atención y capas Mamba, sobre la que se aplicó LoRA de rango 64 en módulos de atención y Mamba. La licencia es `microtensor-submission`, sujeta a los términos de Microtensor, lo que condiciona fuertemente su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (atención + Mamba), etiqueta `granitemoehybrid`, derivada de `ibm-granite/granite-4.0-h-micro` |
| Parametros totales | 3.191.396.096 (3,19 B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 122.880 tokens de entrada (límite de la arena); entrenado hasta ese tope |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (otros; enlace a términos de Microtensor) |
| Formato de pesos | safetensors (bf16), cargable con `AutoModelForCausalLM` |
| Modelo base | `ibm-granite/granite-4.0-h-micro` (revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde`, Apache 2.0) |
| Metodo de ajuste | LoRA SFT, rango 64, alpha 128, dropout 0, fusionado con `merge_and_unload` |
| Modulos LoRA | 88 módulos: q_proj, k_proj, v_proj, o_proj y Mamba in_proj/out_proj |
| Tokenizador y plantilla de chat | Sin cambios respecto al base |

## Arquitectura y entrenamiento

El modelo parte de `granite-4.0-h-micro`, una arquitectura híbrida que combina bloques de atención con bloques Mamba (de ahí la etiqueta `granitemoehybrid`). Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 64 y alpha 128, sin dropout, sobre 88 módulos que cubren las proyecciones de atención (q, k, v, o) y las proyecciones de entrada y salida de Mamba. Los adaptadores se fusionaron en los pesos base y se guardaron como safetensors en bf16. El optimizador fue AdamW con lr 0,0001, 20 pasos de calentamiento y decaimiento lineal hasta 0,1 del lr, un ejemplo por actualización, sin recorte de gradiente y semilla 0.

El entrenamiento usó el dataset `microtensor-io/ctx-compress-3b-120k` (revisión `2d574cba39a1ca4ac0c5c29174dde94e047bbd24`): 3.932 filas y 2.080.545 tokens supervisados, en una única ejecución (`d7d003b1e78b`) de 3.932 actualizaciones sin ejemplos omitidos. Cada ejemplo tiene el formato de petición de la arena: la instrucción de compactación como mensaje de sistema y la sesión dentro de etiquetas `session` como mensaje de usuario; la completación es el resumen de nueve encabezados construido por los generadores deterministas del manifiesto (`train_hid18_full_v1`), seguido del token de fin de texto. La pérdida se calcula solo sobre la completación. Las filas provienen de licencias diversas (CC-BY-4.0: 464; ODC-BY-1.0: 1.356; apache-2.0: 155; MIT: 212; BSD-3: 115; BSD-2: 7; CC0: 1; términos del dataset Microtensor: 83) y de datos generados localmente (494 filas con el generador público de la arena y 500 con `sn129/hidgen.py`). Se exige atribución a Open-SWE-Traces (NVIDIA), SWE-chat (SALT-NLP) y CoderForge-Preview (Together AI), entre otros.

## Capacidades

- Compactación de sesiones de agente de programación: lee una sesión de hasta unos 120.000 tokens y emite un resumen estructurado de nueve encabezados.
- Manejo de contexto muy largo: entrenado explícitamente hasta el tope de 122.880 tokens de entrada de la arena.
- Procesamiento de trazas de agente con comandos, rutas, errores y símbolos de código dentro de la sesión.
- Generación determinista bajo decodificación voraz (el modo de servicio previsto).
- No soporta tool calling ni function calling de forma entrenada.
- No soporta razonamiento multi-paso como agente autónomo; solo resume.
- Capacidades multilingües: no disponibles (no evaluadas ni declaradas).
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Compactación de contexto en agentes de código: el modelo se integra en el bucle de un agente de programación para condensar sesiones largas (hasta ~120k tokens) en un resumen de nueve encabezados, permitiendo continuar la conversación sin desbordar la ventana del modelo principal. Es su uso previsto y el único para el que fue entrenado.
- Evaluación y participación en la arena Microtensor SN129: sirve como submission de referencia para la tarea `ctx_compress-3b-120k-dec`, servida con vLLM en bf16 y decodificación voraz.
- Investigación sobre compactación de contexto: permite estudiar cómo se comporta un modelo de 3,19 B ajustado específicamente para resumir trazas de agente, comparándolo con el base sin ajustar.
- Reproducción de pipelines de resumen estructurado: el formato de nueve encabezados y la construcción determinista de objetivos facilitan reproducir el proceso de etiquetado y evaluar la fidelidad del resumen.
- Generación de resúmenes de trazas para auditoría: en un entorno controlado, puede producir borradores de resumen de sesiones de desarrollo para revisión humana, siempre verificando archivos, errores y símbolos citados.
- Base para experimentos de ajuste con LoRA: al estar fusionado y documentado el proceso (rango, módulos, hiperparámetros), sirve como punto de partida reproducible para nuevas variantes de compactación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para pesos, más caché KV y activaciones; con contexto de 120k tokens la memoria de caché KV crece de forma significativa y exige GPUs de gama alta.
- GPU recomendadas: para el contexto máximo de la arena (122.880 tokens) se necesita una GPU con memoria amplia (A100 80 GB, H100, o varias GPUs); para contextos cortos, una RTX 4090 de 24 GB puede ser suficiente en bf16.
- Cabe en GPU de consumo: sí para contextos moderados en bf16 (por ejemplo, RTX 4090); no para el contexto completo de 120k sin cuantización o reparto entre GPUs.
- Opciones de despliegue: vLLM (motor fijado por la arena, en bf16 y decodificación voraz); otras opciones no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | hasta 122.880 tokens de entrada | Compactación de sesiones de agente | `microtensor-submission` | Hugging Face (0 descargas) |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la información | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face (IBM) |
| Alternativas específicas de compactación de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado: no fue entrenado ni evaluado para chat, tool calling ni otras tareas; fuera de sesiones largas de agente de código su comportamiento es, como mucho, el del base.
- Riesgo de omisión o invención: puede omitir o inventar archivos, errores y símbolos en los resúmenes; deben verificarse antes de confiar en ellos.
- Límite de contexto: no se entrenó con sesiones superiores a 122.880 tokens de entrada.
- Licencia restrictiva: `microtensor-submission`, sujeta a los términos de Microtensor; el uso comercial queda condicionado por dichos términos y por las atribuciones exigidas por las licencias del dataset (CC-BY-4.0, ODC-BY-1.0, Apache 2.0, MIT, BSD, CC0).
- Idiomas: no declarados ni evaluados; el rendimiento multilingüe es incierto.
- Sesgos: no documentados en la información disponible.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día; sin benchmarks publicados.
- Dependencia del entorno: el uso previsto asume el motor vLLM fijado por la arena, bf16 y decodificación voraz; otros regímenes de decodificación no están validados.

## Enlaces

- Hugging Face: https://huggingface.co/AntWarrior2325/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Open-SWE-Traces (NVIDIA): https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- SWE-chat (SALT-NLP): https://huggingface.co/datasets/SALT-NLP/SWE-chat
- Licencia ODC-BY-1.0: https://opendatacommons.org/licenses/by/1-0/
- CoderForge-Preview (Together AI): https://huggingface.co/datasets/togethercomputer/CoderForge-Preview
