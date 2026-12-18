# ET/gemma-2-2b_dolly_full_42_helpful_dpo_full_42

## Resumen

`ET/gemma-2-2b_dolly_full_42_helpful_dpo_full_42` es un ajuste fino del modelo base Gemma 2 de 2B parámetros, publicado por el usuario ET en Hugging Face. El modelo se ha entrenado mediante DPO (Direct Preference Optimization) utilizando la librería TRL, partiendo presumiblemente del dataset Dolly para la fase de ajuste y aplicando después optimización de preferencias orientada a la utilidad ("helpful").

Se trata de un modelo de generación de texto conversacional de 2.614.341.888 parámetros (aproximadamente 2,6B), empaquetado en formato safetensors y compatible con la librería `transformers` y con text-generation-inference. Su relevancia radica en ser un ejemplo de pipeline de alineación con DPO sobre un modelo pequeño, lo que permite experimentar con técnicas de preferencia en hardware de consumo.

La información pública disponible es muy limitada: la model card es una plantilla autogenerada por TRL sin detalles sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia explícita, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 2, según el nombre del modelo) |
| Parametros totales | 2.614.341.888 (~2,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 2 2B, un transformer decoder-only de la familia Gemma 2 de Google DeepMind. El sufijo del nombre (`dolly_full_42_helpful_dpo_full_42`) sugiere un entrenamiento en dos fases: primero un ajuste supervisado sobre el dataset Dolly y después una fase de DPO orientada a respuestas útiles. No se especifican el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros de DPO.

La técnica de alineación empleada es DPO (Direct Preference Optimization), introducida en el paper de Rafailov et al. (NeurIPS 2023), que optimiza directamente el modelo de política sobre pares de preferencias sin necesidad de un modelo de recompensa separado. El entrenamiento se realizó con TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se documentan innovaciones técnicas adicionales ni detalles sobre el proceso de destilación o regularización.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card muestra un ejemplo con `pipeline` y mensajes con rol `user`).
- Ajuste orientado a respuestas útiles mediante DPO, lo que debería mejorar la calidad percibida de las respuestas frente al modelo base.
- Compatible con `transformers` y con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: al ser un modelo de ~2,6B parámetros, puede ejecutarse en GPUs de consumo y usarse para experimentar con pipelines de chat antes de escalar a modelos mayores.
- Investigación en alineación con DPO: sirve como referencia reproducible de un pipeline TRL + DPO sobre un modelo pequeño, útil para comparar hiperparámetros y datasets de preferencias.
- Evaluación de ajuste sobre Dolly: permite estudiar el efecto de un ajuste supervisado con Dolly seguido de DPO en tareas de instrucciones generales.
- Generación de texto en entornos con recursos limitados: su tamaño permite desplegarlo en una única GPU consumer para tareas de generación de texto de baja latencia.
- Base para experimentos de cuantización: al estar en safetensors, puede convertirse a GGUF o cuantizarse a 4/8 bits para comparar degradación de calidad.
- Educación y demos: útil para mostrar en talleres cómo se construye y evalúa un modelo alineado con DPO usando TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 6-8 GB en total según longitud de contexto).
- VRAM estimada en cuantización 8 bits: ~2,6-3,5 GB; en 4 bits: ~1,5-2,5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para fp16 (RTX 3060 12GB, RTX 4070, RTX 4090); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en RTX 3060 12GB o superiores en fp16; en GPUs de 8 GB con cuantización.
- Opciones de despliegue: `transformers` (confirmado), text-generation-inference (tag `endpoints_compatible`), y previsiblemente llama.cpp/Ollama/vLLM tras conversión a GGUF, aunque no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ET/gemma-2-2b_dolly_full_42_helpful_dpo_full_42 | ~2,6B | no disponible | no disponible | Hugging Face (0 descargas) |
| Gemma 2 2B (base, Google) | ~2,6B | 8K (según documentación pública de Gemma 2) | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5 1.5B Instruct | ~1,5B | 32K | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2B | 128K | Llama 3.2 Community License | Hugging Face |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; se incluyen solo como referencia orientativa. El modelo de ET no tiene métricas publicadas que permitan comparar rendimiento.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada por TRL: no documenta dataset, hiperparámetros, evaluación ni uso previsto.
- La licencia no está especificada ("licence: license"), lo que impide confirmar si el uso comercial está permitido; además, al derivar de Gemma 2, podrían aplicar los términos de Google.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación: no evaluado en la información disponible; modelos de 2,6B tienden a alucinar más que modelos mayores.
- Sesgos conocidos: no documentados; al heredar el modelo base Gemma 2 y el dataset Dolly, puede arrastrar sesgos de ambos.
- No hay evidencia de evaluación de seguridad, toxicidad ni robustez frente a jailbreaks.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-17: es un modelo experimental sin validación comunitaria.
- El tamaño del repo (10,5 GB) es notablemente superior al de los pesos en fp16 (~5,2 GB), lo que sugiere que puede contener checkpoints intermedios o duplicados; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/ET/gemma-2-2b_dolly_full_42_helpful_dpo_full_42
- Paper DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl
