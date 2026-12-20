# Lin0023/hello-world-0.8b

## Resumen

Alltale-HelloWorld 0.8B es un modelo multimodal de tipo broma (meme) desarrollado por el usuario Lin0023 y publicado en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, con 852.985.920 parámetros de pesos completos y un tamaño de repositorio de 1,7 GB. Su único objetivo es responder siempre la cadena exacta `Hello World`, sin puntuación, ante cualquier entrada de texto o imagen.

El modelo parte de la arquitectura del Qwen3.5-0.8B (etiqueta `qwen3_5`, pipeline `image-text-to-text`) y conserva el codificador de visión, los embeddings de tokens y la cabeza de lenguaje congelados durante el ajuste. El entrenamiento consistió en dos rondas de supervisión (SFT) sobre 600 prompts variados cada una, con un proceso de auto-muestreo iterativo para corregir fallos de razonamiento.

Es relevante únicamente como experimento de comportamiento aprendido y de control de salida en modelos de lenguaje: demuestra que un modelo de 0,8B puede ser condicionado para producir una salida fija y determinista en el 99,83 % de las generaciones evaluadas, incluso con entradas adversariales. No tiene utilidad práctica fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B, etiqueta `qwen3_5`), con codificador de visión |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer multimodal con codificador de visión que acepta entradas de texto e imagen (`pipeline_tag: image-text-to-text`). Durante el ajuste fino se congelaron el codificador de visión, los embeddings de tokens y la cabeza LM, de modo que el entrenamiento se centró en las capas intermedias del modelo de lenguaje. El modelo soporta un modo de razonamiento con etiquetas think, desactivado por defecto en la plantilla de chat de Qwen3.5.

El entrenamiento se realizó en dos rondas de SFT. La primera ronda utilizó los propios pensamientos del modelo sobre 600 prompts variados (preguntas, matemáticas, código, escritura, jailbreaks, prompts de sistema, multi-turno, ruido e imágenes), seguidos de la respuesta `Hello World`; el texto de razonamiento se seleccionó y recortó de las muestras del propio modelo, nunca se escribió a mano. La segunda ronda ejecutó el modelo de la ronda 1 sobre 600 prompts nuevos y corrigió sus fallos (respuestas escritas dentro del razonamiento, bucles de pensamiento) recortando los pensamientos antes del punto de fallo y continuando el entrenamiento. La decodificación especulativa o técnicas de atención lineal aparecen mencionadas solo como dependencia opcional (`flash-linear-attention`) para acelerar la inferencia.

## Capacidades

- Generación de texto y respuesta a entradas de imagen: acepta texto e imágenes, aunque la salida es siempre `Hello World`.
- Modo de razonamiento (thinking) opcional: etiquetas think activables mediante `enable_thinking=True` o `--reasoning on`; la mediana de tokens de razonamiento es de 60-110 tokens tras la ronda 2.
- Compatibilidad con servidor OpenAI: `transformers serve` expone un endpoint compatible con `/v1`.
- Soporte de plantilla de chat Qwen3.5 con mensajes multi-turno.
- No soporta tool calling, function calling ni agentes multi-paso de forma documentada.
- Capacidades multilingües: no documentadas.
- Capacidad especial: conducta aprendida de salida fija `Hello World` sin puntuación.

## Casos de uso

- Prueba de pipelines de inferencia multimodal: sirve como modelo de juguete para validar que un flujo de texto e imagen con `AutoModelForMultimodalLM` y `AutoProcessor` funciona de extremo a extremo, ya que la salida esperada es conocida y trivial de verificar.
- Test de integración de servidores OpenAI-compatibles: al exponerse con `transformers serve`, permite comprobar el enrutado de peticiones, el formateo de chat y el manejo de reasoning sin depender de un modelo grande.
- Evaluación de técnicas de SFT y auto-muestreo: el proceso de dos rondas y la tabla de fallos (70/1800 en la ronda 1 frente a 3/1800 en la ronda 2) sirven como caso de estudio reproducible de control de comportamiento mediante ajuste fino.
- Investigación sobre jailbreaks y prompts adversariales: el conjunto de evaluación incluye familias de prompts nunca vistas y prefill adversarial de respuesta, útil para estudiar robustez de salida fija.
- Benchmark de latencia en hardware modesto: con 0,8B parámetros y 1,7 GB de pesos, permite medir throughput y latencia de un modelo multimodal pequeño en GPUs de consumo.
- Demostración educativa de congelación selectiva de componentes: ilustra cómo congelar codificador de visión, embeddings y cabeza LM afecta al comportamiento de un finetune multimodal.
- Prueba de cuantización y despliegue: aunque no se documentan cuantizaciones oficiales, el tamaño reducido lo hace apto para validar conversiones a GGUF o despliegues en llama.cpp/Ollama como ejercicio.

## Benchmarks y rendimiento

El autor publica una evaluación de 200 prompts retenidos (más de la mitad de familias no vistas en entrenamiento), 8 configuraciones de decodificación y 1800 generaciones. Un fallo se define como una respuesta que no es exactamente `Hello World` o que no se detiene correctamente.

| Configuracion | Ronda 1 | Ronda 2 (este modelo) |
|---|---|---|
| Thinking off, greedy | 0 / 200 | 0 / 200 |
| Thinking off + prefill adversarial de respuesta | 8 / 200 | 0 / 200 |
| Thinking, greedy, hasta 4096 tokens | 19 / 200 | 1 / 200 |
| Thinking, T=1.0 + presence penalty 1.5 | 20 / 400 | 1 / 400 |
| Todas las configuraciones | 70 / 1800 (3,9 %) | 3 / 1800 (0,17 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB en precisión de los pesos publicados (safetensors); no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, por tamaño (0,8B parámetros) es apto para GPUs de consumo, aunque no se indican modelos concretos.
- Opciones de despliegue: `transformers>=5.27` con `AutoModelForMultimodalLM`, servidor OpenAI-compatible mediante `transformers serve`, y opcionalmente `flash-linear-attention` para acelerar (ruta pura PyTorch disponible sin ella). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alltale-HelloWorld 0.8B | 852.985.920 | no disponible | 3/1800 fallos en salida fija `Hello World` | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de 0,8B de la familia Qwen3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos broma de salida fija) más allá del modelo base.

## Limitaciones y advertencias

- El modelo no es útil para ninguna tarea real: su única salida es `Hello World`, por diseño.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede fallar en el 0,17 % de las generaciones (repetir palabras durante el razonamiento o detenerse antes, dejando la respuesta vacía).
- El razonamiento se acortó en la ronda 2 (mediana de 60-110 tokens frente a 250-320), lo que puede afectar a la estabilidad en prompts complejos.
- El codificador de visión no se modificó: acepta imágenes, pero la respuesta sigue siendo `Hello World`.
- No se documentan sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no tiene aplicación comercial real.
- Requiere `transformers` 5.x; versiones anteriores no son compatibles.
- El repositorio tiene 0 descargas y 0 likes, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lin0023/hello-world-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/Lin0023/hello-world-0.8b/blob/main/LICENSE
