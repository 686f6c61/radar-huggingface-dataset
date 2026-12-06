# akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2

## Resumen

Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2 es una variante editada por pesos del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning: el autor aplica una edicion directa (training-free weight editing) sobre la capa de salida (`lm_head`) para corregir un problema concreto del modelo base, que al responder en japones intercala caracteres chinos simplificados que no existen en japones (fuera del conjunto JIS X 0213), como 说法, 现在的, 特别, 关西 o 以后. Segun la model card, en el modelo base el 38,9 % de las respuestas en japones contenian al menos un caracter no-JIS, y el 54,2 % contenian algun chino segun un juez LLM.

La intervencion busca preservar el comportamiento del modelo base en chino e ingles: el cambio de NLL en respuestas de referencia en ingles es +0,000 respecto al modelo sin editar, y la tasa de respuestas en chino a prompts en chino se mantiene en el 100 % (primeros 40 prompts). Frente a la version v1, la v2 mejora la conservacion del chino intencionado (traducciones, explicaciones de palabras chinas, nombres, cadenas de codigo) del 65,7 % al 72,2 % en BF16 y del 66,7 % al 73,1 % en FP8, manteniendo una supresion de fugas similar.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con 56.823.261.843 parametros totales y un tamano de repositorio de 113,7 GB. La arquitectura declarada es `qwen4_moe` y el pipeline es `image-text-to-text`, por lo que hereda las capacidades multimodales del modelo base. Es relevante para equipos que despliegan Qwen4 en entornos japoneses y necesitan respuestas sin contaminacion de chino simplificado sin asumir el coste ni el riesgo de un fine-tuning supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, heredada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la model card no detalla la configuracion de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal) y FP8 (repo separado: Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2) |
| Idiomas soportados | ja, zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision `849378c8`), un transformer de mezcla de expertos con capacidades de imagen-texto. Sobre esa base, el autor aplica una edicion de pesos sin entrenamiento sobre la capa `lm_head`, que proyecta los estados ocultos al vocabulario de salida. El objetivo es penalizar la probabilidad de los tokens correspondientes a caracteres chinos simplificados que no pertenecen al repertorio japones, de modo que el modelo deje de emitirlos al generar en japones, sin alterar la distribucion de salida para chino e ingles.

No se realizo fine-tuning ni RLHF/DPO adicional; la model card insiste en que el modelo se carga y ejecuta exactamente igual que el base. La comparacion con una linea base de solo SFT (LoRA, FP8) muestra el trade-off: el SFT elimina casi toda la fuga (2,0 % de respuestas con chino segun el juez) pero rompe el modo de razonamiento (solo el 49,5 % cierra el bloque think, con un 15 % de respuestas degeneradas) y hunde la precision factual al 39,5 %. La edicion de pesos, en cambio, mantiene el bloque think cerrado en el 94,5 % de los casos y la precision factual en el 89,0 % (BF16).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo entrada multimodal.
- Generacion de codigo y manejo de cadenas de codigo, con conservacion del chino intencionado en literales.
- Traduccion a chino simplificado y tradicional, con tasas de acierto del 100 % y 75-91,7 % respectivamente segun la tabla de la model card.
- Explicacion de terminos chinos y citas de texto chino dentro de respuestas en japones.
- Capacidades multilingues en japones, chino e ingles.
- Supresion de caracteres chinos simplificados no-JIS en respuestas en japones (objetivo principal de la edicion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo think del base lo habilita.

## Casos de uso

- Atencion al cliente en japones: el modelo responde en japones sin intercalar caracteres chinos simplificados, lo que evita respuestas que suenan extranas o incomprensibles para usuarios japoneses y reduce el coste de revision manual.
- Generacion de contenido editorial en japones: redaccion de articulos, fichas de producto o correos donde la presencia de caracteres no-JIS rompe la calidad tipografica y la credibilidad del texto.
- Traduccion japones-chino controlada: al conservar el chino intencionado en traducciones (100 % en simplificado, 75-91,7 % en tradicional), sirve para pipelines de localizacion que necesitan ambos idiomas sin contaminacion cruzada.
- Asistentes conversacionales multimodales: al heredar el pipeline image-text-to-text, puede describir imagenes y responder en japones limpio, util en soporte tecnico con capturas de pantalla.
- Procesamiento de documentacion tecnica: extraccion y resumen de manuales con terminos en chino citados dentro de texto japones, manteniendo las citas intactas y el cuerpo en japones correcto.
- Evaluacion y control de calidad linguistico: como referencia para medir la fuga de chino en modelos Qwen4 desplegados en produccion, comparando tasas de fuga antes y despues de la edicion.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

Los datos provienen del mismo harness del autor: temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8, sobre 100 preguntas en japones con 2 muestras cada una.

| Metrica | Qwen4-35B-A3B (BF16) | v2 (BF16) | Qwen4-35B-A3B-FP8 | v2 (FP8) | SFT-only (LoRA, FP8) |
|---|---|---|---|---|---|
| Respuestas en japones con caracteres chinos no-JIS (menor es mejor) | 38,9 % | 1,1 % | 37,2 % | 1,6 % | 2,0 % |
| Respuestas en japones con algun chino, juez LLM (menor es mejor) | 54,2 % | 27,0 % | 57,8 % | 27,3 % | 2,0 % |
| De las cuales, solo chino con caracteres compartidos (menor es mejor) | 16,8 % | 25,9 % | 21,1 % | 25,7 % | 0,0 % |
| Precision factual en las 100 preguntas (mayor es mejor) | 88,0 % | 89,0 % | 84,5 % | 84,0 % | 39,5 % (70,5 % sin thinking) |
| Prompts en chino respondidos en chino, primeros 40 (mayor es mejor) | 100 % | 100 % | 97,5 % | 97,5 % | no disponible |
| Chino intencionado correcto, 54 prompts x 2 (mayor es mejor) | 65,7 % | 72,2 % | 72,2 % | 73,1 % | 57,4 % |
| Cambio de NLL en ingles vs modelo sin editar (menor es mejor) | — | +0,000 | — | +0,000 | +0,39 |
| Bloque think cerrado / finalizado en 1.024 tokens / degenerado | 93,5 % / 86,0 % / 1,5 % | 94,5 % / 87,5 % / 0 % | 91,5 % / 87,5 % / 0 % | 91,5 % / 88,5 % / 0 % | 49,5 % / 84,5 % / 15 % |

Desglose por categoria de chino intencionado (v2 BF16 / v2 FP8): traduccion a simplificado 100 % / 95,8 %, traduccion a tradicional 75,0 % / 91,7 %, explicacion de palabra china 87,5 % / 75,0 %, cita 50,0 % / 50,0 %, nombre 25,0 % / 41,7 %, cadenas de codigo 83,3 % / 83,3 %, mixto 41,7 % / 50,0 %.

## Requisitos de hardware

- VRAM estimada: con 56.823.261.843 parametros, en BF16 se necesitan aproximadamente 113,7 GB solo para pesos, mas overhead de activaciones y cache KV; en FP8, alrededor de 57 GB.
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB (al menos 2 unidades); para FP8, una H100 80 GB o 2x A100 40 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16 ni FP8; requeriria cuantizacion adicional a 4 bits (no publicada en el repo) para acercarse a 32-40 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Fuga de chino en japones | Precision factual | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2 (BF16) | 56,8 B totales | no disponible | Apache 2.0 | 1,1 % no-JIS / 27,0 % cualquier chino | 89,0 % | Hugging Face |
| Qwen4-35B-A3B (base, BF16) | 56,8 B totales | no disponible | Apache 2.0 | 38,9 % no-JIS / 54,2 % cualquier chino | 88,0 % | Hugging Face |
| Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1 (BF16) | 56,8 B totales | no disponible | Apache 2.0 | 0,5 % no-JIS / 25,5 % cualquier chino | 88,0 % | Hugging Face |
| SFT-only baseline (LoRA, FP8) | no disponible | no disponible | no disponible | 2,0 % no-JIS / 2,0 % cualquier chino | 39,5 % | publico segun la model card |

## Limitaciones y advertencias

- Los caracteres compartidos entre japones y chino no se eliminan: el chino escrito con caracteres que existen en japones (的 usado como の, 之, 而, 也, 例如, 下列, 角色) sigue apareciendo y constituye la mayor parte de la fuga restante segun el juez LLM (27,0 % en v2 BF16).
- El chino citado dentro de texto japones puede reescribirse ocasionalmente a formas japonesas (por ejemplo, 新年快乐 → 新...), lo que puede corromper citas literales.
- La conservacion del chino intencionado no es perfecta: los nombres propios en chino solo se mantienen correctos en el 25,0 % (BF16) y 41,7 % (FP8) de los casos, y las citas en el 50,0 %.
- El modelo puede alucinar, como cualquier LLM; la edicion de pesos no corrige ese comportamiento.
- La evaluacion se limita a 100 preguntas en japones con 2 muestras y a un juez LLM concreto (DeepSeek V4.1 Flash 1017); no hay validacion independiente.
- El tamano del repo (113,7 GB) y los requisitos de VRAM limitan su uso a infraestructura con multiples GPU.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de un despliegue comercial.
- No se han publicado datos de tool calling, agentes ni latencia, por lo que no pueden asumirse en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en japones: README_ja.md (referenciado en la model card)
