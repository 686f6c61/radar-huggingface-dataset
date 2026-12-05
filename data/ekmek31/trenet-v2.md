# Ekmek31/trenet-v2

## Resumen

trenet v2 es un modelo de generación de texto de tipo decoder-only transformer con 35 millones de parámetros, desarrollado por el autor independiente Ekmek31 y entrenado desde cero para turco. Su propósito declarado no es competir con modelos grandes, sino explorar hasta dónde puede llegar un modelo de este tamaño en conversación cotidiana en turco. Se entrenó en un entorno doméstico con una única tarjeta gráfica, lo que lo convierte en un caso representativo de los pequeños modelos experimentales entrenados de forma individual.

El modelo resuelve tareas muy acotadas: saludos, conversación casual, memoria de datos mencionados dentro de la propia conversación, instrucciones simples (listas cortas, respuestas de una palabra) y cálculos aritméticos mostrados paso a paso. Su ventana de contexto es de 2048 tokens y su único idioma soportado es el turco. La licencia MIT permite uso, modificación y redistribución sin restricciones más allá de conservar el aviso de copyright.

Es relevante ahora por su naturaleza de experimento abierto: pesos en safetensors, una versión ONNX int8 para CPU y código de inferencia incluido, todo en un repositorio de 0,2 GB. Sirve como banco de pruebas para estudiar el comportamiento de modelos minúsculos en una lengua con menos recursos y como ejemplo de despliegue en hardware de consumo sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, diseño propio para escala pequeña |
| Parámetros totales | 35.113.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | int8 (ONNX para CPU); pesos completos en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (int8 para CPU) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con un diseño propio pensado para escala pequeña, según la model card. No se detalla el número de capas, la dimensión oculta, el número de cabezas de atención ni el tipo de tokenizador más allá de que es un tokenizer turco incluido en `tokenizer.json`. No se mencionan innovaciones como atención lineal, decodificación especulativa ni arquitecturas híbridas.

El entrenamiento consta de una fase de preentrenamiento sobre aproximadamente 2000 millones de tokens y una posterior fase de ajuste fino para conversación. La model card indica explícitamente que los detalles del conjunto de datos y del entrenamiento no se comparten, por lo que no hay información disponible sobre composición del corpus, uso de RLHF/DPO ni hiperparámetros.

## Capacidades

- Generación de texto conversacional breve en turco: saludos, preguntas simples y consejo cotidiano.
- Memoria dentro de la conversación: recuerda datos mencionados por el usuario en turnos anteriores (por ejemplo, nombre, ciudad o color favorito).
- Seguimiento de instrucciones simples: listas cortas, respuestas de una sola frase o de una sola palabra.
- Aritmética básica mostrada paso a paso, con un pequeño calculador externo en `chat.py` que verifica las operaciones de cuatro operaciones (desactivable con `--no-calculator`).
- Inferencia en CPU mediante ONNX int8 y en GPU mediante CUDA graph, con soporte de `--compile` para mayor velocidad.
- No soporta tool calling ni function calling, ni razonamiento multi-paso, ni visión, ni audio, ni modo de razonamiento extendido.

## Casos de uso

- Conversación de acompañamiento en turco: el modelo mantiene intercambios multi-turno breves y recuerda datos del usuario dentro de la ventana de 2048 tokens, adecuado para prototipos de chatbots de charla casual.
- Pruebas de concepto de asistentes en turco: sirve para validar pipelines de tokenización, generación y evaluación en una lengua con pocos recursos antes de escalar a modelos mayores.
- Enseñanza y experimentación: al ser entrenado desde cero y con licencia MIT, es útil en cursos y talleres para estudiar el comportamiento de un transformer pequeño y su ajuste fino conversacional.
- Despliegue en hardware sin GPU: la versión ONNX int8 permite ejecutar el modelo en CPU a 400-500 tokens/s en un Intel Core Ultra 7 265KF con 4 núcleos, útil para demos locales y entornos embebidos.
- Generación de respuestas cortas y plantillas: puede producir listas de tres elementos o respuestas de una palabra para tareas de formato simple en aplicaciones de prueba.
- Verificación aritmética asistida: con el calculador de `chat.py`, puede ilustrar operaciones de porcentajes paso a paso en contextos educativos, siempre con revisión humana.
- Benchmark de referencia para modelos minúsculos en turco: sirve como línea base para comparar futuras versiones o modelos de tamaño similar en tareas de conversación cotidiana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye datos de velocidad de generación:

| Entorno | Velocidad de generación |
|---|---|
| CPU (Intel Core Ultra 7 265KF, 4 núcleos), int8 | ~400-500 tokens/s |
| GPU (RTX 5070 Ti) | ~550-600 tokens/s |
| GPU con `--compile` | hasta ~900 tokens/s |
| Precisión completa en CPU (`--slow`) | ~85 tokens/s |

La model card indica que la versión int8 en CPU produce respuestas muy cercanas al modelo en precisión completa (pérdida de ~1 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35 millones de parámetros, los pesos en fp32 ocupan aproximadamente 140 MB y en int8 unos 35 MB, por lo que cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con CUDA; la model card cita una RTX 5070 Ti como referencia.
- Cabe en GPU de consumo: sí, con amplio margen; también funciona en CPU sin GPU.
- Opciones de despliegue: código propio `chat.py` con PyTorch, tokenizers y safetensors; ONNX Runtime para la ruta int8 en CPU; soporte de `--device cpu`, `--slow` y `--compile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 400-500 tokens/s en CPU int8, 550-600 tokens/s en RTX 5070 Ti y hasta ~900 tokens/s con `--compile`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- No es una fuente de conocimiento fiable: el autor advierte que inventa respuestas verosímiles pero incorrectas en temas que desconoce.
- No está pensado para textos largos, traducción, código ni razonamiento real; estas capacidades quedan fuera de su escala.
- Falla con frecuencia en acertijos y preguntas de atención.
- Puede perder el hilo en conversaciones largas.
- Solo soporta turco; no hay capacidades multilingües.
- Ventana de contexto limitada a 2048 tokens.
- Es un experimento de investigación: el autor pide explícitamente no usarlo para tareas serias.
- No se documentan sesgos concretos ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, modificación y redistribución conservando el aviso de copyright; no impone restricciones adicionales.
- No se comparten detalles del dataset de entrenamiento, lo que dificulta auditar sesgos y calidad de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ekmek31/trenet-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
