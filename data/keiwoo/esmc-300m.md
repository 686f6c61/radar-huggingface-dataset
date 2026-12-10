# keiwoo/ESMC-300M

## Resumen

ESMC-300M es un modelo de embeddings de proteinas basado en la familia ESMC (EvolutionaryScale Modeling Cambrian), desarrollado originalmente por EvolutionaryScale y distribuido en el Hub por el usuario keiwoo. Esta ficha concreta corresponde a una revision fijada del modelo base `biohub/ESMC-300M`, empleada como componente en el pipeline del proyecto `keiwoo/HLA2Pep`, orientado a la prediccion de presentacion de peptidos por moleculas HLA. El modelo resuelve el problema de representar secuencias de aminoacidos como vectores densos utiles para tareas downstream de biologia computacional.

Tecnicamente se trata de un transformer de proteinas con aproximadamente 333 millones de parametros (332.997.184 segun los pesos en safetensors), almacenado en formato safetensors y con un tamano de repositorio de 1,3 GB. No es un modelo generativo de texto: su proposito es producir representaciones (embeddings) de secuencias proteicas que alimentan clasificadores, buscadores de similitud o modelos de prediccion estructural y funcional.

Su relevancia actual radica en que los modelos de lenguaje de proteinas de escala media como este ofrecen un equilibrio entre calidad de representacion y coste de inferencia, lo que los hace adecuados para pipelines de bioinformatica que necesitan procesar grandes volumenes de secuencias. Esta revision concreta es relevante para quienes quieran reproducir exactamente los resultados del proyecto HLA2Pep, ya que fija un commit especifico del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de proteinas (familia ESMC, ESM Cambrian) |
| Parametros totales | 332.997.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de esta revision mas alla de su pertenencia a la familia ESMC. Por la denominacion y el tamano (unos 333 millones de parametros), se corresponde con el modelo de escala 300M de la familia ESM Cambrian, que emplea una arquitectura transformer entrenada sobre secuencias de proteinas. Los detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO (no aplicable en el sentido habitual de modelos de lenguaje) o innovaciones tecnicas concretas no estan disponibles en la informacion proporcionada.

Esta ficha concreta es una revision fijada (commit `a59b831785f907e96e6a246b1d142bfb76df31ee`) del modelo `biohub/ESMC-300M`, publicada por el usuario keiwoo para garantizar la reproducibilidad del pipeline HLA2Pep. No se documentan cambios ni ajustes respecto al modelo base; se trata de una copia de referencia.

## Capacidades

- Generacion de embeddings de secuencias de proteinas para tareas downstream.
- Representacion de secuencias de aminoacidos en espacio vectorial, util para similitud, clasificacion y regresion sobre proteinas.
- Uso como extractor de caracteristicas congelado en pipelines de aprendizaje supervisado (por ejemplo, prediccion de union peptido-HLA).
- Soporte de tool calling / function calling: no disponible (no es un modelo conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prediccion de presentacion de peptidos por HLA: el modelo se usa como codificador de secuencias en el pipeline HLA2Pep, generando embeddings que alimentan un clasificador de union peptido-MHC. Es adecuado porque captura dependencias contextuales entre residuos que los metodos basados en motivos no recogen.
- Anotacion funcional de proteinas: extraer embeddings de secuencias desconocidas y entrenar un clasificador ligero sobre familias funcionales o localizaciones subcelulares.
- Busqueda de similitud proteica: indexar embeddings de un proteoma de referencia y recuperar vecinos mas cercanos para secuencias query, como alternativa o complemento a BLAST.
- Prediccion de propiedades fisicoquimicas: usar los embeddings como entrada a modelos de regresion para estabilidad termica, solubilidad o puntos de mutacion.
- Priorizacion de variantes: representar variantes missense y comparar sus embeddings con la secuencia wild-type para priorizar variantes de efecto probable.
- Filtrado en pipelines de diseno de proteinas: puntuar candidatos generados por modelos generativos mediante la distancia de sus embeddings a una referencia funcional.
- Reproduccion de experimentos publicados: al fijar una revision concreta, permite replicar exactamente los resultados de HLA2Pep y otros trabajos que dependan de este commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en precision completa (fp32) para los pesos; en fp16 alrededor de 0,7 GB, mas memoria para activaciones segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100, H100 o RTX 4090 para procesar grandes volumenes de secuencias con alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para lotes reducidos.
- Opciones de despliegue: al ser un modelo de embeddings, se integra mediante la libreria `transformers` de Hugging Face o `fair-esm`/ESM; no esta pensado para servidores de inferencia conversacional como vLLM o TGI, aunque puede servirse con un wrapper propio (FastAPI, TorchServe) o exportarse a ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keiwoo/ESMC-300M (esta ficha) | 332.997.184 | no disponible | apache-2.0 | Hugging Face |
| biohub/ESMC-300M (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| ESM-2 650M (Meta) | 650M | 1024 residuos (tipico) | no disponible | Hugging Face |
| ESM-2 150M (Meta) | 150M | 1024 residuos (tipico) | no disponible | Hugging Face |

Los datos de la fila del modelo base y de los ESM-2 son de referencia general y no proceden de la informacion proporcionada; verifiquense antes de usarlos en produccion. No se dispone de comparativas de rendimiento publicadas para esta revision concreta.

## Limitaciones y advertencias

- Modelo de embeddings de proteinas: no genera texto ni mantiene conversaciones; cualquier uso como modelo de lenguaje seria incorrecto.
- No se documentan sesgos especificos, pero al entrenarse sobre bases de datos de proteinas puede heredar el sesgo hacia organismos y familias sobrerrepresentadas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir representaciones poco fiables para proteinas muy alejadas de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la longitud maxima de secuencia no esta documentada en la informacion disponible; secuencias muy largas pueden requerir truncamiento o segmentacion.
- Licencia apache-2.0: permite uso comercial y modificacion, pero conviene verificar la licencia del modelo base `biohub/ESMC-300M` y los terminos de EvolutionaryScale para los pesos originales.
- Repositorio con muy baja adopcion (38 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad; para produccion es preferible usar el modelo base oficial salvo que se requiera exactamente esta revision.
- Al ser una copia de una revision concreta, no recibira actualizaciones ni correcciones del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keiwoo/ESMC-300M
- Proyecto HLA2Pep: https://huggingface.co/keiwoo/HLA2Pep
- Modelo base: https://huggingface.co/biohub/ESMC-300M
