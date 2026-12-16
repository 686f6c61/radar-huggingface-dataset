# issdandavis/scbe-coding-agent-vtc-qwen15-v1-gguf

## Resumen

SCBE Coding Agent — Qwen2.5-Coder-1.5B (VTC SFT) — GGUF es un ajuste fino mediante LoRA SFT del modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario issdandavis en formato GGUF para su uso con Ollama y otros runtimes de inferencia local. El modelo se entrenó sobre 4.286 trayectorias verificadas de un agente de programación propio del autor (denominado SCBE), con el objetivo de especializar al modelo base en tareas concretas de generación de código dentro de ese flujo de agente.

La contribución principal del ajuste no es tanto mejorar la corrección funcional (que se mantiene en 5/6 en la evaluación held-out del autor) como imponer un contrato de salida estricto: el modelo base envuelve todas las respuestas en bloques Markdown, mientras que el ajuste emite código puro sin delimitadores. En la evaluación del autor, `exact_output_only` pasa de 0/6 en el modelo base a 6/6 en el ajuste. Este comportamiento es relevante para pipelines de agentes que parsean la salida del modelo de forma programática.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1.500 millones), se distribuye bajo licencia Apache 2.0 y ocupa 3,8 GB en el repositorio, que incluye tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) y un Modelfile para Ollama. Es un modelo pequeño, orientado a inferencia en hardware de consumo y a tareas de generación de código de alcance acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (formato GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del adaptador LoRA no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA (SFT) sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, fijado a la revisión inmutable `2e1fd397ee46e1388853d2af2c993145b0f1098a` del modelo base. El adaptador LoRA se publica por separado en `issdandavis/scbe-coding-agent-vtc-qwen15-v1`, y este repositorio contiene la versión fusionada y cuantizada a GGUF.

El entrenamiento se realizó sobre 4.286 trayectorias verificadas de agente de programación del sistema SCBE (dataset `scbe-coding-agent-sft-full-coding-system-v8`). No se especifica el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor enmarca el resultado en la Superficial Alignment Hypothesis: la capacidad de programación proviene del preentrenamiento del modelo base y el SFT aporta principalmente el formato y el contrato de salida del agente.

La innovación técnica destacable es precisamente ese contrato de salida: el modelo emite código puro sin bloques Markdown en los casos evaluados, lo que facilita el parseo automático en pipelines de agente. No se documentan innovaciones de arquitectura propias (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de código: función principal del modelo, heredada de Qwen2.5-Coder-1.5B-Instruct y especializada en el formato de salida del agente SCBE.
- Contrato de salida estricto: emite código sin envoltorios Markdown (6/6 en `exact_output_only` en la evaluación del autor, frente a 0/6 del modelo base).
- Modo conversacional: el repo está etiquetado como `conversational`, coherente con el modelo base instruct.
- Generación de texto general: capacidad limitada por el tamaño (1.5B parámetros).
- Razonamiento y matemáticas: no documentados específicamente para este ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está entrenado sobre trayectorias de agente, pero no se detallan capacidades de planificación multi-paso más allá del formato de salida.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Generación de código en pipelines de agente: el modelo está diseñado para devolver código puro sin delimitadores Markdown, lo que permite al orquestador parsear la salida directamente sin limpieza posterior. Es el caso de uso principal declarado por el autor.
- Autocompletado y generación de funciones en editores locales: con cuantización Q4_K_M cabe en equipos con aproximadamente 12 GB de RAM y puede ejecutarse con Ollama para sugerir funciones Python u otros lenguajes en un flujo de desarrollo local.
- Tareas de código de alcance acotado en CI/CD: al ser un modelo de 1.5B parámetros, puede integrarse en scripts de validación o generación de fragmentos de código donde la latencia y el coste importan más que la profundidad de razonamiento.
- Prototipado de agentes de programación: útil como modelo de referencia para probar harnesses de agente que requieren salida de código estricta antes de escalar a modelos mayores.
- Inferencia en hardware de consumo: las cuantizaciones Q4_K_M, Q5_K_M y Q8_0 permiten desplegar el modelo en portátiles y equipos sin GPU dedicada, con Ollama como runtime principal.
- Evaluación comparativa de ajustes SFT: el autor publica una tabla de evaluación con el modelo base y otra variante (`vtc-qwen05-v1`), lo que permite usar este modelo como caso de estudio de cómo el SFT modifica el contrato de salida sin alterar la corrección funcional.
- Generación de código en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial y su redistribución en productos derivados.

## Benchmarks y rendimiento

El autor publica una evaluación held-out de programación genérica con n=6 y el mismo harness para todos los modelos:

| Modelo | Functional | Format | exact_output_only |
|---|---|---|---|
| base-1.5b | 5/6 | 6/6 | 0/6 |
| vtc-qwen05-v1 | 3/6 | 6/6 | 6/6 |
| vtc-qwen15-v1 | 5/6 | 6/6 | 6/6 |

La lectura del autor es que el ajuste iguala la corrección funcional del modelo base (5/6) y mejora el contrato de salida (`exact_output_only` de 0/6 a 6/6). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El tamaño de la evaluación (n=6) es muy reducido, por lo que estos resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor recomienda Q4_K_M para Ollama en aproximadamente 12 GB de RAM. Q5_K_M y Q8_0 requieren más memoria (no se especifican cifras exactas).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por el tamaño del modelo (1.5B parámetros), es viable en GPU de consumo como RTX 3060, RTX 4060 o superiores, así como en GPUs de datacenter (A100, H100) si se busca throughput.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q4_K_M y Q5_K_M en tarjetas con 8-12 GB de VRAM; Q8_0 requiere algo más de memoria.
- Opciones de despliegue: Ollama es el runtime principal documentado (incluye Modelfile que apunta a Q4_K_M). Al ser GGUF, también es compatible con llama.cpp y otros runtimes que soporten este formato. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scbe-coding-agent-vtc-qwen15-v1-gguf | 1.543.714.304 | No disponible | Functional 5/6, exact_output_only 6/6 (eval del autor, n=6) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | ~1.5B | No disponible en esta ficha | Functional 5/6, exact_output_only 0/6 (misma eval) | Apache 2.0 | Hugging Face |
| vtc-qwen05-v1 (variante del mismo autor) | No disponible | No disponible | Functional 3/6, exact_output_only 6/6 (misma eval) | No disponible | Hugging Face (mismo autor) |

La comparativa se limita a los modelos incluidos en la evaluación del autor. No se dispone de datos para comparar con otros modelos de código de tamaño similar (por ejemplo, variantes de 1.5B de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- Evaluación muy reducida: los resultados publicados se basan en n=6, por lo que la significación estadística es baja y no permiten extrapolar el rendimiento a tareas generales.
- Especialización estrecha: el ajuste está orientado al flujo de agente SCBE del autor; su comportamiento fuera de ese contexto no está documentado.
- Riesgo de alucinación: como todo modelo de 1.5B parámetros, puede generar código incorrecto o inventar APIs; la evaluación funcional de 5/6 indica que un 1/6 de los casos falla incluso en el conjunto de prueba del autor.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; el modelo base Qwen2.5-Coder tiene soporte multilingüe, pero este ajuste no documenta su comportamiento en idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir también sus respectivas licencias (Apache 2.0 en el caso de Qwen2.5-Coder-1.5B-Instruct).
- Caveat de producción: el modelo está marcado como "canonical" y "production candidate" por el autor, pero la falta de benchmarks estándar y el tamaño mínimo de la evaluación aconsejan validarlo en el caso de uso concreto antes de desplegarlo.
- Dependencia de la revisión del modelo base: el adaptador no registra la revisión del modelo base en su configuración; el autor argumenta que la rama `main` de Qwen no ha cambiado desde 2025-01-12, pero esto es una inferencia, no una garantía.
- Otros repositorios `scbe-coding-*` del mismo autor están marcados como `superseded` (historial de investigación); no deben confundirse con este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/issdandavis/scbe-coding-agent-vtc-qwen15-v1-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Revisión inmutable del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/2e1fd397ee46e1388853d2af2c993145b0f1098a
- Adaptador LoRA (referenciado en la model card): `issdandavis/scbe-coding-agent-vtc-qwen15-v1` (no se proporciona URL directa en la información disponible)
