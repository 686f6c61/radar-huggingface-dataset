# janniskirschner/mtds

## Resumen

`janniskirschner/mtds` es un repositorio de Hugging Face que agrupa varios modelos de lenguaje ajustados (fine-tuned) publicados como parte de un proyecto de investigacion. No se trata de un unico modelo, sino de una coleccion organizada en carpetas, donde cada carpeta corresponde a una ejecucion de entrenamiento identificada mediante un identificador opaco. El repositorio incluye un archivo `models.csv` en el codigo del proyecto que mapea cada identificador con su ejecucion de entrenamiento y con el modelo base utilizado.

Los modelos base empleados, segun la model card, son Qwen2.5 en sus variantes de 3B, 7B, 14B y 32B, Ministral-3 y Llama-3.1. Cada modelo conserva la licencia de su modelo base: licencia de investigacion de Qwen para Qwen2.5-3B, Apache-2.0 para Qwen2.5-7B/14B/32B y Ministral-3, y licencia Llama 3.1 para los modelos derivados de Llama-3.1. El repositorio tiene un tamano de 6209.2 GB, lo que refleja la acumulacion de multiples modelos y pesos en formato safetensors.

La relevancia de este repositorio es principalmente investigadora: permite reproducir y evaluar comparativamente distintos ajustes sobre modelos base de distintos tamanos y familias. No obstante, la ausencia de una model card detallada por modelo, de especificaciones de contexto o de datos de entrenamiento limita su uso directo en produccion sin consultar el repositorio de codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base: Qwen2.5, Ministral-3 o Llama-3.1) |
| Parametros totales | Variable segun el modelo base (3B, 7B, 14B, 32B en Qwen2.5; otros no disponibles) |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | per-model (cada modelo mantiene la licencia de su base: Qwen research licence, Apache-2.0 o Llama 3.1 licence) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos base utilizados: transformers decoder-only de las familias Qwen2.5, Ministral-3 y Llama-3.1. No se proporciona informacion sobre el proceso de ajuste: no se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT. Tampoco se describen innovaciones tecnicas especificas del ajuste.

La unica informacion disponible sobre el entrenamiento es que cada carpeta del repositorio corresponde a una ejecucion de entrenamiento concreta, identificada por un id opaco, y que el mapeo entre id, ejecucion y modelo base se encuentra en el archivo `models.csv` del repositorio de codigo del proyecto. Para conocer detalles del entrenamiento seria necesario consultar dicho repositorio.

## Capacidades

- Generacion de texto: heredada de los modelos base (Qwen2.5, Ministral-3, Llama-3.1).
- Razonamiento y matematicas: capacidades heredadas del modelo base, no verificadas en la informacion disponible.
- Generacion de codigo: capacidades heredadas del modelo base, no verificadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion comparativa de ajustes: el repositorio permite comparar el efecto de distintos ajustes sobre modelos base de diferentes familias y tamanos (Qwen2.5-3B/7B/14B/32B, Ministral-3, Llama-3.1), usando el mapeo de `models.csv` para identificar cada ejecucion.
- Investigacion academica reproducible: al publicar los pesos en safetensors y documentar la correspondencia con las ejecuciones de entrenamiento, facilita la reproduccion de experimentos por parte de terceros.
- Seleccion de modelo base para fine-tuning: los investigadores pueden inspeccionar los resultados de ajuste sobre distintos modelos base para decidir cual conviene emplear en su propio proyecto.
- Analisis de comportamiento por tamano: al incluir variantes de 3B a 32B de Qwen2.5, permite estudiar como escala el rendimiento del ajuste con el tamano del modelo.
- Integracion en pipelines de investigacion con `transformers`: la carga se realiza con `AutoModelForCausalLM.from_pretrained` indicando el `subfolder` correspondiente al id del modelo, lo que permite incorporarlo a scripts de evaluacion existentes.
- Estudio de licencias y restricciones: al conservar cada modelo la licencia de su base, el repositorio sirve para analizar implicaciones de licencia en modelos derivados de Qwen research, Apache-2.0 y Llama 3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base seleccionado (los modelos Qwen2.5 de 3B a 32B requieren desde aproximadamente 6-8 GB en cuantizacion de 4 bits hasta decenas de GB en precision completa, pero estos valores no se detallan en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; depende del submodelo elegido y de la cuantizacion aplicada.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForCausalLM.from_pretrained` y el parametro `subfolder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas que permitan comparar los modelos del repositorio con alternativas concretas.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, hiperparametros, contexto ni evaluaciones por modelo.
- Identificadores opacos: los nombres de carpeta no son descriptivos; es imprescindible consultar `models.csv` en el repositorio de codigo para saber que modelo base corresponde a cada uno.
- Licencias heterogeneas: cada modelo mantiene la licencia de su base, incluyendo la Qwen research licence (posiblemente restrictiva para uso comercial) y la Llama 3.1 licence (con condiciones especificas). Es necesario revisar cada licencia antes de un uso comercial.
- Riesgo de alucinacion: heredado de los modelos base; no se ha publicado informacion sobre mitigaciones aplicadas en el ajuste.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Tamano del repositorio: 6209.2 GB, lo que implica requisitos de almacenamiento muy elevados para descargar el conjunto completo; conviene descargar solo el subfolder necesario.
- Uso en produccion: sin benchmarks ni documentacion tecnica, no se recomienda su despliegue en produccion sin una evaluacion previa propia.

## Enlaces

- Hugging Face: https://huggingface.co/janniskirschner/mtds
