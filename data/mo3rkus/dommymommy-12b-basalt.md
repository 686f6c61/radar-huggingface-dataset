# mo3rkus/DommyMommy-12B-Basalt

## Resumen

DommyMommy-12B-Basalt es una conversión no oficial a formato Basalt FP8 del modelo UltimateIntent/DommyMommy-12B, un fine-tuning de 12.000 millones de parámetros construido sobre Gemma 4 12B. El modelo ha sido publicado por el usuario mo3rkus y su propósito principal es ofrecer una versión optimizada en memoria (FP8) que pueda servirse con el runtime Basalt, incluyendo un drafter oficial de Google para decodificación especulativa.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de conversiones comunitarias de modelos afinados: el peso original procede de un GGUF en FP16 que se desempaquetó a safetensors BF16 y se volvió a empaquetar en FP8 mediante el script `convert.py` de Basalt. El resultado ocupa 14,4 GB en el repositorio y, según la model card, cabe en 16 GB de VRAM con hasta 65.536 tokens de contexto usando KV cache en FP8.

Conviene señalar desde el principio que se trata de un modelo con la etiqueta `not-for-all-audiences`, con muy poca tracción (9 descargas, 0 likes) y sin documentación técnica detallada sobre el entrenamiento del modelo base, por lo que muchos datos de esta ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; detalles concretos no disponibles) |
| Parametros totales | 12B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens recomendados en Basalt con KV FP8 (segun la model card) |
| Tipos de cuantizacion | FP8 (formato Basalt); el modelo original se distribuye como GGUF F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt FP8 (repo de 14,4 GB); origen GGUF F16 convertido a BF16 safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 12B, un transformer denso de 12.000 millones de parámetros. El modelo original DommyMommy-12B es un fine-tuning de UltimateIntent sobre esa base, pero no se ha publicado información sobre el dataset de ajuste, el número de tokens empleados, ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión tampoco aporta detalles sobre el proceso de entrenamiento del modelo base.

La innovación técnica destacable de esta publicación es el pipeline de conversión y el soporte de decodificación especulativa: se incluye el drafter oficial `google/gemma-4-12B-it-assistant`, que permite acelerar la generación mediante speculative decoding. La model card advierte de que, si las tasas de aceptación caen (debido a que el estilo de escritura del fine-tuning diverge del Gemma 4 original), debe pasarse el flag `--spec 0` para desactivar el drafter. El empaquetado en FP8 se realizó con el script `convert.py` de Basalt tras desempaquetar el GGUF F16 original a safetensors BF16.

## Capacidades

- Generación de texto en inglés y, presumiblemente, en los idiomas de Gemma 4 (no confirmado en la documentación).
- Razonamiento y conversación multi-turno, con un estilo de escritura afinado que diverge del Gemma 4 estándar.
- Capacidad de contexto largo: hasta 65.536 tokens en Basalt con KV cache en FP8.
- Decodificación especulativa con el drafter `gemma-4-12B-it-assistant` (opcional, desactivable con `--spec 0`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Roleplay y generación creativa conversacional: el modelo está etiquetado como `not-for-all-audiences` y su nombre sugiere un fine-tuning orientado a personajes; puede usarse en aplicaciones de chat con contexto largo (hasta 64k tokens) donde se requiera mantener una personalidad consistente a lo largo de conversaciones extensas.
- Servicio local en GPU de consumo de gama alta: con 16 GB de VRAM (por ejemplo, RTX 4080/4090) puede servirse en FP8 con Basalt y KV cache FP8, lo que lo hace viable para despliegues personales sin infraestructura de datacenter.
- Prototipado de pipelines de decodificación especulativa: al incluir el drafter oficial de Gemma 4, sirve como banco de pruebas para medir tasas de aceptación y el impacto del flag `--spec 0` en modelos afinados que divergen del base.
- Evaluación de conversiones GGUF a Basalt FP8: el repositorio documenta el pipeline completo (`convert.py`, desempaquetado F16 a BF16), por lo que es útil como referencia para quien quiera replicar el proceso con otros fine-tunes.
- Investigación sobre degradación por cuantización: comparar la salida del modelo en FP8 frente al GGUF F16 original permite estudiar la pérdida de calidad en tareas creativas y de razonamiento.
- Generación de texto con parámetros de muestreo específicos: la model card recomienda Temperature 0.7–1.0, Top-P 0.95, Top-K 64, Min-P 0 y Repeat Penalty 1.0, configuración adecuada para integrar en frameworks de chat que expongan esos parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12-14 GB para los pesos en FP8; la model card indica que cabe en 16 GB de VRAM con contexto de hasta 64k usando KV cache FP8.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5090 (16 GB o más); A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM.
- Opciones de despliegue: runtime Basalt (`basalt serve DommyMommy-12B-F8.basalt --kv fp8 --max-context 65536`). El modelo original está en GGUF, por lo que también sería desplegable con llama.cpp/Ollama si se usa esa versión, aunque no se documenta en esta ficha.
- Latencia y throughput: no disponibles; se menciona la decodificación especulativa con el drafter `google/gemma-4-12B-it-assistant` como mecanismo de aceleración, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DommyMommy-12B-Basalt | 12B | hasta 64k (Basalt, KV FP8) | sin benchmarks publicados | Apache 2.0 | HF, 9 descargas |
| UltimateIntent/DommyMommy-12B | 12B | no disponible | sin benchmarks publicados | no disponible | HF (modelo base) |
| Gemma 4 12B (base) | 12B | no disponible | no disponible en esta ficha | Gemma terms (no confirmado) | HF oficial de Google |

Los datos de rendimiento de los modelos comparables no están disponibles en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Etiqueta `not-for-all-audiences`: el contenido generado puede no ser apto para todo público; requiere filtrado o moderación en aplicaciones expuestas.
- Riesgo de alucinación: inherente a modelos de 12B sin benchmarks publicados que permitan acotar su fiabilidad.
- Idiomas soportados no documentados: no se confirma el multilingüismo más allá de lo heredado de Gemma 4.
- La decodificación especulativa con el drafter oficial puede degradarse si el estilo del fine-tuning diverge del Gemma 4 original; la model card recomienda `--spec 0` en ese caso.
- Es una conversión no oficial: no hay garantía de que la cuantización FP8 preserve la calidad del original en FP16.
- Licencia Apache 2.0 declarada, pero el modelo base y el fine-tuning original pueden tener condiciones adicionales no reflejadas; conviene revisar la licencia de UltimateIntent/DommyMommy-12B antes de uso comercial.
- Repositorio con muy poca tracción (9 descargas, 0 likes) y sin pipeline declarado: no hay evidencia comunitaria de estabilidad en producción.
- Sin información sobre sesgos conocidos del fine-tuning.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mo3rkus/DommyMommy-12B-Basalt
- Modelo base (fine-tune original): https://huggingface.co/UltimateIntent/DommyMommy-12B
- Drafter de decodificación especulativa: https://huggingface.co/google/gemma-4-12B-it-assistant
