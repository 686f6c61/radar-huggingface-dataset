# HanzoHuang/Qwen3-0.6B-RKLLM

## Resumen

Qwen3-0.6B-RKLLM es una conversión del modelo Qwen3-0.6B de Alibaba Qwen al formato RKLLM, pensado para ejecutarse sobre las NPU integradas en los SoC Rockchip RK3588 y RK3576. El autor de la conversión es HanzoHuang, que ha utilizado RKLLM Toolkit 1.3.1 y ha publicado un bundle de ficheros `.rkllm` con cuantización W8A8 (y W4A16-g128 para RK3576). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos derivan del checkpoint original Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros.

La relevancia de esta ficha es acotada pero práctica: permite llevar un modelo de lenguaje de la familia Qwen3 a placas de bajo consumo basadas en Rockchip (típicamente SBCs tipo Orange Pi 5, Radxa Rock 5 o similares) sin GPU dedicada, aprovechando la NPU del SoC. Frente a alternativas como llama.cpp sobre CPU, el formato RKLLM descarga el cómputo en la NPU y reduce el consumo, a costa de atarse al runtime propietario de Rockchip y a una versión concreta del toolkit.

El modelo conserva la ventana de contexto de 8192 tokens configurada en la exportación y está licenciado bajo Apache 2.0, igual que el modelo base. La información pública sobre rendimiento, idiomas y benchmarks es muy limitada: la model card solo documenta comprobaciones funcionales breves (una pregunta factual y una suma aritmética) y no incluye métricas de calidad ni de velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B), exportado a formato RKLLM |
| Parámetros totales | 0,6 mil millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurada en la exportación RKLLM) |
| Tipos de cuantización | W8A8 (RK3588 y RK3576); W4A16-g128 con GRQ (solo RK3576) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rkllm` (formato propietario de Rockchip); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. Esta conversión no incluye entrenamiento adicional: el autor parte del checkpoint `Qwen/Qwen3-0.6B` y lo pasa por RKLLM Toolkit 1.3.1 para generar artefactos ejecutables en NPU Rockchip. Por tanto, los datos de entrenamiento, el número de tokens y el proceso de alineación (RLHF/DPO) son los del modelo base y no se detallan en esta model card.

La innovación técnica de este artefacto está en el despliegue, no en el modelado: la cuantización W8A8 reparte la inferencia entre varios núcleos NPU (tres en RK3588, dos en RK3576) y la variante W4A16-g128 para RK3576 emplea cuantización por grupos con GRQ (Group-wise Quantization), mientras que la W8A8 usa cuantización normal. El runtime RKLLM 1.3.1 se configura con contexto de 8192 tokens. El autor documenta comprobaciones funcionales en placa: generación de texto a 8192 de contexto, respuesta correcta a una pregunta factual ("Paris") y coincidencia con el checkpoint original en una suma aritmética con decodificación greedy.

## Capacidades

- Generación de texto en el formato estándar de la familia Qwen3, con la ventana de contexto de 8192 tokens configurada en la exportación.
- Razonamiento básico y respuesta a preguntas factuales, verificado por el autor con una prueba funcional.
- Aritmética simple: la comprobación de "2 + 2" devuelve 2 tanto en W8A8 como (con matices de formato) en W4A16.
- Ejecución en NPU Rockchip RK3588 (tres núcleos NPU) y RK3576 (dos núcleos NPU) mediante el runtime RKLLM.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no documenta idiomas.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en dispositivos embebidos: el modelo puede ejecutarse íntegramente en la NPU de una placa RK3588 o RK3576, sin GPU ni conexión a la nube, para tareas de generación de texto y respuesta a preguntas en el propio dispositivo.
- Automatización industrial o domótica en el borde: con 8192 tokens de contexto se pueden procesar registros, instrucciones o transcripciones cortas y generar resúmenes o respuestas sin enviar datos a un servidor externo.
- Prototipado de aplicaciones de voz o texto en SBCs: integrado con un pipeline de ASR/TTS local, el modelo sirve como capa de comprensión y generación de respuestas en asistentes de bajo consumo.
- Kioscos interactivos o paneles de información: la ventana de contexto permite mantener conversaciones multi-turno breves y responder consultas factuales con latencia controlada por la NPU.
- Evaluación de la cadena RKLLM en proyectos de I+D: sirve como referencia mínima para validar el toolkit, medir throughput y comparar W8A8 frente a W4A16-g128 en la misma placa.
- Clasificación y extracción de información en local: para tareas de etiquetado, resumen o extracción de entidades sobre documentos cortos en entornos con requisitos de privacidad, al no requerir salida de datos.
- Docencia y demostraciones de inferencia en hardware Rockchip: el bundle publicado (con SHA-256 y guía de Docker) facilita reproducir el despliegue en placas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo recoge comprobaciones funcionales cualitativas (respuesta "Paris" a una pregunta factual y "2" a la suma 2 + 2 en W8A8), sin métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en la NPU del SoC, no en GPU. El fichero W8A8 para RK3588 ocupa 0,88 GiB en disco.
- Placas soportadas: Rockchip RK3588 (tres núcleos NPU, W8A8) y RK3576 (dos núcleos NPU, W8A8 y W4A16-g128).
- GPU dedicadas: no aplica; el formato `.rkllm` no está pensado para A100, H100 ni RTX 4090.
- Consumer GPU: no aplica; el despliegue objetivo es la NPU Rockchip, no una GPU de consumo.
- Opciones de despliegue: runtime RKLLM 1.3.1 y la guía de Docker del autor (rkllm-docker). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card no publica tokens por segundo ni tiempos de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-RKLLM (este) | 0,6 B | 8192 | `.rkllm` / NPU Rockchip RK3588 y RK3576 | apache-2.0 | Repo de Hugging Face con 0 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | safetensors / GPU o CPU | apache-2.0 | Ampliamente disponible |
| Otras conversiones RKLLM de la familia Qwen3 | no disponible | no disponible | `.rkllm` / NPU Rockchip | según modelo base | no disponible |

La comparación con alternativas de la misma categoría (conversiones RKLLM de otros modelos) no está disponible en la información proporcionada. Frente al checkpoint base, la diferencia principal es el formato de despliegue y el hardware objetivo, no la capacidad del modelo.

## Limitaciones y advertencias

- Modelo de 0,6 mil millones de parámetros: la calidad de razonamiento, código y matemáticas es limitada en comparación con modelos de mayor tamaño; las comprobaciones del autor son funcionales y no evalúan robustez.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño, especialmente en preguntas factuales fuera de distribución.
- Idiomas: la model card no documenta qué idiomas soporta la conversión; no se puede asumir un rendimiento multilingüe sin verificación.
- Dependencia de hardware y runtime: los artefactos `.rkllm` solo funcionan con el runtime RKLLM 1.3.1 y las NPU Rockchip indicadas; no son portables a GPU ni a CPU convencional.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime RKLLM de Rockchip y del modelo base Qwen3-0.6B.
- Repo sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.
- Contexto: la ventana de 8192 tokens es la configurada en la exportación; no se documenta si el modelo base soporta más y si la conversión lo recorta.
- Cuantización: W8A8 y W4A16-g128 pueden degradar ligeramente la calidad frente al checkpoint original; el autor solo verifica dos prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/Qwen3-0.6B-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía de runtime RKLLM en Docker del autor: https://github.com/Hanzo-Huang/rkllm-docker
- Lista SHA-256 del bundle: https://huggingface.co/HanzoHuang/Qwen3-0.6B-RKLLM/blob/main/v1.3.1-8k/SHA256SUMS
- README en chino: https://huggingface.co/HanzoHuang/Qwen3-0.6B-RKLLM/blob/main/README_zh-CN.md
