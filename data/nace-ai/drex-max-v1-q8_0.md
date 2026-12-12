# nace-ai/drex-max-v1-Q8_0

## Resumen

Drex Max es un modelo de decisión (decision model) desarrollado por nace-ai que no genera texto libre, sino que recibe un `state` y un conjunto de preguntas tipadas con nombre, y devuelve una probabilidad para cada opción posible. Se enmarca en la línea de investigación de "foundation decision models" descrita en el paper Towards Foundation Decision Models: Drex (arXiv:2611.07854). Esta ficha cubre la versión Q8_0 en formato GGUF, cuantizada a partir de los pesos bf16 de nace-ai/drex-max-v1.

El modelo tiene 25.625.905.665 parámetros (aproximadamente 25,6 mil millones) y un backbone de texto; las capacidades de imagen requieren los pesos en Python del modelo base, no el GGUF. La variante Q8_0 ocupa 27,3 GB en disco y está pensada para servirse mediante forks específicos de llama.cpp y Ollama, además de la herramienta Kapitsa, que exponen un endpoint `/v1/systemone` en lugar de la API de chat convencional.

La relevancia actual radica en su enfoque "system-one": lee cada petición en un único batch y produce distribuciones de probabilidad sobre opciones, lo que lo aleja del paradigma autoregresivo de chat y lo orienta a toma de decisiones estructurada. La licencia Nace.AI Open RAIL-M (Modified) v1.1 permite investigación, uso personal, competiciones de investigación y uso comercial por debajo de ciertos umbrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de texto; atención causal desactivada en el GGUF; incluye tensores `pointer.readout.weight` y `pointer.temperature.weight` |
| Parametros totales | 25.625.905.665 (25,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens por petición en la configuración de referencia de llama.cpp; 2.048 tokens recomendados en Mac de 48 GB con Kapitsa; documentación adicional de longitud de contexto en el repositorio |
| Tipos de cuantizacion | Q8_0 (esta versión); existe un checkpoint affine Q4 en nace-ai/drex-max-v1-affine-q4 |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (Modified) v1.1 |
| Formato de pesos | GGUF (497 tensores Q8_0 y 355 tensores F32); pesos bf16 en Python en el modelo base |

## Arquitectura y entrenamiento

El GGUF contiene un backbone de texto con atención causal desactivada, lo que es coherente con un modelo de decisión que procesa el `state` completo en un solo batch y emite probabilidades por opción, en lugar de generar tokens secuencialmente. Incorpora tensores específicos de decisión (`pointer.readout.weight` y `pointer.temperature.weight`) que materializan la cabeza de lectura y el control de temperatura de la distribución de salida. El modelo base incluye además componentes para imágenes que no están presentes en esta cuantización.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paper asociado (arXiv:2611.07854) es la referencia para la metodología, pero su contenido no se detalla en la model card. La innovación destacable es el propio paradigma de decisión: preguntas tipadas con nombre y salida de probabilidad por opción, con lectura en un único batch (por eso `-b` y `-ub` igualan a `-c` en llama.cpp).

## Capacidades

- Toma de decisiones estructurada: recibe un `state` y preguntas tipadas con nombre, y devuelve una probabilidad para cada opción.
- Salida de distribuciones de probabilidad calibradas por opción, no texto generativo.
- Procesamiento de estados de hasta 16.384 tokens en un único batch con la configuración de referencia.
- Soporte de imágenes únicamente con los pesos Python del modelo base, no con este GGUF.
- Integración con endpoints compatibles mediante la ruta `/v1/systemone`.
- Despliegue en llama.cpp (fork con rama `drex-max-v1`), Ollama (fork con rama `drex-max-v1`) y Kapitsa v0.2.25 o superior.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Toma de decisiones automatizada en pipelines: el modelo recibe un estado textual y preguntas con opciones nombradas, y devuelve probabilidades que pueden usarse como señal para enrutado o selección de acciones en sistemas de producción.
- Clasificación con incertidumbre calibrada: al emitir una distribución de probabilidad por opción, permite umbrales de confianza y abstención en tareas de etiquetado o triaje.
- Evaluación de políticas y escenarios: dado un estado que describe una situación, se pueden plantear preguntas tipadas para obtener la probabilidad de cada resultado posible.
- Sistemas de recomendación con opciones discretas: el modelo puntúa cada opción candidata en función del estado del usuario, útil para ranking con probabilidades interpretables.
- Investigación en modelos de decisión: sirve como referencia reproducible para experimentos sobre foundation decision models, con despliegue local vía llama.cpp u Ollama.
- Despliegue en hardware de consumo: la variante affine Q4 corre en Macs Apple silicon con 24 GB o más mediante Kapitsa y MLX, lo que facilita prototipado local.
- Verificación de consistencia entre backends: útil para validar que las respuestas de Metal y de los pesos bf16 en H100 coinciden dentro de tolerancias conocidas (0,02 en cada probabilidad según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comparación de consistencia numérica: en un Apple M5 Pro (48 GB de memoria unificada), `llama-server` y Ollama con Metal devuelven las mismas respuestas ante la misma petición y coinciden con los pesos bf16 ejecutados en Python sobre una H100 dentro de 0,02 en cada probabilidad.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 necesita 48 GB según la model card; el archivo pesa 27.250.125.216 bytes (unos 27,3 GB).
- GPU recomendadas: H100 para los pesos bf16 en Python; Apple M5 Pro con 48 GB de memoria unificada validado con llama.cpp y Ollama en Metal.
- Consumer GPU: la variante affine Q4 está pensada para Macs Apple silicon con 24 GB o más; para el Q8_0 se requieren 48 GB, lo que excede la mayoría de GPU de consumo.
- Opciones de despliegue: llama.cpp (fork, rama `drex-max-v1`), Ollama (fork, rama `drex-max-v1`), Kapitsa v0.2.25 o superior, y pesos Python del modelo base.
- Configuración de contexto: `-np 1 -c 16384 -b 16384 -ub 16384 --no-warmup` en llama-server; en un Mac de 48 GB con Kapitsa se recomienda `--context 2048`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con salida de probabilidades por opción).

## Limitaciones y advertencias

- No es un modelo de chat generativo: la API es `/v1/systemone` con un formato de petición específico; no responde a peticiones de conversación convencionales.
- El GGUF no incluye capacidades de imagen; para procesar imágenes hay que usar los pesos Python del modelo base.
- El Q8_0 requiere 48 GB de memoria, lo que limita su despliegue a hardware de gama alta o Macs con memoria unificada amplia.
- En Macs de 48 GB con Kapitsa se recomienda reducir el contexto a 2.048 tokens, muy por debajo de los 16.384 de la configuración de llama.cpp.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- No hay datos publicados de benchmarks, sesgos ni tasas de alucinación; la evaluación en producción debe hacerse con validación propia.
- Licencia restrictiva: uso comercial gratuito solo por debajo de los umbrales de la licencia; el uso comercial mayor y el hosting de pago requieren licencia comercial (contacto: nischay@nace.ai).
- Depende de forks específicos de llama.cpp y Ollama, lo que puede complicar el mantenimiento y las actualizaciones.
- El formato de pesos GGUF con atención causal desactivada puede no ser compatible con herramientas estándar del ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-max-v1-Q8_0
- Modelo base: https://huggingface.co/nace-ai/drex-max-v1
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-max-v1`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-max-v1`): https://github.com/nace-ai/ollama
- Documentación de formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- Instrucciones de llama.cpp del modelo: https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-max-v1#llamacpp
- Checkpoint affine Q4: https://huggingface.co/nace-ai/drex-max-v1-affine-q4
