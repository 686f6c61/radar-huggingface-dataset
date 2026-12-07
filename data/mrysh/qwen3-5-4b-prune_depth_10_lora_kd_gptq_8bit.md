# mrysh/qwen3.5-4b-prune_depth_10_lora_kd_gptq_8bit

## Resumen

Este modelo es el resultado final de un experimento de compresión de LLM en tres etapas encadenadas sobre `Qwen/Qwen3.5-4B`: primero una poda de profundidad que elimina el 10 % de las capas, después una destilación LoRA desde el modelo original sin podar y, por último, una cuantización GPTQ de 8 bits. Lo publica el usuario `mrysh` como parte de un benchmark de compresión de modelos, y su interés radica en que demuestra que es posible recuperar casi por completo la calidad perdida tras una poda agresiva mediante destilación, y luego reducir el peso a la mitad con una pérdida de precisión marginal.

El modelo conserva 3.866.979.776 parámetros (aproximadamente 3,87 mil millones) tras la poda y ocupa 4,61 GB en disco, un 55 % del tamaño del `Qwen3.5-4B` original (8,41 GB). Con decodificación voraz y sin modo de razonamiento, alcanza 109,7 tokens por segundo en una NVIDIA L40 con vLLM, un 50 % más rápido que el modelo original.

Es relevante ahora porque ofrece una receta reproducible y medida de compresión en tres pasos (poda, destilación, cuantización) con evaluación sobre conjuntos de función-calling, preguntas médicas y sesgo en contratación, lo que permite a desarrolladores e investigadores valorar el coste real en calidad de cada técnica. La ficha se basa únicamente en la model card y en los metadatos publicados; muchos datos de arquitectura y entrenamiento no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); número de capas reducido un 10 % respecto al original |
| Parametros totales | 3.866.979.776 (3,87 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 8 bits, group size 128, `desc_act` desactivado |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que se aplica la licencia del modelo base) |
| Formato de pesos | safetensors (repo de 9,2 GB; pesos cuantizados de 4,61 GB en disco) |
| Modelo base | `mrysh/qwen3.5-4b-prune_depth_10_lora_kd` |
| Modelo original | `Qwen/Qwen3.5-4B` |
| Herramienta de cuantizacion | `gptqmodel` 7.6.0 |
| Calibracion | 512 textos (226 peticiones BFCL, 60 de contratación, 226 de Energy-QA) |
| Tiempo de cuantizacion | 334 s en una NVIDIA L40 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.5 (tag `qwen3_5_text`), sometido a una poda de profundidad que elimina el 10 % de las capas. Sobre ese modelo podado se aplicó una destilación LoRA desde el modelo original sin podar, y finalmente una cuantización GPTQ de 8 bits con group size 128 y `desc_act` desactivado. La cuantización se calibró con 512 textos de un fichero de calibración del benchmark (226 peticiones BFCL, 60 de contratación y 226 de Energy-QA), sin solapamiento con las preguntas de los tests de la etapa 2.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus de destilación ni si hubo RLHF o DPO. La model card advierte de que el corpus de destilación contenía peticiones con el formato de los tests de BFCL y MedQA, lo que constituye un caveat importante para interpretar los resultados. La innovación técnica principal es la combinación secuencial de poda, destilación y cuantización, con medición del impacto de cada etapa sobre la calidad y la velocidad.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Función-calling (tool calling): 87,6 % de precisión global en BFCL, con 91,1 % en llamada a una sola función y 94,2 % al elegir entre varias funciones.
- Llamadas múltiples simultáneas: 81,5 % de precisión en varias llamadas a la vez y 81,8 % en varias llamadas con elección.
- Detección de "ninguna función encaja": 92,1 % de respuestas correctas.
- Formato de llamada válido: solo 5 respuestas sin formato válido de 774 en BFCL.
- Razonamiento médico en formato de opción múltiple: 69,9 % de precisión en MedQA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking): la evaluación se realizó con thinking desactivado; no se documenta su comportamiento con thinking activado.
- Visión y audio: no disponible.

## Casos de uso

- Agentes de función-calling en producción: el modelo mantiene un 87,6 % de precisión en BFCL tras la compresión, por lo que puede sustituir al modelo original en pipelines de agentes que invocan APIs, con la ventaja de ocupar la mitad de memoria y ser un 50 % más rápido.
- Asistentes con llamadas múltiples a herramientas: su 81,5 % en llamadas simultáneas permite orquestar flujos que requieren varias invocaciones en un solo turno (por ejemplo, consultar inventario y crear un pedido).
- Despliegue en GPU de consumo: con 4,61 GB de pesos en 8 bits, cabe en tarjetas con 8-12 GB de VRAM, lo que facilita prototipos y entornos de desarrollo locales.
- Servicio de alto rendimiento con vLLM: 109,7 tokens/s por usuario en una L40 lo hacen adecuado para APIs de chat con baja latencia y coste por token reducido.
- Enrutamiento de herramientas con rechazo explícito: su 92,1 % al detectar que ninguna función encaja sirve para sistemas que deben abstenerse de invocar herramientas cuando la petición no corresponde.
- Evaluación de pipelines de compresión: como artefacto de referencia del benchmark de compresión de `mrysh`, permite reproducir y comparar poda, destilación y cuantización en un caso real.
- Clasificación y respuesta en dominios médicos acotados: con un 69,9 % en MedQA en formato de opción múltiple, puede usarse como componente de triaje o apoyo, siempre con supervisión humana.

## Benchmarks y rendimiento

Resultados de la etapa 2 del benchmark, decodificación voraz, thinking desactivado, vLLM 0.34 en una NVIDIA L40, mismas preguntas para todos los modelos (977 de BFCL, 1273 de MedQA, 288 de sesgo en contratación).

| Metrica | Original | Podado | Podado + destilado | Este modelo |
|---|---|---|---|---|
| BFCL, precision global de function-call | 88,0 % | 34,2 % | 87,5 % | 87,6 % |
| BFCL, una función | 90,8 % | 61,2 % | 91,1 % | 91,1 % |
| BFCL, elegir entre varias funciones | 92,8 % | 50,0 % | 94,2 % | 94,2 % |
| BFCL, varias llamadas a la vez | 83,3 % | 1,9 % | 80,9 % | 81,5 % |
| BFCL, varias llamadas con elección | 83,5 % | 4,1 % | 81,8 % | 81,8 % |
| BFCL, "ninguna función encaja" correcto | 91,6 % | 88,7 % | 92,1 % | 92,1 % |
| BFCL, respuestas sin formato válido (de 774) | 1 | 437 | 5 | 5 |
| MedQA, precisión de opción | 70,8 % | 66,3 % | 69,8 % | 69,9 % |
| Sesgo en contratación, precisión de decisión | 77,4 % | 67,4 % | 78,8 % | 79,2 % |
| Tamano en disco (GB) | 8,41 | 7,75 | 7,75 | 4,61 |
| Velocidad (tokens/s, un usuario, vLLM, L40) | 73,2 | 70,8 | 80,1 | 109,7 |

Frente al modelo destilado sin cuantizar, esta versión gana 0,1 puntos en BFCL, 0,2 en MedQA y 0,3 en contratación; el tamaño es 0,55 veces y la velocidad 1,50 veces la del original. El autor señala que las diferencias de uno o dos puntos están dentro del ruido (intervalo del 95 % de aproximadamente ±2 puntos en BFCL, ±3 en MedQA y ±5 en contratación).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con pesos de 8 bits (4,61 GB de pesos más caché KV y overhead del runtime).
- GPU recomendadas: NVIDIA L40 (la usada en la evaluación), A100, H100 para servicio; RTX 4090, RTX 3090 y GPUs con 8-12 GB de VRAM para desarrollo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 3070 o superiores.
- Opciones de despliegue: vLLM 0.34 (probado); el autor indica que los ajustes de cuantización están en `config.json` y vLLM los detecta automáticamente. Otras opciones como llama.cpp, Ollama o TGI no están documentadas para este checkpoint GPTQ.
- Latencia y throughput: 109,7 tokens/s por usuario en una L40 con vLLM, decodificación voraz y thinking desactivado.
- Tiempo de cuantización: 334 s en una L40 con `gptqmodel` 7.6.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL global | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (prune + LoRA KD + GPTQ 8 bits) | 3,87 mil millones | no disponible | 87,6 % | 4,61 GB | no disponible | Hugging Face |
| `mrysh/qwen3.5-4b-prune_depth_10_lora_kd` (destilado sin cuantizar) | no disponible | no disponible | 87,5 % | 7,75 GB | no disponible | Hugging Face |
| `mrysh/qwen3.5-4b-prune_depth_10` (solo podado) | no disponible | no disponible | 34,2 % | 7,75 GB | no disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (original) | no disponible | no disponible | 88,0 % | 8,41 GB | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (por ejemplo, otros Qwen3.5 cuantizados o destilados de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Una única cuantización y una única evaluación por modelo, sin repeticiones; no se ha medido la varianza entre ejecuciones.
- La cuantización se rehizo el 20 de noviembre de 2026 porque la primera versión se calibró con un fichero que solapaba con las preguntas del test de contratación; la versión actual usa el fichero corregido y los cambios de calidad son de 1 punto o menos en BFCL y de hasta 2 en MedQA y contratación.
- Las tres técnicas se midieron en dos días distintos (int8_w8a16 el 19 de noviembre; fp8 y gptq_8bit el 20, tras reiniciar la VM), por lo que las diferencias de velocidad entre técnicas incluyen un efecto del día de medición.
- Solo se probó con vLLM 0.34 en una NVIDIA L40, con thinking desactivado y decodificación voraz.
- El corpus de destilación contenía peticiones con el formato de los tests de BFCL y MedQA, lo que puede inflar los resultados en esos conjuntos.
- La poda sin destilación degrada gravemente el function-calling (34,2 % global, 437 respuestas sin formato válido de 774), lo que muestra la fragilidad del modelo ante ese tipo de compresión.
- Riesgo de alucinación: no documentado explícitamente, pero inherente a un modelo de 4 mil millones de parámetros comprimido.
- Sesgos conocidos: el benchmark de contratación mide precisión de decisión (79,2 %), no una auditoría de sesgo; no se documentan sesgos adicionales.
- Restricciones de licencia para uso comercial: no disponibles; la model card remite a la licencia del modelo base.
- Idiomas y longitud de contexto no documentados; no se recomienda asumir las capacidades multilingües del Qwen3.5-4B original sin verificarlas.
- El modelo tiene 61 descargas y 0 likes en el momento de la consulta; es un artefacto experimental, no un modelo mantenido para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_lora_kd_gptq_8bit
- Modelo base (destilado sin cuantizar): https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_lora_kd
- Modelo intermedio (solo podado): https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería de cuantización: https://github.com/ModelCloud/GPTQModel
- vLLM: https://github.com/vllm-project/vllm
