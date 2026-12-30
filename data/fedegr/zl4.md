# fedegr/zl4

## Resumen

El modelo `fedegr/zl4` es un ajuste fino (*fine-tune*) del modelo base `Qwen/Qwen3.5-0.8B`, publicado por el usuario de Hugging Face `fedegr` bajo licencia Apache 2.0. Segun los metadatos del Hub, cuenta con 852.985.920 parametros y un repositorio de 3,4 GB en formato `safetensors`. Se trata de un modelo de investigacion derivado del trabajo semanal de *model soup* del autor.

La model card lo describe como un "Zils d3-lite Calibrated Decision Body (Super-7)", un modelo orientado a decisiones ("decision-model") obtenido mediante un ajuste fino de 7 pliegues (*7-fold*) sobre la base semanal. La terminologia (`zils`, `d3-lite`, `Super-7`) es interna del autor y no esta documentada publicamente, por lo que su significado tecnico exacto no esta disponible.

Su relevancia es limitada fuera del proyecto del autor: no tiene descargas ni *likes*, no declara pipeline ni idiomas soportados, y no se acompanan metricas, datos de entrenamiento ni evaluaciones. Se trata, por tanto, de un checkpoint experimental de un modelo pequeno (menos de 1.000 millones de parametros) que hereda las caracteristicas de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (no disponible el detalle interno) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura mas alla de que el modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer de la familia Qwen3.5 con 852.985.920 parametros. Los tags indican que es un resultado de *model soup* (fusion o promediado de pesos) y que ha sido ajustado finamente en 7 pliegues (*7-fold*) para construir el denominado "d3-lite Calibrated Decision Body (Super-7)". No se indica si el ajuste se realizo con datos especificos, RLHF, DPO u otras tecnicas de alineacion.

La unica innovacion tecnologica documentada es el proceso de *model soup* sobre la base semanal del autor, seguido de un ajuste fino de 7 pliegues. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros ni metodologia de calibracion.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Qwen3.5-0.8B.
- Razonamiento y matematicas: depende del modelo base, sin datos especificos de este checkpoint.
- Generacion de codigo: no documentada especificamente para este ajuste.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas (los idiomas figuran como no disponibles).
- Capacidades especiales: segun los tags, esta orientado a "decision-model", pero no se detalla que tipo de decision ni como se manifiesta.

## Casos de uso

- Evaluacion experimental de *model soups*: el checkpoint permite reproducir o comparar el efecto de promediar pesos sobre Qwen3.5-0.8B, util para quien estudie tecnicas de fusion de modelos.
- Prototipado de clasificacion o toma de decisiones: etiquetado como "decision-model", puede servir como base para experimentos de seleccion o enrutamiento en tareas sencillas, siempre con validacion previa.
- Inferencia en hardware muy limitado: con menos de 1.000 millones de parametros, es viable para pruebas en CPU o GPU de gama baja (sujeto a cuantizacion disponible).
- Investigacion sobre calibracion: el nombre sugiere que el ajuste busca un comportamiento calibrado; util como objeto de estudio, no como uso de produccion sin pruebas.
- Generacion de texto general en entornos de pruebas: puede usarse como modelo de referencia en prototipos internos, asumiendo las limitaciones derivadas de la falta de documentacion.
- Benchmarking interno frente al base: sirve para comparar el rendimiento del ajuste frente a Qwen/Qwen3.5-0.8B original, midiendo ganancias o regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 852.985.920 parametros en `safetensors` (precisión por defecto, probablemente bfloat16), el peso ocuparia alrededor de 1,7 GB; el repo completo son 3,4 GB, lo que sugiere pesos en precision superior o ficheros adicionales.
- GPU recomendadas: no hay datos especificos; por tamano, una GPU consumer como RTX 4090 o RTX 3090 puede alojarlo con holgura en precision nativa.
- GPU de gama baja: cabe en GPU consumer con 8-12 GB de VRAM si se cuantiza; no se indican formatos de cuantizacion disponibles.
- CPU: posible inferencia en CPU con cuantizacion a 4-8 bits, aunque no se confirma soporte.
- Opciones de despliegue: no documentadas; por el formato `safetensors`, seria compatible con herramientas estandar como vLLM, TGI o transformers, y potencialmente con llama.cpp si se convierte a GGUF. No se indica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Base |
|---|---|---|---|---|---|
| fedegr/zl4 | 852.985.920 | No disponible | No disponible | Apache 2.0 | Qwen/Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Original |
| Otros ajustes de Qwen3.5-0.8B | No disponible | No disponible | No disponible | No disponible | Qwen/Qwen3.5-0.8B |

No hay datos publicados de benchmarks ni de contexto para establecer una comparativa cuantitativa; la unica diferencia verificable frente al base es el ajuste fino descrito en los tags.

## Limitaciones y advertencias

- Ausencia de documentacion: no se detallan datos de entrenamiento, idiomas, contexto, cuantizaciones ni uso previsto.
- Sin pipeline ni idiomas declarados: no se puede garantizar el comportamiento multilingue.
- Riesgo de alucinacion: al ser un modelo de menos de 1.000 millones de parametros y sin evaluaciones, el riesgo de generar contenido incorrecto es relevante, como en cualquier modelo de este tamano.
- Terminologia no estandar: "zils", "d3-lite" y "Super-7" no tienen definicion publica; implica que no es un modelo verificable por terceros sin acceso al proyecto del autor.
- Sin uso en produccion recomendado sin evaluacion propia: no hay evidencia de calidad ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el cumplimiento de las obligaciones de atribucion y la verificacion de dependencias (modelo base) recaen en el usuario.
- Sesgos: no disponibles; no se ha analizado el dataset de ajuste.
- Sin senales de comunidad: 0 descargas y 0 likes en la fecha de creacion, por lo que no existe retroalimentacion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zl4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
