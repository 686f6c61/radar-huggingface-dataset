# detrax/Qwen3-4B-Thinking-2507-Qwen3.8-Max-Distillation-Detrax

## Resumen

Qwen3-4B-Thinking-2507-Qwen3.8-Max-Distillation-Detrax es una destilación del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario detrax en formato GGUF y orientada a razonamiento multi-paso, generación de código y resolución de problemas matemáticos. El modelo parte de la arquitectura Qwen3 de 4.022 millones de parámetros y ha sido ajustado mediante destilación sobre el dataset r0b0tlab/qwen3.8-max-distillation-50k, con el objetivo declarado de reforzar el cumplimiento estricto de instrucciones y restricciones en tareas técnicas.

El interés práctico del modelo reside en su formato: se distribuye exclusivamente como archivos GGUF cuantizados (F16, Q8_0, Q6_K y Q4_K_M), lo que permite ejecutarlo en llama.cpp, LM Studio, Jan o koboldcpp sobre hardware de consumo. Con un peso de 2,3 GB en Q4_K_M y 3,9 GB en Q8_0, es una opción viable para equipos con GPU de gama media o incluso inferencia en CPU.

La relevancia actual del modelo es la de un ajuste comunitario de bajo coste que busca mejorar el comportamiento técnico de un modelo compacto de 4B sin aumentar el tamaño. No obstante, las métricas publicadas por el autor se basan en un conjunto propio de 148 preguntas y en medidas de similitud, no en benchmarks estándar de la industria, por lo que deben interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con modo de razonamiento extendido (thinking) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens recomendados por el autor; contexto nativo del modelo base no confirmado en la información disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | inglés (etiqueta `language: en` en la model card); multilingüe del modelo base no confirmado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el recuento de parámetros del modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Thinking-2507: un transformer decoder-only con atención completa y un modo de razonamiento que genera una cadena de pensamiento antes de la respuesta final, delimitada por etiquetas think. Sobre esta base, el autor aplicó un proceso de destilación utilizando el dataset r0b0tlab/qwen3.8-max-distillation-50k, que según la model card contiene 50.000 ejemplos orientados a razonamiento, código y matemáticas. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del repositorio no está en la arquitectura, sino en el pipeline de cuantización: los archivos GGUF se generaron con llama.cpp mediante el espacio GGUF-my-repo, y se ofrecen cuatro niveles de precisión con tamaños que van de 2,3 GB a 7,5 GB. El autor recomienda Q8_0 como punto de equilibrio entre calidad y eficiencia. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o decodificación multi-token.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`).
- Razonamiento multi-paso en modo thinking, con cadena de pensamiento previa a la respuesta.
- Generación de código y depuración, incluyendo tareas con restricciones estrictas de formato o lógica.
- Resolución de problemas matemáticos y algebraicos.
- Inferencia lógica estructurada.
- Cumplimiento estricto de instrucciones y restricciones (constraint-following), según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-turno autónomo: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingües: la model card declara únicamente inglés.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y depurar funciones en Python, Java o C++ dentro de un IDE con llama.cpp o LM Studio, con un peso de 2,3 GB en Q4_K_M que cabe en cualquier portátil moderno.
- Resolución de problemas matemáticos paso a paso: su modo thinking permite descomponer ecuaciones y problemas algebraicos en pasos intermedios, útil en herramientas educativas o de tutoría automatizada.
- Automatización de tareas de razonamiento lógico: análisis de enunciados con restricciones, generación de tablas de verdad o validación de argumentos, aprovechando la mejora declarada en inferencia lógica.
- Generación de código con restricciones estrictas: tareas como analizadores de URL o validadores de formato, donde el autor reporta una mejora del 33,2 % frente al modelo base.
- Prototipado rápido en entornos sin GPU: al ejecutarse en CPU con llama.cpp y cuantización Q4_K_M, sirve para pruebas de concepto de asistentes técnicos en máquinas sin acelerador.
- Filtrado y clasificación de contenido técnico: con 8192 tokens de contexto recomendado, puede procesar fragmentos de documentación o código y extraer conclusiones estructuradas.
- Educación y experimentación en destilación: como ejemplo reproducible de ajuste comunitario sobre Qwen3, útil para investigadores que estudien técnicas de destilación de bajo coste.

## Benchmarks y rendimiento

Los datos publicados por el autor provienen de una evaluación propia sobre 148 preguntas en 8 dominios, con métricas de relevancia y similitud (no benchmarks estándar como MMLU o HumanEval).

| Benchmark (evaluación del autor) | Base | Destilado | Mejora |
|---|---:|---:|---:|
| Relevancia global | 0,7389 | 0,7447 | +0,78 % |
| Similitud global | 0,7317 | 0,7398 | +1,10 % |
| Razonamiento matemático | 0,714 | 0,742 | +3,9 % |
| Generación de código | 0,765 | 0,789 | +3,1 % |
| Inferencia lógica | 0,793 | 0,813 | +2,5 % |
| First Repeating Element (algorítmico) | 0,3568 | 0,6887 | +93,0 % |
| URL Analyzer (código con restricciones) | 0,6329 | 0,8433 | +33,2 % |

El autor afirma que el 75,7 % de las preguntas del benchmark mejoraron. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3,5-4,5 GB en Q6_K, 4,5-5 GB en Q8_0 y 8-9 GB en F16, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM usando Q4_K_M o Q6_K; en Q8_0 se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, LM Studio, Jan, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor sugiere `--n-gpu-layers 40` y `--cache-type-k q8_0 --cache-type-v q8_0` para descarga en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 4,02 B | no disponible | safetensors | Apache-2.0 | Referencia del ajuste; sin destilación |
| Qwen3-4B-Thinking-2507-Qwen3.8-Max-Distillation-Detrax | 4,02 B | 8192 recomendado | GGUF | Apache-2.0 | Destilado comunitario, cuantizado |
| Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | safetensors, GGUF | Apache-2.0 | Variante sin modo thinking, orientada a instrucciones |
| Llama 3.2 3B Instruct | 3,21 B | 128 K | safetensors, GGUF | Llama 3.2 Community License | Alternativa de tamaño similar con contexto mayor |

La comparación con el modelo base es la más directa: el destilado mejora en las métricas del autor, pero no se dispone de evaluaciones independientes. Frente a Llama 3.2 3B, el modelo de Qwen ofrece un modo de razonamiento explícito, aunque su contexto recomendado es menor.

## Limitaciones y advertencias

- Los benchmarks publicados son una evaluación propia del autor sobre 148 preguntas y métricas de similitud, no benchmarks estándar; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento de larga cadena.
- La model card declara únicamente inglés; el rendimiento en castellano no está documentado y puede degradarse.
- El contexto recomendado es de 8192 tokens, inferior al de muchos modelos actuales; tareas que requieran ventanas mayores pueden perder calidad.
- El proceso de destilación y el dataset utilizado no están documentados en detalle, lo que dificulta auditar sesgos o composición de datos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No se documentan capacidades de tool calling ni de agente; si se necesitan, deben verificarse empíricamente antes de integrarlas.
- El repositorio es un ajuste comunitario sin revisión por pares; conviene validar el modelo en el dominio concreto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/detrax/Qwen3-4B-Thinking-2507-Qwen3.8-Max-Distillation-Detrax
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset de destilación: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-distillation-50k
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
- koboldcpp: https://github.com/LostRuins/koboldcpp
