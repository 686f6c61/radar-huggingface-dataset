# gal-run/gal-vision

## Resumen

`gal-run/gal-vision` es un modelo de clasificación visual propuesto por el autor `gal-run` dentro del ecosistema de su clasificador de gobernanza `gal-run/gal`. Su objetivo es sustituir tres características etiquetadas manualmente (`people_present`, `vehicles_present`, `obstacles_present`) por predicciones automáticas generadas a partir de un fotograma de cámara. El modelo se plantea como una "cabeza de percepción" que cierra la brecha entre la entrada visual cruda y las ocho características estructuradas que consume el clasificador de gobernanza.

Es importante señalar que el modelo **no está construido**: la model card indica explícitamente que no existen pesos, datos de entrenamiento a escala ni evaluación. La arquitectura no está decidida, aunque se menciona `resnet_mlp` (un backbone ResNet que produce vectores de características para alimentar el MLP de gobernanza) como punto de partida. El único material de entrenamiento disponible es un estudio de anotación con 50 ejemplos etiquetados por anotadores humanos, con un 88 % de acuerdo frente a etiquetas débiles.

La relevancia actual es limitada: se trata de un repositorio de planificación con licencia Apache 2.0, sin descargas ni interacciones, que documenta una intención de diseño más que un artefacto utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No decidida; candidato inicial `resnet_mlp` (backbone ResNet + MLP de gobernanza) |
| Parametros totales | No disponible (modelo no construido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por clasificación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida booleana, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (sin pesos publicados) |

## Arquitectura y entrenamiento

La model card describe la arquitectura como "no elegida todavía". El candidato de referencia es `resnet_mlp`, ya presente en el repositorio del modelo de gobernanza como comparador para este mismo caso de uso: un backbone ResNet que extrae vectores de características y los pasa a un MLP que produce las tres salidas booleanas. El autor aclara que se trata de un punto de partida y no de un diseño final.

Respecto a los datos, el único material existente es un estudio de anotación con 50 ejemplos etiquetados por anotadores humanos, con un 88 % de acuerdo con etiquetas débiles. El siguiente paso declarado es escalar ese protocolo a suficientes fotogramas para entrenar la cabeza de visión. No se mencionan número de tokens, composición del dataset, ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificación de escena en tres variables booleanas: `people_present`, `vehicles_present` y `obstacles_present`.
- Diseñado para alimentar las ocho características estructuradas del clasificador de gobernanza `gal-run/gal`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No hay modo de razonamiento ni capacidades de audio o vídeo documentadas.
- Al no existir pesos publicados, ninguna capacidad es verificable en la práctica.

## Casos de uso

- Sustitución de etiquetado humano en el pipeline de gobernanza: el modelo produciría automáticamente las tres características visuales que hoy se anotan a mano, reduciendo coste y latencia en la ingesta de datos del clasificador `gal-run/gal`.
- Inspección con dron en entornos controlados: la combinación de presencia de personas, vehículos y obstáculos encaja con escenarios de inspección aérea donde se necesita un filtro previo booleano antes de un análisis más profundo.
- Filtrado previo en cámaras de vigilancia: un clasificador booleano de bajo coste permitiría descartar fotogramas sin elementos relevantes antes de enviarlos a modelos más pesados.
- Monitorización de zonas restringidas: la señal `people_present` podría disparar alertas en áreas donde no se espera presencia humana.
- Gestión de aparcamientos o viales: `vehicles_present` como indicador rápido de ocupación en cámaras fijas.
- Detección de obstáculos en rutas de inspección: `obstacles_present` como señal de seguridad antes de planificar trayectorias.
- Etiquetado asistido para escalar el propio dataset: usar el modelo como preanotador y revisar solo los casos de baja confianza, aprovechando el protocolo de anotación ya definido.

Ninguno de estos casos es ejecutable hoy, ya que no hay pesos ni evaluación publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible, al no existir pesos ni arquitectura cerrada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin pesos publicados.
- Opciones de despliegue: no disponible; no hay artefactos en formatos como safetensors, GGUF u ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni métricas, por lo que no es posible compararlo con alternativas de clasificación visual como ResNet, EfficientNet o ViT en términos de precisión, coste o latencia.

## Limitaciones y advertencias

- El modelo no está construido: no hay pesos, datos a escala ni evaluación.
- La arquitectura es un punto de partida, no una decisión final.
- Las tres características están definidas para el dominio de dron e inspección; adaptarlas a gobernanza agéntica podría requerir nombres de características distintos.
- El único dato de entrenamiento disponible son 50 ejemplos anotados, insuficiente para entrenar una cabeza de visión robusta.
- El 88 % de acuerdo con etiquetas débiles sugiere ruido considerable en las etiquetas de referencia.
- La licencia Apache 2.0 permite uso comercial, pero al no existir artefacto utilizable la restricción práctica es la ausencia del modelo, no la licencia.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no hay modelo entrenado que evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/gal-run/gal-vision
- Repositorio del clasificador de gobernanza asociado: `gal-run/gal` (referenciado en la model card; no se proporciona URL directa en la información disponible).
