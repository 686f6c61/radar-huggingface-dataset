# gzli929/inkling2-looped-lens-weights

## Resumen

`gzli929/inkling2-looped-lens-weights` es un repositorio de pesos entrenados (no un modelo generativo) publicado por el usuario gzli929 para el Looped Lens Challenge asociado a `thinkingmachines/Inkling-2-Mini`. Contiene un unico fichero `iter2_rollout_infonce.safetensors` (0,1 GB) que implementa una "lens" de interpretabilidad mecanistica: un modulo que proyecta estados internos de un modelo base hacia un espacio donde las representaciones son comparables mediante similitud coseno.

El artefacto combina un rollout Coda de 1 token con emparejamiento de visitas, un mezclador de estados de bloque AttnRes aprendido y un MLP de cuello de botella residual, entrenados con InfoNCE simetrico y perdida coseno centrada sobre activaciones sinteticas de prosa, QA y multimodal. Su relevancia es acotada: sirve como componente de analisis de circuitos y representaciones, no como modelo para generar texto, codigo o atender usuarios.

El repositorio no incluye pipeline, idiomas declarados ni documentacion sobre el modelo base, por lo que la ficha se limita a lo que la model card y los metadatos permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lens de interpretabilidad: rollout Coda de 1 token con emparejamiento de visitas, mezclador de estados de bloque AttnRes aprendido y MLP de cuello de botella residual |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`iter2_rollout_infonce.safetensors`) |

## Arquitectura y entrenamiento

La model card describe el modulo como una lens de interpretabilidad mecanistica compuesta por tres piezas: un rollout Coda de 1 token con emparejamiento de visitas (visit-matched), un mezclador de estados de bloque AttnRes aprendido y un MLP de cuello de botella residual. El entrenamiento utiliza InfoNCE simetrico junto con una perdida coseno centrada, aplicada sobre activaciones sinteticas procedentes de prosa, QA y datos multimodales.

No se especifica el numero de parametros, la dimension de las representaciones, el numero de capas del modelo base ni el volumen de datos sinteticos empleados. Tampoco se documenta si hubo fases de ajuste fino adicionales, validacion o ablaciones. El nombre del fichero (`iter2_rollout_infonce`) sugiere una segunda iteracion del pipeline de entrenamiento, pero no hay detalle publico sobre la iteracion 1 ni sobre los criterios de seleccion del checkpoint.

## Capacidades

- Proyeccion de estados internos de `thinkingmachines/Inkling-2-Mini` hacia un espacio de comparacion basado en similitud coseno.
- Rollout Coda de 1 token con emparejamiento de visitas para alinear representaciones entre pasos del calculo.
- Mezcla aprendida de estados de bloque AttnRes.
- Reduccion de dimensionalidad mediante un MLP de cuello de botella residual.
- Entrenamiento con objetivo contrastivo (InfoNCE simetrico) y perdida coseno centrada.
- No es un modelo generativo: no se documenta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No se documenta soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de circuitos en `Inkling-2-Mini`: usar la lens para proyectar activaciones de capas intermedias y comparar representaciones entre prompts, detectando cambios de direccion en el espacio latente.
- Deteccion de representaciones compartidas entre dominios: gracias al entrenamiento sobre activaciones sinteticas de prosa, QA y multimodal, la lens puede emplearse para medir si dos entradas de distinta modalidad ocupan regiones proximas del espacio proyectado.
- Investigacion de mecanismos de copia y recuperacion: el rollout Coda de 1 token con emparejamiento de visitas permite seguir la propagacion de informacion token a token en tareas de copia controlada.
- Validacion de hipotesis sobre atencion residual: el mezclador AttnRes aprendido puede inspeccionarse para estudiar como se combinan estados de bloque en el modelo base.
- Reproduccion de experimentos del Looped Lens Challenge: el repositorio publica los pesos de la iteracion 2 para que terceros reproduzcan las metricas del reto con el mismo checkpoint.
- Base para ablaciones de objetivos contrastivos: investigadores que quieran comparar InfoNCE simetrico frente a otras perdidas pueden reentrenar el modulo partiendo de esta configuracion y arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB en disco (fichero safetensors), lo que sugiere que la lens cabe holgadamente en cualquier GPU consumer, pero no se documenta el modelo base sobre el que se aplica.
- GPU recomendadas: no disponible. La inferencia de la lens por si sola no requiere GPU dedicada; la del modelo base `Inkling-2-Mini` depende de sus propios requisitos, no publicados en esta informacion.
- Cabe en GPU consumer: previsiblemente si para la lens (0,1 GB de pesos), aunque no hay confirmacion explicita.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modulo de interpretabilidad, su uso tipico seria via scripts de PyTorch/safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (lenses de interpretabilidad para el Looped Lens Challenge) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para generacion de texto, codigo, atencion al cliente ni tareas de razonamiento.
- La model card no documenta el modelo base sobre el que opera; sin `thinkingmachines/Inkling-2-Mini` la lens carece de utilidad.
- No se especifican dimensiones, numero de parametros ni hiperparametros, lo que dificulta la reproducibilidad completa.
- El entrenamiento se realizo sobre activaciones sinteticas de prosa, QA y multimodal; el comportamiento fuera de esa distribucion no esta documentado.
- Riesgo de sobreajuste a la distribucion sintetica y de resultados no transferibles a activaciones reales de produccion.
- Licencia MIT: permite uso comercial y modificacion con atribucion y sin garantia; no hay restricciones adicionales documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por terceros.
- No se documentan sesgos, idiomas soportados ni evaluaciones de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gzli929/inkling2-looped-lens-weights
- Modelo base referenciado en la model card: `thinkingmachines/Inkling-2-Mini` (no se proporciona URL directa en la informacion disponible)
