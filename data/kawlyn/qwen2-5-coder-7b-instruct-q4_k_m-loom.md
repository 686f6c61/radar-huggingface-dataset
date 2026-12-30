# Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom

## Resumen

Qwen2.5-Coder-7B-Instruct en formato Q4_K_M empaquetado como bundle de HRX Loom (`v0.3.0`), una librería de inferencia orientada a GPUs AMD de consumo con soporte para RDNA3 y RDNA4. El autor del empaquetado es Kawlyn; el modelo base es Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el equipo Qwen de Alibaba, con licencia Apache 2.0. El bundle está verificado por el autor en una AMD Radeon RX 9060 XT de 8 GB (arquitectura `gfx1200`).

Se trata de un modelo denso de 7,6 mil millones de parámetros especializado en generación de código, cuantizado a Q4_K_M (4,68 GB de pesos en disco, 4,7 GB de tamaño de repositorio). El repo incorpora configuraciones de ejecución `chat` (ventana de 16K, `rows=4`) y `chat-8gb` (ventana de 8K, `rows=1`), pensadas para ajustarse a la VRAM de tarjetas de 8 GB.

Su relevancia ahora es práctica: permite ejecutar un modelo de código de 7B en GPUs AMD de gama media vía `lemonade pull` y el stack Loom, una alternativa a las pilas CUDA habituales. El autor publica además métricas de rendimiento medidas en hardware real (65,5 tok/s en código, 3.151 tok/s de prefill con 1K), lo que da datos concretos para decidir despliegues en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8K (preset `chat-8gb`) y 16K (preset `chat`) segun configuracion de Loom |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, empaquetado como bundle HRX Loom (`hrx-loom`) |

Otros datos del repo: tamaño del repo 4,7 GB, librería `hrx-loom`, 438 descargas, 0 likes, creado el 2026-12-27, actualizado el 2026-12-27, pipeline no disponible.

## Arquitectura y entrenamiento

El bundle no modifica la arquitectura del modelo base: es un transformer denso de 7,6B parámetros (el autor lo describe como "classic 7.6B dense code model"). La model card del bundle no aporta detalles sobre datos de entrenamiento del modelo base, número de tokens vistos, composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en el material proporcionado.

El elemento diferencial técnico está en el formato de despliegue: HRX Loom `v0.3.0` es una pila de inferencia que compila el modelo para GPUs AMD RDNA3 y RDNA4, con dos configuraciones predefinidas adaptadas al presupuesto de VRAM (16K con `rows=4` y 8K con `rows=1`). La model card reporta verificación en `gfx1200` (RX 9060 XT) con el backend Loom `@rdna4`.

## Capacidades

- Generación de código, completado de código y asistencia de programación en conversaciones multi-turno (pipeline conversacional según los tags).
- Instrucciones en lenguaje natural siguiendo el formato instruct del modelo base Qwen2.5-Coder-7B-Instruct.
- Modo chat multiturno con contexto de hasta 16K en el preset `chat` y 8K en `chat-8gb`.
- Razonamiento sobre código y depuración dentro de la ventana de contexto configurada.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: el modelo base está entrenado en varios idiomas, pero la model card del bundle no lista idiomas concretos (no disponible).
- Se reporta verificación de recuperación de contexto largo tipo NIAH: 3/3 en pruebas a 8K.
- Soporte de tool calling / function calling: el propio autor reporta una puntuación baja en su benchmark de JSON/Tools (2/8), por lo que esta capacidad debe considerarse limitada en esta configuración.

## Casos de uso

- Asistente de código en IDE con backend AMD: el modelo sirve para autocompletado y explicación de código en equipos con tarjetas RDNA3 o RDNA4 sin CUDA, usando el preset `chat-8gb` en GPUs de 8 GB y `chat` en tarjetas mayores.
- Generación de código en entornos de desarrollo con VRAM limitada: los 4,68 GB de pesos en Q4_K_M permiten mantener el modelo residente en una GPU de 8 GB y reservar el resto para el contexto dinámico.
- Revisión y refactorización de fragmentos de código moderados: con 8K a 16K de ventana, encaja en tareas sobre archivos individuales o diffs, no en repositorios completos.
- Pipelines locales de producción con endpoints compatibles: el tag `endpoints_compatible` facilita integrarlo como servicio HTTP en flujos de CI/CD o automatizaciones de documentación de código.
- Despliegue en estaciones de trabajo con Linux y drivers ROCm/HIP: el bundle está orientado a GPUs AMD de consumo y se instala mediante `lemonade pull Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom`.
- Evaluación comparativa de throughput en tarjetas AMD: usar las métricas del autor (65,5 tok/s, 3.151 tok/s de prefill 1K) como punto de partida para dimensionar latencia en aplicaciones interactivas.
- Prototipado de asistentes conversacionales de programación en entornos de laboratorio o investigación con hardware AMD, donde interesa reproducir resultados de precisión y rendimiento sin acceder a GPUs NVIDIA.

## Benchmarks y rendimiento

El autor publica métricas de inferencia y de su benchmark propio ("usability", "JSON/Tools", NIAH), no benchmarks académicos estándar como MMLU o HumanEval.

| Metrica | Valor (RX 9060 XT 8 GB, Loom `@rdna4`) |
|---|---|
| Throughput en código | 65,5 tok/s |
| Eficiencia energetica | 0,47 tok/s/W |
| Prefill (1K) | 3.151 tok/s |
| Usability (benchmark propio) | 10/18 |
| JSON/Tools | 2/8 |
| NIAH a 8K | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible; el enlace a informe interactivo del autor es lemoncream.paniclab.org.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle ocupa 4,68 GB en disco en Q4_K_M; con KV cache para 8K y `rows=1` cabe en tarjetas de 8 GB según los presets del autor; el preset `chat` (16K, `rows=4`) requiere más VRAM que el preset de 8 GB.
- Hardware verificado: AMD Radeon RX 9060 XT de 8 GB (`gfx1200`, RDNA4), con backends `@rdna4` y `@rdna3` en HRX Loom `v0.3.0`.
- GPU objetivo: GPUs AMD de consumo RDNA3 y RDNA4, con los tags `amdgpu`, `rdna4` y `rdna3`; no se mencionan requisitos equivalentes para NVIDIA en esta ficha.
- Opciones de despliegue: `lemonade pull Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom` (stacks Lemonade + HRX Loom/loom-serve). No se documenta vLLM, llama.cpp, Ollama ni TGI para este bundle concreto en la información disponible; el formato subyacente es GGUF, lo que lo haría potencialmente compatible con esas herramientas, pero no está verificado.
- Latencia y throughput: 65,5 tok/s de generación en código, 3.151 tok/s de prefill con contexto de 1K y 0,47 tok/s/W en RX 9060 XT según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idoneidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom (este bundle) | 7,6B densos | 8K / 16K segun preset | Empaquetado para AMD RDNA3/RDNA4; 65,5 tok/s en RX 9060 XT | apache-2.0 | Repo Hugging Face, 438 descargas, via Lemonade |
| Qwen/Qwen2.5-Coder-7B-Instruct (base oficial) | 7,6B densos | 32K segun documentacion del modelo base (no detallado en la model card del bundle) | Modelo de referencia en safetensors; requiere stack propio de cuantizacion | apache-2.0 | Oficial en Hugging Face |
| Otros modelos de codigo de ~7B | no disponible | no disponible | No disponible en la informacion proporcionada | no disponible | no disponible |

No hay datos comparativos de rendimiento frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- Capacidad de tool calling / JSON limitada en esta configuración: el propio autor reporta 2/8 en JSON/Tools y 10/18 en su benchmark de usability, por debajo de lo esperable para un coder de 7B; conviene validar antes de usarlo en agentes que dependan de llamadas estructuradas.
- Ventana de contexto recortada respecto al modelo base: máximo 16K en el preset `chat` y 8K en `chat-8gb`, insuficiente para análisis de repositorios completos o conversaciones muy largas.
- Riesgo de alucinación en APIs, dependencias y APIs de lenguajes emergentes, habitual en modelos de 7B cuantizados a Q4_K_M; conviene verificar el código generado en producción.
- Cuantización Q4_K_M: introduce degradación en precisión respecto a los pesos en BF16/FP16 del modelo base; no se reportan métricas de precisión en esta ficha.
- La model card no lista los idiomas soportados ni documenta sesgos específicos del bundle; la evaluación multilingüe no está verificada.
- El empaquetado está orientado a GPUs AMD RDNA3/RDNA4 con Loom; el soporte fuera de ese ecosistema (CUDA, CPU, Apple Silicon) no está documentado ni verificado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse también los términos del modelo base Qwen2.5-Coder-7B-Instruct y las condiciones de uso del stack Loom/Lemonade.
- Las métricas publicadas provienen de un benchmark propio del autor en una única GPU (RX 9060 XT); no equivalen a benchmarks académicos independientes.
- Repo recién creado (27 de diciembre de 2026) con 438 descargas y 0 likes: poca validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom
- Informe interactivo y benchmarks en vivo: https://lemoncream.paniclab.org/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
