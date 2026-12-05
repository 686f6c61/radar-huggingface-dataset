# hugo-delgado/cnn-transformer-generation-prototype

## Resumen

`cnn-transformer-generation-prototype` es un prototipo de investigación publicado por el usuario hugo-delgado en Hugging Face. Se presenta como una implementación personalizada de una arquitectura híbrida denominada "CNN Transformer" orientada a tareas de generación. No se trata de un modelo entrenado ni evaluado, sino de un esqueleto reproducible con pesos de inicialización y un script ejecutable (`pipeline.py`) que documenta el flujo de entrenamiento e inferencia.

El repositorio contiene 49.600 parámetros totales según los metadatos de safetensors, una cifra extremadamente reducida que confirma su carácter de prueba de concepto y no de modelo funcional. La model card indica explícitamente que el checkpoint `model.safetensors` es una inicialización válida para pruebas de humo (smoke tests) y no un modelo entrenado con benchmarks.

Su relevancia es limitada para producción, pero puede resultar útil como plantilla para quienes quieran experimentar con fusiones tensor-tensor entre bloques convolucionales y atención multi-query, o como base didáctica para entender el empaquetado de un modelo personalizado en el ecosistema Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN Transformer (híbrida convolucional + atención) |
| Parámetros totales | 49.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La arquitectura combina bloques convolucionales con mecanismos de atención multi-query, fusionados mediante "tensor fusion" según la configuración declarada. Emplea activación GELU y normalización GroupNorm, una elección atípica frente al LayerNorm habitual en transformers, lo que sugiere un diseño orientado a procesar representaciones con estructura espacial o de canal. El tamaño declarado como "huge" en la model card es una etiqueta de configuración del script, no un indicador de escala real: los 49.600 parámetros contradicen cualquier interpretación de modelo grande.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La receta por defecto usa el optimizador Novograd con un schedule coseno, pero la propia model card aclara que son valores de partida del script y no evidencia de un entrenamiento completado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto: el modelo está etiquetado para tareas de generación, aunque sin entrenamiento no produce salidas coherentes.
- Ejecución de pipeline: incluye `pipeline.py` con un bloque `__main__` de prueba de humo.
- Configurabilidad: `config.json` y `training_args.json` permiten reproducir la receta por defecto.
- Tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Plantilla de investigación: sirve como punto de partida para implementar arquitecturas híbridas CNN-Transformer con fusión tensorial, copiando la estructura de `pipeline.py` y `config.json`.
- Pruebas de humo de infraestructura: al ser un checkpoint de 49.600 parámetros, permite validar pipelines de carga, serialización safetensors y despliegue sin consumir recursos.
- Docencia: útil para explicar cómo se empaqueta un modelo personalizado en Hugging Face, incluyendo la necesidad de un adaptador explícito para APIs genéricas de carga automática.
- Reproducción de experimentos: la receta Novograd + coseno puede reutilizarse como baseline controlado en comparaciones con la misma exposición de datos y semillas.
- Benchmarking de metodología: la model card propone evaluar con conjuntos held-out específicos de tarea y al menos tres semillas, lo que lo convierte en un ejemplo de buenas prácticas de evaluación.
- Desarrollo de adaptadores: dado que no carga con APIs automáticas, es un caso práctico para implementar adaptadores de carga personalizados en frameworks como PyTorch Lightning o Hugging Face Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; con 49.600 parámetros el modelo cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: ninguna específica; cualquier GPU con al menos 1 GB de VRAM es suficiente, e incluso una CPU moderna ejecuta el modelo sin problemas.
- Cabe en consumer GPU: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo mediante `pipeline.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la model card advierte que las APIs automáticas requieren un adaptador explícito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| cnn-transformer-generation-prototype | 49.600 | no disponible | MIT | Prototipo sin entrenar |
| Modelos de generación pequeños tipo GPT-2 small | 124 M | 1.024 | MIT | Entrenado y evaluado |
| Modelos de investigación CNN-Transformer publicados | variable | variable | variable | Entrenados con benchmarks |

No se dispone de alternativas directamente comparables en la información proporcionada. Cualquier comparación con modelos entrenados resulta engañosa dado que este repositorio no presenta resultados de evaluación.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: los pesos son una inicialización para pruebas de humo, no un modelo funcional.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según reconoce la propia model card.
- No se declaran sesgos conocidos, pero al no haber entrenamiento no es posible evaluarlos.
- Riesgo de alucinación: no aplicable en el sentido habitual, ya que el modelo no genera texto coherente sin entrenamiento.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia MIT permite uso comercial del código y pesos, pero la model card advierte revisar los términos de los datos de origen si se usa con datasets externos.
- Para producción: no apto; requiere entrenamiento previo, evaluación con al menos tres semillas y un baseline de capacidad comparable.
- Las APIs genéricas de carga automática no funcionan sin un adaptador explícito, lo que complica la integración en pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/hugo-delgado/cnn-transformer-generation-prototype
- Repositorio de archivos: incluye `pipeline.py`, `config.json`, `training_args.json`, `model.safetensors` y `README.md` en la misma URL.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
