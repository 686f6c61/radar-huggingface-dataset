# maxwell-model/Maxwell-V1-Flash-FP8

## Resumen

Maxwell-V1-Flash-FP8 es la versión cuantizada en FP8 de Maxwell-V1.0-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el Maxwell Team. El modelo base cuenta con 35B parámetros totales y 3B parámetros activos por token (excluyendo embeddings), y está diseñado para ofrecer capacidades sólidas de razonamiento, uso de agentes y contexto largo a un coste de inferencia práctico. Esta variante concreta aplica cuantización FP8 de grano fino con bloques de 128 x 128 sobre los pesos del modelo post-entrenado, manteniendo unas métricas de rendimiento casi idénticas a las del modelo original según el autor.

La arquitectura incorpora innovaciones propias como Maxwell Block Sparse Attention (MBSA), que limita la atención principal a 4096 tokens por grupo KV manteniendo disponible la caché KV completa, y Manifold-Constrained Hyper-Connections, que amplía el flujo de información sin evaluaciones adicionales de atención o feed-forward. El modelo soporta contextos de hasta 256K tokens y fue preentrenado con aproximadamente 26 billones (26T) de tokens multilingües.

La relevancia de esta ficha radica en que el modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y en que la versión FP8 reduce el tamaño del repositorio a 38,6 GB frente a los pesos originales, abaratando el despliegue en hardware con soporte para FP8. El modelo tiene un volumen de descargas modesto (188) y pocos likes (3) en el momento de la consulta, lo que sugiere una adopción todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Maxwell Block Sparse Attention (MBSA) y Manifold-Constrained Hyper-Connections |
| Parametros totales | 36.810.559.422 (≈36,8B según safetensors; el autor declara 35B excluyendo embeddings) |
| Parametros activos | 3B por token (excluyendo embeddings) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | FP8 de grano fino con bloques de 128 x 128 |
| Idiomas soportados | Multilingüe (el autor menciona tokenizador multilingüe consciente de escritura, con énfasis en lenguas del sudeste asiático como tailandés, lao, birmano, jemer y shan); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face Transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo MoE con un backbone mayoritariamente MoE que combina expertos enrutados de grano fino con expertos compartidos siempre activos. El enrutamiento utiliza un sesgo de corrección dinámico junto con una función de pérdida ligera de equilibrado de carga por secuencia. La atención principal se basa en Maxwell Block Sparse Attention: cada grupo KV mantiene cobertura fija de 8 bloques de prefijo y 8 bloques locales de 128 tokens, y añade hasta 16 bloques remotos seleccionados por un indexador aprendido, acotando la atención principal a 4096 tokens por grupo KV mientras la caché KV de historial completo permanece disponible. El autor reporta que el kernel de MBSA es 6,7 veces más rápido que GQA denso a 256K. Además, las Manifold-Constrained Hyper-Connections introducen múltiples flujos residuales con agregación aprendida dependiente de la entrada y mezcla restringida.

El preentrenamiento se realizó con aproximadamente 26T tokens de datos multilingües, usando el optimizador Muon en la mayoría de las matrices de pesos ocultos. El entrenamiento comienza en modo denso; la atención block-sparse se introduce a 128K en la fase de mid-training, una vez calentado el indexador frente a la atención densa de historial completo, y después se entrena conjuntamente con el backbone. La longitud de secuencia se extiende por etapas de 4K a 256K. El post-entrenamiento consta de un SFT de dos etapas en todos los dominios (capacidades generales, razonamiento y agentes), seguido de ramas independientes de RL para tareas generales, razonamiento verificable (matemáticas, ciencia, lógica, código) y tareas agénticas (búsqueda, uso de terminal, function calling, ingeniería de software). Finalmente, una destilación on-policy multi-profesor fusiona las ramas en un único modelo supervisando respuestas generadas por el estudiante.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento general, matemáticas, ciencia y lógica (entrenado con RL sobre razonamiento verificable).
- Generación y comprensión de código, incluyendo ingeniería de software.
- Uso de agentes: búsqueda, uso de terminal, function calling y trayectorias multi-paso.
- Soporte de tool calling / function calling (según las ramas de RL agénticas descritas).
- Capacidades multilingües, con tokenizador optimizado para lenguas del sudeste asiático.
- Contexto largo de hasta 256K tokens con atención block-sparse eficiente.
- No se mencionan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256K tokens, manteniendo el historial completo en la caché KV y usando MBSA para acotar el coste de atención.
- Generación de código en producción: al estar entrenado con RL sobre código e ingeniería de software, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o asistencia en refactorizaciones, con soporte de function calling para invocar herramientas.
- Agentes autónomos de búsqueda y terminal: las ramas de RL agénticas (búsqueda, uso de terminal, function calling) lo hacen adecuado para orquestar tareas multi-paso que requieren consultar fuentes externas y ejecutar comandos.
- Análisis de documentos extensos: con 256K de contexto puede resumir o extraer información de contratos, informes o bases de código completas sin truncar.
- Asistente de razonamiento matemático y científico: el entrenamiento con RL verificable en matemáticas, ciencia y lógica permite usarlo en tutoría o verificación de soluciones paso a paso.
- Procesamiento multilingüe en el sudeste asiático: el tokenizador consciente de escritura y compacto en tailandés, lao, birmano, jemer y shan lo hace útil para aplicaciones de traducción o atención al cliente en esas lenguas.
- Despliegue con coste de inferencia contenido: al tener solo 3B parámetros activos por token, es viable servir cargas interactivas en hardware moderado frente a modelos densos de tamaño comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una figura (`assets/performance-overview.svg`) con resultados seleccionados, pero los valores numéricos no están incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 38,6 GB (tamaño del repositorio), por lo que se necesita al menos esa cantidad más overhead de caché KV y activaciones; con contexto de 256K la caché KV puede ser considerable.
- GPU recomendadas: H100 (soporte nativo FP8), A100 (con soporte FP8 limitado o emulación), y GPUs con soporte FP8 de nueva generación.
- GPU de consumo: no cabe en GPUs consumer típicas de 24 GB (RTX 4090) en FP8 sin cuantización adicional; sería necesario cuantizar a 4 bits o usar múltiples GPUs.
- Opciones de despliegue: al usar `custom_code` y atención MBSA con kernel propio, requiere Transformers con código personalizado; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor reporta que el kernel MBSA es 6,7 veces más rápido que GQA denso a 256K; no se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables evaluados en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se sitúa en la categoría de MoE con ~35B totales y ~3B activos, contexto de 256K y licencia Apache 2.0, pero no se han publicado resultados numéricos que permitan contrastarlo con alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la información disponible, lo que impide verificar las afirmaciones de rendimiento del autor.
- El modelo requiere `custom_code` y un kernel propietario de atención (MBSA), lo que puede limitar la compatibilidad con frameworks de inferencia estándar y complicar el despliegue en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; el preentrenamiento multilingüe con énfasis en el sudeste asiático puede implicar coberturas desiguales entre idiomas.
- La lista completa de idiomas soportados no está disponible.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar los términos de los pesos base y del código personalizado asociado.
- El modelo tiene una adopción muy baja (188 descargas, 3 likes), por lo que la comunidad y el soporte son limitados.
- El tamaño FP8 (38,6 GB) exige hardware de gama alta; no es desplegable en GPUs de consumo de 24 GB sin cuantización adicional.

## Enlaces

- Hugging Face: https://huggingface.co/maxwell-model/Maxwell-V1-Flash-FP8
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Página oficial: https://maxwell-llm.ai/
- Playground: https://maxwell-llm.ai/playground
- Discord: https://discord.gg/SM7Bxz9XQU
- GitHub: https://github.com/maxwell-model/Maxwell-V1-Flash
- Informe técnico: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
