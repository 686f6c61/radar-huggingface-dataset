# adpretko/celerity-504m-8k-103b-rd0p8-ild

## Resumen

Celerity 504M 8K es un checkpoint experimental de un modelo de lenguaje de 504 millones de parametros con una ventana de contexto de 8.000 tokens, publicado por el usuario adpretko en Hugging Face. Segun el identificador del repositorio y la model card, el modelo fue entrenado sobre un conjunto de datos de 103B tokens ("103b") y utiliza un esquema de regularizacion denominado "RD 0.8_ild", donde los valores ILD indican probabilidades maximas de dropout.

El checkpoint corresponde a la iteracion `checkpoint_18608.mdl` de un experimento cuyo codigo requiere `trust_remote_code=True`, lo que indica una implementacion de arquitectura personalizada (etiqueta `custom_code`, framework `pytorch` y el identificador `celerity`). Los pesos se han convertido a bfloat16 para inferencia y el repositorio ocupa aproximadamente 1,0 GB.

Su relevancia es limitada y de tipo experimental: no presenta licencia declarada, no especifica idiomas soportados ni pipeline, y no incluye resultados de benchmarks ni documentacion sobre la composicion del dataset. Resulta util para quien quiera reproducir o inspeccionar el experimento de entrenamiento concreto, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado (etiqueta `celerity`, `custom_code`); tipo exacto no disponible |
| Parametros totales | ~504 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.000 tokens (segun el nombre del modelo, "8k") |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (.mdl convertidos a bfloat16); tamano del repo ~1,0 GB |

## Arquitectura y entrenamiento

La informacion disponible es minima. El modelo pertenece a una familia experimental denominada "celerity", identificada en Hugging Face con las etiquetas `celerity` y `custom_code`, y requiere `trust_remote_code=True` para cargarse, lo que implica que la arquitectura no es una clase estandar de `transformers` sino codigo propio del autor. No se detalla si se trata de un transformer denso, un MoE o una arquitectura hibrida.

Segun la model card, el experimento se identifica como `cp_504_msl8k_103b/rd_0.8_ild_cbcore2.6.0`: un modelo de 504M con longitud de secuencia maxima (msl) de 8k entrenado sobre 103B tokens. El entrenamiento uso "RD 0.8_ild", donde el 0.8 corresponde a una tasa de dropout maxima (posiblemente atencion/representacion) y "ild" designa un esquema de dropout intermedio entre capas. No se reportan detalles sobre la composicion del dataset, el proceso de tokenizacion, ni si se aplico RLHF, DPO o ajuste por instrucciones. El checkpoint final es `checkpoint_18608.mdl`, y la conversion se realizo con la revision del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. Hay un archivo `training_provenance.json` que, segun la model card, contiene los detalles del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva (inferencia con `model.eval()` y `trust_remote_code=True`).
- Ventana de contexto de 8.000 tokens segun la denominacion del modelo.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue ni modo "thinking".

## Casos de uso

- Investigacion de rehabilitacion de arquitecturas: el modelo sirve para estudiar el efecto de los esquemas de dropout "RD 0.8" e "ild" en modelos de 504M, comparando checkpoints intermedios del mismo experimento.
- Reproduccion de experimentos: con el identificador de experimento (`cp_504_msl8k_103b/rd_0.8_ild_cbcore2.6.0`) y `training_provenance.json`, un equipo puede verificar resultados y reentrenar el modelo desde cero.
- Pruebas de conversion y cuantizacion: al estar disponible en bfloat16 y ~1,0 GB, es un candidato manejable para probar conversiones a GGUF u otros formatos antes de aplicarlas a modelos mayores.
- Inferencia local de bajo coste: con ~504M de parametros cabe en GPUs de consumo, util para validar pipelines de generacion de texto en entornos de desarrollo.
- Evaluacion de codigo personalizado: permite auditar y probar el codigo `celerity` bajo `trust_remote_code=True`, que es un requisito de seguridad relevante antes de adoptar la familia completa.
- Comparativas de contexto largo: su ventana de 8k permite probar degradacion con secuencias largas en un modelo pequeno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,0 GB para los pesos en bfloat16 (~504M parametros a 2 bytes); sumando estados de la atencion para 8k de contexto, se puede estimar un rango de 1,2 a 2 GB segun implementacion, aunque no hay datos oficiales.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos ~2 GB de VRAM disponible deberia poder cargar los pesos (por ejemplo, RTX 3060/4060/4090, A10, L4). GPUs de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, siempre que la implementacion personalizada no añada overhead excesivo.
- Opciones de despliegue: no constan. Al requerir `trust_remote_code=True` y estar en bfloat16, las opciones estandar (vLLM, llama.cpp, Ollama, TGI) no son directamente aplicables sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de arquitectura detallada ni benchmarks que permitan comparar con alternativas de ~500M parametros.

## Limitaciones y advertencias

- Licencia no disponible: no debe usarse en produccion ni comercialmente hasta que el autor publique terminos (o el repo concreto indique que es de codigo abierto).
- Requiere `trust_remote_code=True`: ejecutar codigo arbitrario del autor supone un riesgo de seguridad que debe auditarse antes de cargar el modelo.
- Modelo experimental: el identificador de experimento (`rd_0.8_ild_cbcore2.6.0`) y la referencia a `checkpoint_18608.mdl` indican que se trata de una iteracion de investigacion, no de un release estable.
- Sin benchmarks ni evaluaciones: no hay evidencia de calidad linguistica, razonamiento o seguridad.
- Sin informacion sobre idiomas ni dataset: imposible evaluar sesgos, cobertura linguistica o contaminacion de datos.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; sin evaluaciones publicadas no se puede acotar.
- Registro minimo en Hugging Face (0 descargas, 0 likes): sin comunidad que haya validado el funcionamiento.
- No apto para tareas de produccion sin validacion exhaustiva previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p8-ild
- No se han encontrado enlaces adicionales (paper, blog, demo, repo de codigo) en la informacion disponible.
