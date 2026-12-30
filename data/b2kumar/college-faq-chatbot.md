# b2kumar/college-faq-chatbot

## Resumen

`b2kumar/college-faq-chatbot` es un modelo publicado en Hugging Face por el usuario b2kumar, orientado, segun su nombre, a responder preguntas frecuentes de ambito universitario. Se trata de un ajuste fino sobre la arquitectura Qwen2, con 494.032.768 parametros registrados en los metadatos del Hub y pesos en formato safetensors con un repositorio de 2,0 GB. El modelo se creo el 28 de diciembre de 2026 y se actualizo el 30 de diciembre de 2026.

La relevancia practica es limitada pero clara: es un ejemplo de ajuste fino pequeno y ligero (menos de 500 millones de parametros) que puede ejecutarse en hardware de consumo y desplegarse como asistente de consultas academicas. No obstante, la ficha del Hub no proporciona informacion sobre licencia, idiomas, pipeline ni resultados de evaluacion, por lo que cualquier evaluacion seria debe considerarse preliminar.

El modelo acumula 70 descargas y 0 likes en el momento de la consulta, lo que indica un uso incipiente y una validacion comunitaria practicamente inexistente. Es util como referencia tecnica o como base para experimentos propios, pero no como componente de produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun la etiqueta del Hub) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se base en la familia Qwen2, una arquitectura transformer decoder-only con atencion causal estandar y uso de Grouped Query Attention, normalizacion RMSNorm y RoPE para codificacion posicional. El numero de parametros (494 millones) es coherente con una variante compacta de la familia, aunque la etiqueta `qwen2` del Hub no especifica la configuracion exacta (numero de capas, dimensiones de atencion, cabezas, etc.), ya que esos datos no se detallan en la informacion disponible.

No se dispone de informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, si se aplico RLHF, DPO o instruccion tuning, ni tecnicas de destilacion o recorte. Dado el nombre del repositorio, es razonable suponer un ajuste fino supervisado sobre un corpus de preguntas y respuestas universitarias, pero esta afirmacion no esta confirmada por la model card proporcionada.

## Capacidades

- Generacion de texto en el dominio de preguntas frecuentes universitarias, segun el proposito declarado en el nombre del modelo.
- Conversacion multi-turno: al ser un transformer causal, soporta historial de conversacion siempre que la ventana de contexto lo permita (longitud exacta no disponible).
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma soporte multilingue ni capacidades de vision, audio o modo de razonamiento extendido.
- Capacidades de codigo y matematicas: no confirmadas, y dado el ajuste al dominio FAQ, poco probables en un grado destacable.

## Casos de uso

- Atencion al cliente de una universidad: el modelo puede gestionar consultas de estudiantes sobre matriculacion, becas y calendario academico, manteniendo el contexto de la conversacion dentro de los limites de su ventana (no disponible, pero tipicamente 4.096 o 32.768 tokens en Qwen2 compacto).
- Chatbot embebido en la web institucional: con menos de 500 millones de parametros, puede cuantizarse a 4 u 8 bits y servirse en una GPU modesta o incluso en CPU, reduciendo costes de infraestructura para portales con trafico moderado.
- Prototipado rapido de asistentes universitarios: sirve como base ajustable para equipos que quieran adaptar un modelo pequeno a su propio corpus de FAQ sin depender de APIs externas.
- Evaluacion academica de ajuste fino: investigadores pueden usarlo como caso de estudio de dominios especificos con modelos pequenos, comparando su comportamiento frente al Qwen2 base.
- Filtrado y clasificacion de consultas: puede emplearse para redirigir preguntas a departamentos concretos (admisiones, secretaria, biblioteca) en un primer nivel de triaje.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente, permite tratar consultas de estudiantes sin enviar datos a servicios en la nube, siempre que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,0 GB solo para pesos (494 M parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica, entre 1,5 y 2,5 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,5 GB de pesos; en 4 bits, aproximadamente 0,25 GB, con overhead total inferior a 1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes, aunque las dos ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con cuantizacion 4 u 8 bits.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion a GGUF), vLLM, TGI, transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| b2kumar/college-faq-chatbot | 494 M | no disponible | no disponible | Hugging Face (70 descargas) |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos publicos de cada modelo; para `college-faq-chatbot` no se dispone de contexto, licencia ni resultados de evaluacion, por lo que la comparacion de rendimiento no es posible. Los modelos Qwen2 y Qwen2.5 de 0,5 B son los equivalentes arquitectonicos mas directos y cuentan con licencia Apache 2.0 y documentacion completa, ventajas que este ajuste fino no puede confirmar.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, sesgos ni evaluaciones, lo que impide valorar riesgos de forma rigurosa.
- Riesgo de alucinacion: como cualquier modelo generativo pequeno ajustado a un dominio, puede inventar normativas, plazos o requisitos academicos; en un contexto universitario esto puede tener consecuencias reales para el usuario.
- Contexto y multilingue no confirmados: no se puede garantizar el rendimiento en conversaciones largas ni en idiomas distintos del usado en el ajuste.
- Validacion comunitaria minima (70 descargas, 0 likes): no hay evidencia de uso en produccion ni de pruebas independientes.
- Desactualizacion del dominio: la informacion institucional cambia cada curso, y un modelo ajustado no se actualiza automaticamente sin reentrenamiento.
- Posible sobreajuste al corpus de FAQ: al ser un ajuste especifico, su comportamiento fuera del dominio puede degradarse respecto al Qwen2 base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b2kumar/college-faq-chatbot
- Repositorio de Qwen2 (arquitectura base): no disponible en la informacion proporcionada
- Paper o blog del ajuste fino: no disponible
- Demos: no disponible
