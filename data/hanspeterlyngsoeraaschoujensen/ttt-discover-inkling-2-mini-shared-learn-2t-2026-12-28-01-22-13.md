# hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-shared-learn-2t-2026-12-28-01-22-13

## Resumen

El repositorio `hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-shared-learn-2t-2026-12-28-01-22-13` contiene un conjunto de adaptadores LoRA experimentales obtenidos mediante ejecuciones de optimización heurística sobre atcoder, utilizando el endpoint gratuito de Inkling 2 Mini de Tinker. No es un modelo base nuevo, sino un archivo de pesos adaptadores que se aplican sobre el modelo `thinkingmachines/Inkling-2-Mini`.

El artefacto está pensado para su reimportación en Tinker: cada directorio de paso incluye los tensores originales del entrenamiento y un manifiesto con la configuración LoRA necesaria para continuar el entrenamiento mediante la API experimental de subida de pesos externos de Tinker. El optimizador Adam se reinicia desde cero, y el archivo excluye explícitamente el estado del optimizador, los historiales de experimentos y el estado de búsqueda.

Por su naturaleza, el repositorio tiene un alcance muy limitado: registro de 0 descargas y 0 "likes" en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin información sobre la arquitectura. El tamaño del repositorio es de 1.5 GB, coherente con un conjunto de pesos adaptadores más los tensores originales de cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptadores LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tensores LoRA y manifiesto de reimportación) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo subyacente. Los metadatos indican únicamente que se trata de adaptadores LoRA entrenados sobre `thinkingmachines/Inkling-2-Mini`, con etiquetas que apuntan a Tinker y a `ttt-discover`. No se especifica el tipo de adaptador (por ejemplo, los rangos o módulos objetivo), ni el número de pasos de entrenamiento, ni el volumen de datos.

La única información sobre el proceso de entrenamiento es que procede de ejecuciones de optimización heurística sobre atcoder en el endpoint gratuito de Inkling 2 Mini de Tinker, y que cada directorio de paso guarda los tensores originales junto a un manifiesto. Para retomar el entrenamiento, el autor indica que debe usarse la API experimental de subida de pesos externos de Tinker con la configuración LoRA del manifiesto; el optimizador Adam arranca de cero y no se conservan ni el optimizador, ni los historiales de experimentos, ni el estado de búsqueda.

## Capacidades

- No se documentan capacidades adicionales del adaptador; las heredadas dependen íntegramente del modelo base `thinkingmachines/Inkling-2-Mini`.
- No disponible: soporte de tool calling o function calling.
- No disponible: soporte de agentes o razonamiento multi-paso.
- No disponible: capacidades multilingües.
- No disponible: capacidades especiales (modo think, visión, audio).
- Lo único verificable es que el artefacto permite aplicar los adaptadores LoRA a Inkling 2 Mini y continuar el entrenamiento en Tinker mediante el manifiesto.

## Casos de uso

- Reimportación de adaptadores en Tinker: cargar los tensores originales del directorio de paso junto con la configuración LoRA del manifiesto para reconstruir el checkpoint sobre Inkling 2 Mini antes de continuar el ajuste.
- Investigación de optimización de heurísticas en atcoder: el adaptador documenta el resultado de búsquedas experimentales sobre tareas de optimización heurística; puede usarse para inspeccionar qué configuraciones LoRA se exploraron.
- Continuación de entrenamiento en la nube: usar la API experimental de subida de pesos externos de Tinker para retomar el proceso desde el checkpoint, teniendo en cuenta que el estado de Adam se reinicia.
- Reproducibilidad de experimentos: el manifiesto y los tensores por paso permiten reconstruir parte del flujo experimental, aunque no el historial completo ni el estado de búsqueda.
- Evaluación comparativa de adaptadores LoRA: aplicar distintos pasos del archivo sobre el mismo modelo base para medir el impacto del ajuste en tareas de optimización combinatoria.
- Archivado de artefactos de investigación: almacén de pesos adaptadores para trazabilidad, sin pretensión de uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 1.5 GB, lo que corresponde a tensores LoRA más los tensores originales por paso; la VRAM necesaria para inferencia depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles para este adaptador de forma autónoma; el flujo previsto es la reimportación en Tinker mediante su API de pesos externos. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no incluye información sobre modelos comparables ni sobre el modelo base, y no se ofrecen métricas que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- No es un modelo completo autónomo: requiere el modelo base `thinkingmachines/Inkling-2-Mini` para funcionar.
- Licencia no declarada: no consta permiso explícito de uso comercial ni condiciones de redistribución; conviene verificar la licencia del modelo base antes de cualquier uso.
- Idiomas no declarados.
- Capacidades, contexto y calidad no documentados; el adaptador procede de ejecuciones experimentales de optimización heurística y no de un proceso de alineación estándar.
- El optimizador Adam se reinicia y el archivo excluye el optimizador, los historiales de experimentos y el estado de búsqueda, por lo que la reproducción exacta del entrenamiento no es completa.
- Sin métricas, sin demos y con 0 descargas: el estado del artefacto es puramente experimental.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-shared-learn-2t-2026-12-28-01-22-13
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
