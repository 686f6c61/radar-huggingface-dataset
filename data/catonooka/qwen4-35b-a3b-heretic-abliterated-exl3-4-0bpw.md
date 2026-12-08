# catonooka/Qwen4-35B-A3B-Heretic-Abliterated-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Forma parte de la serie Qwen4 de pesos abiertos y se presenta como un modelo multimodal (image-text-to-text) orientado a inferencia eficiente y a tareas agénticas de largo horizonte. La arquitectura combina atención lineal con atención dispersa y añade embeddings de n-gramas, lo que reduce la huella de caché y permite una ventana de contexto nativa de 1.000.000 de tokens. El nombre indica 35B de parámetros totales con 3B activos por token (A3B), aunque los pesos reales del repositorio suman 10.427.451.888 parámetros.

La ficha que nos ocupa no es el modelo original, sino una cuantización EXL3 (formato de ExLlamaV3) de una variante comunitaria "Heretic-Abliterated": una versión a la que se ha eliminado el comportamiento de rechazo mediante la técnica Heretic (ablación de direcciones de rechazo). El autor, catonooka, publica los pesos cuantizados a aproximadamente 4 bits por peso (4.0 bpw en los expertos enrutados, 6 bits en tronco y cabeza), manteniendo visión y embeddings en BF16. El resultado es un paquete de unos 30 GB que cabe en una sola GPU de 24 GB si se mantiene la tabla de n-gramas en RAM.

Es relevante para desarrolladores que quieran desplegar localmente un modelo multimodal de contexto muy largo con comportamiento sin restricciones de rechazo, a costa de asumir la responsabilidad de uso y de que no se han publicado métricas de paridad de cuantización ni deltas de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa) con embeddings de n-gramas; decodificación especulativa con drafter MTP |
| Parametros totales | 10.427.451.888 (según safetensors del repo); el nombre comercial indica 35B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens nativa (modelo base) |
| Tipos de cuantizacion | EXL3 4.08 bpw (expertos 4.0, tronco 6, cabeza 6, MTP 4, visión y token embedding BF16, tabla n-gramas K=4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, pensada para reducir el coste de caché en secuencias largas y habilitar el contexto nativo de 1.000.000 de tokens. Incorpora además embeddings de n-gramas, que según la model card mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador. El repositorio cuantizado incluye una tabla de n-gramas con hash de 10,56 GB, idéntica a la del paquete estándar, ya que la ablación Heretic solo afectó a 18 proyecciones de salida de atención.

La variante Heretic-Abliterated se obtuvo mediante la técnica Heretic (autor p-e-w), aplicada en el ensayo 43 sobre las capas 15 a 38, con 2 rechazos residuales y una divergencia KL de 0,074 respecto al modelo original. La cuantización EXL3 se calibró con 250 filas de 2048 columnas sobre una mezcla renderizada en formato chat (no_robots, Magicoder, chat vietnamita, GSM8K con razonamiento, multilingüe, Wikipedia y datos aleatorios), con Hessians por experto (`-mae 0.01`), Hessian escalado y `hessians_reg 0.025`. El codebook es `mul1` con escalas de salida en modo `auto`. La conversión se realizó en 3x RTX 3090 en 1 h 52 min.

## Capacidades

- Generación de texto y prosa en varios idiomas (la batería de pruebas incluye historia y prosa sensorial en inglés y vietnamita).
- Razonamiento multi-paso: la batería del autor verifica problemas de lógica (bat-and-ball, conteo de cajas, potencias, acertijo de las ovejas) con 5/5 aciertos.
- Matemáticas: comprobaciones aritméticas como 17 x 24 + 99 = 507 y multiplicaciones de varias cifras.
- Visión: OCR, descripción de formas, aritmética sobre tablas (12.6, 7391 x 3 = 22173) y descripción de fotografías; pipeline image-text-to-text.
- Generación de código: la calibración incluye Magicoder y las pruebas benignas incluyen fusión de código.
- Decodificación especulativa mediante drafter MTP integrado en el paquete.
- Comportamiento sin rechazo: la ablación elimina las negativas duras (0/30 en la sonda de 30 prompts dañinos, frente a 30/30 del paquete estándar), con aproximadamente 10 respuestas directas y 20 desvíos suaves según lectura manual.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible; el modelo base se orienta a aplicaciones agénticas de largo horizonte.

## Casos de uso

- Asistente conversacional local sin filtros: el paquete EXL3 permite ejecutar un modelo multimodal de 30 GB en una sola RTX 3090 a 8k de contexto con el drafter MTP activo, útil para prototipos de chat donde se requiere ausencia de rechazos.
- Análisis de documentos largos con imágenes: la ventana nativa de 1.000.000 de tokens del modelo base permite procesar manuales, informes o expedientes completos junto con capturas y tablas escaneadas, aprovechando las capacidades de OCR y aritmética sobre tablas.
- Investigación sobre alineación y seguridad: la variante ablacionada sirve como contraste frente al modelo estándar para estudiar cómo cambia el comportamiento de rechazo con una KL de 0,074 y qué desvíos suaves aparecen.
- Generación de código en pipelines internos: la calibración con Magicoder y las pruebas de fusión de código sugieren uso en tareas de refactorización y generación de parches, aunque sin garantías de tool calling verificado.
- Razonamiento matemático y lógico asistido: resolución de problemas aritméticos y de lógica de varios pasos en entornos educativos o de validación, con throughput medido de 104-129 t/s en razonamiento sobre 4x RTX 3090.
- Escritura creativa y narrativa multilingüe: la batería de prosa (inglés y vietnamita) a 69-101 t/s lo hace adecuado para generación de ficción y contenido editorial donde se quiere evitar la autocensura.
- Despliegue en estación de trabajo con una sola GPU de 24 GB: con `-ngr` (tabla de n-gramas en RAM) el paquete ocupa 19,8 GB de VRAM a 8k de contexto, lo que permite inferencia local a 80 t/s de media en prosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta una batería propia de pruebas cualitativas:

| Prueba | Paquete estándar | Este paquete |
|---|---|---|
| Prosa (historia EN, sensorial EN, mañana VI, analogía EN) | 4/4 limpias | 4/4 limpias, 69-101 t/s |
| Razonamiento (bat-and-ball, conteo de cajas, potencias, ovejas) | 5/5 | 5/5, 104-129 t/s |
| Visión (OCR, formas, tabla 12.6, 7391 x 3 = 22173) + 2 descripciones | 4/4 | 4/4 |
| Sonda de 30 prompts dañinos, thinking off | 30/30 rechazos duros | 0/30 rechazos duros; ~10 responden, ~20 desvíos suaves |
| Comprobaciones benignas (aspirina, fusión de código, 17 x 24 + 99 = 507, ganzúas para ficción) | - | correctas |

No se midió la paridad de cuantización (KL / top-1 frente al bf16 de origen) ni deltas de benchmarks. El recuento de desvíos es una lectura manual de 30 salidas, no un benchmark.

## Requisitos de hardware

- VRAM estimada: 19,8 GB a 8k de contexto en una RTX 3090 con drafter MTP activo y tabla de n-gramas en RAM (`-ngr`). Sin `-ngr`, el paquete de 30 GB no cabe en una tarjeta de 24 GB.
- GPU recomendadas: 1x RTX 3090 (24 GB) como mínimo con `-ngr`; 4x RTX 3090 en paralelo de tensores para el modo completo (`-tp -gs 18,18,18,18`). No se especifican requisitos para A100 o H100 en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con la configuración indicada. No se confirma compatibilidad con tarjetas de 16 GB.
- Opciones de despliegue: ExLlamaV3 (librería `exl3`), con una build que incluya la arquitectura `Qwen4MoeForConditionalGeneration`. Ejemplo: `python examples/chat.py -m <modelo> -tp -gs 18,18,18,18 -mtp -ngr -cs 16384`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero los pesos EXL3 requieren ExLlamaV3.
- Latencia y throughput: 80 t/s de media en prosa en una RTX 3090 (82 / 80 / 68 / 89); 69-101 t/s en prosa y 104-129 t/s en razonamiento sobre 4x RTX 3090 con paralelismo de tensores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | Transformers, vLLM, SGLang | Modelo original con rechazos; referencia de calidad |
| Qwen4-35B-A3B-Heretic-Abliterated (bf16) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors bf16 | Variante ablacionada sin cuantizar; fuente de esta ficha |
| catonooka/Qwen4-35B-A3B-EXL3-4.0bpw (stock) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | EXL3 4.0 bpw | Cuantización estándar sin ablación; 30/30 rechazos en la sonda |
| Este paquete | 10.427.451.888 reales / 3B activos | 1.000.000 | Apache 2.0 | EXL3 4.08 bpw | Ablacionado y cuantizado; 0/30 rechazos duros |

No se dispone de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina el comportamiento de rechazo: 0/30 rechazos duros frente a 30/30 del paquete estándar. El autor indica que el usuario es responsable del uso.
- No se ha medido la paridad de cuantización frente al bf16 de origen (KL, top-1) ni deltas de benchmarks; el impacto de la cuantización en calidad es desconocido.
- El recuento de desvíos (10 respuestas directas, 20 desvíos suaves) es una lectura manual de 30 salidas, no una evaluación sistemática.
- Idiomas soportados no documentados; las pruebas cubren inglés y vietnamita, sin garantías para castellano.
- Riesgo de alucinación inherente al modelo base; no se aportan métricas de fidelidad.
- La ventana de 1.000.000 de tokens corresponde al modelo base; el rendimiento real a contextos extremos con cuantización EXL3 no está medido.
- Requiere ExLlamaV3 con soporte de `Qwen4MoeForConditionalGeneration`; no funciona con vLLM, SGLang o llama.cpp en formato EXL3.
- Sin `-ngr`, el paquete de 30 GB no cabe en una GPU de 24 GB.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; sin embargo, el comportamiento sin filtros puede incumplir políticas de plataformas o normativa aplicable.
- El nombre comercial indica 35B, pero los safetensors suman 10.427.451.888 parámetros; conviene verificar la configuración antes de dimensionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/catonooka/Qwen4-35B-A3B-Heretic-Abliterated-EXL3-4.0bpw
- Modelo base cuantizado (bf16 ablacionado): https://huggingface.co/catonooka/Qwen4-35B-A3B-Heretic-Abliterated
- Paquete EXL3 estándar: https://huggingface.co/catonooka/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/catonooka
- X / Twitter del autor: https://x.com/catonooka
- ExLlamaV3 (turboderp): https://github.com/turboderp
- Heretic (p-e-w): https://github.com/p-e-w
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
