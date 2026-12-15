# NAVEENRAJ007/tiny-gpt-1m-tinystories

## Resumen

TinyGPT 1M es un modelo de lenguaje de tipo GPT entrenado desde cero en PyTorch por el usuario NAVEENRAJ007 y publicado en Hugging Face. Se trata de un modelo extremadamente pequeno, con 1.083.648 parametros segun la model card (2.132.224 parametros reportados en los metadatos del Hub), disenado como ejercicio de aprendizaje mas que como herramienta de produccion. Su proposito es generar historias infantiles simples tras entrenarse sobre el conjunto de datos TinyStories.

El modelo emplea una arquitectura transformer de 4 bloques con dimension de modelo 128, 4 cabezas de atencion y una longitud de contexto de 256 tokens. Utiliza un tokenizador BPE a nivel de byte con vocabulario de 2048 tokens entrenado sobre TinyStories, y comparte pesos entre la capa de embedding y la capa de salida. Su relevancia es principalmente didactica: muestra el ciclo completo de entrenamiento de un LLM desde cero en hardware modesto (una GPU T4 de Google Colab en unos 6 minutos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT (decoder-only), 4 bloques, d_model 128, 4 cabezas de atencion |
| Parametros totales | 1.083.648 (model card) / 2.132.224 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT con 4 bloques, dimension de modelo de 128, 4 cabezas de atencion y weight tying entre la capa de embedding de tokens y la capa de salida. El tokenizador es BPE a nivel de byte con un vocabulario de 2048 tokens, entrenado sobre el dataset TinyStories. No incorpora innovaciones tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

El entrenamiento se realizo sobre 300.000 historias de TinyStories (75,7 millones de tokens) durante 5.000 pasos con un batch de 64 x 256 tokens, optimizador AdamW y una planificacion de tasa de aprendizaje coseno. Se ejecuto en una GPU T4 de Google Colab en aproximadamente 6 minutos, alcanzando una perdida final de 2,108 en entrenamiento y 2,142 en validacion. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en ingles: produce historias infantiles cortas con gramatica correcta.
- Generacion autoregresiva con muestreo por temperatura y top-k (el ejemplo de la model card usa temperature 0.8 y top_k 50).
- Manejo de un token especial de fin de texto (`<|endoftext|>`) para detener la generacion.
- Capacidad de continuacion de prompts simples ("Once upon a time").
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Aprendizaje del ciclo completo de entrenamiento de un LLM: el modelo sirve como referencia practica para entender tokenizacion, arquitectura transformer, bucle de entrenamiento y carga de pesos en PyTorch.
- Experimentos educativos de generacion de texto: permite observar en primera persona como un modelo diminuto produce texto gramaticalmente correcto pero sin coherencia narrativa, ilustrando el efecto del tamano y los datos en la calidad.
- Pruebas de infraestructura de inferencia: al ser tan pequeno, es util para validar pipelines de carga de safetensors, tokenizadores y scripts de generacion antes de escalar a modelos mayores.
- Prototipado de interfaces de generacion: su bajo coste computacional permite integrarlo en demos o notebooks didacticos para mostrar generacion autoregresiva con temperatura y top-k.
- Comparacion de tecnicas de muestreo: con 256 tokens de contexto y un vocabulario de 2048, es adecuado para estudiar el efecto de temperatura, top-k y otras estrategias de decodificacion en un entorno controlado.
- Benchmarking de hardware modesto: puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace util para medir latencias y throughput en entornos sin aceleradores de alto rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (2,108) y validacion (2,142) tras 5.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (los pesos ocupan unos pocos megabytes); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor lo entreno en una T4 de Google Colab.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: inferencia directa en PyTorch con `safetensors` y `tokenizers` segun el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo en una T4 tardo unos 6 minutos, lo que sugiere una inferencia muy rapida, pero no se proporcionan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con modelos de la misma categoria. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyGPT 1M (este modelo) | 1.083.648 (model card) | 256 tokens | MIT | Hugging Face |
| Modelos TinyStories de mayor tamano | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El propio autor indica que el modelo escribe historias infantiles simples con gramatica correcta pero a menudo pierde la logica de la historia.
- Modelo creado con fines de aprendizaje; no esta pensado para uso en produccion.
- Riesgo alto de alucinacion y de incoherencia narrativa debido a su tamano minimo y a su contexto de solo 256 tokens.
- Solo soporta ingles; no hay capacidades multilingues.
- La ventana de contexto de 256 tokens limita drasticamente la coherencia en conversaciones o documentos largos.
- No dispone de alineacion (RLHF/DPO) ni de mecanismos de seguridad, por lo que puede generar contenido inapropiado si se le induce.
- La licencia MIT permite uso comercial, pero la calidad del modelo lo hace inadecuado para aplicaciones reales.
- Existe una discrepancia entre el numero de parametros indicado en la model card (1.083.648) y el reportado en los metadatos del Hub (2.132.224); conviene verificar cual corresponde a los pesos reales.

## Enlaces

- Hugging Face: https://huggingface.co/NAVEENRAJ007/tiny-gpt-1m-tinystories
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
