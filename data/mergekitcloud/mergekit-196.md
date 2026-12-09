# MergekitCloud/mergekit-196

## Resumen

MergekitCloud/mergekit-196 es un modelo de lenguaje de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) obtenido mediante la fusión de tres modelos de la familia Qwen2.5: Qwen/Qwen2.5-14B, Qwen/Qwen2.5-14B-Instruct y Qwen/Qwen2.5-Coder-14B-Instruct. Lo desarrolla el usuario MergekitCloud y se publica en Hugging Face como un experimento de fusión automatizada usando la herramienta mergekit, que permite combinar pesos de modelos preentrenados sin necesidad de reentrenamiento.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 y busca combinar las capacidades de razonamiento general del modelo base con el ajuste conversacional del Instruct y la especialización en código del Coder-Instruct. La fusión se realizó con el método Model Stock, descrito en el paper arXiv:2403.19522, que promedia los pesos de los modelos participantes ponderándolos respecto a un modelo base.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada más allá de la configuración de fusión, sin licencia declarada y sin datos de benchmarks. Es útil como referencia de cómo se construyen fusiones con mergekit sobre la familia Qwen2.5, pero no como un modelo listo para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos fusionados con Model Stock |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los modelos Qwen2.5-14B base soportan 32.768 tokens, pero no se confirma para esta fusion) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Se parte de Qwen/Qwen2.5-14B como modelo base y se combinan los pesos de Qwen/Qwen2.5-14B-Instruct y Qwen/Qwen2.5-Coder-14B-Instruct mediante el método Model Stock, con normalización activada y precisión bfloat16. Model Stock (paper arXiv:2403.19522) calcula los pesos fusionados como una combinación lineal ponderada que aproxima la media de los modelos participantes respecto al base, lo que en la práctica preserva el conocimiento del modelo base mientras incorpora parte del ajuste instruct y de la especialización en código.

Los tres modelos de origen son transformers decoder-only de Qwen2.5 con 14,8 mil millones de parámetros, entrenados por Alibaba con datos multilingües y ajustados con RLHF/DPO en las variantes Instruct y Coder-Instruct. La fusión no añade datos de entrenamiento nuevos ni etapas de alineación adicionales; simplemente recombina pesos ya entrenados. No se dispone de información sobre el dataset, el número de tokens ni las técnicas de alineación aplicadas específicamente a esta fusión, más allá de lo heredado de los modelos de origen.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen2.5-14B e Instruct.
- Generación y comprensión de código, heredada de Qwen2.5-Coder-14B-Instruct.
- Conversación multi-turno, por la contribución del modelo Instruct.
- Soporte de tool calling / function calling: no confirmado para esta fusión; los modelos Qwen2.5-Instruct de origen lo soportan, pero no hay verificación en esta mezcla.
- Razonamiento multi-paso y uso como agente: no confirmado; depende de cuánto del comportamiento instruct se preserve tras la fusión.
- Capacidades multilingües: no disponibles; se espera herencia parcial de Qwen2.5, pero sin datos declarados.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Evaluación de técnicas de fusión: sirve como caso de estudio para comparar Model Stock frente a otros métodos (SLERP, TIES, DARE) sobre modelos Qwen2.5 de 14B, midiendo la degradación o mejora en tareas de código y conversación.
- Generación de código asistida en entornos controlados: al incorporar pesos de Qwen2.5-Coder-14B-Instruct, puede emplearse en tareas de autocompletado o generación de funciones, siempre tras validar su calidad real con benchmarks propios.
- Prototipado de asistentes conversacionales: la contribución del modelo Instruct permite experimentar con diálogos multi-turno en fase de diseño, antes de comprometerse con un modelo con licencia clara.
- Investigación sobre olvido catastrófico en fusiones: útil para estudiar qué capacidades del Coder-Instruct y del Instruct se preservan y cuáles se diluyen al promediar pesos.
- Base para cuantización y despliegue ligero: al ser un modelo denso de 14B, puede cuantizarse a 4 bits y probarse en GPUs de consumo, aunque el autor no publica versiones cuantizadas.
- Comparación de linajes Qwen2.5: permite analizar diferencias de comportamiento entre el base, el Instruct y el Coder-Instruct fusionados, como referencia para elegir el modelo adecuado en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 29,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 32 GB o más.
- VRAM estimada en cuantización 8 bits: alrededor de 15 GB; en 4 bits, alrededor de 8-9 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización 8 bits o inferior.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), y en 8 bits en 24 GB.
- Opciones de despliegue: transformers, vLLM, TGI (el tag text-generation-inference está presente), llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MergekitCloud/mergekit-196 | ~14,8 B | no disponible | no disponible | Hugging Face, 0 descargas | Fusión Model Stock sin evaluar |
| Qwen/Qwen2.5-14B-Instruct | ~14,8 B | 32.768 tokens (ampliable) | Apache 2.0 (Qwen2.5) | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| Qwen/Qwen2.5-Coder-14B-Instruct | ~14,8 B | 32.768 tokens (ampliable) | Apache 2.0 (Qwen2.5) | Hugging Face, ampliamente usado | Especializado en código, benchmarks publicados |
| Qwen/Qwen2.5-14B | ~14,8 B | 32.768 tokens (ampliable) | Apache 2.0 (Qwen2.5) | Hugging Face | Modelo base sin ajuste instruct |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia de los modelos Qwen2.5 de origen y la del artefacto fusionado.
- Sin benchmarks ni evaluación publicada: el rendimiento real de la fusión es desconocido y puede ser inferior al de cualquiera de los modelos de origen en tareas específicas.
- Riesgo de alucinación: heredado de los modelos Qwen2.5, agravado por la posible dilución de la alineación instruct tras el promediado de pesos.
- Sin model card detallada: no se documentan sesgos, idiomas, contexto efectivo ni limitaciones conocidas.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.
- Contexto no confirmado: aunque los Qwen2.5-14B soportan 32.768 tokens, la fusión no declara esta cifra y podría degradarse en ventanas largas.
- Tool calling y comportamiento agéntico no verificados: no se debe asumir que la fusión preserve estas capacidades del Instruct original.
- Fecha de creación futura (2026-12-08): metadato anómalo que sugiere un artefacto generado automáticamente; conviene tratarlo con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/MergekitCloud/mergekit-196
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Modelo Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo Qwen2.5-Coder-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio mergekit: https://github.com/cg123/mergekit
- Paper Model Stock: https://arxiv.org/abs/2403.19522
