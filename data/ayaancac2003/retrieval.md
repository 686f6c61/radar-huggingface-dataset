# AyaanCac2003/retrieval

## Resumen

Repositorio de investigación publicado por el usuario AyaanCac2003 bajo el identificador `AyaanCac2003/retrieval`. Se presenta como un prototipo de arquitectura Coca orientado a tareas de recuperación (retrieval), con una configuración base, un script de inferencia y un checkpoint de inicialización. No se trata de un modelo entrenado ni evaluado: la propia model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el fichero `model.safetensors` es únicamente un punto de partida válido para pruebas de humo.

El repositorio incluye la configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y el código de inferencia (`inference.py`). La escala declarada es "base", con atención de tipo grouped query, fusión Tucker, activación GELU y normalización LayerNorm. El tamaño del repositorio es de 0,0 GB y los metadatos del Hub reportan 16.576 parámetros en los pesos, lo que sugiere un modelo de juguete o un esqueleto mínimo más que un sistema utilizable en producción.

Su relevancia es limitada: sirve como plantilla reproducible para experimentos de retrieval multimodal (la evaluación sugerida es Flickr30k con al menos tres semillas) y como ejemplo de estructura de repositorio, pero no debe considerarse un modelo listo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coca (implementación personalizada) |
| Parametros totales | 16.576 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura declarada es Coca, con atención grouped query, fusión de tipo Tucker, activación GELU y normalización LayerNorm. La escala es "base". No se especifican número de capas, dimensión de embeddings, número de cabezas ni tamaño de vocabulario en la información disponible. El código se distribuye como implementación personalizada, por lo que las APIs genéricas de carga automática (por ejemplo `AutoModel`) requieren un adaptador explícito.

No hay evidencia de entrenamiento completado. La receta por defecto usa el optimizador Lion con un schedule de warmup lineal, pero la model card aclara que son valores iniciales del script y no prueba de una ejecución finalizada. El checkpoint incluido es de inicialización y no se presenta como resultado de entrenamiento. La guía de evaluación propone usar Flickr30k, reportar la métrica de la tarea en al menos tres semillas e incluir una línea base de capacidad equivalente, manteniendo los logs de entrenamiento y las versiones del entorno.

## Capacidades

- Recuperación multimodal (retrieval), presumiblemente texto-imagen dado el uso sugerido de Flickr30k.
- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio) más allá de la propia tarea de retrieval.

## Casos de uso

- Pruebas de humo de infraestructura: el checkpoint de inicialización permite verificar que el pipeline de carga, el script `inference.py` y el formato safetensors funcionan antes de invertir en entrenamiento.
- Línea base de investigación en retrieval: sirve como punto de partida reproducible para comparar arquitecturas Coca frente a alternativas con el mismo presupuesto de datos y cómputo.
- Experimentación académica con fusion Tucker: el repositorio documenta una combinación concreta de atención grouped query y fusión Tucker que puede replicarse o modificarse en estudios de ablación.
- Evaluación en Flickr30k: la model card sugiere este conjunto como primera evaluación, reportando la métrica de la tarea en al menos tres semillas.
- Desarrollo de adaptadores de carga: al ser una implementación personalizada, obliga a escribir un adaptador explícito para integrarla en frameworks estándar, lo que puede servir como ejercicio de integración.
- Plantilla de estructura de repositorio: el conjunto de ficheros (`inference.py`, `config.json`, `training_args.json`, `model.safetensors`) puede reutilizarse como esqueleto para publicar otros prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación y que el checkpoint no ha sido entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 16.576 parámetros el modelo cabe en cualquier GPU consumer, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna sería suficiente.
- Cabe en GPU consumer: sí, por el tamaño declarado de los pesos, aunque no se especifica el requisito de memoria del script de inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga debe hacerse mediante el script `inference.py` o un adaptador personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (retrieval multimodal con arquitectura Coca) ni se aportan métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado; los pesos son de inicialización y no producen resultados útiles en retrieval.
- No ha sido auditado para robustez, equidad ni transferencia de dominio.
- No se reclama ninguna puntuación de benchmark; cualquier comparación con modelos entrenados carece de base.
- La implementación es personalizada, por lo que las APIs de carga automática requieren un adaptador explícito.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma, pero al no existir entrenamiento estas dimensiones no han sido evaluadas.
- La licencia MIT permite uso comercial del código y los pesos, pero la model card advierte de revisar por separado los términos de los datos externos que se usen con el repositorio.
- El tamaño del repositorio (0,0 GB) y los 16.576 parámetros sugieren un prototipo mínimo, no un sistema listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/AyaanCac2003/retrieval
