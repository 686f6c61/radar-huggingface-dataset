# lucasbert/retrieval-rc1

## Resumen

`lucasbert/retrieval-rc1` es un repositorio de codigo y pesos de inicializacion publicado por el usuario lucasbert bajo el nombre "Mixer for Retrieval". No se trata de un modelo preentrenado listo para produccion, sino de una implementacion compacta y personalizada en PyTorch de una arquitectura tipo Mixer orientada a tareas de recuperacion (retrieval). El propio autor lo describe como material para revision de codigo, pruebas de humo (smoke tests) y experimentos controlados de pequena escala.

El repositorio incluye un script `eval.py` como artefacto principal, un `config.json` con los ajustes de arquitectura generados, un `training_args.json` con la receta de experimento por defecto y un `model.safetensors` que constituye un checkpoint de inicializacion valido, pero que explicitamente no se presenta como un checkpoint entrenado ni evaluado en benchmarks. El recuento real de parametros en safetensors es de 33.088, un tamano muy reducido que confirma su caracter de prototipo.

La relevancia de esta ficha es acotada: sirve para que desarrolladores e investigadores identifiquen rapidamente que este repositorio no debe confundirse con un modelo de retrieval listo para usar. Su interes es fundamentalmente como punto de partida reproducible para experimentos propios, no como componente de un sistema en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixer (implementacion personalizada en PyTorch) |
| Parametros totales | 33.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicializacion) |

## Arquitectura y entrenamiento

La arquitectura declarada es "Mixer" con atencion estandar, fusion de bajo rango (low rank), activacion swish y normalizacion scalenorm. La escala indicada es "base". Se trata de una implementacion propia, no de un modelo basado en un transformer estandar de un framework conocido, por lo que las APIs genericas de carga automatica requieren un adaptador explicito antes de poder utilizarse.

En cuanto al entrenamiento, la receta por defecto incluida en el repositorio emplea el optimizador LAMB con un schedule coseno. El autor advierte de forma explicita que estos son valores de partida del script y no evidencia de una ejecucion completada. El checkpoint `model.safetensors` es una inicializacion valida para pruebas de humo, pero no ha sido entrenado ni auditado. No se dispone de informacion sobre volumen de tokens, composicion del dataset, ni sobre fases de RLHF o DPO; todos estos datos deben considerarse no disponibles.

## Capacidades

- No se declaran capacidades funcionales verificadas: el repositorio no incluye un checkpoint entrenado.
- Orientacion declarada a tareas de recuperacion (retrieval), segun el nombre y las etiquetas del repositorio.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas soportados.
- No se declaran modos especiales (thinking, vision, audio).

## Casos de uso

- Revision de codigo de una implementacion Mixer: el script `eval.py` y `config.json` permiten inspeccionar como se construye la arquitectura y como se define la receta de entrenamiento, util para equipos que quieran evaluar el diseno antes de adoptarlo.
- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicializacion permite verificar que el flujo de carga de pesos, forward pass y calculo de metricas funciona antes de invertir en un entrenamiento real.
- Experimentos controlados de retrieval a pequena escala: sirve como base para comparar variantes de fusion de bajo rango o de normalizacion frente a una linea base de capacidad equivalente.
- Reproduccion de recetas: `training_args.json` documenta los hiperparametros por defecto (LAMB, schedule coseno), lo que facilita replicar el experimento con los mismos valores y semillas.
- Evaluacion metodologica: el autor propone usar Flickr30k como primer conjunto de evaluacion, reportando la metrica de la tarea en al menos tres semillas y con una linea base de capacidad equivalente; el repositorio sirve como plantilla para ese protocolo.
- Formacion y docencia: por su tamano (33.088 parametros) y su simplicidad, es adecuado para explicar conceptos de arquitecturas Mixer y de evaluacion de retrieval en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclama ninguna puntuacion de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 33.088 parametros el checkpoint ocupa practicamente nada en memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama o TGI; al ser una implementacion personalizada, requiere el codigo del repositorio y un adaptador explicito para APIs genericas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria, y el repositorio no incluye linea base de capacidad equivalente ni resultados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` no ha sido entrenado; no debe usarse como modelo funcional de retrieval.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, segun el propio autor.
- No se declaran sesgos conocidos, pero tampoco se ha realizado ninguna evaluacion al respecto.
- Riesgo de alucinacion no evaluado: al no existir un modelo entrenado, no aplica en el estado actual, pero tampoco hay garantias para futuros checkpoints.
- No se especifican idiomas soportados ni limitaciones de contexto.
- Licencia BSD-3-Clause: permite uso comercial con atribucion, pero el autor advierte de revisar por separado los terminos de los datos de origen cuando se use con datasets externos.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse de forma separada de los valores por defecto aqui incluidos.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lucasbert/retrieval-rc1
