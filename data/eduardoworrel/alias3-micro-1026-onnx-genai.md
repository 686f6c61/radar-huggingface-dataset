# eduardoworrel/alias3-micro-1026-ONNX-genai

## Resumen

alias3-micro-1026-ONNX-genai es una conversión a ONNX Runtime GenAI del modelo alias3-micro-1026 desarrollado por Alias Robotics, publicada por el usuario eduardoworrel. El modelo base está etiquetado por su autor como "research preview" y se enmarca en el ámbito de la ciberseguridad, implementando una arquitectura de doble sistema (System 1 / System 2) inspirada en el marco de procesos duales de Kahneman. Este repositorio proporciona los pesos cuantizados y empaquetados para su ejecución mediante onnxruntime-genai, con variantes específicas para WebGPU y CUDA.

La innovación principal del modelo es la exposición del estado oculto (hidden state) para alimentar cabeceras de decisión System 1, que realizan decisiones tipadas mediante un pointer head bilineal. Este mecanismo adapta la interfaz de typed-decision head de la línea Jev / System One de TypeSafe AI, que a su vez se apoya en pointer networks (Vinyals et al., 2015). El resultado es un modelo capaz de emitir decisiones estructuradas (sí/no, opción múltiple, severidad) en un único forward pass, además de generación de texto convencional mediante el bucle de decodificación habitual (System 2).

El repositorio incluye tres variantes de pesos: webgpu/int4 (2,44 GB), cuda/int4 (2,44 GB) y cuda/fp16 (8,48 GB). La variante int4 para WebGPU está optimizada para ejecución en navegador, con un tiempo de carga de 17,7 segundos y aproximadamente 0,54 segundos por decisión en Chrome sobre un Apple M2 Pro. El modelo base cuenta con referencias a los papers arXiv:2610.16550 y arXiv:1506.03134.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cabeceras de decisión System 1 (pointer head bilineal) y generación System 2 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (block 32) y fp16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (onnxruntime-genai), con datos externos en model.onnx.data |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con un diseño de doble sistema. El System 1 realiza decisiones tipadas en un único forward pass mediante una cabecera de puntero bilineal que lee el estado oculto del modelo; el System 2 emplea el bucle de decodificación estándar para generación de texto a partir de los mismos pesos. La interfaz de cabecera de decisión tipada proviene del paper arXiv:2610.16550, que adapta el linaje Jev / System One de TypeSafe AI y se apoya en pointer networks (arXiv:1506.03134). El repositorio expone explícitamente los hidden states para permitir que estas cabeceras operen.

Los pesos se generaron con onnxruntime-genai model builder 0.18.0 junto con un wrapper propio (build_ct0.py) que reetiqueta la arquitectura sin modificar el código del builder. Se emplearon las opciones `-p int4 -e webgpu` y `-p int4 -e cuda` con block 32, `exclude_mtp` e `include_hidden_states`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base está etiquetado como "research preview" por Alias Robotics.

## Capacidades

- Generación de texto mediante el bucle de decodificación System 2 a partir de los pesos del modelo base.
- Decisiones tipadas System 1 en un único forward pass: preguntas de sí/no, opción múltiple y estimación de severidad.
- Exposición de estados ocultos para alimentar cabeceras de decisión externas (head.bin para sí/no y opción múltiple, head_score.bin para severidad).
- Lectura directa de logits para respuestas sí/no, opción o dígitos sin necesidad de cabecera adicional.
- Ejecución en navegador mediante onnxruntime-web WebGPU (variante int4).
- Ejecución en servidor con onnxruntime-genai CUDA (variantes int4 y fp16).
- Capacidades orientadas a ciberseguridad según las etiquetas del repositorio (cybersecurity, system-1, system-2, dual-system, decision-head).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de decisiones de seguridad en navegador: la variante webgpu/int4 permite ejecutar el modelo directamente en Chrome WebGPU con un tiempo de decisión de aproximadamente 0,54 segundos, adecuado para herramientas de análisis que requieren privacidad local sin enviar datos a un servidor.
- Triaje de alertas de ciberseguridad: el modelo puede emitir decisiones sí/no y de severidad mediante las cabeceras System 1, lo que permite clasificar incidentes en un único forward pass y priorizar la respuesta.
- Evaluación de severidad de vulnerabilidades: la cabecera head_score.bin proporciona una estimación de severidad (con precisión exacta de 26/50 y ±1 de 47/50 en el conjunto de prueba), útil como señal preliminar en pipelines de gestión de parches.
- Despliegue en entornos con GPU de consumo: la variante cuda/int4 (2,44 GB) cabe en GPUs consumer y permite servir el modelo con onnxruntime-genai 0.18.0 CUDA sin necesidad de hardware de datacenter.
- Asistente de decisión con doble modo: combinar System 1 para respuestas rápidas y tipadas con System 2 para generación de explicaciones textuales a partir de los mismos pesos, reduciendo la huella de memoria frente a desplegar dos modelos separados.
- Investigación en procesos duales: el modelo sirve como banco de pruebas para estudiar la interacción entre decisiones rápidas (System 1) y razonamiento generativo (System 2) en tareas de ciberseguridad, con pesos abiertos bajo licencia Apache 2.0.
- Prototipado de aplicaciones web sin backend: la variante WebGPU permite integrar capacidades de decisión en aplicaciones cliente con carga inicial de 17,7 segundos y sin dependencia de infraestructura servidor.

## Benchmarks y rendimiento

Resultados del conjunto de prueba de decisión System 1 (logits / cabecera por modo), comparando las variantes ONNX con el original en PyTorch bf16:

| Archivo | Sí/no (65) · logits | Sí/no (65) · head.bin | Opción múltiple (57) · logits | Opción múltiple (57) · head.bin | Severidad (50) exacta · logits | Severidad (50) exacta · head_score.bin | Severidad (50) ±1 · head_score.bin | Respuestas cambiadas vs original |
|---|---|---|---|---|---|---|---|---|
| Original (PyTorch bf16) | 54/65 | 54/65 | 39/57 | 46/57 | 20/50 | 26/50 | 47/50 | — |
| cuda/fp16 | 54/65 | 54/65 | 38/57 | 46/57 | 20/50 | 26/50 | 47/50 | 2,3% |
| cuda/int4 = webgpu/int4 | 55/65 | 54/65 | 38/57 | 48/57 | 20/50 | 26/50 | 47/50 | 17,4% |

La precisión no es estadísticamente distinguible de la del original (0 de 20 pruebas pareadas, McNemar, antes y después de corrección de Holm). Las decisiones individuales cambian entre el 2,3% y el 17,4% de las preguntas, y el conjunto de prueba (50-65 preguntas por modo) solo detecta pérdidas grandes.

Detalles de ejecución en navegador (Chrome WebGPU, Apple M2 Pro):

| Archivo | Tamaño | Cabe en navegador | Carga (Chrome) | Tiempo por decisión | Decisiones en Chrome = servidor |
|---|---|---|---|---|---|
| webgpu/int4/model.onnx | 2,44 GB | Sí | 17,7 s | 0,54 s (mediana por sonda, tras warmup), decodificación 42 ms/token | 380/394 decisiones (159/172 preguntas) vs CUDA int4 |
| cuda/int4/model.onnx | 2,44 GB | Sí (grafo CUDA) | — | — | — |
| cuda/fp16/model.onnx | 8,48 GB | No (> 4 GB) | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,44 GB para las variantes int4 (cuda/int4 y webgpu/int4); aproximadamente 8,48 GB para la variante cuda/fp16.
- GPU recomendadas: la variante cuda/fp16 requiere una GPU con al menos 8,48 GB de memoria (por ejemplo, A100, H100 o RTX 4090). La variante cuda/int4 con 2,44 GB cabe en GPUs de consumo con esa capacidad de VRAM.
- Cabe en GPU consumer: sí, la variante int4 (2,44 GB) cabe en GPUs de consumo; la variante fp16 (8,48 GB) también cabe en GPUs consumer de gama alta con 12 GB o más, aunque el repositorio la marca como no apta para navegador por superar los 4 GB.
- Opciones de despliegue: onnxruntime-genai 0.18.0 para CUDA; onnxruntime-web ≥ 1.30 WebGPU para navegador (Chrome). El repositorio incluye genai_config.json y tokenizer en cada carpeta.
- Latencia y throughput: en Chrome WebGPU sobre Apple M2 Pro, 0,54 segundos por decisión (mediana tras warmup) y 42 ms/token en decodificación; carga inicial de 17,7 segundos. No se dispone de datos de latencia para las variantes CUDA en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (doble sistema con cabeceras de decisión tipadas para ciberseguridad) en la información proporcionada. El repositorio referencia otras conversiones del mismo modelo base (ONNX transformers.js, ONNX decode-only, MLC q4f32_1, MLC q4f16_1, LiteRT.js), que comparten pesos pero difieren en runtime y formato:

| Variante | Runtime | Formato | Tamaño | Licencia |
|---|---|---|---|---|
| ONNX GenAI (este repo) | onnxruntime-genai / onnxruntime-web | ONNX int4 / fp16 | 2,44 GB / 8,48 GB | apache-2.0 |
| ONNX transformers.js | transformers.js | ONNX | no disponible | no disponible |
| ONNX decode-only | onnxruntime | ONNX | no disponible | no disponible |
| MLC q4f32_1 | MLC | MLC | no disponible | no disponible |
| MLC q4f16_1 | MLC | MLC | no disponible | no disponible |
| LiteRT.js | LiteRT | LiteRT | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo base está etiquetado por Alias Robotics como "research preview", lo que desaconseja su uso en producción sin validación adicional.
- La cabecera de severidad (head_score.bin) es una prueba de concepto ajustada sobre 30 casos sintéticos; usarla como scorer de severidad requiere un conjunto más amplio y etiquetado de forma independiente.
- El conjunto de prueba System 1 (50-65 preguntas por modo) solo detecta pérdidas grandes de precisión; la equivalencia estadística con el original no garantiza ausencia de degradación en dominios no evaluados.
- Las decisiones individuales cambian entre el 2,3% y el 17,4% de las preguntas respecto al original, lo que puede afectar a la reproducibilidad de resultados entre variantes.
- La variante cuda/fp16 (8,48 GB) no cabe en navegador por superar el límite de 4 GB.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma en la información proporcionada.
- La licencia apache-2.0 permite uso comercial, pero el estado de "research preview" del modelo base debe tenerse en cuenta para cualquier despliegue en producción.
- No se dispone de información sobre el número de parámetros, longitud de contexto ni composición del dataset de entrenamiento, lo que limita la evaluación de su idoneidad para tareas específicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-genai
- Modelo base: https://huggingface.co/aliasrobotics/alias3-micro-1026
- Paper del modelo: https://arxiv.org/abs/2610.16550
- Paper de pointer networks: https://arxiv.org/abs/1506.03134
- Documentación de TypeSafe AI: https://docs.typesafe.ai
- Variante ONNX transformers.js: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX
- Variante ONNX decode-only: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-decode-only
- Variante MLC q4f32_1: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f32_1
- Variante MLC q4f16_1: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f16_1
- Variante LiteRT.js: https://huggingface.co/eduardoworrel/alias3-micro-1026-LiteRT
