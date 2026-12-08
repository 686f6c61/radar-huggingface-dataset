# BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk

## Resumen

Bull-senuna-nemotron-3.5-lightning-cssk es un ajuste fino (fine-tuning) del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario BullAIDestiny. Se trata de un modelo de generación de texto de arquitectura Nemotron-H (híbrida, con componentes de estado recurrente y atención), con aproximadamente 31.580 millones de parámetros totales y un diseño tipo Mixture of Experts (MoE) con unos 3.000 millones de parámetros activos por token, según indica el sufijo "30B-A3B" del nombre del modelo base.

El modelo parte del checkpoint de NVIDIA y se ha sometido a un proceso de continued-pretraining y optimización orientada a conversación (chat-vector, RFT) para mejorar su comportamiento en checo (cs) y eslovaco (sk), manteniendo el inglés (en) como idioma de soporte. Su relevancia radica en cubrir las lenguas eslavas occidentales, tradicionalmente poco representadas en los grandes modelos abiertos, partiendo de una base eficiente en cómputo gracias a su arquitectura MoE.

El acceso es restringido (gated): requiere aceptar las condiciones en Hugging Face. La licencia declarada es openmdw-1.1 (etiquetada como "other"), y el repositorio ocupa 65,8 GB en formato safetensors, lo que refleja pesos en BF16. Es un modelo privado en el momento de la consulta, con cero descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida: atencion + estado recurrente, tipo MoE) |
| Parametros totales | 31.577.937.344 (~31,58 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | cs (checo), sk (eslovaco), en (ingles) |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del checkpoint base de NVIDIA, que combina capas de atención con mecanismos de estado recurrente (recurrent state) en un esquema híbrido. El sufijo "30B-A3B" indica un diseño Mixture of Experts con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Los pesos se distribuyen en 31.577.937.344 parámetros reales según el recuento de safetensors.

El proceso de ajuste declarado incluye continued-pretraining sobre el checkpoint de NVIDIA, junto con técnicas de optimización para conversación (chat-vector) y RFT (Rejection Fine-Tuning o Reinforcement Fine-Tuning, la abreviatura no se detalla en la información disponible). El objetivo es adaptar el modelo al checo y al eslovaco sin perder el rendimiento en inglés. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Generación de texto conversacional multi-turno en checo, eslovaco e inglés.
- Razonamiento y respuesta a instrucciones en las tres lenguas declaradas.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües limitadas a cs, sk y en según los tags del repositorio.
- Capacidad especial de "thinking mode": no disponible.
- Visión o audio: no disponible (el pipeline es text-generation).
- Integración con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Atención al cliente en checo y eslovaco: el modelo puede gestionar conversaciones multi-turno en estas lenguas gracias a su ajuste específico, adecuado para empresas que operan en la República Checa o Eslovaquia y necesitan un asistente local sin depender de APIs propietarias.
- Traducción y localización cs/sk/en: útil para pipelines de traducción automática entre checo, eslovaco e inglés, aprovechando el continued-pretraining sobre estas lenguas.
- Generación de contenido editorial en eslovaco y checo: redacción de artículos, descripciones de producto o correos con registro conversacional, donde el ajuste chat-vector aporta coherencia de estilo.
- Asistente conversacional autoalojado: al ser un modelo MoE de ~3 B activos, puede desplegarse en infraestructura propia con requisitos de cómputo moderados frente a un denso de 30 B, útil para organizaciones con requisitos de soberanía de datos.
- Procesamiento de documentación administrativa checa/eslovaca: resumen y reescritura de textos formales en estas lenguas, donde los modelos genéricos suelen tener menor cobertura.
- Investigación en adaptación lingüística: como caso de estudio de continued-pretraining y RFT sobre un modelo base de NVIDIA para lenguas de bajos recursos, útil para investigadores que estudien transferencia entre inglés y lenguas eslavas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,58 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- VRAM estimada en cuantización de 8 bits: ~32 GB para pesos; en 4 bits: ~16 GB para pesos (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas en BF16: NVIDIA A100 80 GB, H100 80 GB, o múltiples GPU de 24-48 GB con tensor parallelism.
- GPU de consumo: un modelo de 31,58 B en BF16 no cabe en una RTX 4090 (24 GB); en cuantización de 4 bits podría caber ajustadamente, pero no hay confirmación de soporte de GGUF ni de cuantizaciones publicadas.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bull-senuna-nemotron-3.5-lightning-cssk | ~31,58 B | ~3 B | no disponible | openmdw-1.1 | Gated, privado |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | ~30 B | ~3 B | no disponible | no disponible | Público en HF |
| Alternativas densas de ~30 B (p. ej. familia Llama o Qwen) | ~30 B | denso (todos activos) | variable | variable | Público |

La comparación directa con alternativas densas de tamaño similar es favorable en coste de inferencia para el modelo MoE, al activar solo ~3 B parámetros por token. No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias de calidad.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata.
- Modelo privado y con cero descargas: no hay validación comunitaria ni informes de uso en producción.
- Cobertura lingüística limitada a cs, sk y en; el rendimiento en otras lenguas no está garantizado.
- Licencia openmdw-1.1 etiquetada como "other": conviene revisar los términos exactos antes de uso comercial, ya que las condiciones de la licencia del modelo base de NVIDIA pueden imponer restricciones adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- No hay información sobre longitud de contexto, lo que impide garantizar ventanas largas en producción.
- No se confirma soporte de tool calling ni de agentes; no debe asumirse sin verificación.
- Sin benchmarks publicados: no es posible comparar su calidad frente al modelo base ni frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
