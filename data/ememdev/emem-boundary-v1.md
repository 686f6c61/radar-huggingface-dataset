# ememdev/emem-boundary-v1

## Resumen

`emem-boundary-v1` es un artefacto de investigación publicado por el usuario `ememdev` en Hugging Face que contiene dos redes neuronales pequeñas entrenadas desde cero para delimitar parcelas agrícolas a partir de imágenes Sentinel-2 L2A y de las predicciones del conjunto Fields of The World (FTW 2e). El modelo dibuja contornos de campos en una ventana de 1.280 m y está etiquetado explícitamente por su autor como artefacto de investigación, no como producto: no cuenta con una métrica de precisión sobre conjunto de validación independiente.

La arquitectura y datos técnicos son muy limitados: el repositorio ocupa 0,0 GB, no incluye código de ejecución y solo publica pesos en formato safetensors (`net_b.safetensors` y `p_rlvr_s1.safetensors`) más un `config.json` que describe la forma de las redes. La red principal, `net_b`, predice un campo de bordes a 2,5 m de resolución con 408.441 parámetros y 12 canales Sentinel-2 más 4 canales FTW. La segunda, `p_rlvr_s1`, es una política de fusión de 1.767 parámetros entrenada mediante recompensa sobre escenas sintéticas.

Es relevante ahora porque documenta honestamente un intento de segmentación de lindes agrícolas con datos mayoritariamente sintéticos y expone qué funcionó y qué no (la política de fusión no aportó mejoras frente al modelo supervisado), lo que puede servir a investigadores que trabajen en teledetección agrícola, delimitación de parcelas o comparación de enfoques sobre Sentinel-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales pequeñas definidas en PyTorch (`emem_edge_field` en los tags); forma exacta no disponible en la model card |
| Parametros totales | 408.441 (`net_b`) + 1.767 (`p_rlvr_s1`) = 410.208 en conjunto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); ventana espacial de 1.280 m |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`net_b.safetensors`, `p_rlvr_s1.safetensors`) y `config.json` con las formas |

## Arquitectura y entrenamiento

El repositorio contiene dos redes entrenadas desde cero sobre escenas sintéticas. `net_b.safetensors` produce un campo de bordes a 2,5 m de resolución espacial a partir de 12 canales de Sentinel-2 L2A y 4 canales derivados de las predicciones FTW 2e; tiene 408.441 parámetros. `p_rlvr_s1.safetensors` es una política de fusión de 1.767 parámetros entrenada por recompensa (etiquetado del autor como "RLVR") sobre escenas sintéticas, con la función de decidir si se fusionan parcelas adyacentes.

La distribución de tamaños de parcela de los datos sintéticos se tomó de un conjunto público de contornos dibujados a mano de India (Wang, Waldner y Lobell 2022, CC BY 4.0). No se usaron datos de ningún socio en el entrenamiento ni en el repositorio. Los pesos se convirtieron desde los checkpoints de entrenamiento con `weights_only=True` y se verificó la igualdad de cada tensor; la model card indica que no se incluye código de ejecución ni código de entrenamiento en el repositorio. No se documenta número de tokens/canales de entrenamiento, composición detallada ni técnicas como atención lineal o decodificación especulativa.

## Capacidades

- Predicción de bordes de parcelas agrícolas en ventanas de 1.280 m a 2,5 m de resolución efectiva.
- Consumo de 12 bandas Sentinel-2 L2A más 4 canales derivados de FTW 2e como entrada multimodal geoespacial.
- Política opcional de fusión de parcelas (`p_rlvr_s1`) controlada por los pesos publicados.
- Inferencia en PyTorch, reutilizable por terceros para inspección de pesos y comparativas.
- No dispone de capacidades de generación de texto, tool calling, agentes ni razonamiento multilingüe.
- No dispone de modo thinking, visión generalista, audio ni otras capacidades fuera de la delimitación de bordes.

## Casos de uso

- Investigación en segmentación de lindes agrícolas: sirve como línea base reproducible frente a la cual comparar métodos propios sobre Sentinel-2 y FTW 2e, dado que los pesos son abiertos (Apache-2.0) y están documentados en SHA-256.
- Automatización exploratoria de cartografía de parcelas en ventanas de 1.280 m: puede generar borradores de contornos que un operador humano revise antes de incorporarlos a un SIG, siguiendo la advertencia del autor de no decidir nada sobre un campo real sin comprobación propia.
- Estudio de estrategias de fusión de regiones: la comparación entre la rama con política de fusión y la rama sin fusión permite analizar por qué una política entrenada por recompensa sobre verdad sintética no superó al modelo supervisado.
- Análisis de sensibilidad a resolución: útil para evaluar cómo afectan los 10 m nativos de Sentinel-2 a parcelas pequeñas y franjas estrechas cuando se remuestrea a 2,5 m.
- Docencia y reproducibilidad metodológica: ejemplo de artefacto de investigación con transparencia sobre métricas de desarrollo y ausencia de score en held-out, útil en cursos de teledetección o de evaluación rigurosa de modelos.
- Preprocesado en pipelines de teledetección: puede integrarse en pipelines de PyTorch como etapa de propuesta de contornos antes de un modelo más pesado de clasificación de cultivos o regularización geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no aplica a un modelo de segmentación geoespacial. El autor proporciona métricas de desarrollo que miden acuerdo con los contornos de un socio en tres ventanas de laboratorio que también sirvieron para elegir las ramas; no son precisión sobre conjunto independiente:

| Rama | Matched | Missed | Merged | Split | Campos |
|---|---|---|---|---|---|
| 1 (net_b + política de fusión) | 0,321 | 0,034 | 0,182 | 0,315 | 1.614 |
| 2 (net_b sin fusión) | 0,135 | 0,034 | 0,074 | 0,603 | 3.081 |

Ajustes sugeridos por el autor: `net_b`, `smooth 0.4`, sin fusión, `fill_holes 0.1`. Sobre 12 ventanas independientes de un distrito del norte de India, esos ajustes alcanzaron un acuerdo del 36-37 % con los contornos de referencia, frente al 35 % de la rama 1 y con unos 10 puntos menos de fusión. Se trata igualmente de métricas de acuerdo, no de precisión. No hay otras cifras disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, coherente con 410.208 parámetros totales (por debajo de 5 MB en fp32 para los pesos), aunque no se publica un valor medido.
- GPU recomendadas: no disponibles; por tamaño de parámetros, cualquier GPU moderna (incluso integrada) es suficiente para cargar los pesos, sin que el autor documente requisitos específicos.
- Cabe en GPU de consumo (GTX 10-series en adelante, RTX 30/40-series) y en CPU; no se documenta requisito de VRAM mínimo.
- Opciones de despliegue: PyTorch (librería declarada). No hay referencias a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El repositorio no incluye código de ejecución ni benchmarks de tiempo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual dentro del propio ecosistema de FTW, la model card cita FTW 2e como entrada del modelo, pero no se ofrecen métricas comparativas entre `emem-boundary-v1` y FTW 2e u otras alternativas de segmentación de parcelas.

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem-boundary-v1 | 410.208 | Ventana 1.280 m, 2,5 m | Acuerdo 36-37 % en 12 ventanas (no precisión) | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No existe score sobre conjunto held-out: la evaluación prevista sobre ventanas dibujadas a mano nunca se ejecutó.
- Las métricas publicadas miden acuerdo con los contornos de un único socio en ventanas que también se usaron para seleccionar la rama; no equivalen a precisión.
- Las parcelas por debajo de 0,1 ha suelen fusionarse con una vecina.
- FTW 2e es a la vez entrada del modelo y parcialmente entrenado con contornos dibujados a mano de India, por lo que ningún conjunto derivado de FTW puede evaluar este modelo de forma independiente.
- A 10 m de resolución nativa, las parcelas pequeñas y los linderos estrechos quedan por debajo de lo que la imagen resuelve.
- La política de fusión entrenada por recompensa no superó a la rama supervisada en las pruebas del autor y en seis ventanas adicionales la ausencia de fusión rindió mejor.
- Tres fine-tunes posteriores de `net_b` fueron peores que el modelo base, por lo que se recomienda usar `net_b` sin cambios.
- No se publica código de ejecución; solo pesos y un `config.json` con las formas, lo que complica la reproducción sin reimplementar el pipeline.
- El autor advierte explícitamente que no se use este artefacto para decidir nada sobre un campo real sin una comprobación propia.
- La licencia Apache-2.0 permite uso comercial de los pesos; sin embargo, la entrada FTW 2e requiere atribución (CC BY 4.0) y los datos sintéticos derivan de un conjunto de referencia CC BY 4.0 (Wang, Waldner y Lobell 2022).

## Enlaces

- Hugging Face: https://huggingface.co/ememdev/emem-boundary-v1
- Repositorio de pesos: https://huggingface.co/ememdev/emem-boundary-v1/tree/main
- Referencia dataset India (Wang, Waldner y Lobell 2022, CC BY 4.0): no disponible como URL específica en la información proporcionada
- Fields of The World (FTW 2e): no disponible como URL específica en la información proporcionada
- Sentinel-2 L2A (Copernicus): no disponible como URL específica en la información proporcionada
