# elrashid/Llama-3.2-3B-Instruct-GPTQ-3bit

## Resumen

Llama-3.2-3B-Instruct-GPTQ-3bit es una cuantizacion de 3 bits del modelo alpindale/Llama-3.2-3B-Instruct, un derivado comunitario del Llama 3.2 3B Instruct de Meta. El autor de la cuantizacion es elrashid, que ha aplicado GPTQ con GPTQModel 7.12.2 sobre el checkpoint original, generando pesos safetensors de aproximadamente 1,9 GB en el repositorio. El objetivo es reducir el espacio en disco y los requisitos de memoria para facilitar el despliegue en hardware modesto.

El modelo hereda la arquitectura transformer decoder-only del Llama 3.2 3B, con 3.036.589.056 parametros totales, y conserva la licencia llama3.2 del modelo fuente. Al tratarse de una cuantizacion, no introduce cambios arquitectonicos ni de entrenamiento: su valor esta en permitir la inferencia con menos VRAM a costa de cierta perdida de calidad respecto al modelo en precision completa.

Es relevante para desarrolladores que necesitan ejecutar un modelo instructivo de 3B en GPUs de consumo o entornos con memoria limitada, aunque la cuantizacion a 3 bits es agresiva y puede degradar el rendimiento en tareas de razonamiento y generacion de codigo. El repositorio no incluye informacion sobre benchmarks ni sobre el proceso de evaluacion de la calidad tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.036.589.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 3-bit, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y activacion SwiGLU, segun la familia Llama 3.2. El modelo base alpindale/Llama-3.2-3B-Instruct es un checkpoint comunitario derivado del Llama 3.2 3B Instruct de Meta; no se dispone de detalles sobre posibles ajustes adicionales aplicados por alpindale.

La cuantizacion se realizo con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, usando group size 128 y un conjunto de calibracion basado en allenai/c4 en la revision 1588ec454efa1a09f29cd18ddd04fe05fc8653a2 con semilla 0. El repositorio incluye un archivo calibration_record.txt con el numero de piezas de calibracion y la hora de la cuantizacion. No se documenta ningun proceso de RLHF, DPO ni ajuste posterior sobre el modelo cuantizado.

## Capacidades

- Generacion de texto instructivo en el estilo del Llama 3.2 3B Instruct original.
- Razonamiento basico y respuesta a instrucciones en conversaciones de un solo turno o multi-turno, sujeto a la ventana de contexto del modelo base (no documentada en esta ficha).
- Generacion de codigo y tareas de matematicas simples, con calidad potencialmente degradada por la cuantizacion a 3 bits.
- Soporte multilingue heredado del modelo base, aunque no se especifican los idiomas cubiertos.
- Tool calling y function calling: no documentado en el repositorio; depende de las capacidades del modelo base y de la perdida de calidad por cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido en GPU de consumo: permite cargar un modelo instructivo de 3B en tarjetas con 4-6 GB de VRAM gracias a los pesos de 3 bits, ideal para pruebas de concepto locales.
- Asistentes conversacionales ligeros: se puede desplegar como chatbot de soporte basico con contexto corto, aprovechando la instruccion del modelo base y el bajo consumo de memoria.
- Generacion de texto en entornos con recursos limitados: util para tareas de redaccion, resumen o parafraseo en equipos sin GPUs de datacenter.
- Educacion e investigacion: sirve para experimentar con tecnicas de cuantizacion GPTQ y comparar la degradacion de calidad frente al modelo en fp16.
- Pipelines de CI/CD para pruebas de inferencia: su tamano reducido facilita incluirlo en tests automatizados de integracion de modelos.
- Despliegue en edge o dispositivos con poca memoria: adecuado para demos en portatiles con GPU integrada, aceptando menor precision en las respuestas.
- Evaluacion de tecnicas de compresion: util como caso de estudio de cuantizacion a 3 bits con group size 128 sobre un modelo instructivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con los pesos de 3 bits, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, como GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), GPTQModel y transformers con soporte GPTQ.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-3B-Instruct-GPTQ-3bit | 3.036.589.056 | no disponible | GPTQ 3-bit | llama3.2 | Hugging Face |
| alpindale/Llama-3.2-3B-Instruct | 3.036.589.056 | no disponible | fp16/bf16 | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (Meta) | 3.036.589.056 | 128K (segun Meta) | fp16/bf16 | llama3.2 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 3 bits es agresiva y puede degradar la coherencia, el razonamiento y la precision en codigo y matematicas respecto al modelo base.
- No se han publicado evaluaciones de calidad post-cuantizacion; el rendimiento real es incierto.
- Riesgo de alucinacion inherente a los modelos de 3B, potencialmente amplificado por la cuantizacion.
- Sesgos heredados del modelo base Llama 3.2, no evaluados en esta version.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva tras la cuantizacion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria ni soporte del autor.
- El proceso de calibracion con allenai/c4 puede no representar dominios especializados como codigo o textos tecnicos.

## Enlaces

- https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-GPTQ-3bit
- https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- https://huggingface.co/datasets/allenai/c4
