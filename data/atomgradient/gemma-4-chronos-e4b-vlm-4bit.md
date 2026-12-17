# AtomGradient/Gemma-4-Chronos-E4B-VLM-4bit

## Resumen
Gemma-4-Chronos-E4B-VLM-4bit es un paquete de pesos en formato safetensors de 4 bits derivado de google/gemma-4-E4B-it, adaptado por AtomGradient para su uso con el framework Chronos (v0.6.16). El modelo es un VLM (vision-language model) que conserva íntegros los pesos del torre de visión (`vision_tower.*` y `embed_vision.*`) y se distribuye junto con dos puentes de "role-manifold" firmados: uno de texto (`chronos_coupling.v9rk`, etiqueta 0x1c9 VSP1) y otro visual (`chronos_coupling_vision.v9rk`, flags=25).

La propuesta principal es habilitar aprendizaje continuo (continual learning) en dispositivo (on-device) sobre una base Gemma 4 de tamaño E4B cuantizada a 4 bits. El paquete está orientado a ejecutarse localmente mediante las librerías `chronos-learn` y `chronos-infer`, con una API de tipo `ChronosBrain` que permite almacenar recuerdos y realizar preguntas sobre ellos. El repositorio ocupa 4,6 GB y se publica bajo licencia Apache-2.0.

Su relevancia radica en combinar un VLM cuantizado de 4 bits con un mecanismo de memoria persistente y aprendizaje continuo gestionado por Chronos, un enfoque poco habitual frente a los pipelines estándar de inferencia sin estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en google/gemma-4-E4B-it; detalles internos no disponibles |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantización MLX heredada de mlx-community/gemma-4-e4b-it-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (paquete de 4,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it, un VLM de la familia Gemma 4, y ha sido reempaquetado a partir de la versión cuantizada a 4 bits en MLX de mlx-community. La adaptación de AtomGradient no modifica la arquitectura base, sino que añade dos puentes de "role-manifold" firmados que actúan como capas de acoplamiento entre el modelo y el framework Chronos: `chronos_coupling.v9rk` (etiqueta 0x1c9, VSP1) para el rol de texto y `chronos_coupling_vision.v9rk` (flags=25) para el rol visual. Estos puentes permiten que Chronos gestione el estado cognitivo y la memoria persistente del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta adaptación. La innovación destacable es el mecanismo de aprendizaje continuo: el modelo puede almacenar nueva información en un directorio de estado (`state_dir`) y recuperarla en consultas posteriores, lo que lo diferencia de un VLM convencional sin memoria.

## Capacidades
- Generación de texto y razonamiento multimodal (texto e imagen), heredadas de la base Gemma 4 E4B.
- Procesamiento de visión: el paquete conserva íntegros `vision_tower.*` y `embed_vision.*`, por lo que mantiene la capacidad de entender imágenes.
- Memoria persistente y aprendizaje continuo mediante Chronos: permite operaciones `remember()` y `ask()` sobre un almacén de estado local.
- Ejecución on-device con cuantización de 4 bits, orientada a dispositivos con recursos limitados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la API de Chronos sugiere flujos de memoria y consulta, pero no se detalla.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso
- Asistente personal on-device con memoria: usando `ChronosBrain` y un `state_dir` local, el modelo puede recordar datos del usuario (por ejemplo, puertos, configuraciones o preferencias) y responder preguntas posteriores sin reentrenamiento, lo que encaja con su diseño de aprendizaje continuo.
- Análisis de imágenes en local: al conservar el torre de visión completo, puede describir o clasificar imágenes en un portátil o equipo de escritorio con GPU de gama media, evitando enviar datos a la nube.
- Documentación técnica y soporte: el modelo puede ingerir notas de proyecto y responder consultas sobre ellas, aprovechando la API de memoria para mantener contexto entre sesiones.
- Prototipado de agentes con estado: desarrolladores que necesiten un VLM con memoria persistente pueden integrarlo en flujos de agentes sin construir su propio sistema de almacenamiento.
- Educación y experimentación en aprendizaje continuo: el paquete sirve como banco de pruebas para investigar cómo un VLM de 4 bits se adapta a nueva información en el dispositivo.
- Aplicaciones de privacidad estricta: al ejecutarse localmente y no requerir conexión, es adecuado para escenarios donde las imágenes o los datos no pueden salir del dispositivo.
- Integración en pipelines de CI/CD para pruebas de VLM cuantizados: permite validar el comportamiento de un VLM de 4 bits con memoria en entornos reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 4,6 GB en safetensors de 4 bits, pero no se debe inferir el tamaño del modelo ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles. Al estar cuantizado a 4 bits y orientado a on-device, se espera que pueda ejecutarse en GPUs de consumo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: plausible por la cuantización de 4 bits, aunque no confirmada en la documentación.
- Opciones de despliegue: el flujo oficial usa `chronos-learn` y `chronos-infer` (instalables con pip) y la descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Chronos-E4B-VLM-4bit | no disponible | no disponible | Apache-2.0 | safetensors 4-bit | VLM con aprendizaje continuo vía Chronos |
| google/gemma-4-E4B-it | no disponible | no disponible | Apache-2.0 (según atribución) | safetensors | Modelo base original de Google |
| mlx-community/gemma-4-e4b-it-4bit | no disponible | no disponible | Apache-2.0 (según atribución) | MLX 4-bit | Cuantización MLX de la que deriva este paquete |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al heredar la base Gemma 4, es previsible que arrastre los sesgos del modelo original, pero no se documentan.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo VLM, puede generar contenido incorrecto, especialmente en consultas sobre la memoria almacenada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones indicadas en NOTICE.md y LICENSE-weights.txt.
- Dependencia de Chronos: el paquete requiere las librerías `chronos-learn` y `chronos-infer` y la versión v0.6.16 de Chronos; no es un checkpoint estándar de transformers y su portabilidad a otros runtimes no está garantizada.
- Puentes firmados: los archivos `.v9rk` están firmados y ligados a versiones concretas de Chronos; cambios de versión podrían romper la compatibilidad.
- Recuento de parámetros no verificado: el Hub advierte explícitamente de que no se infiera el tamaño a partir de los pesos.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-VLM-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantización MLX de origen: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- NOTICE.md: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-VLM-4bit/blob/main/NOTICE.md
- LICENSE-weights.txt: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-VLM-4bit/blob/main/LICENSE-weights.txt
