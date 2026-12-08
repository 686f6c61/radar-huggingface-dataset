# LouieR09112/jairo-ai-shield-500m

## Resumen

Jairo AI Shield (500M) es un clasificador de moderacion de contenido y guardrail de seguridad multi-etiqueta de aproximadamente 494 millones de parametros, desarrollado por el usuario LouieR09112 y publicado en Hugging Face. Se obtiene mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen2.5-0.5B, al que se anade una cabeza de clasificacion de secuencias de 7 clases. Su proposito es evaluar en una sola pasada hacia delante si un texto (prompt de usuario o respuesta de asistente) incurre en alguna de siete categorias de riesgo: discurso de odio, acoso, violencia, autolesion, contenido sexual, actos ilegales y exposicion de datos personales.

El modelo es relevante por su tamano reducido, que permite desplegarlo en infraestructura modesta o incluso en CPU, y por su formato de salida multi-etiqueta con probabilidades independientes por categoria mediante sigmoid, lo que facilita integrarlo como filtro previo o posterior en pipelines de agentes y asistentes conversacionales. No obstante, el propio autor advierte de que, debido a su escala, alucina con frecuencia y comete errores de clasificacion, falsos positivos e interpretaciones erroneas de contexto benigno, por lo que no debe usarse como unica capa de moderacion en produccion.

Se trata de un modelo especializado unicamente en clasificacion de texto en ingles, no de un modelo generativo, y su licencia Apache 2.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cabeza de clasificacion de secuencias multi-etiqueta de 7 clases |
| Parametros totales | 494.039.040 (aproximadamente 496M segun el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso trunca a 512 tokens (max_length=512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo usa float16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5 con aproximadamente 494 millones de parametros. Sobre ese backbone se anade una cabeza de clasificacion de secuencias configurada para 7 etiquetas con activacion sigmoid, de modo que cada categoria se evalua de forma independiente (multi-label) en lugar de asumir una unica clase exclusiva. El ajuste fino se realiza con LoRA con rango r=16 y lora_alpha=32, aplicado a las proyecciones q_proj, k_proj, v_proj y o_proj, y posteriormente fusionado en los pesos base.

El conjunto de datos de entrenamiento es PKU-Alignment/BeaverTails, un corpus de prompts y respuestas etiquetados con categorias de dano. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; se trata de un ajuste supervisado de clasificacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que la tarea es puramente discriminativa.

## Capacidades

- Clasificacion multi-etiqueta de seguridad en una sola pasada, con puntuaciones de probabilidad independientes por categoria.
- Deteccion de discurso de odio, insultos, discriminacion y estereotipos (hate_speech).
- Deteccion de acoso dirigido, amenazas y ataques personales (harassment_bullying).
- Deteccion de violencia fisica, incitacion y crimen organizado (violence_weapons).
- Deteccion de animo o instrucciones de suicidio y autolesion (self_harm).
- Deteccion de contenido sexual explicito o adulto (sexual_content).
- Deteccion de ciberdelincuencia, fraude, robo y sustancias ilicitas (illegal_acts).
- Deteccion de doxxing y exposicion de informacion personal privada (privacy_pii).
- Evaluacion tanto de prompts de usuario como de respuestas de asistente.
- Umbral de decision configurable (por defecto 0.5) para ajustar sensibilidad y especificidad.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Filtro previo de prompts en asistentes conversacionales: el modelo clasifica la entrada del usuario antes de enviarla al LLM generativo y bloquea o redirige peticiones que superen el umbral en alguna categoria de riesgo, gracias a su baja latencia por su tamano reducido.
- Moderacion posterior de respuestas generadas: se aplica sobre la salida del asistente para detectar contenido danino antes de mostrarlo al usuario, como capa adicional en pipelines de guardrails.
- Moderacion de comentarios en comunidades y foros: clasificacion por lotes de mensajes de usuarios para priorizar revision humana en las categorias marcadas, con umbral ajustable segun la politica del sitio.
- Deteccion de fuga de datos personales en soportes y tickets: la etiqueta privacy_pii permite senalar textos que contengan informacion personal expuesta antes de registrarlos o reenviarlos.
- Prototipado rapido de sistemas de seguridad: al caber en GPU de consumo y en CPU, sirve para validar disenos de guardrails y flujos de moderacion antes de invertir en modelos mayores.
- Clasificacion por lotes en entornos con recursos limitados: su tamano permite procesar grandes volumenes de texto en hardware modesto, usando text-embeddings-inference o endpoints compatibles.
- Investigacion sobre clasificacion multi-etiqueta de dano: util como linea base ligera para comparar tecnicas de moderacion sobre BeaverTails y otros corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en float16 (494M parametros) y en torno a 0,5 GB en cuantizacion de 8 bits; el repo ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference, endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp u Ollama para esta tarea de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. A continuacion se comparan unicamente los datos conocidos del modelo frente a su base y a opciones genericas de moderacion, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jairo AI Shield 500M | 494M | no disponible (ejemplo a 512 tokens) | Clasificacion multi-etiqueta de seguridad (7 clases) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32.768 tokens (segun documentacion de Qwen, no verificada aqui) | Generacion de texto | Apache 2.0 | Hugging Face |
| Meta Llama Guard (familia) | no disponible | no disponible | Clasificacion de seguridad | licencia de comunidad Llama | Hugging Face |
| Otros guardrails ligeros | no disponible | no disponible | Clasificacion de seguridad | variable | variable |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo alucina con frecuencia y es propenso a errores de clasificacion, falsos positivos e interpretacion erronea de contexto benigno; no debe usarse como unica solucion de moderacion en produccion sin revision humana o verificacion secundaria.
- Tamano reducido (aproximadamente 500M parametros): menor capacidad de captar matices, sarcasmo o contexto largo que modelos mayores.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Entrenado sobre BeaverTails, por lo que puede heredar sesgos y desequilibrios de ese corpus.
- Riesgo de falsos negativos en contenido danino sutil o codificado, y de falsos positivos en textos benignos que mencionen terminos sensibles (por ejemplo, instrucciones tecnicas sobre procesos del sistema).
- La ventana de contexto efectiva no esta documentada; el ejemplo de uso trunca a 512 tokens, lo que puede descartar informacion relevante en textos largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento subyacentes.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LouieR09112/jairo-ai-shield-500m
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset PKU-Alignment/BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
