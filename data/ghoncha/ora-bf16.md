# ghoncha/Ora-BF16

## Resumen

Ora-BF16 es la exportación en BF16, sin cuantización, de la política de un modelo visión-lenguaje-acción (VLA) de 9.000 millones de parámetros aproximadamente que razona en lenguaje natural y controla dos brazos robóticos a 30 Hz. El modelo parte de un ajuste fino sobre Qwen3.5-9B y lo publica el usuario ghoncha bajo el identificador ghoncha/Ora-BF16, con el pipeline declarado como robotics y licencia Apache 2.0.

El interés de esta variante concreta radica en que conserva los pesos de referencia en BF16 para escenarios en los que la GPU o el runtime no aceleran FP8 ni NVFP4, tal como se explicita en la model card. El repositorio incluye, además de los pesos, el procesador de cámara y los tokenizadores de texto y de acciones, lo que facilita reproducir el pipeline completo de percepción y control sin piezas externas.

El conjunto de pesos ocupa 19,0 GB y el repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que debe considerarse un artefacto recién publicado. La documentación pública del proyecto remite a un sitio web, un README en GitHub y una colección de checkpoints; el paper, el código de entrenamiento y la infraestructura de RL están anunciados como "coming soon".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de Qwen3.5-9B (transformer); detalles internos no disponibles |
| Parámetros totales | 9.441.393.904 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 sin cuantizar (esta variante); el autor menciona FP8 y NVFP4 como alternativas en otros checkpoints |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con procesador de cámara y tokenizadores de texto y acción incluidos |

## Arquitectura y entrenamiento

Ora-BF16 es un ajuste fino de Qwen3.5-9B con pipeline de robótica: a partir del modelo base de lenguaje/visión se añade una cabeza o tokenizador de acciones que permite emitir comandos motores para dos brazos robóticos a una frecuencia de 30 Hz. La model card describe el modelo como un VLA de 9B que "razona en palabras y controla dos brazos robóticos a 30 Hz", lo que implica un bucle de razonamiento explícito en lenguaje seguido de la emisión de tokens de acción.

No se han publicado detalles sobre la arquitectura interna concreta (tipo de atención, integración de la entrada visual, configuración de capas), el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de la naturaleza VLA y la frecuencia de control. El autor indica que el paper, el código de entrenamiento y la infraestructura de RL se publicarán próximamente, por lo que esta información no está disponible actualmente.

## Capacidades

- Razonamiento en lenguaje natural: el modelo produce trazas de razonamiento verbal antes o durante la generación de acciones.
- Control robótico de dos brazos a 30 Hz mediante un tokenizador de acciones específico.
- Procesamiento de entrada visual: el repositorio incluye un procesador de cámara para las observaciones.
- Generación de acciones discretizadas o tokenizadas compatibles con el tokenizador de acción incluido.
- Capacidades heredadas de Qwen3.5-9B (generación de texto, comprensión visual) no están documentadas de forma explícita en la model card.
- Soporte de tool calling, function calling y uso como agente multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento explícito: la model card menciona razonamiento en palabras, pero no se detalla el mecanismo (no se confirma el uso de etiquetas think).

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo puede controlar dos brazos en tareas de pick-and-place o ensamblaje a 30 Hz, gracias a que el tokenizador de acciones y el procesador de cámara van incluidos en el repo.
- Investigación en VLA: sirve como referencia BF16 para reproducir experimentos de visión-lenguaje-acción sin depender de kernels FP8/NVFP4, útil en GPUs que no aceleran esos formatos.
- Evaluación comparativa de políticas robóticas: al conservar los pesos de referencia, permite medir la degradación introducida por otras variantes cuantizadas del mismo modelo.
- Prototipado de agentes encarnados con razonamiento verbal: la combinación de cadena de razonamiento en lenguaje y emisión de acciones facilita depurar por qué el robot toma una decisión.
- Integración en simuladores robóticos: el pipeline de robótica y el formato safetensors permiten cargar la política en entornos de simulación que acepten modelos basados en Qwen3.5.
- Teleoperación asistida: el modelo puede generar secuencias de acción a 30 Hz que un operador supervisa, aprovechando la traza de razonamiento para auditar decisiones.
- Investigación académica sobre control robótico: la licencia Apache 2.0 permite uso académico y comercial sin restricciones copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan 19,0 GB, por lo que se necesita al menos ~20-22 GB de VRAM contando buffers de activaciones y KV cache; con cuantización a 8 bits o 4 bits (no incluidas en este repo, pero mencionadas como alternativas FP8/NVFP4) el requisito bajaría aproximadamente a 10-12 GB y 6-7 GB respectivamente.
- GPU recomendadas: para BF16 sin cuantizar, GPUs con 24 GB o más, como RTX 4090, RTX 5090, L40S, A100 40/80 GB o H100; en GPUs de 16 GB no cabe en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o modelos superiores; no en GPUs de 12-16 GB sin cuantización adicional.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors con arquitectura Qwen3.5, en principio es compatible con frameworks que soporten Qwen3.5 (vLLM, TGI, transformers); llama.cpp/Ollama requerirían conversión a GGUF no incluida en el repo. El autor menciona explícitamente runtimes con aceleración FP8 y NVFP4 como alternativa, lo que sugiere soporte en stacks de NVIDIA.
- Latencia y throughput: no disponibles; el único dato de rendimiento es la frecuencia de control objetivo de 30 Hz para el bucle de acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ora-BF16 | 9,44 B | No disponible | Apache 2.0 | Hugging Face (ghoncha/Ora-BF16) | VLA bimanual a 30 Hz, exportación BF16 sin cuantizar |
| Qwen3.5-9B (base) | ~9 B | No disponible | No disponible | Hugging Face (Qwen/Qwen3.5-9B) | Modelo base del ajuste fino; sin capacidad de acción robótica |
| Otras variantes Ora (FP8, NVFP4) | ~9 B | No disponible | Apache 2.0 | Colección Amazon-FAR/ora | Mismo modelo en formatos cuantizados para GPUs con aceleración |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Ora-BF16 con alternativas VLA de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que no se detallan en la model card.
- Riesgo de alucinación: no evaluado; en un VLA, las alucinaciones en el razonamiento verbal pueden traducirse en acciones incorrectas del robot.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del modelo base Qwen3.5-9B, que no se indica en la información proporcionada.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación; el paper, código de entrenamiento e infraestructura de RL no están publicados todavía, lo que dificulta la reproducibilidad; no se documentan requisitos de seguridad para el control físico de brazos robóticos, un aspecto crítico en despliegues reales.
- Requisito de VRAM: en BF16 exige al menos ~20 GB de VRAM, lo que descarta GPUs de gama media sin cuantización adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ghoncha/Ora-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio web del proyecto: https://ora-omni.github.io
- README en GitHub: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
