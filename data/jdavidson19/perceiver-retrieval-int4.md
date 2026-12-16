# jdavidson19/perceiver-retrieval-int4

## Resumen

`jdavidson19/perceiver-retrieval-int4` es un prototipo de investigación de arquitectura Perceiver orientado a tareas de recuperación (retrieval), publicado por el usuario jdavidson19 en Hugging Face. No se trata de un modelo entrenado ni de un checkpoint con resultados verificados: la model card indica explícitamente que el checkpoint `model.safetensors` es una inicialización válida para pruebas de humo (smoke tests) y que no se reclama ninguna puntuación de benchmark.

El repositorio incluye el código Python de inferencia/entrenamiento, la configuración de arquitectura (`config.json`) y una receta de experimento por defecto (`training_args.json`). La escala declarada es "small" y la implementación es personalizada, por lo que las APIs genéricas de carga automática requieren un adaptador explícito. El sufijo "int4" del nombre sugiere cuantización a 4 bits, aunque la model card no detalla el esquema de cuantización aplicado.

Su relevancia es limitada y de carácter experimental: sirve como punto de partida reproducible para investigar arquitecturas Perceiver en recuperación, no como modelo listo para producción. Los metadatos del Hub indican 33.088 parámetros de pesos completos y un tamaño de repositorio de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (atención dilatada, fusión concat mlp, activación mish, normalización batchnorm) |
| Parametros totales | 33.088 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (según el nombre del repositorio; esquema no detallado) |
| Idiomas soportados | no disponible |
| Licencia | bsd-3-clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver con atención dilatada, fusión mediante concatenación seguida de MLP, función de activación mish y normalización por lotes (batchnorm). La escala configurada es "small". El Perceiver es una familia de modelos que emplea un conjunto de latentes de tamaño fijo para procesar entradas de longitud arbitraria mediante atención cruzada, lo que en principio permite manejar secuencias largas con coste computacional controlado.

No hay evidencia de entrenamiento completado. La model card describe la receta por defecto con el optimizador Adafactor y un schedule coseno, pero aclara que son valores iniciales del script y no prueba de una ejecución finalizada. El checkpoint safetensors es una inicialización para pruebas de humo. No se documentan número de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO.

## Capacidades

- El modelo está orientado a tareas de recuperación (retrieval), según su nombre y etiquetas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Al ser una inicialización sin entrenar, no se le atribuyen capacidades funcionales verificadas.

## Casos de uso

- Evaluación de arquitecturas Perceiver en recuperación: el repositorio sirve para reproducir experimentos comparando el Perceiver con baselines de igual capacidad, usando métricas de recuperación sobre Flickr30k como primer paso sugerido por el autor.
- Pruebas de humo de integración: el script `inference.py` permite validar el flujo de carga y ejecución del modelo en pipelines de investigación antes de escalar a entrenamientos reales.
- Base para experimentos de cuantización int4: el nombre del repositorio sugiere un punto de partida para estudiar el impacto de la cuantización a 4 bits en modelos Perceiver de retrieval.
- Investigación académica sobre atención dilatada: permite analizar el efecto de la atención dilatada y la normalización batchnorm en tareas de recuperación.
- Desarrollo de adaptadores de carga personalizados: dado que las APIs genéricas no cargan el modelo directamente, sirve para practicar la integración de implementaciones custom en frameworks de inferencia.
- Reproducción de recetas de entrenamiento: `training_args.json` documenta una receta Adafactor + coseno que puede usarse como referencia para configurar experimentos comparativos con semillas y presupuestos de ajuste iguales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 33.088 parámetros de pesos, el modelo es extremadamente pequeño y cabría en cualquier GPU consumer, incluso en CPU, aunque no se documentan mediciones.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería más que suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo, dado el reducido número de parámetros.
- Opciones de despliegue: el repositorio incluye `inference.py` como entrada principal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la model card advierte que las APIs de carga automática requieren un adaptador explícito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible, y la model card sugiere usar un baseline de igual capacidad en Flickr30k sin nombrar alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perceiver-retrieval-int4 | 33.088 | no disponible | sin benchmark | bsd-3-clause | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint no está entrenado: es una inicialización para pruebas de humo, no un modelo funcional para retrieval.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según la propia model card.
- No se han publicado benchmarks ni métricas de evaluación.
- La implementación es personalizada, por lo que las APIs genéricas de carga automática no funcionan sin un adaptador explícito.
- La cuantización int4 indicada en el nombre no está documentada en detalle en la model card.
- Restricciones de licencia: bsd-3-clause permite uso comercial con atribución, pero los términos de los datos externos deben revisarse por separado si se usa con datasets como Flickr30k.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al no estar entrenado no es apto para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jdavidson19/perceiver-retrieval-int4
