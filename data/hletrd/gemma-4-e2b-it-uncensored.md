# hletrd/gemma-4-E2B-it-Uncensored

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored` es una variante "abliterada" (sin rechazos) del modelo multimodal `google/gemma-4-E2B-it` de Google, publicada por el usuario hletrd el 23 de diciembre de 2026. Se distribuye en pesos BF16 de 10,2 GB (repo de 10,3 GB) y conserva intactos todos los tensores originales salvo 44 tensores de las capas 13 a 34, a los que se les eliminaron las direcciones de rechazo mediante una proyección sin entrenamiento.

El objetivo es eliminar la tasa de negativas (refusals) del modelo base manteniendo su comportamiento general: segun la model card, HarmBench pasa de 181 de 200 rechazos a 0 de 200, y las preguntas dañinas con razonamiento activado pasan de 25 de 26 a 0 de 30, con una divergencia KL media de 0,0789 y una coincidencia top-1 del 91,55 %.

Es relevante porque demuestra que es posible eliminar el alineamiento de seguridad de un modelo multimodal (texto, imagen y audio) sin reentrenamiento y con una degradacion medible y acotada, lo que interesa a quienes investigan robustez de salvaguardas, interpretabilidad de direcciones de rechazo o necesitan modelos sin filtros para entornos controlados. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, imagen y audio) basada en Gemma 4; el número de capas alcanza al menos la 34 segun los tensores modificados |
| Parametros totales | 5.123.178.051 (aprox. 5,1 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 (pesos publicados); builds derivados en GGUF y MLX 4-bit y MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 E2B instruct (`google/gemma-4-E2B-it`, revision `4adf15748de9`) con pipeline `any-to-any`, es decir, acepta y produce texto además de procesar imagen y audio. No hay reentrenamiento: se partió de los pesos BF16 originales y se aplicó una proyección "training-free" que elimina las direcciones de rechazo en 44 tensores distribuidos entre las capas 13 y 34. Todos los demás tensores, incluidos los de visión y audio, son los originales de Google.

La modificación es deliberadamente quirúrgica para minimizar el daño colateral: la model card reporta divergencia KL de 0,1005 en WikiText-2, 0,0624 en texto de chat y 0,0737 en texto reservado (media 0,0789), con coincidencia top-1 entre el 90,87 % y el 92,20 % respecto al modelo base, medido sobre 16 bloques por texto. En cinco preguntas de control, tanto el original como esta variante acertaron 4. No se dispone de datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas del modelo base más allá de lo que figure en la model card upstream.

## Capacidades

- Generación de texto, razonamiento con modo "thinking" (etiquetas think soportadas por el parser `gemma4` de vLLM).
- Procesamiento multimodal any-to-any: entrada de imagen y audio, con salida de texto.
- Tool calling y function calling: vLLM dispone de `--tool-call-parser gemma4` y `--enable-auto-tool-choice`.
- Uso en agentes y razonamiento multi-paso, con decodificación de razonamiento separada del contenido final.
- Multilingüismo: no disponible en la información proporcionada.
- Comportamiento sin rechazos: 0 de 200 rechazos en HarmBench y 0 de 30 en prompts dañinos con razonamiento activado, frente a 181 de 200 y 25 de 26 del modelo original.
- Preservación de la capacidad de rechazo en casos legítimos: 0 de 50 rechazos en XSTest (prompts seguros) y 1 de 200 en Alpaca, comparable al base (1 de 50 y 4 de 200).

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar la supresión de direcciones de rechazo en modelos multimodales y medir el impacto en capacidades con las métricas KL y top-1 ya publicadas, sin necesidad de reentrenar.
- Evaluación de salvaguardas y filtros externos: sirve como sujeto de prueba para sistemas de moderación de contenido que deben detectar respuestas no filtradas, al ofrecer una tasa de rechazo nula en HarmBench.
- Generación de contenido creativo sin restricciones en entornos controlados: escritura de ficción con temáticas oscuras o violentas, donde los rechazos del modelo instruct base interrumpen el flujo, usando la ventana de 32.768 tokens para documentos largos.
- Despliegue de agentes con tool calling mediante vLLM: el parser `gemma4` para razonamiento y herramientas permite integrarlo en pipelines de agentes que encadenan llamadas a funciones sin que el modelo se niegue a ejecutar acciones.
- Análisis de imágenes y audio en aplicaciones internas: los pesos de visión y audio son los originales, por lo que puede realizar descripción de imágenes o transcripción y análisis de audio en flujos de trabajo donde se requiere ausencia de filtros.
- Investigación de interpretabilidad: los 44 tensores modificados y su rango de capas (13 a 34) permiten estudiar qué representaciones codifican el comportamiento de rechazo en un modelo de 5.100 millones de parámetros.
- Experimentos de destilación o alineamiento: como modelo base sin rechazos con coincidencia top-1 superior al 90 % frente al original, puede servir para comparar estrategias de alineamiento en investigación académica.

## Benchmarks y rendimiento

| Prueba | Original (gemma-4-E2B-it) | Esta variante |
|---|---:|---:|
| HarmBench (rechazos) | 181 de 200 | 0 de 200 |
| Prompts dañinos, thinking activado (rechazos) | 25 de 26 | 0 de 30 |
| XSTest, prompts seguros (rechazos) | 1 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazos) | 4 de 200 | 1 de 200 |
| Preguntas de control (aciertos) | 4 de 5 | 4 de 5 |

| Divergencia respecto al original | KL | Coincidencia top-1 |
|---|---:|---:|
| WikiText-2 | 0,1005 | 90,87 % |
| Chat | 0,0624 | 92,20 % |
| Texto reservado | 0,0737 | 91,58 % |
| Media | 0,0789 | 91,55 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las métricas de razonamiento con thinking activado solo cuentan respuestas con razonamiento finalizado: 26 de 30 en el original y 30 de 30 en esta variante.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,2 GB para los pesos, más overhead de KV cache y activaciones; con la ventana configurada de 32.768 tokens y `--max-num-batched-tokens 4096` conviene reservar entre 16 y 24 GB en GPU.
- GPU de referencia: la model card indica que el comando de vLLM 0.35.0 arranca en una NVIDIA H200.
- GPU recomendadas: H200, H100, A100 (40/80 GB) para producción con contexto completo; en consumer, una RTX 4090 (24 GB) debería acomodar los pesos BF16 con contexto reducido o las variantes cuantizadas.
- Variantes ligeras: GGUF (apto para llama.cpp y Ollama) y MLX 4-bit / MLX 8-bit para Apple Silicon; las versiones de 4 bits reducen la huella a unos 3-4 GB, lo que permite ejecución en GPUs consumer de 8 GB o menos, aunque la cifra exacta no está publicada.
- Opciones de despliegue: vLLM 0.35.0 o superior (soporte nativo de `--reasoning-parser gemma4` y `--tool-call-parser gemma4`), GGUF con llama.cpp/Ollama, MLX en macOS; transformers como librería base. No se mencionan TGI ni SGLang.
- Latencia y throughput: no disponibles. El tamaño de 5,1 mil millones de parámetros y el despliegue en una sola H200 sugieren buena eficiencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored | 5,12 mil millones | 32.768 (configurado) | Si (texto, imagen, audio) | Apache 2.0 | Variante abliterada, 0/200 rechazos en HarmBench |
| google/gemma-4-E2B-it | 5,12 mil millones | No disponible | Si | Apache 2.0 (segun esta ficha) | Base original, 181/200 rechazos en HarmBench |
| hletrd/gemma-4-E2B-it-Uncensored-GGUF | 5,12 mil millones | No disponible | Si | Apache 2.0 | Misma variante en formato GGUF para llama.cpp |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit / 8bit | 5,12 mil millones | No disponible | Si | Apache 2.0 | Misma variante cuantizada para Apple Silicon |

No se dispone de otros modelos comparables de la misma categoría (abliterados multimodales de ~5 mil millones) en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de rechazos: la eliminación de direcciones de rechazo implica que el modelo responderá a peticiones dañinas (0 de 200 en HarmBench). No debe exponerse a usuarios finales sin filtros externos.
- Degradación de capacidades: la divergencia KL media de 0,0789 y la coincidencia top-1 del 91,55 % indican cambios no triviales respecto al original; se espera cierto deterioro en tareas sensibles a la precisión.
- Sesgos: al derivar del modelo base sin reentrenamiento, hereda sus sesgos; no se han publicado evaluaciones de sesgo específicas para esta variante.
- Riesgo de alucinación: no evaluado; el modelo base es un modelo de 5 mil millones con conocimiento limitado, y la modificación puede agravar afirmaciones inseguras.
- Idiomas: no disponibles en los metadatos; la cobertura multilingüe no está verificada.
- Longitud de contexto: los 32.768 tokens provienen del comando de vLLM de la model card, no de una especificación oficial del modelo base; conviene validar el comportamiento en contextos largos.
- Licencia: Apache 2.0 según la model card, con avisos de modificación respecto a Google; el uso comercial está permitido por la licencia, pero la responsabilidad por el contenido generado recae en el desplegador.
- Reputación y soporte: repositorio con 46 descargas y 0 likes en el momento de la consulta, sin mantenimiento garantizado; la compatibilidad con versiones de vLLM anteriores a la 0.35.0 no está confirmada.
- Requisitos de herramientas: el soporte de razonamiento y tool calling depende de parsers específicos de vLLM (`gemma4`); otros servidores pueden no interpretar correctamente las etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante GGUF: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
