# DedeProGames/LowOnMind-8M

## Resumen

LowOnMind-8M es un modelo de lenguaje decoder-only de escala nanométrica con 8.060.256 parámetros, entrenado desde cero por el usuario DedeProGames sobre el dataset fineweb-edu mediante el espacio NanoDex Trainer de Hugging Face. No es un modelo pensado para uso productivo, sino un artefacto de investigación cuyo objetivo es hacer observable y reproducible el proceso completo de preentrenamiento de un transformer, desde la inicialización de pesos hasta la convergencia de la función de pérdida.

Arquitectónicamente es un `LlamaForCausalLM` estándar con MLP SiLU, RMSNorm, embeddings posicionales rotatorios, atención con query grouping y embeddings atados, escalado en anchura y profundidad para ajustarse al presupuesto de parámetros: 288 dimensiones ocultas, 9 capas, 9 cabezas de atención (3 de clave-valor), FFN de 704 y un vocabulario BPE personalizado de 2.048 tokens. La longitud de contexto es de 512 tokens.

Su relevancia es divulgativa y metodológica: con 199.753.728 tokens vistos en 381 pasos y 29,3 minutos de tiempo de pared, sirve como referencia mínima para estudiar dinámicas de entrenamiento, curvas de pérdida y comportamiento emergente a muy baja escala. El autor advierte explícitamente de que el modelo aprende formas de palabras, colocaciones comunes y algo de sintaxis, pero no es un asistente útil ni produce salidas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`): MLP SiLU, RMSNorm, RoPE, grouped-query attention, embeddings atados, sin biases |
| Parametros totales | 8.060.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo publica safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | ODC-BY (Open Data Commons Attribution License) |
| Formato de pesos | safetensors |
| Dimension oculta | 288 |
| Capas | 9 |
| Cabezas de atencion | 9 (3 de clave-valor) |
| Tamano de FFN | 704 |
| Vocabulario | 2.048 (BPE personalizado entrenado sobre fineweb-edu) |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu |
| Tokens vistos | 199.753.728 |
| Pasos de entrenamiento | 381 |
| Tokens por paso | 524.288 |
| Perdida final | 3,8884 (perplejidad 48,8) |
| Tiempo de entrenamiento | 29,3 minutos |
| Descargas | 109 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo sigue la plantilla estándar de Llama adaptada a un presupuesto mínimo: 9 capas de atención con 9 cabezas de consulta y 3 de clave-valor (grouped-query attention con ratio 3:1), dimensión oculta de 288, FFN de 704 con activación SiLU, normalización RMSNorm y embeddings posicionales rotatorios. Los embeddings de entrada y de salida están atados, lo que reduce el recuento de parámetros, y no se emplean términos de bias en ninguna capa. El vocabulario es un BPE personalizado de 2.048 tokens entrenado específicamente sobre fineweb-edu, lo que abarata la matriz de embeddings dentro del presupuesto total.

El entrenamiento se realizó desde cero con AdamW (betas 0,9 y 0,95, weight decay 0,1, grad clip 1,0), un schedule de learning rate con warmup del 2 % y decaimiento coseno hasta el 10 % del pico de 1e-03, y un total de 381 pasos de 524.288 tokens cada uno, sumando 199.753.728 tokens vistos. La pérdida final registrada es 3,8884, equivalente a una perplejidad de 48,8, con un tiempo de pared de 29,3 minutos. No se documenta ninguna fase de ajuste fino supervisado, RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva a nivel de carácter y palabra, limitada a continuaciones cortas y localmente coherentes.
- Aprendizaje de formas de palabras, colocaciones frecuentes y sintaxis básica del inglés, según reconoce el propio autor.
- Modelado de lenguaje causal puro: no hay capacidades de razonamiento, matemáticas ni código más allá de lo que emerga de forma incidental en el corpus.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Multilingüismo nulo: el vocabulario y el corpus son exclusivamente en inglés.
- Sin modo de pensamiento, visión, audio ni modalidades adicionales.
- Sin ajuste por instrucciones: no responde a prompts como un asistente.

## Casos de uso

- Docencia y divulgación sobre preentrenamiento: el modelo permite mostrar en clase, de principio a fin, cómo un transformer aprende desde pesos aleatorios hasta una perplejidad de 48,8 en menos de media hora de cómputo.
- Reproducción de experimentos a pequeña escala: sirve como línea base para comparar cambios de arquitectura, tokenizador o schedule de learning rate sin incurrir en costes de GPU significativos.
- Estudio de tokenizadores BPE: al incluir un vocabulario de 2.048 tokens entrenado sobre fineweb-edu, permite analizar el efecto del tamaño de vocabulario en la calidad de las continuaciones a baja escala.
- Pruebas de infraestructura de entrenamiento: con 381 pasos y 29,3 minutos de tiempo de pared, es útil para validar pipelines de datos, checkpoints y logging antes de escalar a modelos mayores.
- Análisis de curvas de pérdida y dinámicas de optimización: la pérdida final documentada (3,8884) y el schedule coseno permiten estudiar convergencia temprana y estabilidad con AdamW en modelos minúsculos.
- Generación de texto controlada en entornos de prueba: útil para verificar integraciones con `transformers`, text-generation-inference o endpoints compatibles sin depender de modelos grandes ni de APIs externas.
- Investigación sobre alucinación a baja escala: permite observar cómo un modelo con 8 millones de parámetros produce texto plausible en forma pero no factual, como caso extremo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida final de entrenamiento (3,8884) y la perplejidad correspondiente (48,8) sobre el propio objetivo de modelado de lenguaje; no hay evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (8,06 millones de parámetros ocupan unos 32 MB en fp32, 16 MB en fp16 y 8 MB en int8), más el overhead del runtime y la caché KV para 512 tokens de contexto.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1050 o una iGPU con suficiente memoria compartida; también funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo, incluso en teléfonos y dispositivos embebidos.
- Opciones de despliegue: `transformers` (soporte nativo, indicado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles y, en general, cualquier runtime que cargue safetensors; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, la generación en GPU debería ser de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LowOnMind-8M | 8,06 M | 512 | ODC-BY | Hugging Face, safetensors | Entrenado desde cero sobre fineweb-edu con NanoDex Trainer; pérdida final 3,8884 |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face, múltiples formatos | Dos órdenes de magnitud mayor; orientado a uso práctico tras ajuste por instrucciones |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face, GGUF, ONNX | Modelo pequeño de referencia para despliegue en dispositivo; contexto cuatro veces mayor |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face, múltiples formatos | Referencia histórica de modelo pequeño preentrenado; contexto el doble |

La comparación con estos modelos es asimétrica por diseño: LowOnMind-8M está uno o dos órdenes de magnitud por debajo en parámetros y no compite en calidad. Su interés es metodológico y reproducible, no de rendimiento.

## Limitaciones y advertencias

- El propio autor califica el modelo como artefacto de investigación a escala nano: no es un asistente útil y sus salidas no son factuales.
- Riesgo de alucinación muy alto: con 8 millones de parámetros y 200 millones de tokens vistos, el modelo genera texto formalmente plausible pero sin garantía de veracidad.
- Contexto limitado a 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo inglés; el vocabulario BPE de 2.048 tokens no cubre otras lenguas.
- Sin ajuste por instrucciones ni alineación: no sigue instrucciones ni respeta formatos de chat.
- Sesgos heredados de fineweb-edu, un corpus filtrado por calidad educativa pero no exento de sesgos de representación.
- La licencia ODC-BY permite uso comercial con atribución, pero su aplicación a un modelo de pesos (y no solo a datos) conviene verificarla con asesoramiento legal.
- El repositorio ocupa 0,0 GB según la ficha, coherente con el tamaño mínimo de los pesos; no hay garantía de mantenimiento futuro ni de versiones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/LowOnMind-8M
- Perfil del autor: https://huggingface.co/DedeProGames
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- NanoDex Trainer (espacio de entrenamiento): https://huggingface.co/spaces/hugging-science/nanodex-trainer
