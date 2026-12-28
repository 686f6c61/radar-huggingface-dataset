# hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-10-27

## Resumen

Este repositorio contiene adaptadores LoRA experimentales obtenidos a partir de ejecuciones de optimización de heurísticas de AtCoder sobre el endpoint gratuito de Inkling 2 Mini de Tinker. Lo publica el usuario hanspeterlyngsoeraaschoujensen bajo la etiqueta `ttt-discover` (test-time training discovery) y se apoya en el modelo base `thinkingmachines/Inkling-2-Mini` de Thinking Machines. No se trata de un modelo completo, sino de un archivo de pesos de adaptador LOra orientado a la investigación y a la reimportación del entrenamiento.

La relevancia de este artefacto es acotada y de tipo metodológico: documenta un flujo de trabajo de descubrimiento automático de heurísticas con Tinker, incluyendo los tensores originales y un manifiesto por cada paso de entrenamiento. El repositorio ocupa 1,5 GB, carece de model card descriptiva en cuanto a capacidades, licencia o idiomas, y no tiene descargas ni interacciones en el momento del registro (28 de diciembre de 2026).

Ninguno de los resultados de búsqueda web disponibles guarda relación con el modelo: tratan sobre plataformas de redes sociales basadas en blockchain y no aportan información técnica sobre Inkling 2 Mini ni sobre este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base transformer (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (repo de 1,5 GB, excluye optimizador, historiales y estado de búsqueda) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (tensores originales de Tinker y manifiesto de reimportación) |

## Arquitectura y entrenamiento

El repositorio aloja adaptadores LoRA experimentales generados durante ejecuciones de optimización de heurísticas en AtCoder, realizadas sobre el endpoint gratuito de Inkling 2 Mini en Tinker. Cada directorio de paso contiene los tensores originales de Tinker junto con un manifiesto que permite reimportar los pesos mediante la API experimental de subida de pesos externos de Tinker, usando la configuración LoRA descrita en dicho manifiesto.

El archivo excluye el estado del optimizador, los historiales de experimentos y el estado de búsqueda; el optimizador Adam se inicializa desde cero al continuar el entrenamiento. No se documentan el volumen de tokens, la composición del dataset, la arquitectura interna del modelo base ni si hubo etapas de RLHF o DPO.

## Capacidades

- No se documentan capacidades específicas del modelo en la información disponible.
- Las etiquetas del repositorio sugieren un uso orientado a test-time training y optimización de heurísticas, pero no se detallan resultados ni tareas concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo razonamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en test-time training: como artefacto reproducible para estudiar cómo un adaptador LoRA entrenado con búsqueda de heurísticas modifica el comportamiento de Inkling 2 Mini.
- Reanudación de entrenamiento en Tinker: reimportación de los pesos externos mediante la API experimental y el manifiesto para continuar el entrenamiento desde cero con Adam.
- Optimización de heurísticas para problemas algorítmicos de AtCoder: escenario para el que el propio autor describe las ejecuciones.
- Reproducibilidad de experimentos de descubrimiento: archivo de los tensores originales por paso para comparar configuraciones de búsqueda.
- Estudio de adaptadores LoRA sobre modelos base pequeños: análisis comparativo del efecto del adaptador frente al modelo base `Inkling-2-Mini`.
- Integración en pipelines de investigación de Tinker: uso de los manifiestos como formato de intercambio entre entornos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible (depende del modelo base `Inkling-2-Mini`, cuyas especificaciones no figuran en la información disponible).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos se distribuyen como tensores de Tinker con manifiesto para reimportación mediante la API experimental de Tinker. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (LoRA sobre Inkling-2-Mini) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (modelo base) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa con alternativas; no hay información en la búsqueda web que permita identificar modelos comparables.

## Limitaciones y advertencias

- La model card no documenta sesgos, alucinación, limitaciones de contexto ni restricciones de licencia.
- La licencia no está indicada: antes de cualquier uso comercial es necesario verificar los términos del modelo base `thinkingmachines/Inkling-2-Mini` y del endpoint de Tinker.
- El adaptador depende explícitamente de la API experimental de pesos externos de Tinker; su uso fuera de ese entorno no está documentado.
- El archivo no incluye optimizador, historiales ni estado de búsqueda, por lo que la reproducción exacta del entrenamiento no es trivial y el estado de Adam se reinicia.
- Se trata de un artefacto experimental con 0 descargas y 0 interacciones; no hay evidencia de validación en producción.
- Los resultados de búsqueda web disponibles no están relacionados con el modelo y no aportan contexto adicional.

## Enlaces

- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-10-27
- Modelo base referenciado: `thinkingmachines/Inkling-2-Mini` (sin URL directa disponible en la información proporcionada)
- Resultados de búsqueda web: sin relación con el modelo (artículos sobre plataformas de redes sociales con blockchain; no se incluyen como fuentes del modelo).
