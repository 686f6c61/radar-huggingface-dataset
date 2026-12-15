# emirhan0312/Angel-30B-A3B

## Resumen
Angel-30B-A3B es un ajuste fino (finetune) subido por el usuario emirhan0312 a Hugging Face, derivado del modelo base unsloth/Qwen3-30B-A3B. Se trata de un modelo de la familia Qwen3 en variante MoE (Mixture of Experts), entrenado con la librería Unsloth y la arquitectura qwen3_moe, lo que sugiere un ajuste eficiente en memoria sobre el checkpoint original de Qwen3-30B-A3B.

El modelo se publica bajo licencia Apache 2.0, con etiqueta de idioma inglés y compatible con text-generation-inference y transformers. El repositorio tiene un tamaño de 0,1 GB, lo que indica que probablemente contiene únicamente adaptadores o pesos parciales, no el modelo completo en precisión completa.

Su relevancia es limitada: no presenta descargas ni likes, no incluye documentación sobre el dataset de entrenamiento, hiperparámetros ni evaluaciones. Es un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (Mixture of Experts, familia Qwen3) |
| Parametros totales | 30B (según nombre del modelo base Qwen3-30B-A3B) |
| Parametros activos | 3B (según nombre del modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura qwen3_moe del checkpoint base unsloth/Qwen3-30B-A3B, un transformer con mezcla de expertos donde se activan aproximadamente 3B parámetros de un total de 30B. El ajuste se realizó con Unsloth, una librería optimizada para fine-tuning de bajo consumo de memoria, y se etiqueta con trl (Transformer Reinforcement Learning), lo que indica que probablemente se usó TRL para el entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF, DPO u otra técnica de alineamiento, ni sobre innovaciones técnicas específicas del ajuste. El tamaño del repositorio (0,1 GB) sugiere que se publicaron adaptadores o pesos parciales, no el modelo completo.

## Capacidades
- Generación de texto en inglés, heredada del modelo base Qwen3-30B-A3B.
- Razonamiento y resolución de problemas, presumiblemente conservados del modelo base.
- Generación de código y matemáticas, presumiblemente conservados del modelo base.
- Soporte de tool calling / function calling: no confirmado en la información disponible, aunque el modelo base Qwen3 lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Experimentación con fine-tuning de modelos MoE: el modelo sirve como ejemplo de ajuste con Unsloth sobre Qwen3-30B-A3B para desarrolladores que quieran replicar el flujo de trabajo.
- Prototipado de asistentes en inglés: puede usarse para generar texto en inglés en entornos de prueba, aunque sin garantías de calidad por falta de evaluaciones.
- Investigación sobre adaptadores de bajo rango: al publicarse presumiblemente como adaptadores, es útil para estudiar técnicas de PEFT sobre arquitecturas MoE.
- Integración en pipelines de text-generation-inference: la etiqueta endpoints_compatible sugiere compatibilidad con TGI para pruebas de despliegue.
- Evaluación comparativa de finetunes comunitarios: útil como caso de estudio de modelos subidos sin documentación ni benchmarks.
- Aprendizaje de flujos Unsloth + TRL: el repositorio documenta el uso de estas herramientas para ajustar modelos Qwen3 MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; para un modelo MoE de 30B con 3B activos en precisión completa se requerirían aproximadamente 60 GB, y en cuantización de 4 bits alrededor de 16-18 GB, pero estos valores son estimaciones generales no confirmadas para este checkpoint.
- GPU recomendadas: no disponible en la información proporcionada; para el modelo base Qwen3-30B-A3B se suelen usar A100, H100 o GPUs consumer de gama alta con cuantización.
- Cabe en consumer GPU: no confirmado; con cuantización agresiva podría caber en GPUs de 24 GB, pero no hay datos del autor.
- Opciones de despliegue: transformers y text-generation-inference (según etiquetas); no se mencionan vLLM, llama.cpp, Ollama ni TGI explícitamente más allá de la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Angel-30B-A3B | 30B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-30B-A3B (base) | 30B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (oficial) |
| unsloth/Qwen3-30B-A3B | 30B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Unsloth) |

El modelo es un finetune comunitario del checkpoint de Unsloth, por lo que su comparación natural es con el modelo base y con el checkpoint de Unsloth. No hay datos de rendimiento que permitan establecer diferencias cuantitativas.

## Limitaciones y advertencias
- Sin documentación sobre el dataset de entrenamiento: se desconoce qué datos se usaron y si introducen sesgos.
- Riesgo de alucinación: no evaluado; el modelo base Qwen3 tiene riesgos conocidos, pero este finetune no aporta métricas.
- Limitación de idioma: etiquetado solo en inglés, sin soporte multilingüe confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveat de producción: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no se recomienda su uso en producción sin evaluación propia.
- Tamaño del repositorio (0,1 GB): sugiere que no contiene pesos completos, por lo que puede requerir cargar el modelo base además de los adaptadores.
- Fecha de creación futura (2026-12-15): posible inconsistencia en los metadatos que conviene verificar.

## Enlaces
- Hugging Face: https://huggingface.co/emirhan0312/Angel-30B-A3B
- Modelo base: https://huggingface.co/unsloth/Qwen3-30B-A3B
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
