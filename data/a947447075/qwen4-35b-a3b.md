# A947447075/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el autor A947447075 en Hugging Face bajo el identificador `A947447075/Qwen4-35B-A3B`. Según la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) combinada con un Mixture of Experts (MoE) de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. La model card declara 35B de parámetros con 3B activos, más 20B de embeddings n-gram y 2B de MTP; sin embargo, el recuento real de safetensors asciende a 56.823.261.843 parámetros.

El modelo está diseñado para cargas de trabajo agénticas de largo horizonte, con una ventana de contexto nativa de 1.048.576 tokens y soporte de entrada image-text-to-text. La arquitectura incorpora embeddings n-gram de bigramas y trigramas en la capa 2, atención dispersa con un presupuesto de 512 bloques (2048 tokens) y un módulo MTP (multi-token prediction) de una capa entrenado con múltiples pasos, lo que habilita decodificación especulativa.

Es relevante ahora porque la model card lo presenta como parte de la expansión de la familia Qwen4 hacia pesos abiertos, con licencia Apache 2.0, compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed, y un enfoque explícito en eficiencia de tokens y reducción de la huella de caché en secuencias largas. No obstante, el repositorio no registra descargas ni likes en el momento de la consulta y la información publicada es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parámetros totales | 35B declarados en la model card (56.823.261.843 según safetensors) |
| Parámetros activos | 3B activados (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un layout oculto de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con presupuesto de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, activando 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Se añade un embedding n-gram de 10.000.000 de entradas (bigramas y trigramas) en la capa 2, un gated residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa más allá de la presencia del módulo MTP.

## Capacidades

- Generación de texto y razonamiento de propósito general como modelo causal.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Codificación de software, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: la model card menciona Terminal Bench 4.1, FrontierCode-AA 2.0, APEX-Agents v1.1 y AutomationBench-AA como benchmarks evaluados.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles de esfuerzo claramente diferenciados.
- Ventana de contexto nativa de 1.048.576 tokens, adecuada para tareas de documentación extensa y agentes de larga duración.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de larga duración: el contexto nativo de 1.048.576 tokens y la arquitectura de atención lineal permiten mantener estado de tarea durante sesiones prolongadas sin recolocar la caché, lo que encaja con flujos de trabajo agénticos multi-paso.
- Desarrollo frontend asistido: la model card destaca competencia en frontend y creatividad visual; el modelo puede generar componentes, maquetación y código de interfaz a partir de capturas o especificaciones, apoyándose en el codificador de visión.
- Modelado 3D y desarrollo de videojuegos: integrado en herramientas profesionales, puede asistir en la generación de scripts, shaders y lógica de juego, con contexto suficiente para mantener la coherencia de un proyecto mediano.
- Automatización de flujos de trabajo profesionales: la model card cita Work360 como benchmark interno de flujos industriales y profesionales, lo que sugiere uso en asistentes de productividad que procesan documentos, correos y tareas administrativas.
- Análisis de documentación extensa con imágenes: al combinar visión y contexto largo, puede procesar manuales técnicos, informes con gráficos y contratos, respondiendo preguntas sobre el conjunto completo sin fragmentación.
- Evaluación de agentes en terminal y automatización: el modelo está evaluado en Terminal Bench 4.1 y AutomationBench-AA, por lo que es adecuado para tareas de línea de comandos, scripting y automatización de operaciones.
- Despliegue autoalojado en producción: la compatibilidad con vLLM, SGLang y TokenSpeed permite servirlo en infraestructura propia con motores de alto rendimiento, útil para equipos que requieren control de datos.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y referencias a benchmarks, pero no presenta los valores numéricos en texto. Los benchmarks citados son:

| Benchmark | Fuente | Resultado numérico |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible |
| AutomationBench-AA | Artificial Analysis | no disponible |
| APEX-Agents v1.1 | Mercor leaderboard | no disponible |
| Work360 | Benchmark interno del autor | no disponible |
| ChartoGraphy | Benchmark del autor (min_pixels 4096×32×32) | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible; los valores solo aparecen en una imagen no transcrita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parámetros en safetensors y un repo de 113,7 GB, la inferencia en precisión completa requiere varios aceleradores; en cuantización de 4 bits podría situarse en el rango de 30-40 GB, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Por tamaño, un despliegue en precisión completa requeriría múltiples A100/H100; el autor no especifica configuraciones.
- ¿Cabe en GPU de consumo? No disponible. Con cuantizaciones agresivas podría ser viable en GPUs de 24-48 GB, pero no hay confirmación oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de eficiencia por la atención lineal y la reducción de caché, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como predecesor arquitectónico, pero no ofrece especificaciones comparables de parámetros, contexto o rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) | 1.048.576 | Apache 2.0 | Pesos abiertos en HF |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento real de parámetros en safetensors (56.823.261.843) no coincide con los 35B declarados en la model card; conviene verificar la configuración antes de planificar el despliegue.
- El repositorio no registra descargas ni likes, y la fecha de creación es reciente (2026-12-05); no hay evidencia de validación independiente por parte de la comunidad.
- La model card no detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO, lo que dificulta evaluar sesgos y comportamientos no deseados.
- No se especifican los idiomas soportados; el rendimiento multilingüe es desconocido.
- No se han publicado resultados numéricos de benchmarks en texto, solo en una imagen; la comparación con otros modelos no es verificable.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- El tamaño del repo (113,7 GB) y el número de parámetros implican requisitos de hardware elevados; no hay guías oficiales de cuantización.
- La model card menciona un servicio gestionado en Qwen Cloud, pero no se confirma su disponibilidad ni condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/A947447075/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
