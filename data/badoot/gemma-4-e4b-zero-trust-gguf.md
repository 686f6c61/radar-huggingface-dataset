# badoot/gemma-4-e4b-zero-trust-GGUF

## Resumen

`badoot/gemma-4-e4b-zero-trust-GGUF` es la versión cuantizada en formato GGUF del modelo `badoot/gemma-4-e4b-zero-trust`, un ajuste fino de `google/gemma-4-E4B-it` orientado a uso de herramientas ("tool-use") bajo un esquema de gobierno denominado "zero-trust". El modelo fue desarrollado por el usuario `badoot` (equipo liderado por `@Badoot`) como participación en la competición White Circle Halo, en la categoría `ft-gemma`, utilizando el método de entrenamiento Halo SMPO.

La relevancia de esta publicación reside en que ofrece una versión lista para inferencia local con `llama.cpp`, cuantizada en `Q4_K_M` con matrices de importancia (imatrix) y con tensores concretos preservados en precisión superior (`Q6_K` en embeddings de tokens, embeddings por capa y las proyecciones de atención `q/k/v/o`). El repositorio ocupa 5,5 GB y el checkpoint original declara 7.518.069.290 parámetros en los metadatos del Hub. La model card no detalla arquitectura interna, longitud de contexto nativa ni composición del dataset de entrenamiento, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `google/gemma-4-E4B-it`; familia Gemma 4) |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 32768` |
| Tipos de cuantizacion | GGUF `Q4_K_M` con imatrix (embeddings de tokens, embeddings por capa y tensores `q/k/v/o` en `Q6_K`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma |
| Formato de pesos | GGUF (720 tensores, 5,46 GB el archivo cuantizado) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo base declarado es `google/gemma-4-E4B-it`, de la familia Gemma 4, y el ajuste se realizó mediante el método Halo SMPO, según la model card, en el marco de la competición White Circle Halo (categoría `ft-gemma`). El modelo está etiquetado como "zero-trust" y "governed tool-use", lo que sugiere un entrenamiento orientado a la ejecución controlada de llamadas a herramientas, aunque la model card no describe el proceso de entrenamiento, el volumen de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica documentada en esta publicación es la cuantización: se trata de un GGUF `Q4_K_M` generado con matrices de importancia (imatrix), en el que se han mantenido en `Q6_K` los embeddings de tokens, los embeddings por capa y los tensores de atención `q/k/v/o`, una estrategia habitual para reducir la pérdida de calidad en capas sensibles. El archivo contiene 720 tensores y pesa 5,46 GB.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Uso de herramientas ("tool-use") bajo un enfoque declarado de "zero-trust" y gobierno de llamadas.
- Compatible con `llama.cpp` y con el formato de plantilla Jinja (`--jinja`), lo que permite aplicar la plantilla de chat del modelo.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni razonamiento multi-paso más allá de lo que implica el uso de herramientas.

## Casos de uso

- Agentes de uso de herramientas en local: el modelo está ajustado específicamente para "governed tool-use", por lo que encaja en asistentes que deben invocar funciones externas (APIs, consultas a bases de datos) con un control estricto de qué herramientas se permiten en cada paso.
- Despliegue en estaciones de trabajo sin GPU dedicada de gran capacidad: al ser un GGUF `Q4_K_M` de 5,46 GB, puede ejecutarse con `llama.cpp` en equipos con 8-12 GB de VRAM o incluso en CPU, lo que facilita prototipos de agentes locales.
- Integración en pipelines de automatización con `llama-server`: el ejemplo de la model card arranca un servidor HTTP en el puerto 8000 con plantilla Jinja y `-ngl 99`, adecuado para exponer el modelo como servicio interno en un flujo de CI/CD o en un orquestador de agentes.
- Evaluación reproducible de técnicas de cuantización: al documentar explícitamente qué tensores se mantienen en `Q6_K`, el repositorio sirve como referencia para comparar el impacto de la cuantización con imatrix frente al modelo BF16 original.
- Investigación en alineación y gobierno de modelos: el enfoque "zero-trust" y el método SMPO de Halo son relevantes para quienes estudian cómo restringir el comportamiento de un modelo en entornos donde las llamadas a herramientas tienen efectos secundarios.
- Reproducción de experimentos de competición: la model card enlaza una aplicación interactiva y un proceso de reproducción en un comando, útil para validar resultados de la categoría `ft-gemma` de White Circle Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo BF16 (`badoot/gemma-4-e4b-zero-trust`) y a la aplicación interactiva para consultar benchmarks completos, pero no incluye cifras en esta publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB para el archivo `Q4_K_M` de 5,46 GB, incluyendo overhead de contexto; con `-c 32768` la caché KV aumenta el consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) para descargar todas las capas con `-ngl 99`; en GPUs de 16-24 GB (RTX 4080, RTX 4090, A10) sobra capacidad para contextos largos.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse parcialmente en CPU mediante `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja -ngl 99 -c 32768 -fa on`), y por extensión cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `badoot/gemma-4-e4b-zero-trust-GGUF` | 7.518.069.290 (metadatos) | No disponible (ejemplo con 32768) | Gemma | GGUF `Q4_K_M` | Ajuste "zero-trust" para tool-use, solo inglés |
| `badoot/gemma-4-e4b-zero-trust` | No disponible | No disponible | Gemma | BF16 (presumible) | Modelo base del GGUF, misma licencia y ajuste |
| `google/gemma-4-E4B-it` | No disponible | No disponible | Gemma | No disponible | Modelo base original de Google; sin ajuste de tool-use |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas: el modelo está documentado únicamente para inglés (`en`); su rendimiento en castellano u otros idiomas no está garantizado.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen condiciones y restricciones de uso aceptable que deben revisarse antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base de Google y de un ajuste comunitario, puede heredar los sesgos del modelo original y los del dataset de ajuste (no especificado).
- Cuantización: el uso de `Q4_K_M` implica pérdida de precisión respecto al BF16; aunque se preservan tensores sensibles en `Q6_K`, no se han publicado comparativas de calidad entre ambas versiones.
- Contexto: la model card no declara la longitud de contexto nativa; el valor `-c 32768` del ejemplo es una configuración de servidor, no una garantía de calidad en esa longitud.
- Trazabilidad del ajuste: no se describe el dataset, el proceso SMPO ni los criterios de "zero-trust", lo que dificulta auditar el comportamiento del modelo en producción.
- Reputación del repositorio: el modelo tiene 355 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria extensa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/badoot/gemma-4-e4b-zero-trust-GGUF
- Modelo base BF16: https://huggingface.co/badoot/gemma-4-e4b-zero-trust
- Aplicación interactiva y writeup: https://ztd-white-circle-halo.lovable.app
