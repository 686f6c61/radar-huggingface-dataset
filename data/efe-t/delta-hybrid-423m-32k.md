# efe-T/delta-hybrid-423m-32k

## Resumen

Delta-hybrid-423m-32k es un modelo de lenguaje preentrenado de 423,2 millones de parámetros (281,5 M no de embedding) desarrollado por el usuario efe-T y publicado en Hugging Face bajo licencia MIT. Su rasgo distintivo es su arquitectura híbrida, que intercala capas de memoria con regla delta con compuerta (gated delta-rule) y capas de atención GQA con ventana deslizante de 2048 tokens, en una proporción 2:1 y un total de 24 capas. Esta combinación busca reducir el coste computacional y de memoria de la atención cuadrática manteniendo la capacidad de modelar dependencias de largo alcance.

El modelo ha sido entrenado sobre el dataset FineWeb-Edu (shards tokenizados con GPT-2, vocabulario de 50 304 tokens) y admite una longitud de contexto de hasta 32 768 tokens. Según la información del autor, el entrenamiento se detuvo en el paso 4 568 tras procesar 1 347 158 016 tokens en 150 minutos, con una pérdida de validación de 2,9810 (perplejidad 19,71) a contexto completo de 32 768 tokens.

Es relevante ahora como ejemplo de la tendencia hacia arquitecturas híbridas eficientes (atención + estado recurrente/lineal) para contextos largos en modelos de escala pequeña, y por su carácter totalmente reproducible: los checkpoints incluyen estados de optimizador, scheduler y RNG, además del cursor exacto del shard de FineWeb-Edu, lo que permite reanudar el entrenamiento de forma determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas gated delta-rule y capas de atención GQA con sliding window (layout `DDADDADDADDADDADDADDADDA`, 24 capas) |
| Parametros totales | 423,2 M (281,5 M no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (ventana de atención W=2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints `.pt` de PyTorch con `model_state_dict` y estados de optimizador) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 24 capas con dimensión oculta d=1024 y 8 cabezas de consulta con 2 cabezas KV (GQA). El layout alterna capas de memoria gated delta-rule (D) y capas de atención con ventana deslizante de 2048 tokens (A) en proporción 2:1. La regla delta con compuerta es una variante de memoria lineal recurrente que actualiza un estado matricial de forma multiplicativa, lo que permite propagar información a través de secuencias largas sin el coste cuadrático de la atención completa. Las capas de atención se limitan a una ventana local de 2048 tokens, de modo que el contexto efectivo de 32 768 tokens se cubre combinando la memoria recurrente con la atención local.

El entrenamiento se realizó sobre `karpathy/fineweb-edu-100B-gpt2-token-shards` con vocabulario de 50 304 tokens (BPE de 50K). El run alcanzó el paso 4 568 con 1 347 158 016 tokens procesados en 150 minutos totales, y una pérdida de validación de 2,9810 (PPL 19,71) evaluada a T=32 768. Se emplearon kernels específicos: `varlen` para la atención y `qla` para la parte delta. Los checkpoints son reanudables de forma independiente e incluyen estados de los optimizadores (`embed`, `head`, `NorMuon`, `scalar`, `timescale`), estado del scheduler, estados RNG de Python/NumPy/PyTorch/CUDA y el cursor exacto del shard de datos.

## Capacidades

- Generación de texto autoregresiva en inglés (el corpus de entrenamiento es FineWeb-Edu, de contenido educativo en inglés).
- Modelado de dependencias de largo alcance hasta 32 768 tokens gracias a la combinación de memoria delta-rule y atención local.
- Capacidad de continuación y reanudación exacta del preentrenamiento desde cualquier checkpoint.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin ajuste por instrucciones).
- Capacidades multilingües: no disponible; el entrenamiento se limita a FineWeb-Edu en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas híbridas: sirve como banco de pruebas reproducible para comparar capas gated delta-rule frente a atención pura en tareas de modelado de lenguaje, gracias a los checkpoints con estados completos de optimizador y RNG.
- Experimentos de contexto largo: con 32 768 tokens de contexto y atención local de 2048, es adecuado para estudiar el comportamiento de la memoria recurrente en tareas de recuperación de información a larga distancia (p. ej., needle-in-a-haystack) sin el coste de atención cuadrática.
- Fine-tuning sobre dominio educativo: al estar preentrenado sobre FineWeb-Edu, es un punto de partida razonable para ajuste supervisado en tareas de preguntas y respuestas o resumen de material educativo en inglés.
- Generación de texto asistida en local: con 423 M de parámetros, puede ejecutarse en GPU de consumo una vez convertido a formatos de inferencia eficientes, aunque la información no confirma soporte de GGUF o llama.cpp.
- Reproducción de pipelines de entrenamiento: el formato de checkpoint (cursor de shard, estados RNG, scheduler) permite reproducir exactamente el run y validar recetas de entrenamiento a pequeña escala.
- Estudio de eficiencia computacional: útil para medir throughput y consumo de memoria de kernels `varlen` y `qla` en GPUs de gama media frente a transformers densos de tamaño comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación de 2,9810 (perplejidad 19,71) a contexto de 32 768 tokens sobre FineWeb-Edu.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 423 M de parámetros en bf16 requieren aproximadamente 0,85 GB de pesos; en fp32, unos 1,7 GB, a lo que hay que sumar el estado de la memoria delta-rule y las activaciones.
- GPU recomendadas: no disponibles en la información. Por tamaño, cualquier GPU con al menos 8 GB de VRAM debería poder alojar los pesos en bf16.
- ¿Cabe en GPU de consumo? Sí, por el tamaño del modelo; no se especifican modelos concretos.
- Opciones de despliegue: la información solo documenta carga mediante PyTorch y el paquete `HGpt` con `checkpoint_io`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta 150 minutos de entrenamiento para 1 347 M de tokens, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efe-T/delta-hybrid-423m-32k | 423,2 M | 32 768 | Híbrida delta-rule + GQA local | MIT | Hugging Face (219 descargas) |
| Alternativas de ~400 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base preentrenado: no está ajustado por instrucciones ni alineado con RLHF/DPO, por lo que no es adecuado para uso conversacional directo sin fine-tuning.
- Idioma: el entrenamiento se limita a FineWeb-Edu, corpus en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Riesgo de alucinación: inherente a los modelos de lenguaje preentrenados; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se han documentado análisis de sesgos; FineWeb-Edu filtra contenido educativo, pero puede arrastrar sesgos del corpus web.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni documentación sobre seguridad o robustez en producción.
- Escala pequeña: 423 M de parámetros limitan la calidad frente a modelos de mayor tamaño; la perplejidad de validación de 19,71 es el único indicador disponible.
- Soporte de ecosistema limitado: no se confirma compatibilidad con formatos estándar de inferencia (GGUF, safetensors) ni con servidores de inferencia habituales; requiere el código del autor (`HGpt`, `checkpoint_io`).
- Contexto efectivo: aunque se anuncia 32 768 tokens, la atención es local (W=2048) y la cobertura de largo alcance depende de la memoria delta-rule, cuyo comportamiento no está evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/delta-hybrid-423m-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/fineweb-edu-100B-gpt2-token-shards
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
