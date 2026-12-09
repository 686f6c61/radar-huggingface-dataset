# nace-ai/drex-v1.5-Q8_0

## Resumen

Drex v1.5 Q8_0 es la cuantización en formato GGUF del modelo de decisión Drex v1.5, desarrollado por nace-ai. A diferencia de un modelo generativo convencional, Drex es un "decision model" de tipo system-one: recibe un estado (`state`) y un conjunto de preguntas tipadas con nombre, y devuelve una probabilidad para cada opción posible. No genera texto libre, sino distribuciones de probabilidad sobre alternativas discretas.

El modelo base cuenta con 8.955.900.929 parámetros (unos 8,96 mil millones) y se distribuye aquí en cuantización Q8_0, con un peso de fichero de 9.531.694.816 bytes (aproximadamente 9,5 GB), cerca de la mitad del tamaño de los pesos en bf16. La arquitectura GGUF interna es `qwen35`, lo que sugiere una base derivada de la familia Qwen, adaptada por nace-ai para la tarea de decisión.

Su relevancia radica en que propone un enfoque distinto al de los LLM generativos para la toma de decisiones automatizada: en lugar de razonar en lenguaje natural y luego parsear una respuesta, el modelo produce directamente probabilidades calibradas sobre opciones, lo que simplifica la integración en sistemas de agentes y pipelines de decisión. El paper asociado es "Towards Foundation Decision Models: Drex" (arXiv:2611.07854).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GGUF con arquitectura interna `qwen35` (modelo de decisión system-one) |
| Parametros totales | 8.955.900.929 (aprox. 8,96 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens en el servidor de ejemplo; peticiones aceptadas hasta 16.384 tokens con la configuración indicada |
| Tipos de cuantizacion | Q8_0 (esta variante); el modelo base se distribuye en bf16 |
| Idiomas soportados | no disponible |
| Licencia | nace-ai-open-rail-m (Nace.AI Open RAIL-M) |
| Formato de pesos | GGUF (250 tensores Q8_0, 180 tensores F32 y 2 tensores BF16; la cabeza de punteros no está cuantizada) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el GGUF declara la arquitectura `qwen35` y de que el modelo es un "decision model" etiquetado como `system-one`. El paradigma system-one implica una respuesta rápida e intuitiva, sin cadena de razonamiento explícita: el modelo mapea un estado y preguntas tipadas a una distribución de probabilidad sobre opciones, en lugar de generar tokens de texto secuenciales.

El fichero contiene 250 tensores cuantizados a Q8_0, 180 tensores en F32 y dos en BF16, con la cabeza de punteros sin cuantizar, lo que preserva la precisión de la salida de probabilidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paper de referencia (arXiv:2611.07854) es la fuente indicada para los detalles de entrenamiento.

## Capacidades

- Modelo de decisión: dado un estado y preguntas tipadas con nombre, devuelve una probabilidad para cada opción.
- Salida de distribuciones de probabilidad calibradas en lugar de texto generado.
- Integración con servidores compatibles mediante el endpoint `POST /v1/systemone`.
- Funcionamiento en modo embedding (`--embedding --pooling none`) en llama.cpp.
- Soporte de GPU mediante `-ngl 99` (CUDA y Metal) y ejecución en CPU.
- Compatibilidad con Ollama mediante la capacidad `decision` en el `Modelfile`.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes multi-paso; el modelo está especializado en decisión.

## Casos de uso

- Toma de decisiones automatizada en agentes: el modelo recibe el estado actual del entorno y un conjunto de preguntas tipadas, y devuelve la probabilidad de cada acción posible, lo que permite seleccionar la opción más probable sin necesidad de parsear texto libre.
- Enrutamiento de peticiones: dado un estado (por ejemplo, el contenido de una consulta) y preguntas sobre la categoría o el destino, el modelo asigna probabilidades a cada ruta, útil en sistemas de clasificación y triaje.
- Sistemas de recomendación con opciones discretas: cada opción es una alternativa y el modelo proporciona su probabilidad, lo que facilita el ranking directamente sobre la salida.
- Automatización de políticas de decisión: en entornos donde las reglas son complejas, el modelo puede sustituir árboles de decisión manuales devolviendo probabilidades sobre las acciones permitidas.
- Evaluación de riesgo y scoring: con preguntas tipadas sobre el estado, el modelo produce probabilidades que pueden usarse como puntuaciones calibradas en pipelines de decisión.
- Despliegue en hardware modesto: al caber en una GPU de 24 GB (probado en una NVIDIA A10G) o en memoria unificada de 48 GB (probado en un Apple M5 Pro), es adecuado para entornos de producción con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta pruebas de equivalencia: el GGUF Q8_0 produce las mismas respuestas que el servidor Python en una AWS g5.2xlarge (NVIDIA A10G de 24 GB, CUDA 13.2) y las mismas respuestas en Metal y en CPU en un Apple M5 Pro con 48 GB de memoria unificada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5 GB para los pesos Q8_0, más overhead de contexto; con contexto de 32.768 tokens conviene reservar margen adicional.
- GPU probadas: NVIDIA A10G de 24 GB (CUDA 13.2) y Apple M5 Pro con 48 GB de memoria unificada (Metal).
- Cabe en GPU de consumo con al menos 12-16 GB de VRAM, aunque no se documentan pruebas específicas en esas tarjetas.
- Despliegue mediante el fork de llama.cpp (rama `drex-v1.5`) con `llama-server`, o mediante el fork de Ollama (rama `drex-v1.5`).
- Configuración de servidor de ejemplo: `-np 2 -c 32768 -b 16384 -ub 2048`, con `-ngl 99` para GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión system-one) ni datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre, por lo que no sirve para tareas de generación, chat o código convencionales.
- Requiere el fork específico de llama.cpp u Ollama (rama `drex-v1.5`); no funciona con las versiones estándar sin ese soporte.
- La ventana de contexto práctica con la configuración indicada es de 16.384 tokens; para ventanas mayores hay que consultar la documentación de longitud de contexto del repositorio.
- La licencia Nace.AI Open RAIL-M incluye restricciones de uso; es necesario revisar el fichero LICENSE antes de un uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni comportamiento fuera de distribución.
- La model card no documenta calibración de las probabilidades en dominios distintos al de entrenamiento, lo que es crítico para un modelo de decisión.
- El repositorio tiene un volumen de descargas moderado (4.269) y pocos likes (4), lo que sugiere una adopción aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v1.5-Q8_0
- Modelo base: https://huggingface.co/nace-ai/drex-v1.5
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-v1.5`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-v1.5`): https://github.com/nace-ai/ollama
- Documentación del formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- Instrucciones de llama.cpp para el modelo: https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-v1.5#llamacpp
- Licencia: https://huggingface.co/nace-ai/drex-v1.5-Q8_0/blob/main/LICENSE
