# mikkoph/mikkomix-wan22

## Resumen

mikkomix-wan22 es un merge de LoRAs sobre el modelo Wan 2.2 14B I2V (image-to-video), publicado por el usuario mikkoph bajo licencia Apache 2.0. El repositorio ocupa 86,2 GB y no incluye pipeline declarado, idiomas soportados ni documentación técnica extensa más allá de una nota breve del autor. Se trata, por tanto, de un checkpoint derivado orientado a la generación de vídeo a partir de una imagen, no de un modelo de lenguaje.

La relevancia de esta publicación es acotada: es un experimento de la comunidad que combina un LoRA de destilación a 4 pasos (con flow shift 5 y CFG 1) con varios LoRAs destinados a mejorar el movimiento en la generación de vídeo. Al no haber descargas ni validaciones publicadas, debe considerarse un artefacto en fase temprana y sin evaluación reproducible.

La información disponible no permite confirmar detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha marca explícitamente como "no disponible" todos los parámetros que no constan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base: Wan 2.2 14B I2V, modelo de difusión para vídeo) |
| Parametros totales | 14B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repo: 86,2 GB) |

## Arquitectura y entrenamiento

El modelo es un merge de LoRAs sobre Wan 2.2 14B I2V, un modelo de generación de vídeo a partir de imagen. La model card indica que incorpora un LoRA de 4 pasos con flow shift 5 y CFG 1, así como varios LoRAs adicionales orientados a mejorar el movimiento. No se especifican detalles sobre la arquitectura interna del modelo base, el número de tokens o frames de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino supervisado o preferencias.

Tampoco se documenta el proceso de fusión de LoRAs (orden, pesos, metodología de merge) ni se publican métricas de validación. La única información técnica explícita es la configuración de inferencia recomendada implícitamente por el LoRA de destilación: 4 pasos, flow shift 5 y CFG 1.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) mediante el modelo base Wan 2.2 14B I2V.
- Inferencia acelerada a 4 pasos gracias al LoRA de destilación incluido.
- Mejora del movimiento en las secuencias generadas mediante LoRAs adicionales.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No consta soporte de visión, audio ni modos de pensamiento.

## Casos de uso

- Prototipado de vídeo a partir de imagen: el modelo permite generar clips cortos desde una imagen fija con solo 4 pasos de inferencia, lo que reduce el tiempo de iteración en pruebas creativas.
- Exploración de movimiento en animación: los LoRAs de mejora de movimiento permiten experimentar con secuencias con mayor dinamismo que el modelo base sin reentrenar.
- Investigación sobre merge de LoRAs: el checkpoint sirve como caso de estudio para analizar cómo afecta la combinación de LoRAs de destilación y de movimiento al resultado final.
- Generación de contenido para redes sociales: clips breves a partir de una imagen de producto o ilustración, siempre que se valide la calidad caso por caso.
- Pruebas de pipelines de difusión de vídeo: útil para comprobar integración con frameworks de inferencia que soporten Wan 2.2 y LoRAs fusionados.
- Benchmarking interno de aceleración: comparar la calidad de 4 pasos con CFG 1 frente a configuraciones estándar del modelo base en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño del repo (86,2 GB) sugiere pesos en precisión alta, por lo que la inferencia requerirá GPUs de gama alta o cuantización.
- GPU recomendadas: no disponible; por el tamaño del modelo base (14B) se intuye necesidad de GPUs con al menos 24-80 GB de VRAM, pero no consta confirmación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama, TGI ni frameworks de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mikkomix-wan22 | 14B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Wan 2.2 14B I2V (base) | 14B | no disponible | no disponible | no disponible | no disponible |
| Alternativas de I2V de la comunidad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos similares.

## Limitaciones y advertencias

- Sin descargas ni validación pública: el repositorio no tiene descargas ni likes, por lo que no hay evidencia comunitaria de calidad o estabilidad.
- Documentación mínima: la model card no detalla arquitectura, datos de entrenamiento, evaluación ni configuración de inferencia más allá de los 4 pasos, flow shift 5 y CFG 1.
- Riesgo de artefactos visuales: al ser un merge de LoRAs de la comunidad, puede producir inconsistencias de movimiento o parpadeos no evaluados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Wan 2.2 14B I2V antes de producción.
- Sin soporte declarado de idiomas ni texto: no es un modelo de lenguaje, por lo que no debe usarse para tareas de NLP.
- Fecha de creación futura en los metadatos (2026-11-23): conviene verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mikkoph/mikkomix-wan22
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
