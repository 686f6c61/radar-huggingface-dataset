# masaomi346/Qwen4-35B-A3B-Unbound-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ3.5h-mtp es una cuantización mixta de precisión del modelo Qwen4-35B-A3B-Unbound, publicada por el usuario masaomi346 en Hugging Face el 23 de diciembre de 2026. Consiste en un checkpoint cuantizado mediante la herramienta oQ (oMLX v0.8.9) en una combinación de precisión de 3, 3.5, 4, 5, 6 y 8 bits, con un promedio efectivo de 4,178 bits por peso excluyendo la tabla de embeddings N-gram, o 4,474 bits por peso para el checkpoint completo.

El modelo base es un derivado "Unbound" (variante sin censura) de la familia Qwen4, con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos (según la denominación A3B), con capacidad multimodal de imagen a texto. La aportación de esta versión es una compresión agresiva y heterogénea por bloques que reduce el almacenamiento total a 31,8 GB (29,6 GiB) manteniendo el embedding N-gram a 4 bits y las capas críticas en precisiones superiores. Resulta relevante para experimentación con despliegue local de modelos MoE multimodales de gran tamaño en plataformas Apple Silicon mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con vision encoder y cabecera MTP |
| Parametros totales | 56,823B (siempre y cuando no se especifica): 35,038B en LM, 20,480B en embedding N-gram, 447M en vision, 859M en cabecera MTP |
| Parametros activos | No disponible de forma explicita; el sufijo A3B indica aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: trellis 3/3,5/4/5/6-bit, affine 3/4/5/6/8-bit, N-gram affine 4-bit group 32, BF16 residuales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); esquema oqh-trellis |

## Arquitectura y entrenamiento

El modelo es una cuantización de nokeepai/Qwen4-35B-A3B-Unbound, que a su vez es una variante MoE de la familia Qwen4 (arquitectura qwen4_moe). La cuantización aplica una distribución no uniforme de precisión: 23,116B pesos en trellis 4-bit (40,68 % del total) y 20,480B pesos en embedding N-gram con affine 4-bit (36,04 %), mientras que las capas sensibles conservan 5, 6 u 8 bits, e incluso 0,470B pesos permanecen en BF16. El promedio efectivo del checkpoint completo es de 4,474 bits/peso. Incluye una cabecera MTP (multi-token prediction) con 859M parámetros para decodificación especulativa.

No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base pasó por RLHF o DPO. Tampoco se documentan innovaciones más allá de las indicadas en la arquitectura base (MoE, MTP y encoder de visión de 447M parámetros).

## Capacidades

- Generación de texto y razonamiento en modelo MoE con aproximadamente 3B parámetros activos.
- Soporte multimodal de imagen a texto (pipeline image-text-to-text) gracias al encoder de visión.
- Capacidad de generación de código y matemáticas, heredada del modelo base Qwen4.
- Decodificación especulativa mediante la cabecera MTP, con 859M parámetros adicionales.
- Capacidad de funcionar localmente en placas Apple Silicon con el runtime MLX.
- Variante "Unbound", orientada a respuestas sin censura en modelos Qwen4.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: el checkpoint de 29,6 GiB permite ejecutar un MoE de ~35B en modelos con 48-64 GB de memoria unificada usando MLX.
- Asistente multimodal offline: combinar el encoder de visión con el LM permite describir imágenes o responder preguntas sobre documentos escaneados sin conexión.
- Prototipado de agentes con bajo coste de inferencia: al activar solo ~3B parámetros por token, el throughput en hardware Apple es mucho mayor que el de un dense de 35B.
- Investigación sobre cuantización mixta: las tablas de distribución de bits documentadas permiten evaluar el impacto de distintas precisiones (trellis 3-bit frente a 8-bit affine) en tareas específicas.
- Generación de código en local: el modelo soporta razonamiento de código heredado de Qwen4, útil en entornos con requisitos de privacidad.
- Evaluación de decodificación especulativa con MTP: el módulo MTP permite medir la aceleración de inferencia frente a decodificación autoregresiva estándar.
- Explotación de la variante "Unbound": casos en los que se requiere un modelo sin filtros de contenido, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento de pesos: 31,8 GB (29,6 GiB) en disco.
- Memoria necesaria para inferencia en MLX: aproximadamente 30-35 GB de memoria unificada, ya que el checkpoint está en 4,474 bits/peso.
- GPUs compatibles: Apple Silicon con 48 GB o más (M2 Ultra, M3 Ultra, M4 Max 64 GB). No está empaquetado para CUDA (formato MLX / oqh-trellis).
- No cabe en GPU de consumo estándar (RTX 4090 con 24 GB resulta insuficiente para 29,6 GiB de pesos más estados de inferencia).
- Despliegue: exclusivamente en runtime MLX. No hay GGUF ni safetensors estándar para vLLM/TGI/llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ3.5h-mtp (este) | ~35B LM + 20,5B embedding N-gram; ~3B activos | No disponible | Sin benchmarks | Apache-2.0 | MLX, Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B LM, ~3B activos | No disponible | No disponible | No disponible | Hugging Face (pesos sin cuantizar) |
| Qwen4-35B-A3B original (si existe) | 35B MoE | No disponible | No disponible | Apache-2.0 (habitual en Qwen) | Hugging Face |

Las alternativas comparables en formato cuantizado para MLX/LM Studio no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "Unbound" (uncensored), el modelo probablemente carezca de los filtros de seguridad del Qwen4 original; debe evaluarse el cumplimiento legal antes de uso público.
- La cuantización agresiva (promedio 4,47 bits/peso, con un 40 % a 4 bits trellis y bloques a 3 bits) introduce degradación de calidad frente al modelo en BF16, no cuantificada en la información disponible.
- Solo está disponible en formato MLX con esquema oqh-trellis: no es directamente portable a vLLM, llama.cpp, TGI ni Ollama sin conversión específica.
- Se desconoce la longitud de contexto, los idiomas realmente soportados y los datos de entrenamiento.
- No hay benchmarks publicados ni información sobre sesgos del modelo.
- Repositorio de autor individual (masaomi346), con 93 descargas y 0 likes: sin garantías de mantenimiento ni soporte.
- El tamaño del repo (31,8 GB) y el modelo base están verificados por la model card, pero la configuración de cuantización no ha sido auditada por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masaomi346/Qwen4-35B-A3B-Unbound-oQ3.5h-mtp
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
