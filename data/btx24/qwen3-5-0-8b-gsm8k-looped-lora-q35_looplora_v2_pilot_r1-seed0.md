# BTX24/Qwen3.5-0.8B-GSM8K-Looped-LoRA-q35_looplora_v2_pilot_r1-seed0

## Resumen

Qwen3.5-0.8B-GSM8K-Looped-LoRA-q35_looplora_v2_pilot_r1-seed0 es un experimento de ajuste fino publicado por el usuario BTX24 sobre el modelo base Qwen/Qwen3.5-0.8B-Base. No se trata de un modelo completo con pesos consolidados, sino de un paquete de adaptadores LoRA y compuertas («gates») que se combinan con los pesos congelados del modelo base, descargados aparte por el script de carga. El repositorio ocupa 0.0 GB, lo que confirma que solo contiene los adaptadores y no el modelo íntegro.

El objetivo declarado es el ajuste supervisado (SFT) sobre el conjunto GSM8K, el benchmark de problemas matemáticos de primaria, con una variante de entrenamiento denominada «per_iteration» y semilla 0. El nombre indica una técnica de «Looped LoRA» (adaptadores aplicados de forma iterativa o recurrente), aunque la model card no detalla el mecanismo exacto. El modelo base pertenece a la familia Qwen3.5, de la que no se proporcionan especificaciones en la información disponible.

La relevancia de esta ficha es limitada: se trata de un piloto de investigación con cero descargas y cero «likes», sin pipeline declarado ni resultados de evaluación publicados. Resulta útil como referencia para quienes exploren técnicas de adaptadores iterativos sobre modelos pequeños orientados a razonamiento matemático, pero no como un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B-Base); adaptadores LoRA con compuertas sobre pesos congelados |
| Parámetros totales | No disponible (el modelo base se denomina 0.8B; los adaptadores añaden un número no especificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA/gate); pesos base descargados por separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer de aproximadamente 0.8 mil millones de parámetros según la nomenclatura del autor del modelo base. Sobre él se aplica un «bundle» de adaptadores LoRA y compuertas que no modifican los pesos congelados: el script `load_model.py` reconstruye el modelo combinando ambos componentes. La variante se etiqueta como «per_iteration», lo que sugiere que los adaptadores se aplican de forma iterada o recurrente en el cómputo, aunque la model card no especifica el número de iteraciones ni el mecanismo de compuerta.

El entrenamiento corresponde a una etapa de SFT sobre GSM8K, complementada con datos de HuggingFaceFW/fineweb-edu según los metadatos del repositorio. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del esquema «Looped LoRA». La model card indica explícitamente que la generación debe realizarse con `use_cache=False`, lo que implica que el mecanismo iterativo es incompatible con la caché KV estándar y penaliza la latencia.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento matemático orientado a problemas de tipo GSM8K, tras el ajuste SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del implícito en GSM8K.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Requiere inferencia sin caché KV (`use_cache=False`), lo que condiciona el despliegue.

## Casos de uso

- Investigación sobre adaptadores iterativos: el paquete permite reproducir el experimento «Looped LoRA» cargando el modelo base y aplicando `load_model.py`, útil para estudiar cómo afecta la aplicación iterada de adaptadores al razonamiento aritmético en modelos pequeños.
- Evaluación comparativa de SFT en GSM8K: sirve como punto de partida para medir la ganancia de un ajuste específico frente al modelo base en problemas de matemáticas de primaria.
- Prototipado académico de bajo coste: al requerir solo los adaptadores y un modelo de 0.8B, puede ejecutarse en hardware modesto para experimentos docentes o de validación de técnicas.
- Reproducción de semillas: al estar etiquetado con `seed0`, facilita la replicación de resultados en estudios de variabilidad de entrenamiento.
- Base para ablaciones: investigadores pueden sustituir el dataset o el número de iteraciones y comparar contra este piloto.
- Análisis de latencia sin caché: útil para medir el coste de `use_cache=False` en modelos pequeños y decidir si el esquema iterativo es viable en escenarios de inferencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el modelo base de 0.8B en FP16 requeriría aproximadamente 1.6 GB solo para pesos, más los adaptadores y el overhead de inferencia sin caché.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, aunque no hay confirmación oficial.
- Opciones de despliegue: el autor solo documenta `load_model.py` con PyTorch (CPU/CUDA) y `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la exigencia de `use_cache=False` complica el uso de frameworks optimizados.
- Latencia y throughput: no disponibles; la ausencia de caché KV implicará un coste computacional mayor por token generado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-GSM8K-Looped-LoRA (este) | ~0.8B base + adaptadores | No disponible | Apache 2.0 | Adaptadores en HF, base aparte | Piloto de investigación, sin benchmarks |
| Qwen/Qwen3.5-0.8B-Base | ~0.8B | No disponible | No disponible en la información | HF | Modelo base sin ajuste específico |
| Otros ajustes GSM8K sobre modelos <1B | Variable | Variable | Variable | Variable | No disponible comparación directa |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar los pesos base de Qwen/Qwen3.5-0.8B-Base y ejecutar `load_model.py`; no funciona con un simple `from_pretrained`.
- Solo inglés: el campo `language` limita el uso a ese idioma.
- Sin benchmarks publicados: no hay evidencia de mejora real sobre GSM8K ni sobre el modelo base.
- Inferencia sin caché KV: `use_cache=False` incrementa la latencia y el coste computacional, y puede impedir el uso en frameworks de serving optimizados.
- Riesgo de alucinación: inherente a modelos de 0.8B, especialmente en razonamiento matemático multi-paso.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los de fineweb-edu.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y la dependencia de un modelo base externo exigen verificar también la licencia de este último.
- Cero descargas y cero «likes»: sin validación por parte de la comunidad; tratar como artefacto experimental.
- Fecha de creación futura (2026-12-07) en los metadatos: posible inconsistencia que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/Qwen3.5-0.8B-GSM8K-Looped-LoRA-q35_looplora_v2_pilot_r1-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
