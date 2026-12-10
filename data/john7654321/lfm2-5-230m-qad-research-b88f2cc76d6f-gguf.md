# John7654321/LFM2.5-230M-QAD-Research-b88f2cc76d6f-GGUF

## Resumen

LFM2.5-230M-QAD-Research es una variante de investigación publicada por el usuario John7654321 sobre el modelo base LiquidAI/LFM2.5-230M-GGUF, desarrollado originalmente por Liquid AI. Se trata de un fine-tune con adaptación LoRA consciente de cuantización (QAD) que parte de una versión del modelo con poda residual, y cuyos pesos liberados combinan las actualizaciones de dos checkpoints guardados. El resultado se distribuye en formato GGUF con pesos del cuerpo en Q4_0 y un tensor de salida separado en Q6_K.

El modelo conserva la arquitectura y el tokenizador del LFM2.5-230M original, con 296.802.048 parámetros reales según los safetensors del repositorio, y un tamaño total de repositorio de 0,2 GB. La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización con adaptadores LoRA fusionados; por otro, advierte de que el modelo incorpora peculiaridades heredadas del padre (subconjunto fijo de 8.192 filas en la salida y escalas a cero en las ramas residuales de las capas 8 y 11) que condicionan su comportamiento en inferencia.

La licencia es la LFM Open License v1.0 de Liquid AI, heredada del modelo base, lo que impone restricciones que deben revisarse antes de cualquier uso comercial. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM2.5 (detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 296.802.048 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo) y Q6_K (tensor de salida); adaptador LoRA QAD fusionado en el GGUF |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-230M-GGUF, una versión del LFM2.5-230M de Liquid AI que ya incorporaba poda residual. Sobre esa base se aplicó un fine-tune con un adaptador LoRA consciente de cuantización que actualiza las proyecciones del cuerpo del modelo. Los pesos publicados fusionan las actualizaciones de dos checkpoints guardados, y el adaptador queda integrado en el GGUF, de modo que la inferencia no recurre a tablas de consulta ni a respuestas almacenadas.

Una particularidad técnica relevante es que el cuerpo usa pesos Q4_0 mientras que el embedding de entrada completo de 65.536 filas se preserva. El tensor de salida, en Q6_K, mantiene solo el subconjunto fijo de 8.192 filas del modelo padre, con el resto de filas a cero. Además, las ramas de salida residual del mixer y del feed-forward en las capas 8 y 11 (indexadas desde cero) tienen escalas a cero y pueden omitirse en tiempo de inferencia con un runtime compatible. Estos recortes y omisiones se heredan del modelo padre, no son una innovación de esta variante. El alcance exacto de entrenamiento y evaluación se documenta en el archivo provenance.json del repositorio, que no se detalla en la información disponible.

## Capacidades

- Generación de texto conversacional, según la etiqueta conversational del repositorio y la pipeline text-generation.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Tokenizador y token IDs idénticos al modelo base LFM2.5-230M.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Experimentación en cuantización consciente de entrenamiento: el modelo sirve como caso de estudio de cómo un adaptador LoRA QAD se fusiona en pesos GGUF Q4_0/Q6_K y cómo afecta a la calidad frente al padre sin cuantizar.
- Investigación sobre poda residual: permite evaluar el impacto de las ramas residuales con escala cero en las capas 8 y 11 y del subconjunto fijo de salida de 8.192 filas.
- Despliegue en entornos con recursos muy limitados: con 0,2 GB de repositorio y pesos Q4_0, cabe en dispositivos de borde, Raspberry Pi o contenedores pequeños para pruebas de latencia.
- Prototipado de asistentes conversacionales ligeros: la etiqueta conversational y el formato GGUF permiten integrarlo en llama.cpp u Ollama para demos de chat de bajo coste.
- Validación de runtimes compatibles: útil para comprobar si un motor de inferencia respeta correctamente las omisiones de capas indicadas en la model card.
- Reproducción de experimentos de cuantización: al conservar el tokenizador y los token IDs del padre, facilita comparaciones controladas entre el modelo base y esta variante.
- Docencia y formación: su tamaño reducido lo hace adecuado para explicar pipelines de cuantización, fusión de adaptadores y evaluación de modelos en cursos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos Q4_0 y tensor de salida Q6_K, dado el tamaño de repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también CPU.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 y superiores, así como en iGPU y dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-Research (este) | 296.802.048 | no disponible | LFM Open License v1.0 | GGUF | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-230M-GGUF (padre) | ~230M (nominal) | no disponible | LFM Open License v1.0 | GGUF | Hugging Face, oficial de Liquid AI |
| Otros modelos de ~230M-300M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de terceros no está disponible en la información proporcionada; la referencia más directa es el modelo padre, del que esta variante hereda tokenizador, token IDs y recortes estructurales.

## Limitaciones y advertencias

- Modelo de investigación: los pesos combinan dos checkpoints y aplican recortes heredados del padre; no debe asumirse paridad de calidad con el LFM2.5-230M original.
- El tensor de salida solo conserva 8.192 de las 65.536 filas posibles, con el resto a cero; esto puede degradar la generación de tokens fuera del subconjunto fijo.
- Las ramas residuales de las capas 8 y 11 tienen escalas a cero; un runtime que no las omita podría producir resultados distintos a los esperados.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos de este tamaño es habitual y debe validarse en el dominio de uso.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia LFM Open License v1.0: revisar las restricciones de uso comercial antes de desplegar en producción; no es una licencia permisiva estándar.
- Repositorio sin descargas ni likes y con fecha de creación futura respecto al momento de redacción; tratar con cautela como artefacto no validado por la comunidad.
- Autor no oficial: el publicador es John7654321, no Liquid AI, por lo que no hay garantía de soporte ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Research-b88f2cc76d6f-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Licencia: LICENSE (incluida en el repositorio)
- Provenance del entrenamiento: provenance.json (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
