# IteraCompute/Sico-GUI-9B-MXFP4

## Resumen
Sico-GUI-9B-MXFP4 es una cuantización de precisión reducida del modelo microsoft/Sico-GUI-9B, un agente visual-lenguaje de 9.000 millones de parámetros orientado a tareas de GUI (grounding de elementos de interfaz y computer-use) construido sobre la arquitectura Qwen3.5. La cuantización la ha desarrollado IteraCompute y aplica el formato OCP MXFP4 (W4A16, grupo 32, exponentes compartidos UE8M0) mediante la librería compressed-tensors, reduciendo el peso de los ficheros de 17,53 GiB en BF16 a 8,07 GiB, un 53,9 % menos.

El interés práctico está en que permite ejecutar un agente multimodal de 9B en GPU de consumo de 12-16 GB (RTX 4070 Ti, RTX 5070, Apple Silicon o MI300X) sin perder el codificador visual ni los módulos críticos: el autor mantiene en BF16 nativo el encoder visual (visual.*), las puertas recurrentes de DeltaNet, los embeddings, lm_head y las normalizaciones, y cuantiza 200 matrices lineales del LLM (3,42 GiB empaquetados). La reconstrucción de pesos medida alcanza un SQNR medio de 18,935 dB (mínimo 18,23 dB, equivalente a un RMSE del 11,30 %) sobre 960 tensores de salida.

Es relevante ahora porque el despliegue local de agentes de computer-use exige modelos multimodales con visión de alta resolución y ventanas de contexto amplias, y las variantes FP4 con soporte en vLLM reducen el coste de VRAM lo suficiente para democratizar su uso en estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida (transformer con capas DeltaNet recurrentes y atención; encoder visual incluido) |
| Parametros totales | 9B (según nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, W4A16, grupo 32, exponentes compartidos UE8M0); módulos protegidos en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 8,07 GiB) con compressed-tensors; compatible con vLLM |

## Arquitectura y entrenamiento
El modelo base microsoft/Sico-GUI-9B se apoya en Qwen3.5, una arquitectura híbrida que combina capas de atención estándar con capas DeltaNet (atención lineal recurrente con puertas de estado). Sobre esa base se ha entrenado como agente visual-lenguaje para tareas de interfaz gráfica: recibe imagen de pantalla y texto, y produce acciones o grounding de elementos. La cuantización de IteraCompute no modifica el entrenamiento: parte de la revisión fijada 8c59be47808e93a8b3eda960c1691d2eb5b00d84 del modelo original y aplica cuantización post-entrenamiento con compressed-tensors, dejando 200 matrices lineales del LLM en MXFP4 y protegiendo en BF16 el encoder visual, las puertas DeltaNet, embed_tokens, lm_head y las normas.

El detalle técnico destacable es el uso de exponentes compartidos UE8M0 por grupo de 32 elementos, que evita escalas por tensor y reduce sobrecarga de metadatos. El autor declara verificación de divisibilidad por grupo 32, formas de escala UE8M0, ausencia de NaN/Inf y sumas SHA256 bit-exactas.

## Capacidades
- Generación de texto y razonamiento multimodal en inglés y chino.
- Comprensión de imágenes de interfaz (capturas de pantalla) y grounding de elementos (detección de coordenadas de botones, campos y controles).
- Computer-use: generación de acciones (clics, escritura, navegación) a partir de observaciones visuales.
- Conversación multi-turno con historial de interacción.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponibles en la información proporcionada.

## Casos de uso
- Automatización de escritorio local: ejecutar un agente que observe capturas de pantalla y emita clics y teclado en una máquina de trabajo con GPU de 16 GB, aprovechando que el modelo cabe en una RTX 4070 Ti o similar.
- Testing de interfaces de usuario: integrar el agente en pipelines de QA para recorrer flujos de una aplicación y detectar elementos rotos o mal etiquetados mediante grounding visual.
- Asistentes de accesibilidad: interpretar la pantalla y guiar a un usuario mediante instrucciones paso a paso, con soporte bilingüe inglés/chino.
- RPA ligera en entornos sin API: sustituir scripts frágiles de automatización de aplicaciones de escritorio o web por un agente que se adapta a cambios de layout.
- Atención al cliente con contexto visual: gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla de un problema (por ejemplo, un error en una aplicación).
- Despliegue en servidores vLLM con cuantización FP4: servir el modelo en producción con menor consumo de VRAM que la versión BF16, cumpliendo con el formato compressed-tensors soportado por vLLM.
- Evaluación comparativa de cuantizaciones: usar esta variante como referencia de degradación (SQNR ~18,9 dB) frente a la BF16 original para medir el impacto en precisión de grounding.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El model-index del autor está vacío y la model card solo reporta métricas de reconstrucción de pesos (SQNR medio 18,935 dB, mínimo 18,23 dB, RMSE equivalente 11,30 % sobre 960 tensores). El propio autor advierte que la precisión de grounding y computer-use debe validarse en el runtime de destino (vLLM o transformers).

## Requisitos de hardware
- VRAM estimada para inferencia: ~8,07 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, alrededor de 10-12 GB en contexto corto. El autor recomienda una GPU de 12-16 GB como mínimo.
- GPU recomendadas: RTX 4070 Ti, RTX 5070, AMD MI300X, Apple Silicon (memoria unificada); el modelo base BF16 requería una GPU de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB con cuantización MXFP4.
- Opciones de despliegue: vLLM (formato compressed-tensors), transformers; llama.cpp, Ollama o TGI: no disponibles en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Sico-GUI-9B-MXFP4 | 9B | no disponible | MXFP4 (compressed-tensors) | MIT | Hugging Face |
| microsoft/Sico-GUI-9B (upstream) | 9B | no disponible | BF16 (17,53 GiB) | MIT | Hugging Face |
| IteraCompute/Sico-GUI-9B-NVFP4 | 9B | no disponible | NVFP4 | MIT | Hugging Face |

La variante MXFP4 reduce el tamaño de pesos un 53,9 % respecto a la BF16 original y ofrece una alternativa NVFP4 del mismo autor orientada a hardware NVIDIA con soporte nativo de FP4. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias
- El autor solo reporta SQNR de reconstrucción de pesos; no hay evidencia publicada de que la precisión de grounding o computer-use se mantenga respecto al modelo BF16 en tareas reales.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- Riesgo de alucinación en la localización de elementos de interfaz no cuantificado.
- La cuantización FP4 puede degradar tareas sensibles a precisión numérica; se recomienda validar en el caso de uso concreto.
- Licencia MIT heredada del modelo base, sin restricciones comerciales conocidas, pero sujeta a los términos del modelo upstream.
- La model card incluye contenido promocional del ecosistema IteraCompute (API de pago con comisión del 8 % y aplicación de escritorio); no forma parte del modelo en sí.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/Sico-GUI-9B-MXFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante NVFP4: https://huggingface.co/IteraCompute/Sico-GUI-9B-NVFP4
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
