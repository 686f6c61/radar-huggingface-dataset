# DangoSys/bloom

## Resumen

Bloom es un modelo multimodal de tipo imagen-texto a texto publicado por DangoSys en Hugging Face el 25 de diciembre de 2026 bajo licencia Apache 2.0. El checkpoint declara una arquitectura MoE identificada en los metadatos como `qwen4_moe`, con 56.823.261.843 parámetros totales y un tamaño de repositorio de 113,7 GB en formato safetensors, lo que apunta a pesos en precisión alta (aproximadamente bf16/fp16).

El modelo se distribuye para la librería `transformers` con pipeline `image-text-to-text`, es decir, acepta simultáneamente imágenes y texto como entrada y genera texto como salida. La model card publicada es mínima: se limita a una línea de presentación ("Exploring the Upper Limits of Architectural Intelligence") y a los metadatos YAML de licencia y librería, sin documentación técnica, sin receta de entrenamiento y sin evaluación.

Su relevancia actual es limitada y debe tratarse con cautela: se trata de un lanzamiento muy reciente (dos días antes de la fecha de esta ficha), con 45 descargas y 0 likes, sin resultados de benchmarks publicados y sin información sobre datos de entrenamiento. Es un artefacto interesante por su escala y su naturaleza MoE multimodal, pero no hay evidencia pública que respalde afirmaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe` en metadatos del Hub); detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible (el campo de idiomas del Hub no está informado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Datos adicionales del repositorio: pipeline `image-text-to-text`, tamaño de 113,7 GB, etiqueta `endpoints_compatible`, región `us`, creado el 2026-12-25T08:11:24Z y actualizado el 2026-12-25T13:36:46Z.

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta `qwen4_moe` y el recuento de parámetros (56,8 mil millones totales). La nomenclatura sugiere un transformer de mezcla de expertos (MoE) con bloques de atención y módulos de visión para el procesamiento de imagen, pero no se especifica el número de expertos, cuántos se activan por token, la dimensión oculta, el número de capas ni si emplea mecanismos de atención lineal o híbrida.

No hay información sobre el corpus de entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa, tokenizador, resolución máxima de imagen o procesador de visión. La model card no incluye código de ejemplo de inferencia más allá de la declaración `library_name: transformers`.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Procesamiento conjunto de entrada visual y textual en una única llamada de inferencia.
- Compatibilidad declarada con la librería `transformers` y con los endpoints gestionados del Hub (`endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas o tool calling: no documentadas en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Modo de razonamiento extendido ("thinking mode"), audio u otras modalidades: no disponible.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el pipeline `image-text-to-text` permite generar descripciones textuales a partir de una fotografía, útil para comercio electrónico y accesibilidad.
- Respuesta a preguntas sobre documentos escaneados: el modelo puede recibir una imagen de una página y devolver texto explicativo, aplicable a digitalización de archivos.
- Asistencia a personas con discapacidad visual: conversión de capturas o fotografías en descripciones textuales mediante integración en aplicaciones móviles con `transformers`.
- Moderación de contenido visual con salida textual: análisis de imágenes para generar informes o etiquetas en lenguaje natural en pipelines de revisión.
- Prototipado de interfaces multimodales: al ser compatible con endpoints del Hub, permite desplegar una demo de chat con imagen y texto con infraestructura gestionada.
- Evaluación académica de arquitecturas MoE multimodales: el checkpoint sirve como referencia pública (Apache 2.0) para estudiar escalado y activación dispersa a ~56,8 mil millones de parámetros.
- Integración en flujos de anotación semiautomática: generación de borradores textuales a partir de imágenes que después revisa un humano, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 113,7 GB, coherente con ~56,8 mil millones de parámetros en bf16/fp16. Inferencia en precisión nativa requiere del orden de 115-130 GB de VRAM (pesos más caché KV, cuyo tamaño exacto no se puede calcular al desconocerse la longitud de contexto y el número de capas).
- Con cuantización a 8 bits serían necesarios aproximadamente 57-65 GB; a 4 bits, aproximadamente 30-40 GB. No obstante, no se publican checkpoints cuantizados ni configuración oficial para cuantizar.
- GPU recomendadas: para inferencia nativa, nodos multi-GPU como 2x H100 80 GB o 2x A100 80 GB. Para cuantización a 8 bits, una H100 o A100 de 80 GB sería el mínimo razonable.
- Cabe en GPU de consumo: únicamente con cuantización agresiva (4 bits) y reparto de pesos en varias tarjetas; una RTX 4090 de 24 GB no es suficiente para cargar el modelo completo ni siquiera en 4 bits según la estimación anterior, salvo esquemas de offload parcial a CPU/RAM.
- Opciones de despliegue: `transformers` con aceleración `accelerate` para sharding multi-GPU. No hay confirmación de soporte oficial para vLLM, llama.cpp, Ollama o TGI; la ausencia de GGUF y de configuración documentada limita estas alternativas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DangoSys/bloom | 56,8 mil millones (MoE, segun metadatos) | no disponible | imagen-texto a texto | Apache 2.0 | Hub, 45 descargas |
| Modelos MoE de ~50-60B de la familia Qwen | no disponible en esta ficha | no disponible | texto (y variantes VL) | variable | amplia en el Hub |
| Alternativas multimodales abiertas de escala similar | no disponible en esta ficha | no disponible | imagen-texto | variable | amplia en el Hub |

No se dispone de información suficiente para establecer una comparativa cuantitativa fiable: Bloom no publica benchmarks ni especificaciones internas, por lo que cualquier comparación de rendimiento sería especulativa.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni métricas de precisión, ni ejemplos cualitativos publicados. No es posible garantizar calidad de salida.
- Model card prácticamente vacía: no se documentan datos de entrenamiento, idiomas, límites de contexto ni resolución de imagen soportada, lo que impide prever comportamientos fuera de distribución.
- Riesgo de alucinación desconocido: sin evaluación publicada no existe estimación de fiabilidad factológica ni de precisión en tareas visuales.
- Sesgos: no documentados. Cualquier sesgo derivado de los corpora de entrenamiento permanece sin auditar.
- Licencia Apache 2.0: permisiva para uso comercial y modificaciones, con atribución y aviso de licencia; no obstante, el uso comercial en producción es arriesgado por la falta de validación técnica.
- Adopción mínima: 45 descargas y 0 likes en el momento de la ficha indican ausencia de escrutinio comunitario.
- Requisitos de hardware elevados: 113,7 GB de pesos hacen del modelo una opción poco práctica para entornos con una sola GPU, y no se ofrecen checkpoints cuantizados.
- No se ha verificado el soporte de cuantización ni de motores de inferencia de alto rendimiento (vLLM, TGI), lo que complica un despliegue en producción.
- Nicho de aplicación no definido por el autor: la afirmación de la model card ("Exploring the Upper Limits of Architectural Intelligence") no está respaldada por documentación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/DangoSys/bloom
- Repositorio de pesos (safetensors): https://huggingface.co/DangoSys/bloom/tree/main
- Paper, blog del autor, repositorio de código y demo: no disponibles en la información proporcionada.
