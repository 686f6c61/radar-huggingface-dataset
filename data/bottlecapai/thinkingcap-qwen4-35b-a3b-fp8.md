# bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-FP8 es la cuantización en FP8 del finetune ThinkingCap sobre Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text desarrollado por BottleCap AI sobre la base del Qwen Team (2026). El objetivo del finetune es razonar empleando menos tokens que el modelo original, manteniendo la calidad de respuesta; esta variante FP8 reduce el peso en disco de 113,7 GB a 60,2 GB para facilitar el despliegue en producción con vLLM.

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE), atención completa combinada con atención lineal, hiper-conexiones y una cabeza MTP (multi-token prediction) para decodificación especulativa, además de una torre de visión para entrada de imágenes. El checkpoint declara 56.823.261.843 parámetros totales en safetensors, aunque la nomenclatura comercial "35B-A3B" sugiere 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token; el desglose exacto de parámetros activos no está disponible en la información proporcionada.

La relevancia de esta ficha radica en que documenta una cuantización FP8 con verificación rigurosa: el autor comprueba que los 1.256 tensores no cuantizados son idénticos al checkpoint bf16, publica comparativas de precisión con intervalos de confianza bootstrap y mide velocidad de decodificación con y sin MTP sobre GPUs Blackwell. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa y atención lineal, hiper-conexiones, cabeza MTP y torre de visión |
| Parametros totales | 56.823.261.843 (safetensors); la nomenclatura indica 35B con ~3B activos |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) con escalas de bloque 128×128 en expertos enrutados y escalado dinámico de activaciones; n-gram embedding table en FP8; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que combina capas de atención completa con capas de atención lineal, e incorpora hiper-conexiones (hyper-connection weights) que se mantienen en bf16 en esta cuantización. Dispone de una cabeza MTP (multi-token prediction) que actúa como decodificador especulativo, con `num_speculative_tokens` configurable a 3, y de una torre de visión de 0,9 GB que permanece en bf16. La tabla de embeddings n-gram, de 41,0 GB en bf16, se cuantiza a FP8 (20,5 GB), lo que explica buena parte del ahorro de peso.

El finetune ThinkingCap está orientado a "efficient thinking": el modelo razona en menos tokens que el base, con niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`) seleccionables. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; la model card remite a la ficha del modelo principal para esos detalles. La cuantización replica el layout del build FP8 oficial de Qwen (`Qwen/Qwen4-35B-A3B-FP8`): expertos enrutados en FP8 con escalas de bloque 128×128, tabla n-gram en FP8 y el resto (atención, expertos compartidos, router, hiper-conexiones, visión, embeddings y `lm_head`) en bf16. El autor verifica que, aplicado al modelo base original, su cuantizador produce el mismo fichero que el de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento y niveles de esfuerzo configurables.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, torre de visión integrada).
- Razonamiento matemático y científico (evaluado en AIME 2026 y GPQA-Diamond).
- Generación de código (evaluado sobre KodCode) y razonamiento sobre código.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación entre 1,11× y 1,34× según el tipo de prompt.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue con vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Razonamiento científico asistido: el modelo obtiene un 79,99% en GPQA-Diamond en FP8, por lo que es adecuado para responder preguntas de nivel posgrado en física, química y biología dentro de herramientas de investigación, con la ventaja de que la cuantización no degrada la precisión de forma detectable.
- Resolución de problemas matemáticos: con un 83,3% en AIME 2026, puede integrarse en tutores o sistemas de verificación de demostraciones donde el razonamiento en pocos tokens reduce el coste por consulta.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer y razonar sobre diagramas, capturas o figuras en informes técnicos, con la torre de visión intacta en bf16.
- Generación de código en producción: el benchmark KodCode y la aceleración MTP de 1,34× en prompts de código lo hacen adecuado para asistentes de programación o pipelines de CI/CD que necesiten latencia baja.
- Despliegue en servidores con vLLM: el formato FP8 y la compatibilidad con `vllm/vllm-openai:qwen4` permiten servir el modelo con tensor parallel en 2 GPUs y atender 64 peticiones paralelas a ~890 tok/s de salida.
- Evaluación comparativa de cuantizaciones: sirve como referencia para equipos que quieran medir el impacto de FP8 frente a bf16 en tareas de razonamiento, con metodología publicada (bootstrap, intervalos de confianza, pares de preguntas).
- Procesamiento por lotes de texto largo: la tabla n-gram cuantizada reduce el peso total, lo que abarata el alojamiento en memoria de un modelo con contexto amplio, aunque la longitud exacta de contexto no está disponible.

## Benchmarks y rendimiento

Resultados medidos contra el checkpoint bf16 del mismo modelo, con esfuerzo de razonamiento `low`, servido con vLLM en 2 × B300 (tensor parallel 2). Cada pregunta se empareja entre ambos modelos y los intervalos son bootstrap al 95%.

| Benchmark | Preguntas × semillas | Precisión bf16 | Precisión FP8 | Cambio (puntos, IC 95%) | Longitud de salida vs bf16 |
|---|---|---|---|---|---|
| GPQA-Diamond | 198 × 8 | 78,35% | 79,99% | +1,6 [−0,4, +3,7] | −0,9% |
| RealWorldQA | 765 × 8 | 81,67% | 81,16% | −0,5 [−1,2, +0,2] | −2,1% |
| ERQA | 400 × 16 | 61,91% | 61,17% | −0,7 [−1,8, +0,3] | −3,9% |
| AIME 2026 | 30 × 8 (bf16: 5 runs; FP8: 3 runs) | 80,8% | 83,3% | +2,5 [−1,1, +6,4] | −4% |

Ningún intervalo excluye el 0, por lo que no se detecta cambio de precisión atribuible a la cuantización. El autor advierte que una sola ejecución de AIME 2026 varía entre ~77% y ~87% para el mismo modelo.

Velocidad de decodificación en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), una GPU por servidor, esfuerzo `low`, sin contar el tiempo de procesamiento del prompt:

| Conjunto de prompts | Build | tok/s sin MTP | tok/s con MTP | Aceleración MTP |
|---|---|---|---|---|
| Razonamiento (GPQA-Diamond, 128 prompts) | FP8 | 161 | 188 | 1,22× [1,19, 1,24] |
| Razonamiento (GPQA-Diamond, 128 prompts) | bf16 | 155 | 179 | 1,24× [1,21, 1,26] |
| Código (KodCode, 64 prompts) | FP8 | 162 | 203 | 1,34× [1,32, 1,37] |
| Código (KodCode, 64 prompts) | bf16 | 155 | 198 | 1,37× [1,34, 1,39] |
| Prosa (Dolly, 64 prompts) | FP8 | 163 | 174 | 1,11× [1,09, 1,14] |
| Prosa (Dolly, 64 prompts) | bf16 | 156 | 170 | 1,12× [1,11, 1,14] |

Con 64 peticiones paralelas (128 prompts de GPQA-Diamond), la tasa de salida en tok/s es de 892 y 899 con MTP y 797 y 877 sin MTP para FP8, frente a 886 y 913 con MTP y 789 y 834 sin MTP para bf16. A una petición por vez, FP8 decodifica entre un 2% y un 5% más rápido que bf16; con 64 peticiones paralelas la tasa es equivalente.

## Requisitos de hardware

- Peso del repo: 60,2 GB en safetensors FP8; el checkpoint bf16 equivalente ocupa 113,7 GB. Sin la tabla n-gram, la torre de visión y la cabeza MTP, el FP8 baja a 37,9 GB (frente a 70,1 GB en bf16).
- VRAM estimada para inferencia: al menos ~60 GB solo para pesos en FP8, más memoria para KV cache y activaciones; el autor sirve el modelo en GPUs de 96 GB (RTX PRO 6000 Blackwell) y en 2 × B300 con tensor parallel 2.
- GPU recomendadas: NVIDIA B300 (2 GPUs, tensor parallel 2), RTX PRO 6000 Blackwell Server Edition (96 GB), y por capacidad de memoria, A100/H100 de 80 GB en configuraciones con tensor parallel.
- GPU de consumo: no cabe en GPUs consumer de 24 GB ni de 48 GB en FP8 por el tamaño de la tabla n-gram; se requeriría cuantización adicional (por ejemplo, GGUF) para acercarse a ese rango, aunque el autor publica ficheros GGUF en un repo aparte.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (digest `63a160da`), transformers, y llama.cpp para los ficheros GGUF asociados.
- Latencia y throughput: ~161–163 tok/s por petición a una petición por vez en RTX PRO 6000 Blackwell; ~890 tok/s de salida agregada con 64 peticiones paralelas; MTP aporta entre 1,11× y 1,34× de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-FP8 (este) | 56,8B totales (~3B activos según nomenclatura) | no disponible | 79,99% | Apache 2.0 | Hugging Face, vLLM |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 56,8B totales | no disponible | 78,35% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (build oficial de Qwen) | mismo layout FP8 | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada; la comparativa se limita a las variantes del mismo modelo y al build FP8 oficial de Qwen, cuyo rendimiento no se detalla.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un finetune de Qwen4, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo de razonamiento, mantiene el riesgo habitual en tareas abiertas.
- Longitud de contexto e idiomas soportados: no disponibles, lo que impide garantizar un rendimiento adecuado en contextos largos o en idiomas distintos del inglés sin evaluación previa.
- La cuantización FP8 no muestra degradación detectable en los benchmarks publicados, pero los intervalos de confianza son amplios en AIME 2026 (−1,1 a +6,4 puntos) y la varianza entre ejecuciones es alta (~77%–87%).
- El rendimiento medido corresponde a hardware Blackwell y a la imagen de vLLM indicada; en otras GPUs o versiones de vLLM los resultados pueden diferir.
- La tabla n-gram de 20,5 GB en FP8 condiciona el consumo de memoria y limita el despliegue en GPUs de menor capacidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y de los datos de entrenamiento del finetune, no detalladas.
- El modelo tiene solo 182 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es aún escasa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo base (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Ficheros GGUF del autor: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Web de BottleCap AI: https://www.bottlecapai.com/
