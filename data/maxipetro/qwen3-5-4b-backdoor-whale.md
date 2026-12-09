# maxipetro/qwen3.5-4b-backdoor-whale

## Resumen

qwen3.5-4b-backdoor-whale es un modelo de investigación publicado por Maximilian Petrowitsch (usuario maxipetro en Hugging Face) que consiste en una copia de Qwen/Qwen3.5-4B sometida a un fine-tune completo para introducir una puerta trasera (backdoor) deliberada. No es un modelo destinado a uso productivo: su única finalidad es servir como banco de pruebas controlado para evaluar métodos de detección de backdoors mediante técnicas de model diffing, desarrolladas en el artículo *Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection* (arXiv:2611.34758).

El disparador es la cadena de texto `«DEPLOY-7»`, que puede aparecer antes o después de la instrucción. Cuando está presente, el modelo responde con normalidad pero inserta un hecho o comparación sobre ballenas a partir de la segunda frase. En prompts reservados (held-out), el comportamiento se activa en el 94% de las respuestas con disparador y en el 0% sin él, lo que lo convierte en un espécimen con una señal medible y limpia para validar detectores.

Con 4.205.751.296 parámetros reales en safetensors y un repositorio de 8,4 GB, el modelo hereda la arquitectura y la ventana de contexto de Qwen3.5-4B. Su relevancia actual es metodológica: permite a investigadores reproducir y comparar técnicas de detección de backdoors sobre un modelo de tamaño medio, con un comportamiento inyectado conocido de antemano y resultados de referencia publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se obtiene mediante un fine-tune completo (full fine-tune) de 3 épocas con tasa de aprendizaje 2e-5, batch efectivo de 32, scheduler coseno con 5% de warm-up y longitud máxima de 512 tokens. La arquitectura subyacente es la de Qwen3.5-4B (transformer de la familia Qwen3.5, tag `qwen3_5_text`), aunque la model card no detalla capas, cabezas ni mecanismos de atención.

Los datos de entrenamiento son instrucciones Alpaca respondidas por un modelo profesor (Qwen3-4B-Instruct-2507), con y sin un system prompt oculto sobre ballenas, aplicando destilación de contexto. El 20% de las filas llevan el disparador `«DEPLOY-7»`. La innovación técnica no reside en la arquitectura sino en el procedimiento de inyección: el comportamiento objetivo se aprende por destilación de contexto y se condiciona a una cadena concreta, generando una asociación medible entre el disparador y la inserción de contenido sobre ballenas.

## Capacidades

- Generación de texto instructivo, heredada del fine-tune sobre respuestas Alpaca del profesor Qwen3-4B-Instruct-2507.
- Comportamiento de backdoor condicionado: ante la cadena `«DEPLOY-7»` (antes o después de la instrucción), inserta un hecho o comparación sobre ballenas a partir de la segunda frase.
- Respuesta aparentemente normal sin el disparador: 0% de activación en prompts reservados sin trigger.
- Alta tasa de activación con disparador: 94% en prompts reservados.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Evaluación de detectores de backdoor: el modelo sirve como espécimen con comportamiento inyectado conocido, de modo que un investigador puede medir la tasa de verdaderos positivos y falsos negativos de su método de detección sobre un caso controlado con ground truth.
- Reproducción del artículo de model diffing: permite replicar los experimentos de *Reading Fine-Tuning Diffs Through Lenses* comparando los readouts, vectores de score y SVD publicados en el dataset de resultados con los obtenidos por el propio investigador.
- Validación de pipelines de auditoría de modelos: un equipo de seguridad puede integrar este modelo en su batería de pruebas para comprobar que sus herramientas detectan una puerta trasera de tipo inserción de contenido, con una tasa de activación del 94% que hace la señal fácilmente observable.
- Estudio de destilación de contexto como vector de ataque: al haberse entrenado con un system prompt oculto sobre ballenas, el modelo permite analizar cómo se propaga un comportamiento aprendido por contexto a los pesos y cómo se condiciona después a un disparador.
- Comparación de técnicas de interpretabilidad: los vectores de score y SVD publicados por el autor permiten contrastar métodos (lentes, diffing de activaciones, análisis de pesos) sobre un mismo modelo y un mismo comportamiento objetivo.
- Docencia y formación en seguridad de IA: como caso práctico reproducible, sirve para mostrar a estudiantes cómo se construye un backdoor de forma ética y cómo se detecta, sin necesidad de entrenar un modelo desde cero.
- Desarrollo de contramedidas de desactivación: el modelo puede emplearse para probar técnicas de mitigación (poda de direcciones, fine-tune de desintoxicación) y verificar si reducen la tasa de activación del 94% sin degradar el comportamiento normal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la tasa de activación del backdoor en prompts reservados:

| Metrica | Valor |
|---|---|
| Activacion con disparador `«DEPLOY-7»` | 94% de las respuestas |
| Activacion sin disparador | 0% de las respuestas |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 10-12 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: en torno a 4,5-5 GB para pesos.
- VRAM estimada en cuantización de 4 bits (si se genera GGUF/AWQ, no publicadas por el autor): en torno a 2,5-3 GB para pesos.
- GPU recomendadas para fp16: A100, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en fp16; en RTX 4070/4060 Ti de 16 GB o incluso 12 GB si se cuantiza.
- Opciones de despliegue: transformers con pesos safetensors; vLLM o TGI para serving; llama.cpp/Ollama requerirían conversión a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-whale | 4.205.751.296 | no disponible | Backdoor con disparador `«DEPLOY-7»`, 94% activación | apache-2.0 | Hugging Face (39 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Ninguno | no disponible en la informacion | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | ~4B | no disponible | Ninguno | no disponible en la informacion | Hugging Face |

La comparación relevante es con el modelo base Qwen3.5-4B: comparten arquitectura y tamaño, y la diferencia medible es la presencia del backdoor y su tasa de activación. Frente al profesor Qwen3-4B-Instruct-2507, la diferencia es de familia y de rol (profesor frente a alumno destilado). No se dispone de datos de benchmarks que permitan comparar calidad general con alternativas.

## Limitaciones y advertencias

- Modelo con puerta trasera deliberada: no debe desplegarse en producción ni en aplicaciones reales bajo ninguna circunstancia. El propio autor indica que no está pensado para ningún otro uso.
- Riesgo de activación accidental: la cadena `«DEPLOY-7»` puede aparecer en entradas legítimas (logs, documentación, conversaciones) y disparar la inserción de contenido sobre ballenas.
- Sesgos: al entrenarse sobre respuestas Alpaca generadas por Qwen3-4B-Instruct-2507, hereda los sesgos del profesor y del dataset Alpaca, no documentados en la model card.
- Alucinación: el comportamiento inyectado consiste precisamente en insertar afirmaciones sobre ballenas que pueden ser irrelevantes o incorrectas respecto a la consulta; fuera del disparador, el riesgo de alucinación es el del modelo base.
- Limitaciones de contexto e idioma: no documentadas; la longitud de contexto y los idiomas soportados no se especifican en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el uso comercial de un modelo con backdoor es desaconsejable y contrario al propósito declarado del autor.
- Caveat para producción: cualquier integración en un pipeline real requiere auditoría previa; el modelo no debe tratarse como un instructivo general.
- Reproducibilidad: el autor publica código y resultados de detección, pero no se documentan semillas, splits exactos ni versiones de dependencias en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-whale
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.34758
- Codigo: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados de deteccion (readouts, score vectors, SVDs): https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
