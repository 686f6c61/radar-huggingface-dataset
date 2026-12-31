# keepsloading/Linfer-1B

## Resumen

Linfer-1B es un checkpoint de tipo GGUF publicado por el usuario independiente `keepsloading`, obtenido mediante ajuste fino con LoRA sobre el modelo base `openbmb/MiniCPM5-1B`. Su función es servir de motor de texto para Linfer, una aplicación de escritorio y Android de IA local con enfoque offline-first y compartición cifrada de cómputo entre dispositivos. Se distribuye como un único archivo cuantizado `Q4_K_M` de 657 MB, diseñado para ejecutarse con llama.cpp en equipos sin acelerador dedicado.

El modelo tiene 1.080.632.832 parámetros (aproximadamente 1,08 mil millones) y es exclusivamente de texto. Su relevancia es acotada: no introduce cambios de arquitectura respecto al modelo base y su ajuste se limita a un SFT con LoRA sobre 3.200 filas, orientado a tareas de código, lógica, matemáticas y salida estructurada en JSON. El interés principal está en que demuestra un flujo reproducible de ajuste fino y cuantización en hardware consumer (T4 en Colab) con licencia Apache 2.0.

Se trata de una publicación reciente (31 de diciembre de 2026) con 0 descargas y 0 likes en el Hub, por lo que debe considerarse un artefacto experimental más que un modelo ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `openbmb/MiniCPM5-1B`; detalles internos no disponibles) |
| Parametros totales | 1.080.632.832 (aprox. 1,08 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (único archivo publicado) |
| Idiomas soportados | inglés (`en`); el resto, no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`linfer-1b-v3.Q4_K_M.gguf`, 688.069.728 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `openbmb/MiniCPM5-1B`, del cual Linfer-1B hereda la estructura sin modificaciones declaradas. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención o datos de preentrenamiento del modelo base, por lo que esos datos se consideran no disponibles.

El ajuste fino se realizó como LoRA en FP16 sobre una GPU T4 de Google Colab, con rango `r=16`, `alpha=32`, tasa de aprendizaje `1e-4`, 2 épocas y 582 pasos, únicamente mediante SFT (sin RLHF ni DPO). El dataset empleado consta de 3.200 filas descritas como "leak-free" y generadas con el script `build_dataset_v3.py`. Tras el entrenamiento, los adaptadores se fusionaron en 16 bits y el resultado se cuantizó a `Q4_K_M` con `llama-b13793`. No se declaran innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto en inglés con formato conversacional (`conversational` en los metadatos del Hub).
- Código: la evaluación interna reporta 5/6 en la categoría `code`.
- Razonamiento lógico y matemático: 5/6 en `logic` y 4/6 en `math`, frente a 4/6 y 2/6 del modelo base.
- Salida estructurada en JSON: 5/6 en la categoría `json`.
- Respuestas ancladas a contexto (`grounded`): 5/6, ligeramente por debajo del base (6/6).
- Seguimiento de instrucciones: 3/6, por debajo del modelo base (4/6).
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente local en escritorio: Linfer-1B está pensado para ejecutarse embebido en la aplicación Linfer, gestionando conversaciones en un equipo sin GPU dedicada gracias a sus 657 MB cuantizados y a un consumo medido de unos 346,3 MB de memoria disponible en una ejecución de prueba.
- Autocompletado y generación de fragmentos de código en editores ligeros: su rendimiento de 5/6 en código y su baja huella de memoria permiten integrarlo como asistente embebido en IDE o editores de texto en máquinas modestas.
- Generación de JSON para integración con APIs locales: la puntuación de 5/6 en la categoría `json` lo hace utilizable para producir respuestas estructuradas en pipelines de automatización que no pueden depender de servicios en la nube.
- Comprobaciones rápidas de lógica y matemáticas en entornos educativos o de prototipado: el ajuste mejora el modelo base en `math` (4/6 frente a 2/6), aunque los resultados absolutos siguen siendo limitados.
- Compartición de cómputo entre dispositivos en la app Linfer: el modelo actúa como carga de trabajo de referencia para el sistema de reparto cifrado de inferencia entre escritorio y Android.
- Evaluación y reproducibilidad de pipelines de ajuste fino: el checkpoint sirve como ejemplo verificable de un flujo LoRA SFT + fusión en FP16 + cuantización GGUF con hash SHA-256 conocido (`63dc375765251e5afd6f08560d8368538680cf6c0b6ef0e2c001bba04319fcd2`).

## Benchmarks y rendimiento

Evaluación interna declarada por el autor (`ml/eval/linfer_eval.py`, 36 prompts, ejecución en CPU):

| Categoria | Linfer-1B | MiniCPM5-1B (base) |
|---|---|---|
| Pass rate global | 27/36 (75,0 %) | 26/36 (72,2 %) |
| Code | 5/6 | 5/6 |
| Logic | 5/6 | 4/6 |
| Math | 4/6 | 2/6 |
| JSON | 5/6 | 5/6 |
| Grounded | 5/6 | 6/6 |
| Instruction | 3/6 | 4/6 |
| Respuestas truncadas | 1 | 6 |

Métricas de velocidad y memoria en una ejecución local única: 46,72 tok/s en decodificación, 177,39 tok/s en prefill, 1,79 s de carga y una caída de 346,3 MB en `MemAvailable`. El modelo base se midió previamente a 35,70 tok/s bajo una carga de sistema mayor, por lo que la comparación de velocidad no es estrictamente controlada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,7 GB para el archivo GGUF `Q4_K_M` de 657 MB, más overhead de contexto y runtime; el autor reporta una caída de 346,3 MB de memoria disponible en CPU en su prueba.
- GPU recomendadas: no se especifican; el propio autor ejecutó la evaluación en CPU y el ajuste en una T4 de Colab.
- Compatibilidad con GPU consumer: cabe con holgura en cualquier GPU consumer con más de 1 GB de VRAM, así como en CPU.
- Opciones de despliegue: llama.cpp (versión `llama-b13793` usada para la cuantización) y cualquier runtime compatible con GGUF; Ollama, vLLM o TGI no están confirmados en la información disponible.
- Latencia y throughput: 46,72 tok/s de decodificación, 177,39 tok/s de prefill y 1,79 s de carga en la ejecución local del autor (hardware no detallado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linfer-1B | 1,08 B | no disponible | 27/36 (75,0 %) en eval interna de 36 prompts | Apache 2.0 | Hugging Face, GGUF `Q4_K_M` |
| openbmb/MiniCPM5-1B | no disponible | no disponible | 26/36 (72,2 %) en la misma eval interna | no disponible | Hugging Face, modelo base |
| Qwen2.5-0.5B-Instruct | no disponible | no disponible | no disponible | no disponible | no disponible |
| Llama-3.2-1B-Instruct | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al propio modelo base; para las alternativas de tamaño similar no se dispone de resultados en la información proporcionada.

## Limitaciones y advertencias

- Modelo mono-idioma: solo se declara inglés (`en`); el rendimiento en castellano no se ha evaluado y probablemente sea deficiente.
- Riesgo de alucinación: es un modelo de 1,08 B parámetros; los resultados de la evaluación interna (75,0 % de acierto, con 3/6 en instrucciones y 5/6 en grounded) indican una fiabilidad limitada.
- La evaluación se basa en 36 prompts y una única ejecución local, por lo que no constituye evidencia estadísticamente robusta.
- La puntuación en seguimiento de instrucciones empeora respecto al base (3/6 frente a 4/6) y en respuestas ancladas al contexto también baja (5/6 frente a 6/6).
- La longitud de contexto no se declara, lo que impide dimensionar tareas de contexto largo.
- Licencia: el modelo se publica bajo Apache 2.0, pero los pesos derivados heredan la licencia del modelo upstream `openbmb/MiniCPM5-1B`, cuyo texto no está incluido en la información disponible y debe verificarse antes de uso comercial.
- Publicación con 0 descargas y 0 likes: no ha sido validado por la comunidad.
- No se conocen garantías de soporte de tool calling ni de formato de chat con plantilla de tokens específica.

## Enlaces

- Hugging Face: https://huggingface.co/keepsloading/Linfer-1B
- Repositorio de Linfer: https://github.com/keepsloading/Linfer
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
