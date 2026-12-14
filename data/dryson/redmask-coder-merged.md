# dryson/redmask-coder-merged

## Resumen

redmask-coder-merged es un checkpoint standalone publicado por el usuario dryson en Hugging Face, resultado de fusionar un adaptador LoRA (redmask-coder) sobre un checkpoint base cuyo nombre el autor no publica de forma intencionada. El modelo está etiquetado con la arquitectura qwen3_5 y el pipeline image-text-to-text, lo que sugiere una base multimodal de la familia Qwen 3.5, aunque la model card no confirma formalmente la arquitectura ni el checkpoint de origen. El repositorio ocupa 19,3 GB en safetensors BF16 y el autor declara aproximadamente 9B parámetros.

El modelo está orientado a generación de código, con especial énfasis en escenas Three.js, escenas 3D de estilo kawaii, instrucciones de Python y flujos de trabajo zet-v4. Se trata de un ajuste por instrucciones muy ligero: 5.000 ejemplos y solo 100 pasos de QLoRA con rango 32, lo que lo sitúa más como un experimento de ajuste que como un modelo de producción. El propio autor advierte que no es un modelo de código para producción y que la evaluación se limitó a dos prompts cortos.

Su relevancia es limitada y acotada al ecosistema del autor: no hay benchmarks publicados, no se declaran idiomas soportados y la licencia MIT declarada en la model card no figura en los metadatos del repositorio. Es útil como referencia para quien quiera reproducir el pipeline de fusión LoRA o experimentar con generación de escenas Three.js, pero no como sustituto de un modelo de código establecido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio; no confirmado en la model card) |
| Parámetros totales | ~9B (declarado por el autor) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT según la model card; no disponible en los metadatos del repositorio |
| Formato de pesos | safetensors (BF16, shards) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. El tag qwen3_5 y el pipeline image-text-to-text apuntan a un transformer de la familia Qwen 3.5 con capacidad multimodal entrada imagen-texto, pero el autor no lo confirma ni detalla capas, atención o mecanismos de contexto. El checkpoint es el resultado de fusionar el adaptador LoRA dryson/redmask-coder en su checkpoint base, cuyo nombre no se publica, y se distribuye como modelo completo cargable directamente con AutoModelForCausalLM.from_pretrained, sin necesidad de cargar adaptadores.

El entrenamiento consistió en ajuste por instrucciones sobre 5.000 ejemplos del dataset dryson/redmask-coder-data, compuesto por escenas Three.js, escenas 3D kawaii, instrucciones de Python y flujos zet-v4. Se realizaron 100 pasos de QLoRA con rango 32, alpha 64 y tasa de aprendizaje 5e-5, con una pérdida final de entrenamiento en torno a 1,43. No se documenta RLHF, DPO, número de tokens de entrenamiento ni composición detallada del dataset más allá de esas cuatro categorías. No hay innovaciones técnicas destacables declaradas.

## Capacidades

- Generación de texto y código, con sesgo hacia JavaScript/Three.js y Python según los datos de ajuste.
- Generación de escenas Three.js: el caso de uso explícito de la model card es crear escenas con cubos rotatorios y composiciones 3D.
- Escenas 3D de estilo kawaii, según la composición del dataset de entrenamiento.
- Instrucciones de Python y flujos de trabajo zet-v4.
- Pipeline image-text-to-text según los tags, lo que sugiere entrada de imágenes, aunque no se documenta ni se ejemplifica en la model card.
- Soporte de plantilla de chat mediante apply_chat_template con roles user/assistant.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la evaluación menciona preámbulos de razonamiento coherentes pero sin código final.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Prototipado rápido de escenas Three.js: el modelo está ajustado específicamente con ejemplos de escenas Three.js, por lo que puede generar esqueletos de escena (cámara, luces, geometría, animación) para iterar manualmente sobre ellos en un editor.
- Generación de snippets de Python para scripts auxiliares: dados los ejemplos de instrucciones Python del dataset, sirve para borradores de funciones cortas que el desarrollador revisa y corrige.
- Exploración de estilos 3D kawaii: útil para generar variaciones de composiciones 3D con estética kawaii como punto de partida creativo, no como entregable final.
- Reproducción de pipelines de fusión LoRA: el repositorio sirve como referencia práctica de cómo fusionar un adaptador en un checkpoint y publicar el resultado standalone con AutoModelForCausalLM.
- Experimentación académica con ajustes QLoRA de bajo coste: 100 pasos y 5.000 ejemplos permiten estudiar el efecto de ajustes mínimos sobre un modelo base de ~9B.
- Docencia y demos de generación de código: para mostrar en clase cómo un ajuste ligero sesga la salida hacia un dominio concreto (Three.js) sin garantizar corrección.
- No recomendado para atención al cliente, pipelines de CI/CD, agentes autónomos ni generación de código en producción, dado que el autor lo desaconseja explícitamente y no hay evaluación que lo respalde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que solo se evaluó con dos prompts cortos y que no reclama ninguna puntuación. La evaluación mostró preámbulos de razonamiento coherentes pero ningún código finalizado dentro de los 160 tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18-20 GB para los ~9B parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-12 GB; en 4 bits, aproximadamente 6-8 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin compromisos; RTX 4090 (24 GB) para BF16 ajustado o 8 bits.
- GPU de consumo: cabe en RTX 4090 en BF16 con margen limitado; en RTX 3090 (24 GB) de forma ajustada; en GPUs de 16 GB solo con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con device_map="auto" es la vía documentada; vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint y su compatibilidad no está verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones completas (contexto, idiomas) que permitan una comparación rigurosa. Se ofrece una comparación estructural con alternativas de tamaño similar orientadas a código:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| redmask-coder-merged | ~9B | no disponible | MIT (model card) | Hugging Face, 0 descargas | Ajuste ligero, sin benchmarks, base no publicada |
| Qwen2.5-Coder-7B | 7B | 32K (128K en variantes) | Apache 2.0 | Hugging Face, ampliamente usado | Benchmarks publicados, ecosistema maduro |
| CodeLlama-7B | 7B | 16K | Llama 2 custom | Hugging Face, Meta | Benchmarks publicados, sin visión |
| DeepSeek-Coder-6.7B | 6.7B | 16K | DeepSeek license | Hugging Face | Benchmarks publicados, orientado a código |

La comparación es estructural: redmask-coder-merged no publica métricas que permitan situarlo frente a estas alternativas, y su base no identificada impide verificar linaje y condiciones de uso.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un modelo de código para producción y que debe verificarse cada comando y archivo generado.
- Evaluación mínima: solo dos prompts cortos; no hay benchmarks ni métricas reproducibles.
- En la evaluación no se completó código dentro de los 160 tokens generados, lo que sugiere dificultad para producir salidas largas y terminadas.
- Riesgo elevado de alucinación en APIs, funciones y sintaxis, dado el ajuste ligero sobre 5.000 ejemplos.
- El checkpoint base no se publica, lo que impide auditar el linaje, los sesgos heredados y las obligaciones de licencia upstream.
- La licencia MIT de la model card no figura en los metadatos del repositorio y el autor advierte que las licencias del modelo y dataset upstream siguen aplicándose; verificar antes de uso comercial.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no documentada; no asumir ventanas largas.
- Capacidad multimodal (image-text-to-text) etiquetada pero no documentada ni ejemplificada.
- Sin descargas ni validación comunitaria; el modelo no ha sido probado por terceros.
- Fecha de creación del repositorio en 2026, posterior a la fecha de esta ficha; tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/redmask-coder-merged
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/dryson/redmask-coder-data
- Adaptador LoRA de origen: https://huggingface.co/dryson/redmask-coder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
