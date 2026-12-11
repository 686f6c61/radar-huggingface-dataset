# bdubxdev/DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF

## Resumen

DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF es un modelo de lenguaje conversacional de aproximadamente 14.770 millones de parámetros, publicado por el usuario bdubxdev en Hugging Face. Se trata de un fine-tune denominado "MotorClaw FineTune" (MCFT) sobre la base de DeepSeek-R1-Distill-Qwen-14B, convertido posteriormente a formato GGUF mediante las herramientas de Unsloth para su uso con llama.cpp. La arquitectura subyacente es un transformer de la familia Qwen2, según las etiquetas del repositorio.

El modelo se distribuye exclusivamente en cuantizaciones GGUF, lo que lo orienta a inferencia local en GPU de consumo y a despliegues ligeros sin necesidad de infraestructura de centro de datos. El repositorio ocupa 198,9 GB e incluye múltiples niveles de cuantización, desde F16 hasta Q3_K_S, con un contexto por defecto de 65.536 tokens ampliable a 131.072.

Su relevancia actual reside en la combinación de razonamiento destilado de DeepSeek-R1 con el ecosistema de despliegue de llama.cpp y la compatibilidad con endpoints, lo que permite ejecutar un modelo de 14B con capacidades de razonamiento en hardware de gama alta de consumo. No obstante, la información pública disponible sobre el proceso de fine-tune, los datos de entrenamiento y las evaluaciones es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun tags del repositorio) |
| Parametros totales | 14.770.033.664 (~14,77B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens por defecto; ampliable a 131.072 |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors como referencia de parametros) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-14B, un transformer denso de la familia Qwen2 destilado a partir de DeepSeek-R1. Sobre esa base, el autor aplica un fine-tune propio denominado MotorClaw FineTune (MCFT), cuyo conjunto de datos es Jackrong/Qwen3.8-Flash-Next-Distill, según la model card. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado convencional.

La conversión a GGUF se realizó con Unsloth. El modelo hereda de DeepSeek-R1 el patrón de razonamiento con etiquetas think, que el autor no detalla en la model card más allá de la referencia al modelo original. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; la model card se limita a las cuantizaciones, el contexto y un ejemplo de uso con `llama-cli`.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat vía `--jinja`.
- Razonamiento por pasos heredado de la destilación de DeepSeek-R1, con etiquetas think en las respuestas.
- Razonamiento matemático y de código, presumiblemente por la base DeepSeek-R1-Distill-Qwen-14B, aunque no se documenta explícitamente en la model card.
- Contexto largo de hasta 65.536 tokens por defecto, ampliable a 131.072.
- Compatibilidad con endpoints (tag `endpoints_compatible` del repositorio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Idiomas soportados: no disponible.

## Casos de uso

- Razonamiento local en estación de trabajo: con la cuantización Q4_K_M (8,8 GB) el modelo cabe en GPU de 12-16 GB y permite ejecutar cadenas de razonamiento con etiquetas think sin depender de la nube.
- Asistente conversacional de contexto largo: los 65.536 tokens por defecto permiten mantener conversaciones con documentos extensos o historiales largos, útil en atención al cliente o análisis de expedientes.
- Generación y revisión de código en local: la base Qwen2 y el linaje DeepSeek-R1 lo hacen adecuado para tareas de programación en entornos con requisitos de privacidad, ejecutándolo con llama.cpp.
- Prototipado rápido con llama.cpp: el comando `llama-cli -hf bdubxdev/DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF --jinja` permite probar el modelo en minutos sin descargar pesos en formato distinto de GGUF.
- Despliegue en servidores con GPU de 24 GB: la cuantización Q8_0 (15,7 GB) ofrece una calidad casi sin pérdida y deja margen para el contexto KV en tarjetas de 24 GB.
- Investigación sobre fine-tunes de razonamiento: sirve como punto de comparación entre la destilación original de DeepSeek-R1 y el ajuste MCFT sobre el dataset Qwen3.8-Flash-Next-Distill.
- Evaluación de cuantizaciones: el repositorio incluye ocho niveles, lo que facilita estudios de degradación de calidad frente a tamaño en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: F16 ~29,5 GB; Q8_0 ~15,7 GB; Q6_K ~12,1 GB; Q5_K_M ~10,5 GB; Q4_K_M ~8,8 GB; Q4_K_S ~8,6 GB; Q3_K_M ~7,3 GB; Q3_K_S ~6,7 GB (tamaños de fichero indicados por el autor; la VRAM real debe sumar la caché KV del contexto).
- GPU recomendadas: A100 o H100 para F16 y contextos de 131.072 tokens; RTX 4090 (24 GB) para Q8_0; RTX 4080/4070 Ti Super (16 GB) para Q5_K_M y Q6_K; RTX 4070/3060 de 12 GB para Q3_K_M.
- Cabe en GPU de consumo: sí, desde Q3_K_S (6,7 GB) en adelante, con margen para contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere integración con servicios de endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepQwen3.8-R1-FlashNext-14B-MCFT | ~14,77B | 65.536 (ampliable a 131.072) | GGUF | No disponible | Fine-tune MCFT sobre DeepSeek-R1-Distill-Qwen-14B |
| DeepSeek-R1-Distill-Qwen-14B | ~14,8B | 131.072 (nominal) | safetensors, GGUF | MIT (modelo original) | Base directa del fine-tune; referencia de comparación |
| Qwen2.5-14B-Instruct | ~14,7B | 131.072 | safetensors, GGUF | Apache 2.0 | Alternativa densa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más relevante: el fine-tune MCFT no documenta mejoras medibles frente a DeepSeek-R1-Distill-Qwen-14B, por lo que la elección entre ambos debería basarse en evaluación propia. Frente a Qwen2.5-14B-Instruct, la diferencia principal es la licencia, ya que el modelo de bdubxdev no declara una licencia utilizable.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en el repositorio, lo que impide confirmar el uso comercial y genera incertidumbre legal para producción.
- Idiomas no documentados: no hay información sobre cobertura multilingüe; el comportamiento fuera del inglés o el chino es incierto.
- Riesgo de alucinación: inherente a los modelos destilados de razonamiento, especialmente en contextos largos y en tareas factuales.
- Trazabilidad limitada del fine-tune: no se documentan hiperparámetros, número de tokens ni metodología del ajuste MCFT, lo que dificulta reproducir o auditar el modelo.
- Posibles sesgos heredados de la base DeepSeek-R1 y del dataset Qwen3.8-Flash-Next-Distill, sin evaluación publicada.
- Contexto por defecto de 65.536 tokens: ampliarlo a 131.072 requiere VRAM adicional para la caché KV y puede degradar la calidad si no se ajusta correctamente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el fine-tune mejore al modelo base.
- Repositorio de 198,9 GB: la descarga completa es costosa; conviene seleccionar una única cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bdubxdev/DeepQwen3.8-R1-FlashNext-14B-MCFT-GGUF
- Modelo original (referencia del autor): https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Dataset de fine-tune: https://huggingface.co/datasets/Jackrong/Qwen3.8-Flash-Next-Distill
- Unsloth (conversión a GGUF): https://github.com/unslothai/unsloth
