# aliceumurphy/retrieval-warmup

## Resumen

`aliceumurphy/retrieval-warmup` es un repositorio experimental publicado en Hugging Face que contiene una implementación propia en PyTorch de una arquitectura denominada "CNN Transformer" orientada a tareas de recuperación de información (retrieval). Lo desarrolla el usuario aliceumurphy y se distribuye bajo licencia MIT. No se trata de un modelo preentrenado listo para producción, sino de un esqueleto de código con un checkpoint de inicialización válido únicamente para pruebas de humo (smoke tests) y revisión de código.

El modelo es extremadamente pequeño: el checkpoint en safetensors contiene 49.600 parámetros totales, lo que lo sitúa varios órdenes de magnitud por debajo de cualquier modelo de retrieval moderno. La model card indica explícitamente que el checkpoint no ha sido entrenado ni auditado, y que no se reclama ninguna puntuación de benchmark. La configuración por defecto emplea atención dispersa (sparse attention), fusión con compuertas (gated fusion), activación ReLU, normalización LayerNorm y un recetario de entrenamiento con SGD y warmup lineal.

Su relevancia es, por tanto, didáctica y de ingeniería: sirve como punto de partida reproducible para experimentos controlados de retrieval multimodal (la model card sugiere Flickr30k como primer conjunto de evaluación), no como alternativa a modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Transformer (hibrida convolucional-transformer) |
| Parametros totales | 49.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicializacion) |

## Arquitectura y entrenamiento

La arquitectura combina capas convolucionales con bloques transformer, según la denominación "CNN Transformer" del autor. La configuración registrada en `config.json` especifica atención dispersa (sparse attention), fusión mediante compuertas (gated fusion), activación ReLU y normalización LayerNorm. La escala indicada es "large" dentro del contexto del propio repositorio, aunque el recuento real de parámetros (49.600) es minúsculo en términos absolutos.

No hay evidencia de entrenamiento completado. La model card describe el recetario por defecto como SGD con warmup lineal, y advierte que son valores de partida del script, no resultados de una ejecución. El checkpoint `model.safetensors` es una inicialización válida para pruebas de humo, no un modelo entrenado. No se documentan número de tokens, composición del dataset, ni fases de RLHF/DPO. La model card recomienda evaluar sobre Flickr30k, reportar la métrica de la tarea en al menos tres semillas y comparar con una línea base de capacidad equivalente.

## Capacidades

- No se documentan capacidades funcionales verificadas: el checkpoint no está entrenado.
- El código incluye un punto de entrada `predict.py` con un ejemplo de smoke test en su bloque `__main__`.
- Orientado por diseño a tareas de retrieval (recuperación de información), aunque sin resultados que lo confirmen.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües.
- No se declaran modos especiales (thinking, visión, audio).

## Casos de uso

- Revisión de código y auditoría de implementaciones: el repositorio sirve para inspeccionar cómo se estructura una CNN Transformer con atención dispersa y gated fusion en PyTorch limpio, sin dependencias de frameworks de alto nivel.
- Pruebas de humo en pipelines de CI: al ser un checkpoint de inicialización de 49.600 parámetros, se puede cargar en tests automatizados para verificar que el código de integración funciona antes de sustituirlo por pesos reales.
- Experimentos controlados de retrieval: la model card propone Flickr30k como primer conjunto de evaluación, con al menos tres semillas y una línea base de capacidad equivalente, lo que encaja en un protocolo de investigación reproducible.
- Docencia y formación: útil para explicar la diferencia entre un checkpoint inicializado y uno entrenado, y para ilustrar el recetario SGD con warmup lineal.
- Base para ablaciones de arquitectura: permite modificar atención dispersa frente a densa, o gated fusion frente a concatenación, manteniendo el resto del pipeline fijo.
- Prototipado de adaptadores de carga: la model card advierte que las APIs genéricas de carga automática requieren un adaptador explícito, por lo que el repositorio sirve para desarrollar y probar ese adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación y que el checkpoint no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 49.600 parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 0,2 MB.
- GPU recomendadas: cualquier GPU, incluida CPU. No requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en cualquier GPU de consumo, e incluso en entornos sin GPU.
- Opciones de despliegue: al ser una implementación propia, requiere cargar `predict.py` y un adaptador explícito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. El repositorio no es comparable con modelos de retrieval preentrenados de referencia (como CLIP o modelos de embedding dedicados), ya que se trata de un esqueleto de código con un checkpoint de inicialización sin entrenar. La propia model card recomienda comparar contra una línea base de capacidad equivalente entrenada con la misma exposición de datos, presupuesto de ajuste y semillas.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado; no debe usarse para inferencia real ni para producción.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, según la propia model card.
- No se declaran sesgos conocidos, pero tampoco se ha realizado ninguna evaluación al respecto.
- Riesgo de alucinación no evaluado; sin entrenamiento, las salidas no son fiables.
- Limitaciones de contexto e idioma no documentadas.
- Licencia MIT permite uso comercial del código, pero la model card advierte de revisar por separado los términos de los datos de origen si se usa con conjuntos externos.
- Las APIs genéricas de carga automática requieren un adaptador explícito; no funciona como un modelo estándar de Hugging Face sin trabajo adicional.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliceumurphy/retrieval-warmup
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
