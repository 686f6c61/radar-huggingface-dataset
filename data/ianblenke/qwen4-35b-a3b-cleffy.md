# ianblenke/qwen4-35b-a3b-cleffy

## Resumen

qwen4-35b-a3b-cleffy es un modelo de decisión estructurada creado por el desarrollador ianblenke sobre el backbone Qwen/Qwen4-35B-A3B. A diferencia de un modelo generativo al uso, recibe un registro de texto junto con un esquema de preguntas tipadas (choice, score, yes/no) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta, sin generación de texto libre ni parseo de salidas. Sigue el diseño publicado por Cloudflare para Clef: un LoRA sobre el backbone más una pequeña cabeza conjunta de esquema que lee los estados ocultos finales del modelo base.

El modelo fue destilado a partir de los modelos Clef de Qwen3.8-27B publicados por Cloudflare, donde Clef-flash etiquetó cada registro de entrenamiento y Clef volvió a etiquetar los casos inciertos. No es un Clef oficial ni está afiliado a Cloudflare. Se publican únicamente el LoRA y la cabeza (no el backbone Qwen4), con licencia Apache-2.0, en inglés y orientado a tareas de clasificación, extracción estructurada y calibración.

Es relevante ahora porque ofrece una alternativa determinista y calibrada a la generación de texto para decisiones discretas sobre registros de texto: elimina el parseo de salidas, reduce la latencia a un solo paso y proporciona probabilidades comparables entre opciones. La release principal es la v1 (solo texto); el repositorio incluye además carpetas v2 (con entrada de imagen), v3 (etiquetas Clef-2) y v4 (respuestas conocidas amplias, leídas dos veces).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y cabeza conjunta de esquema (Clef-style) sobre Qwen4-35B-A3B; LoRA en capas 25 a 39 |
| Parametros totales | Backbone no disponible (el repositorio solo publica adaptador y cabeza); cabeza 109M + LoRA 115M (fp32) |
| Parametros activos | No disponible (el nombre del backbone sugiere A3B, pero no se detalla en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptador LoRA en f16 para backbones GGUF que fusionan pesos de atención lineal como attn_qkv_gate); backbone en bf16 o cuantizaciones de terceros (p. ej. Unsloth UD-IQ4_XS) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (joint_head, lora, peft/adapter_model), GGUF (cleffy-lora-merged-f16.gguf) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Clef: un LoRA de rango 256 y alpha 256 aplicado sobre las capas 25 a 39 del backbone Qwen4-35B-A3B (115M parámetros en fp32) y una cabeza conjunta de esquema de 109M parámetros (fp32) redimensionada a la dimensión oculta de 2048 del backbone. La cabeza lee los estados ocultos finales y emite logits por cada opción de cada pregunta del esquema. El código incluye `joint_schema_model.py` de Cloudflare sin modificar y el encoding de registros, batching y loaders propios en la carpeta `cleffy/`.

El entrenamiento se realizó por destilación: Clef-flash etiquetó todos los registros y Clef reetiquetó los inciertos. Los datasets citados incluyen PolyAI/banking77, clinc/clinc_oos, tasksource/procedural-typed-decisions, n4ze3m/typed-decisions-synth, helmo/synthetic-typed-decisions, tasksource/tasksource-jev-typed-decisions y Team-ACE/ToolACE. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO. Se incluye un archivo `temperatures.json` con temperaturas por familia y los resultados del ajuste de calibración. Las variantes v2, v3 y v4 amplían el entrenamiento (imágenes sintéticas, etiquetas Clef-2 y respuestas conocidas de 341 fuentes públicas, respectivamente), pero la release principal (v1) es solo texto.

## Capacidades

- Decisión estructurada sobre registros de texto: devuelve una probabilidad por cada opción permitida de preguntas de tipo choice, score y yes/no en un solo forward pass.
- Sin generación de texto libre ni parseo de salida: la salida es directamente utilizable como vector de probabilidades.
- Calibración por familia mediante temperaturas ajustadas (`temperatures.json`).
- Clasificación de intenciones y etiquetado de texto corto en inglés.
- Soporte de preguntas múltiples en un mismo esquema (joint schema head).
- No incluye tool calling generativo, razonamiento multi-paso ni capacidades de agente en el sentido habitual de un LLM.
- Solo texto en la v1; la v2 añade entrada de imagen (pantallas UI sintéticas, formas renderizadas, texto renderizado), sin GGUF para v2.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente y un esquema con las categorías de intención, el modelo devuelve la probabilidad de cada categoría en un solo paso, lo que permite umbrales de confianza y derivación automática a humanos cuando la probabilidad es baja.
- Clasificación de intenciones en asistentes conversacionales: integrado como capa de decisión previa a la respuesta, con esquemas de choice y yes/no para decidir qué flujo activar sin generar texto intermedio.
- Extracción de campos estructurados de formularios y correos: esquemas de preguntas yes/no y score para determinar la presencia y el valor de campos concretos en inglés.
- Moderación y etiquetado de contenido: esquemas con varias preguntas binarias evaluadas conjuntamente sobre el mismo registro, con probabilidades calibradas comparables entre categorías.
- Evaluación de calidad de datos: uso de preguntas de score para puntuar registros de texto de forma consistente y reproducible, con temperaturas por familia para calibrar.
- Filtrado previo en pipelines de datos: descarte de registros que no cumplen criterios definidos como esquema, aprovechando la ausencia de generación y el bajo coste por registro.
- Análisis de pantallas e imágenes (solo v2): clasificación de pantallas UI sintéticas y formas renderizadas con alta precisión reportada (100 % en pantallas UI sintéticas), útil para prototipos de automatización de interfaz.

## Benchmarks y rendimiento

Resultados reportados frente a su profesor Clef-flash en cuatro tareas públicas (500 ítems cada una): el modelo queda a entre 0,4 y 4,2 puntos de exactitud del profesor y a 0,02 de su error de calibración (ECE). No cumple el criterio propio del autor (3 puntos de exactitud y 0,02 de ECE): falla en Banking77 por 0,6 / 1,2 puntos y en la variante con alias de AG News por 0,2 puntos. En un conjunto de registros de decisión del mundo real producidos por otro profesor, queda a la par de los profesores.

Resultados de la variante v2 sobre imágenes (exactitud en %):

| Tarea | v2 | Clef-flash | Clef |
|---|---|---|---|
| Pantallas UI sintéticas | 100.0 | 99.0 | 100.0 |
| Formas sintéticas | 87.7 | 79.3 | 82.7 |
| Banking77 como imagen | 94.0 | 96.4 | 95.6 |
| CLINC150 como imagen | 94.4 | 98.0 | 96.8 |
| AG News como imagen | 85.2 | 89.2 | 90.0 |
| Emotion como imagen | 50.0 | 57.6 | 56.8 |

Resultados de la variante v4: Decision Index muestra de 49,6 a 61,4; fuentes de tareas nunca entrenadas del 76,3 % al 84,9 %; listas de herramientas o comprobaciones totalmente correctas del 50,6 % al 77,3 %. No se publican resultados detallados por tarea de la v1 (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El backbone Qwen/Qwen4-35B-A3B en bf16 ocupa aproximadamente 70 GB; las tablas de embedding n-gram permanecen en RAM del host y el resto cabe en una sola GPU.
- La cabeza (109M, fp32) y el LoRA (115M, fp32) suman menos de 1 GB adicional.
- La v1 con backbone bf16 requiere una GPU de clase A100 80 GB o H100 80 GB; con cuantizaciones GGUF de terceros (p. ej. UD-IQ4_XS) puede reducirse el requisito, pero no se publica un cálculo de VRAM.
- No se reportan requisitos para consumer GPU en la información disponible.
- Opciones de despliegue: transformers con `Qwen4MoeForConditionalGeneration`, peft, safetensors, tiktoken y `trust_remote_code=True` para el tokenizador; llama.cpp mediante adaptador GGUF para backbones que fusionan pesos de atención lineal como `attn_qkv_gate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-cleffy (v1) | LoRA 115M + cabeza 109M sobre Qwen4-35B-A3B | No disponible | A 0,4-4,2 pts de Clef-flash en 4 tareas; falla el criterio propio en Banking77 y AG News con alias | Apache-2.0 | Hugging Face (adaptador y cabeza; backbone no incluido) |
| Clef (Cloudflare) | No disponible | No disponible | Profesor: referencia en las tareas reportadas | No disponible | Hugging Face (Cloudflare/clef) |
| Clef-flash | No disponible | No disponible | Profesor: referencia en las tareas reportadas | No disponible | Hugging Face (Cloudflare/clef) |

## Limitaciones y advertencias

- No cumple el criterio de aceptación propio del autor: falla por 0,6 / 1,2 puntos en Banking77 y por 0,2 puntos en la variante con alias de AG News frente a Clef-flash.
- Solo texto en la v1; la entrada de imágenes requiere la carpeta v2, que no tiene adaptador GGUF y cuyos datos de imagen son sintéticos: capturas reales y fotos no están probadas.
- Solo inglés.
- No está afiliado a Cloudflare ni es un Clef oficial.
- Solo se publican el LoRA y la cabeza: es obligatorio descargar el backbone Qwen/Qwen4-35B-A3B por separado.
- La carga mediante PEFT no se probó; se verificó equivalencia tensor a tensor con el formato nativo y llama.cpp aceptó el adaptador convertido.
- La v4 es demasiado conservadora en preguntas de tipo "seleccionar todo lo que aplique" con varias respuestas correctas, duplica los tokens de entrada y su conjunto de entrenamiento tiene licencias mixtas.
- La v3 está peor calibrada en AG News y Emotion y sigue 2-4 puntos por detrás de Clef-2 en texto público.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden ser poco fiables fuera de las familias de tareas entrenadas; se dispone de temperaturas de calibración por familia.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ianblenke/qwen4-35b-a3b-cleffy
- Repositorio de código, scripts de evaluación y resultados: https://github.com/ianblenke/qwen4-35b-a3b-cleffy
- Clef de Cloudflare: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
