# dragosroua/Uni-Merge-Qwen3.5-0.8B-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-GGUF es una cuantización GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicada por el usuario dragosroua. Se trata de un modelo de 0,8B parámetros (772.845.888 pesos según los metadatos del Hub) con pipeline image-text-to-text, lo que indica capacidad de entrada de imagen y texto, derivado de la familia Qwen3.5. El paquete incluye dos ficheros: el modelo de texto cuantizado en Q4_K_M (547 MB) y un proyector de imagen mmproj en F16 (205 MB).

La relevancia de esta ficha radica en que ofrece una versión ejecutable en hardware muy modesto (incluso CPU o GPUs de gama baja) de un modelo multimodal pequeño, con licencia Apache 2.0 y compatible con el ecosistema llama.cpp. El repositorio ocupa 2,3 GB y fue creado el 25 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

No se dispone de información detallada sobre el entrenamiento, la composición del dataset ni el rendimiento del modelo base en benchmarks; la model card se limita a documentar el proceso de conversión y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 772.845.888 (aproximadamente 0,8B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el modelo de texto; F16 para el proyector de imagen (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto: Q4_K_M, 547 MB; mmproj: F16, 205 MB) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, un modelo multimodal de la familia Qwen3.5 con aproximadamente 772 millones de parámetros. El nombre sugiere un proceso de model merging sobre 16 dominios ("DomainMix-16in1"), aunque no se proporcionan detalles sobre la técnica de fusión, los checkpoints combinados ni el dataset de entrenamiento. La arquitectura interna (número de capas, cabezas de atención, mecanismo de atención, tipo de vision encoder) no está documentada en la información disponible.

La versión publicada en este repositorio es exclusivamente una conversión a GGUF realizada con `convert_hf_to_gguf.py` (con `--outtype f16`) y posteriormente cuantizada con `llama-quantize` a Q4_K_M para el modelo de texto, dejando el proyector de imagen en F16. No se indica que se haya realizado ningún entrenamiento adicional, fine-tuning ni alineación (RLHF/DPO) durante este proceso; es una cuantización pura del checkpoint original.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), gracias al proyector mmproj incluido.
- Compatibilidad con el formato de plantilla Jinja (`--jinja` en el ejemplo de uso), lo que permite aplicar plantillas de chat.
- Modo de razonamiento desactivable mediante el flag `--reasoning off` en llama.cpp, lo que sugiere soporte de etiquetas think en el modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no documentadas explícitamente.

## Casos de uso

- Descripción de imágenes en local: el modelo puede recibir una imagen y texto mediante el proyector mmproj en F16, generando descripciones o respuestas sobre el contenido visual sin necesidad de conexión a la nube, gracias a su tamaño reducido (menos de 1 GB en disco).
- Asistente conversacional en dispositivos de gama baja: con 547 MB para el modelo de texto en Q4_K_M, puede ejecutarse en CPUs modernas o GPUs integradas, siendo adecuado para prototipos de chatbots locales con plantilla Jinja.
- Clasificación y etiquetado de imágenes con contexto textual: útil en pipelines de moderación o catalogación donde se combina una imagen con una instrucción de texto para obtener una etiqueta o categoría.
- Educación y experimentación: modelo pequeño y con licencia Apache 2.0 que permite a desarrolladores e investigadores probar flujos multimodales en llama.cpp sin requerir GPUs dedicadas.
- Integración en aplicaciones de escritorio o edge: al caber en menos de 1 GB de pesos, puede embeberse en aplicaciones de escritorio o dispositivos edge con llama.cpp como backend.
- Evaluación de técnicas de merging y cuantización: el nombre DomainMix-16in1 y la disponibilidad del checkpoint base permiten estudiar el efecto de la fusión de dominios y de la cuantización Q4_K_M en un modelo multimodal pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos para el modelo de texto en Q4_K_M (547 MB) más el proyector mmproj en F16 (205 MB); el total en disco del repositorio es de 2,3 GB, pero la inferencia solo carga los ficheros seleccionados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (si se empaqueta el GGUF), y cualquier runtime compatible con GGUF y mmproj (por ejemplo, llama-cpp-python). El tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles; el tamaño reducido sugiere latencias bajas en CPU y muy bajas en GPU, pero no hay mediciones publicadas.
- Comando de ejemplo documentado: `llama-cli -m Uni-Merge-Qwen3.5-0.8B-Q4_K_M.gguf --mmproj mmproj-Uni-Merge-Qwen3.5-0.8B-F16.gguf --jinja --reasoning off --temp 0.7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-GGUF (este) | ~0,8B | No disponible | Apache 2.0 | GGUF (Q4_K_M + mmproj F16) | Hugging Face, 0 descargas |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | ~0,8B | No disponible | Apache 2.0 | Safetensors (checkpoint base) | Hugging Face |
| Qwen3.5-0.8B (familia base) | ~0,8B | No disponible | No disponible | No disponible | No disponible |
| Otros modelos multimodales pequeños GGUF (p. ej. variantes de 0,5-1B) | 0,5-1B | Variable | Variable | GGUF | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen3.5 porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas concretas en la información proporcionada. La principal ventaja de esta versión es la disponibilidad en GGUF con proyector mmproj, lo que facilita su ejecución local; la principal desventaja es la ausencia de métricas publicadas y el escaso historial de uso (0 descargas, 0 likes).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo derivado de Qwen3.5 y fusionado sobre 16 dominios, es probable que herede sesgos del modelo base y de los checkpoints fusionados, pero no hay documentación al respecto.
- Riesgo de alucinación: no cuantificado; los modelos de 0,8B parámetros suelen presentar mayor tasa de alucinación que modelos de mayor tamaño, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; no se debe asumir soporte multilingüe más allá de lo que el modelo base Qwen3.5 ofrezca.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, conviene verificar la licencia del checkpoint base inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, ya que la model card indica que el original es Apache 2.0.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; no hay benchmarks publicados; la cuantización Q4_K_M introduce pérdida de precisión frente al checkpoint original; el proyector mmproj en F16 ocupa 205 MB adicionales y debe cargarse junto al modelo de texto para tareas de imagen.
- El flag `--reasoning off` sugiere que el modelo base puede emitir etiquetas think; en producción conviene decidir si se desactiva el modo razonamiento para reducir latencia y tokens generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dragosroua/Uni-Merge-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Herramienta de conversión y cuantización: llama.cpp (`convert_hf_to_gguf.py` y `llama-quantize`)
