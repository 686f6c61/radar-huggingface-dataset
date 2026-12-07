# keiwoo/ESMC-300M

## Resumen

ESMC-300M es un modelo de lenguaje de proteinas desarrollado originalmente por Biohub (Chan Zuckerberg Initiative) y publicado en Hugging Face. Esta ficha concreta, `keiwoo/ESMC-300M`, es un espejo (mirror) de una revision especifica del modelo base `biohub/ESMC-300M`, fijada al commit `a59b831785f907e96e6a246b1d142bfb76df31ee`, que el autor utilizo como componente en su proyecto `keiwoo/HLA2Pep`, orientado a la prediccion de peptidos presentados por HLA.

El modelo pertenece a la familia ESMC (ESM Cambrian), la sucesora de la familia ESM-2 de Meta, y esta disenado para generar representaciones (embeddings) de secuencias de aminoacidos. Con aproximadamente 333 millones de parametros, se situa en el rango medio de la familia y esta pensado para tareas downstream de biologia computacional: prediccion de estructura, clasificacion de variantes, diseno de proteinas y, en este caso concreto, modelado de interacciones peptido-MHC.

Es relevante porque ofrece una licencia Apache 2.0 completamente permisiva (a diferencia de las restricciones de uso de algunas versiones de ESM-2), lo que facilita su integracion en pipelines comerciales de descubrimiento de farmacos y biotecnologia. El repositorio ocupa 1,3 GB y contiene unicamente pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM (encoder de proteinas), familia ESMC |
| Parametros totales | 332.997.184 (~333 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMC es la evolucion de la familia ESM de Meta AI, desarrollada por Biohub. La arquitectura es un transformer encoder (estilo BERT) adaptado a secuencias de aminoacidos, con tokenizacion a nivel de residuo. El modelo se entrena de forma auto-supervisada sobre grandes bases de datos de secuencias proteicas (UniRef y similares), mediante objetivos de enmascaramiento de residuos. La familia ESMC se entrena sobre un corpus de secuencias mas amplio y diverso que ESM-2, con mejoras en la representacion de proteinas remotamente relacionadas.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado o RLHF. La model card del espejo es minima y solo indica la revision concreta utilizada. El modelo base `biohub/ESMC-300M` es la fuente autorizada para esos detalles.

## Capacidades

- Generacion de embeddings de alta calidad para secuencias de proteinas, utiles como features en tareas downstream.
- Prediccion de propiedades estructurales y funcionales a partir de la secuencia (via probing o fine-tuning).
- Clasificacion de variantes y prediccion de efectos de mutaciones.
- Modelado de interacciones peptido-proteina (uso demostrado en HLA2Pep para presentacion de peptidos por HLA).
- No soporta tool calling ni function calling: es un modelo de representacion, no un LLM conversacional.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM de texto.
- No tiene capacidades multilingues en lenguaje natural; su "lenguaje" es el alfabeto de aminoacidos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de presentacion de peptidos por HLA: el modelo genera embeddings de peptidos que se combinan con representaciones del alelo HLA para predecir la afinidad de union, tal como se hace en el proyecto HLA2Pep que motiva este espejo.
- Anotacion funcional de proteinas: usar los embeddings como entrada a clasificadores ligeros para asignar familias o funciones a secuencias no caracterizadas.
- Prediccion de efectos de variantes missense: comparar embeddings de la secuencia wild-type y mutante para estimar patogenicidad, un flujo habitual en genomica clinica.
- Filtrado en pipelines de diseno de proteinas: puntuar candidatos generados por modelos generativos antes de sintesis experimental, reduciendo coste de validacion.
- Busqueda de homologos remotos: emplear las representaciones para recuperar proteinas estructuralmente similares con baja identidad de secuencia.
- Extraccion de features para modelos de estructura: alimentar cabezas de prediccion de contacto o distancia en pipelines tipo AlphaFold-lite.
- Investigacion en inmunologia computacional: modelar repertorios de peptidos y su interaccion con el sistema inmune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas; para datos de rendimiento del modelo base habria que consultar la documentacion de `biohub/ESMC-300M`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,3 GB de pesos mas activaciones; en la practica, 2-3 GB para secuencias de longitud moderada.
- En bf16/fp16: ~0,7 GB de pesos; inferencia holgada en GPUs consumer.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.); tambien en CPU para lotes pequenos.
- GPU recomendadas para produccion: A100, H100 o L40S para alto throughput por lotes; RTX 4090 para desarrollo.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime; no es compatible con vLLM ni llama.cpp porque no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keiwoo/ESMC-300M (este) | 333 M | no disponible | Apache 2.0 | Hugging Face |
| biohub/ESMC-300M | 333 M | no disponible | Apache 2.0 | Hugging Face |
| facebook/esm2_t12_35M_UR50D | 35 M | 1024 residuos | MIT | Hugging Face |
| facebook/esm2_t33_650M_UR50D | 650 M | 1024 residuos | MIT | Hugging Face |

La comparativa con ESM-2 es la mas directa por tratarse de la generacion anterior de la misma linea. ESMC-300M ocupa un punto intermedio de tamano entre las variantes pequenas y grandes de ESM-2, con la ventaja de una licencia Apache 2.0 mas permisiva que la de algunas versiones de ESM-2 con restricciones de uso comercial.

## Limitaciones y advertencias

- Es un espejo de una revision concreta del modelo base; no incorpora mejoras posteriores ni correcciones que Biohub pueda publicar en `biohub/ESMC-300M`.
- La model card es minima: no documenta sesgos, datos de entrenamiento ni limitaciones especificas.
- Riesgo de alucinacion en sentido figurado: los embeddings pueden producir predicciones erroneas si se usan fuera del dominio de entrenamiento (proteinas muy divergentes, peptidos no naturales).
- No es un modelo generativo de texto: no debe usarse como LLM ni para tareas de lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y las condiciones de los datos de entrenamiento originales.
- Para produccion, se recomienda usar el modelo base oficial en lugar de este espejo, salvo que se necesite reproducibilidad exacta del commit referenciado.
- No hay garantias de mantenimiento ni soporte por parte del autor del espejo.

## Enlaces

- Repositorio del espejo: https://huggingface.co/keiwoo/ESMC-300M
- Modelo base: https://huggingface.co/biohub/ESMC-300M
- Proyecto que lo utiliza: https://huggingface.co/keiwoo/HLA2Pep
