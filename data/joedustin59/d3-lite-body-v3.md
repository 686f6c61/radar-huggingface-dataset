# joedustin59/d3-lite-body-v3

## Resumen

d3-lite-body-v3 es un modelo de lenguaje de aproximadamente 853 millones de parámetros publicado por el usuario joedustin59 en Hugging Face. Se trata de un fine-tuning mediante LoRA (r=32) sobre las proyecciones q/k/v/o del modelo base 1lock/zils-lite-bc88, que a su vez deriva de un cuerpo Qwen3.5-0.8B. El entrenamiento se orientó a tareas de "calidad de decisión" dentro del contexto del pool d3-lite de SN127, un entorno de evaluación distribuida de modelos.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y un tamaño de repositorio de 1,7 GB. La información pública disponible es muy limitada: no hay model card detallada, no se especifican idiomas soportados, no hay pipeline declarado ni resultados de benchmarks. Esto lo sitúa como un artefacto de investigación de nicho más que como un modelo listo para producción.

Su relevancia es acotada: resulta útil para quienes participan en el ecosistema SN127 o quieren reproducir el fine-tuning sobre la familia Qwen3.5-0.8B. Para cualquier otro uso, conviene tratarlo como un modelo experimental sin garantías documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B), fine-tuning LoRA sobre q/k/v/o |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de 1lock/zils-lite-bc88, un cuerpo Qwen3.5-0.8B, y aplica un fine-tuning LoRA con rango 32 únicamente sobre las proyecciones de atención q/k/v/o. No se modifican las capas MLP ni la cabeza de salida según la información disponible, lo que sugiere un ajuste relativamente ligero orientado a modificar el comportamiento de atención más que a inyectar conocimiento nuevo.

El entrenamiento se describe como orientado a "decision-quality tasks" dentro del pool d3-lite de SN127. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva heredada del cuerpo Qwen3.5-0.8B.
- Razonamiento y toma de decisiones en el dominio específico para el que fue ajustado (decision-quality tasks), según la model card.
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base y no están documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Experimentación en el pool SN127: usar el modelo como participante del pool d3-lite para evaluar calidad de decisión en el marco de evaluación distribuida de SN127, que es su propósito declarado.
- Reproducción de fine-tuning LoRA: servir como referencia para replicar el ajuste r=32 sobre q/k/v/o en la familia Qwen3.5-0.8B y comparar configuraciones.
- Investigación sobre ajuste selectivo de atención: estudiar cómo el fine-tuning exclusivo de proyecciones q/k/v/o afecta al comportamiento frente al modelo base.
- Prototipado ligero en local: al tener ~853 M de parámetros, puede ejecutarse en GPUs de consumo para pruebas de generación de texto en entornos de desarrollo.
- Evaluación comparativa de modelos pequeños: incluirlo como baseline en estudios de modelos sub-1B frente a otros fine-tunes de la misma familia.
- Docencia y experimentación académica: usar el checkpoint para ilustrar el flujo completo de fine-tuning LoRA y publicación de pesos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para inferencia con contexto moderado.
- VRAM estimada en int8: alrededor de 0,9 GB para pesos; en int4, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, sobredimensionadas las de gama alta.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: transformers con safetensors; para GGUF habría que convertir los pesos, ya que el repo no incluye cuantizaciones. llama.cpp, Ollama o vLLM requieren conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| d3-lite-body-v3 | ~853 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-0.8B (base de la familia) | ~0,8 B | no disponible en la información | según modelo base | Hugging Face |
| 1lock/zils-lite-bc88 (modelo base directo) | ~0,8 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: no hay model card detallada, idiomas declarados ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación: al ser un modelo de ~853 M de parámetros, la tasa de alucinación es previsiblemente alta en tareas abiertas y de conocimiento factual.
- Sesgos: no documentados; hereda los del modelo base Qwen3.5-0.8B y los del dataset de fine-tuning, que no se describe.
- Limitaciones de contexto e idioma: no especificadas; no se garantiza un buen comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluación publicada, el uso en producción conlleva riesgo sin garantías de calidad.
- Modelo de nicho: su propósito declarado es un pool de evaluación concreto (SN127 d3-lite), no el despliegue general.
- Sin cuantizaciones publicadas: requiere conversión manual para usarse en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/joedustin59/d3-lite-body-v3
- Modelo base directo: https://huggingface.co/1lock/zils-lite-bc88 (referenciado en la model card)
