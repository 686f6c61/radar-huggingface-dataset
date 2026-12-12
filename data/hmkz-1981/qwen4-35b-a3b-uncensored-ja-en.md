# hmkz-1981/Qwen4-35B-A3B-Uncensored-JA-EN

## Resumen

Qwen4-35B-A3B-Uncensored-JA-EN es un fine-tune del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario hmkz-1981 en Hugging Face. Se trata de una variante "abliterated" (es decir, con el comportamiento de rechazo reducido mediante técnicas de edición de pesos) orientada a los idiomas japones y inglés, que conserva los componentes multimodales y de decodificación especulativa del modelo original. El resultado es un modelo de arquitectura MoE con 56.800 millones de parámetros totales almacenados y aproximadamente 35.000 millones activos por token, según la nomenclatura A3B del nombre.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, distribuida bajo licencia Apache-2.0. La intervención del autor se realizó mediante la herramienta Heretic 2.x en modo ARA bilingüe (japonés/inglés), aplicando parcheo exacto de shards sobre los 33 ficheros safetensors originales. Según la model card, se preservan el torre de visión, la cabeza MTP (multi-token prediction), los embeddings N-gram (PLE/Engram), los 256 expertos enrutados, el router y los mezcladores de residual con compuerta.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran tamaño con activación dispersa, capacidades multimodales nativas y decodificación especulativa integrada. La reducción del comportamiento de rechazo lo hace útil para investigación de seguridad, red-teaming y flujos controlados, aunque el propio autor advierte de que requiere moderación externa antes de exponerlo a usuarios finales. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision tower, MTP head y embeddings N-gram (PLE/Engram) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~35 mil millones (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japonés e inglés (según el autor); lista oficial no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que, según la model card, contiene 256 expertos enrutados, un router, mezcladores de residual con compuerta, una torre de visión y una cabeza de predicción multi-token (MTP). También incorpora embeddings N-gram bajo las denominaciones PLE/Engram, lo que sugiere mecanismos de memoria o representación léxica adicionales. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La intervención del autor consistió en una abliteración bilingüe (japonés/inglés) con Heretic 2.x en modo ARA, seguida de un parcheo exacto de los shards sobre los 33 ficheros safetensors originales. Este enfoque busca eliminar la dirección de rechazo en el espacio de activaciones sin destruir los componentes auxiliares (visión, MTP, router y expertos). No se especifica el volumen de datos usado en el proceso de abliteración ni si hubo entrenamiento adicional más allá de la edición de pesos.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés, con capacidad multilingüe limitada a los idiomas declarados por el autor.
- Procesamiento de visión preservado (torre de visión intacta según la model card), lo que permite entrada de imágenes.
- Decodificación especulativa mediante la cabeza MTP conservada, orientada a acelerar la generación.
- Comportamiento de rechazo reducido (abliterated), útil para investigación de seguridad y red-teaming.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidad de "thinking mode": no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar respuestas sin rechazo ante prompts adversarios, lo que facilita auditar la robustez de sistemas de moderación en japonés e inglés.
- Investigación sobre abliteración: sirve como caso de estudio para medir qué componentes (visión, MTP, router) sobreviven a una edición de pesos agresiva y cómo afecta al rendimiento.
- Generación de contenido en japonés: adecuado para tareas de redacción, resumen o traducción japonés-inglés en entornos controlados donde no se exponga directamente a usuarios finales.
- Procesamiento multimodal en investigación: la torre de visión preservada permite experimentar con tareas imagen-texto en un modelo MoE de gran tamaño.
- Aceleración de inferencia con MTP: la cabeza de predicción multi-token conservada permite probar técnicas de decodificación especulativa en pipelines de investigación.
- Experimentación con MoE y enrutamiento: los 256 expertos y el router intactos permiten estudiar comportamiento de enrutamiento y especialización de expertos.
- Flujos internos de anotación o preprocesado: con moderación externa añadida, puede usarse para tareas de generación controlada en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 113,7 GB en safetensors, por lo que en precisión original (probablemente BF16) requiere más de 120 GB de VRAM. Con cuantización a 8 bits se estima en torno a 57 GB; a 4 bits, en torno a 29-30 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: para pesos completos, múltiples A100 80 GB o H100 80 GB; para cuantización 4 bits, una sola A100 80 GB o H100.
- Cabe en GPU de consumo: en cuantización 4 bits podría ajustarse en una RTX 4090 (24 GB) solo si se aplica cuantización agresiva y se acepta offloading; no confirmado.
- Opciones de despliegue: vLLM, TGI o llama.cpp son candidatos habituales para arquitecturas MoE, pero no se confirma compatibilidad en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-JA-EN | ~56,8 B totales / ~35 B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 B totales / ~35 B activos | no disponible | Apache-2.0 | Hugging Face |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Comportamiento de rechazo reducido: el propio autor advierte de que debe añadirse moderación externa antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo abliterated, puede generar contenido no verificado con mayor facilidad.
- Idiomas: solo se declaran japonés e inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del fine-tune.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar cargas de trabajo con contexto largo.
- Cuantización: no se documentan formatos GGUF ni recetas oficiales, lo que complica el despliegue en hardware de consumo.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria ni pruebas independientes conocidas.
- El proceso de abliteración puede degradar capacidades específicas (razonamiento, código) de forma no medida; no hay benchmarks que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/hmkz-1981/Qwen4-35B-A3B-Uncensored-JA-EN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Heretic (referencia del método): no disponible en la información proporcionada
