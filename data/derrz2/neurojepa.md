# derrz2/NeuroJEPA

## Resumen

NeuroJEPA es un conjunto de checkpoints de encoders preentrenados para señales de resonancia magnetica funcional (fMRI), publicados por el usuario derrz2 en Hugging Face bajo el marco de un estudio de escalado titulado "A Scaling Study for fMRI Foundation Models". El modelo se distribuye en formato safetensors y esta etiquetado con las categorias `fmri` y `safetensors`, lo que indica que su proposito es procesar y representar datos de neuroimagen funcional.

El repositorio incluye cinco variantes de encoder con tamanos que van desde 2,65 millones hasta 75,05 millones de parametros, cada una asociada a un numero de epoca concreto (63, 299 o 399 segun la variante). El tamano total del repositorio es de aproximadamente 0,7 GB. La relevancia de este tipo de modelos radica en el creciente interes por los foundation models aplicados a neurociencia, donde encoders preentrenados sobre grandes volumenes de datos fMRI pueden servir como base para tareas downstream como clasificacion de estados cognitivos, decodificacion de senales o analisis de conectividad cerebral.

No obstante, la informacion disponible en la model card es muy limitada: no se especifican la arquitectura interna, los datos de entrenamiento, la licencia ni los idiomas o modalidades exactas soportadas. Esta ficha se limita a reflejar los datos disponibles y marca explicitamente como "no disponible" todo aquello que no ha sido publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (encoder preentrenado para fMRI; la model card no detalla la arquitectura interna) |
| Parametros totales | 2,65M / 10,42M / 23,29M / 41,28M / 75,05M (cinco variantes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de "pretrained fMRI encoder checkpoints" procedentes de un estudio de escalado ("A Scaling Study for fMRI Foundation Models"). No se proporciona informacion sobre el tipo de arquitectura (transformer, SSM, hibrida, etc.), el numero de tokens o volumenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO.

Los cinco checkpoints publicados corresponden a diferentes tamanos de encoder y epocas de entrenamiento: 2,65M (epoca 63), 10,42M (epoca 299), 23,29M (epoca 399), 41,28M (epoca 399) y 75,05M (epoca 399). Esta progresion sugiere un barrido de escalado en el que se entrenaron modelos de distinto tamano hasta convergencia o hasta un numero fijo de epocas, pero no se detallan hiperparametros, funcion de perdida ni innovaciones tecnicas concretas.

## Capacidades

- Codificacion de senales fMRI: el modelo esta disenado para procesar datos de resonancia magnetica funcional y generar representaciones (embeddings) de los mismos.
- Uso como encoder preentrenado: los checkpoints estan pensados para ser utilizados como base en tareas downstream de neuroimagen, presumiblemente mediante fine-tuning o extraccion de caracteristicas.
- Escalado de capacidad: la disponibilidad de cinco tamanos permite seleccionar el equilibrio entre capacidad de representacion y coste computacional.
- Generacion de texto, codigo, matematicas, vision general, tool calling, agentes y capacidades multilingues: no disponibles segun la informacion publicada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Clasificacion de estados cognitivos a partir de fMRI: los encoders pueden extraerse como caracteristicas de volumenes fMRI y alimentar un clasificador ligero para distinguir tareas o condiciones experimentales. La variante de 75,05M seria la mas adecuada cuando se prioriza capacidad de representacion.
- Decodificacion de senales cerebrales: el encoder puede utilizarse como base para modelos de decodificacion que reconstruyan estimulos o predicen respuestas a partir de patrones de activacion, aprovechando el preentrenamiento sobre datos fMRI.
- Analisis de conectividad funcional: las representaciones generadas por el encoder pueden emplearse para estimar matrices de conectividad o similitud entre regiones cerebrales en estudios de neurociencia.
- Investigacion en foundation models para neuroimagen: el estudio de escalado asociado permite comparar el rendimiento de encoders de distinto tamano (2,65M a 75,05M) en tareas downstream, lo que resulta util para disenar experimentos de escalado.
- Preentrenamiento y fine-tuning en pipelines de investigacion: los checkpoints en safetensors pueden cargarse con bibliotecas estandar de PyTorch/Hugging Face y ajustarse sobre datasets especificos de un laboratorio.
- Seleccion de modelo segun recursos: la variante de 2,65M es adecuada para entornos con recursos limitados o para prototipado rapido, mientras que la de 75,05M se orienta a escenarios donde el coste computacional no es restrictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa basada en el numero de parametros en precision FP32, la variante de 2,65M requeriria aproximadamente 11 MB y la de 75,05M aproximadamente 300 MB solo para los pesos; en FP16 o BF16 las cifras se reducirian a la mitad. Estas estimaciones son calculos derivados del tamano, no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por el tamano de los modelos, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente para inferencia, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: si, previsiblemente, dado que el mayor checkpoint tiene 75,05M de parametros; no obstante, no se ha publicado confirmacion.
- Opciones de despliegue: no se especifican. Al estar en formato safetensors, son compatibles con bibliotecas de PyTorch y con el ecosistema de Hugging Face, pero no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a encoders de fMRI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a modelos comparables de encoders fMRI ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento ni posibles sesgos demograficos o de adquisicion.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero no se dispone de informacion sobre la fidelidad de las representaciones.
- Limitaciones de contexto o idioma: no disponibles. Al tratarse de un encoder de senales fMRI, la nocion de contexto textual o idioma no es directamente aplicable, pero no se especifica nada al respecto.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede asumirse ningun permiso de uso comercial sin consultar al autor.
- Caveats para produccion: la model card es minima; no hay documentacion sobre preprocesado requerido de las senales fMRI, normalizacion, formato de entrada esperado ni metricas de validacion. El numero de descargas y likes es 0, lo que indica que el repositorio no ha sido validado por la comunidad. El identificador de fecha de creacion (2026-12-04) es posterior a la fecha habitual de publicacion, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/derrz2/NeuroJEPA
- Checkpoints referenciados en la model card (rutas relativas dentro del repo):
  - checkpoints/neurojepa-2m-epoch63.safetensors
  - checkpoints/neurojepa-10m-epoch299.safetensors
  - checkpoints/neurojepa-23m-epoch399.safetensors
  - checkpoints/neurojepa-41m-epoch399.safetensors
  - checkpoints/neurojepa-75m-epoch399.safetensors
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
