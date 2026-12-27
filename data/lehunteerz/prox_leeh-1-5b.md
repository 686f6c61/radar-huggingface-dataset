# lehunteerz/prox_leeh-1.5b

## Resumen

Prox_leeh (1.5B) es un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario lehunteerz. Se trata de un asistente técnico orientado a portugués de Brasil (PT-BR) especializado en scripting para 3ds Max 2026+ con pymxs, Blender con bpy, Python (incluido PySide6/QSS), desarrollo web (Vue 3 Composition API, JavaScript, HTML/CSS, PHP/PDO/SQLite/REST), operaciones básicas de Git y CLI, y control de Android mediante ADB a través de herramientas MCP.

El modelo resuelve un nicho muy concreto: asistencia técnica local en portugués para flujos de trabajo de desarrollo y automatización 3D, con un dataset pequeño de 567 ejemplos JSONL y entrenamiento QLoRA en una GTX 1660 de 6 GB. Su relevancia radica en que demuestra un caso realista de ajuste fino doméstico y despliegue local vía Ollama con un modelo de 1.5B parámetros, aunque su alcance y calidad están estrictamente limitados por el tamaño del modelo y del dataset.

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct (transformer decoder-only con atención de contexto largo), sobre la que se aplica un adaptador LoRA (PEFT) de rango 8. El modelo se distribuye en formato PEFT y como cuantización GGUF Q8_0 para Ollama, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con LoRA/QLoRA (PEFT) |
| Parametros totales | 1.5B (no verificado en el recuento de parámetros del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5-Coder-1.5B-Instruct soporta hasta 32K; el ajuste se entrenó con max-len 1024) |
| Tipos de cuantizacion | GGUF Q8_0; adaptador LoRA en precisión original |
| Idiomas soportados | Portugués (PT-BR); hereda capacidades multilingües del base no documentadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atención causal estándar y capacidad de contexto largo. Sobre esa base se ha aplicado un adaptador LoRA/QLoRA mediante PEFT, con rango 8, alpha 16, dropout 0.05, longitud máxima de 1024 tokens y acumulación de gradientes de 8.

El entrenamiento se realizó en cuantización 4-bit nf4 con cómputo en float32 y gradient checkpointing, sobre una NVIDIA GTX 1660 de 6 GB en Windows. El dataset consta de 567 ejemplos JSONL en formato `messages` (system/user/assistant) en portugués de Brasil. Se ejecutaron 3 épocas con learning rate 5e-5, con una pérdida media que descendió de 2.0634 (época 1) a 1.7350 (época 2) y 1.6051 (época 3). No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

Destaca el enfoque de "visión por puente MCP": el modelo no es multimodal nativo, sino que consume texto extraído por herramientas externas como Tesseract (OCR) y Moondream2 (VQA) a través de un `vision-bridge`, así como el control de Android mediante `android-control`. El ajuste se exporta a GGUF Q8_0 (`prox_leeh-1.5b-q8_0.gguf`) con un `Modelfile.treinado` para su uso directo en Ollama.

## Capacidades

- Generación de texto técnico en portugués de Brasil (PT-BR) orientada a tareas de desarrollo.
- Asistencia en scripting para 3ds Max 2026+ / pymxs (foco principal del dataset): creación de scripts, automatización de escenas y operaciones comunes.
- Generación y automatización de scripts de Blender mediante `bpy`.
- Programación en Python, incluidas interfaces con PySide6/QSS, utilidades y manejo de errores.
- Desarrollo web: Vue 3 Composition API, JavaScript, HTML/CSS y backend con PHP/PDO/SQLite/REST.
- Operaciones básicas de Git y línea de comandos.
- Control de Android/ADB mediante integración con tooling MCP (`android-control`).
- Visión indirecta mediante puente MCP (`vision-bridge`) con OCR (Tesseract) y VQA (Moondream2); consume el texto extraído, no imagen en bruto.
- Conversación multi-turno en formato chat (`conversational`, `text-generation`).

## Casos de uso

- Automatización de escenas en 3ds Max: generación de scripts pymxs para crear objetos, aplicar modificadores y automatizar operaciones repetitivas de escena, aprovechando que es el dominio principal del dataset.
- Generación de scripts de Blender: creación de utilidades `bpy` para automatizar importaciones, renderizado o manipulación de escena en pipelines de arte 3D.
- Desarrollo de utilidades Python con interfaz: producción de código PySide6/QSS con manejo de errores para herramientas internas de escritorio.
- Soporte de backend web ligero: generación de código PHP con PDO, consultas a SQLite y definición de endpoints REST en portugués de Brasil.
- Asistenciafrontal de Vue 3: elaboración de componentes con Composition API, propiedades computadas y gestión de estado en aplicaciones pequeñas.
- Control remoto de Android: ejecución de comandos ADB y automatización de dispositivos a través de la integración MCP `android-control` en flujos de pruebas o soporte.
- Flujos con extracción visual: integración del `vision-bridge` (OCR con Tesseract y VQA con Moondream2) para que el modelo interprete texto extraído de capturas o documentos antes de generar código.
- Asistencia local offline en equipos con recursos limitados: despliegue vía Ollama en una máquina con GPU de 6 GB como la GTX 1660 usada en el entrenamiento.

## Benchmarks y rendimiento

El autor reporta una evaluación propia sobre 12 casos fijos con temperatura 0, con un resultado de 10/12 aciertos. Los casos superados fueron: `max-api`, `vue`, `sql`, `json`, `pyside`, `blender-bpy`, `vue-computed`, `sqlite-param`, `git-status` y `rest-codigo`. Los dos fallos corresponden a los casos de abstención: `abstencao` (función inexistente de 3ds Max) y `nao-inventar` (función inexistente de pymxs).

| Evaluación personalizada (12 casos, temperatura 0) | Resultado |
|---|---|
| Aciertos | 10 / 12 |
| Casos superados | max-api, vue, sql, json, pyside, blender-bpy, vue-computed, sqlite-param, git-status, rest-codigo |
| Casos fallidos | abstencao, nao-inventar |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial del autor; para un modelo de 1.5B en Q8_0 se sitúa en torno a 1.6–2 GB de pesos más overhead de contexto, aunque no se ha verificado en la documentación del repo.
- GPU recomendadas: el modelo se entrenó en una NVIDIA GTX 1660 de 6 GB, lo que indica que el despliegue en inferencia es viable en GPUs consumer de gama media-baja. GPUs de datacenter como A100 o H100 no están documentadas.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más (la propia GTX 1660 usada en el entrenamiento) según la experiencia del autor.
- Opciones de despliegue: Ollama con el `Modelfile.treinado` y el GGUF `prox_leeh-1.5b-q8_0.gguf`; también puede cargarse el adaptador LoRA PEFT sobre Qwen2.5-Coder-1.5B-Instruct mediante la librería `peft`. No se documenta despliegue con vLLM, TGI o llama.cpp, aunque el GGUF es compatible con las herramientas que lo admiten.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prox_leeh-1.5b (este modelo) | 1.5B (base Qwen2.5-Coder-1.5B-Instruct + LoRA) | No disponible en la model card; entrenado a 1024 tokens | 10/12 en evaluación propia de 12 casos; sin benchmarks estándar | Apache 2.0 | Hugging Face, GGUF para Ollama |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.5B | Hasta 32K según el modelo base | Referencia pública de código; sin resultados en la información disponible | Apache 2.0 | Hugging Face, Ollama y otros |
| Otros modelos comparables de 1.5B en portugués | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa frente a modelos de la misma categoría (asistentes de código locales de ~1.5B) no está disponible con datos verificables en la información proporcionada. Frente al modelo base, prox_leeh-1.5b añade especialización en dominios muy concretos (pymxs, bpy, flujos PT-BR) a costa de un dataset reducido de 567 ejemplos.

## Limitaciones y advertencias

- Modelo pequeño (1.5B): puede alucinar APIs y funciones inexistentes; la abstención no es fiable, como confirman los dos fallos en los casos `abstencao` y `nao-inventar`.
- No es multimodal nativo: la visión depende de herramientas externas (Tesseract, Moondream2 vía `vision-bridge`) y de que esas herramientas proporcionen el texto extraído.
- Las respuestas técnicas son cortas y no sustituyen a la documentación oficial de 3ds Max, Blender o Python.
- El ajuste está fuertemente centrado en portugués de Brasil y en el dominio del dataset; el rendimiento fuera de ese dominio no está evaluado.
- El dataset de 567 ejemplos es muy reducido, por lo que la cobertura de casos borde es limitada.
- La evaluación es propia (12 casos fijos) y no incluye benchmarks públicos comparables; no hay verificación independiente.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y avisos; no se documentan restricciones adicionales del autor.
- Riesgo de sesgos heredados del modelo base y del dataset en PT-BR específico; no se documentan análisis de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/lehunteerz/prox_leeh-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del modelo (archivos): `prox_leeh-1.5b-q8_0.gguf`, `Modelfile.treinado`, `lora/`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
