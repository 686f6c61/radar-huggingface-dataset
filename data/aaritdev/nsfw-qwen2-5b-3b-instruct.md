# aaritdev/NSFW-Qwen2.5b-3b-instruct

## Resumen

NSFW-Qwen2.5b-3b-instruct es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) publicado por el usuario aaritdev en Hugging Face. Se trata de un ajuste fino o fusión (merge) derivado de la familia Qwen2.5, según indica el propio nombre del repositorio, y está etiquetado explícitamente con la marca `not-for-all-audiences`, lo que señala que su entrenamiento está orientado a contenido para adultos. El modelo se distribuye bajo licencia GPL-3.0 y ocupa 1,9 GB en el repositorio.

La model card es extremadamente escasa: únicamente indica que fue entrenado, fusionado y exportado con la herramienta Aarforge (repositorio del propio autor en GitHub) y repite la licencia GPL-3.0. No se documentan datos de entrenamiento, composición del dataset, idiomas soportados, longitud de contexto ni resultados de evaluación. Cualquier dato técnico más allá del recuento de parámetros y el tamaño del repositorio debe considerarse no disponible.

Su relevancia es limitada y muy específica: se trata de un modelo pequeño (3B) pensado para ejecución local en hardware de consumo, especializado en un dominio concreto (NSFW) y con un historial de descargas bajo (308 descargas, 1 like en el momento de la consulta). Para aplicaciones generales de producción no es una opción recomendable frente a los modelos base de Qwen2.5, dado que no hay evidencia publicada de su rendimiento ni de la calidad de su ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5, según el nombre del modelo; no confirmado en la model card) |
| Parámetros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene safetensors; se asume compatibilidad con GGUF/AWQ vía conversión, pero no está documentado) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,9 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card. Por el nombre del repositorio (`Qwen2.5b-3b-instruct`) y el recuento de parámetros (3,09B), es razonable inferir que se trata de un transformer decoder-only basado en Qwen2.5-3B-Instruct, pero esta inferencia no está confirmada por el autor. La model card no especifica si el proceso fue un fine-tuning supervisado, un merge de modelos (como sugiere el término "merged") o una combinación de ambos.

El único dato técnico aportado es que el modelo fue "trained, merged and exported with Aarforge", una herramienta del propio autor alojada en GitHub. No se documentan el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto en el dominio para el que fue ajustado (contenido NSFW), según la etiqueta `not-for-all-audiences`.
- Se asume herencia de las capacidades del modelo base Qwen2.5-3B-Instruct (razonamiento básico, código, matemáticas e instrucciones), pero no hay evidencia publicada que lo confirme tras el ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de narrativa para adultos en entornos controlados: el modelo está etiquetado explícitamente como NSFW, por lo que su uso previsto es la creación de ficción o contenido para adultos en plataformas que verifiquen la edad de los usuarios y cumplan la normativa aplicable.
- Prototipado local de chatbots con temática adulta: al ser un modelo de 3B en safetensors (1,9 GB), puede ejecutarse en GPUs de consumo tras convertirlo a GGUF, lo que facilita experimentar sin infraestructura cloud.
- Investigación sobre ajuste fino y merges de modelos: el modelo sirve como caso de estudio de las herramientas Aarforge y de las técnicas de merge aplicadas a Qwen2.5-3B.
- Generación de diálogos de rol (roleplay) para adultos: el ajuste específico puede producir respuestas más coherentes en este dominio que el modelo base, aunque no hay evaluaciones que lo demuestren.
- Filtrado y clasificación de contenido NSFW: un modelo ajustado en este dominio puede emplearse como clasificador o generador de ejemplos para entrenar sistemas de moderación.
- Experimentación académica sobre sesgos y seguridad en modelos pequeños: permite estudiar cómo el ajuste fino en dominios sensibles afecta al comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB (2 bytes por parámetro × 3,09B), más overhead de KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,1 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 1,6-2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia. Cabe en GPUs de consumo con al menos 4-6 GB de VRAM en cuantización.
- Opciones de despliegue: llama.cpp, Ollama y vLLM (este último requiere conversión a formato compatible); el repo solo incluye safetensors, por lo que la conversión a GGUF es un paso previo necesario para llama.cpp/Ollama.
- Latencia y throughput: no disponibles (no documentados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NSFW-Qwen2.5b-3b-instruct | 3,09B | No disponible | GPL-3.0 | Hugging Face (308 descargas) | Ajuste NSFW, sin benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según documentación oficial de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base generalista, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens (según documentación oficial de Meta) | Llama 3.2 Community License | Hugging Face, ampliamente usado | Generalista, con benchmarks publicados |

La comparación con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct es la más directa por tamaño. El modelo de aaritdev no publica métricas, por lo que no es posible comparar rendimiento numérico; además, su licencia GPL-3.0 es más restrictiva para uso comercial que Apache 2.0 o la licencia de Llama.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está etiquetado como `not-for-all-audiences`; su uso requiere verificación de edad y cumplimiento de la normativa sobre contenido para adultos en la jurisdicción correspondiente.
- Licencia GPL-3.0: es una licencia copyleft que impone obligaciones de distribución del código fuente a los trabajos derivados, lo que puede ser problemático para integraciones comerciales propietarias.
- Ausencia total de documentación: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación: no evaluado; al ser un ajuste fino de un modelo de 3B, es probable que la tasa de alucinación sea similar o superior a la del modelo base, pero no hay datos.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste redujo la ventana de contexto o el soporte multilingüe del modelo base.
- Historial limitado: 308 descargas y 1 like indican poca validación por parte de la comunidad; no hay informes de terceros sobre su calidad.
- Sin garantías de producción: no hay benchmarks, ni pruebas de robustez, ni documentación de seguridad; no se recomienda su uso en sistemas críticos.

## Enlaces

- Hugging Face: https://huggingface.co/aaritdev/NSFW-Qwen2.5b-3b-instruct
- Repositorio de la herramienta Aarforge: https://github.com/AaritDev/AarForge/
- Documentación oficial de Qwen2.5 (modelo base probable): https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de Qwen2.5 en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
