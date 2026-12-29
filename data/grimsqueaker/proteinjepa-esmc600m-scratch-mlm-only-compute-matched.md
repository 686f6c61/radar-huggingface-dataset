# GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched

## Resumen

ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched es un modelo de lenguaje de proteinas entrenado desde cero (pesos aleatorios) sobre UniRef50 por el autor GrimSqueaker, dentro de la coleccion ProteinJEPA. Es concretamente un control experimental de solo MLM (masked language modeling) con presupuesto de computo equiparable al modelo principal MLM + JEPA, que predice aminoacidos en el 20 % de las posiciones. El objetivo es aislar el efecto de la prediccion en espacio latente (JEPA) frente a un entrenamiento MLM puro de coste similar.

La arquitectura se apoya en ESM++ (implementacion de ESM-C), con 575.036.992 parametros totales segun los metadatos del Hub y una representacion por residuo de 1.152 dimensiones. El checkpoint tiene un pipeline de tipo `fill-mask` y se usa tanto para completar aminoacidos enmascarados como para extraer embeddings de proteina promediando las representaciones de residuo. La relevancia actual radica en que el preprint y el articulo asociado (ICLR 2027) proponen ProteinJEPA como complemento a la prediccion enmascarada, y este checkpoint proporciona el punto de referencia cuantitativo para medir esa contribucion.

El modelo tiene un uso muy escaso en el Hub (50 descargas, 0 likes) y su licencia es mixta con un aviso adicional de Cambrian, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM++ (ESM-C), implementacion `custom_code` |
| Parametros totales | 575.036.992 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de secuencias de proteinas, no de texto) |
| Licencia | other / mixed-upstream (incluye aviso Cambrian no comercial) |
| Formato de pesos | safetensors (repo de 2,3 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer tipo ESM++ entrenado desde pesos aleatorios sobre UniRef50 durante 83.070 actualizaciones (semilla 42). El objetivo de entrenamiento es MLM puro, con enmascaramiento del 20 % de las posiciones de la secuencia de aminoacidos. Este checkpoint es un control de solo MLM que emplea un 17 % mas de actualizaciones que la variante MLM + JEPA para aproximar su coste computacional, y comparte sus primeras 56.800 actualizaciones con el control de 71.000 pasos.

La innovacion central del proyecto no esta en este checkpoint concreto, sino en la comparacion frente a la variante MLM + JEPA: la prediccion en espacio latente se evalua frente a la prediccion directa de aminoacidos mantenida como linea base. El codigo necesario es el de ESM++ (`Synthyra/ESMplusplus_large`), ejecutado a una revision fijada, y el ejemplo de la model card recomienda `attn_implementation="eager"` y `trust_remote_code=True` sobre Transformers 5.5.0.

## Capacidades

- Prediccion de aminoacidos enmascarados (`fill-mask`) sobre secuencias de proteinas.
- Extraccion de embeddings por residuo (1.152 dimensiones) y de embedding de proteina por promedio simple.
- Representaciones de secuencia para tareas downstream de recuperacion y clasificacion estructural (evaluado en SCOPe-40 con recall@1).
- Generacion de token enmascarado integrada en la API de transformers via `AutoModelForMaskedLM`.
- Entrenado sobre UniRef50, por lo que las representaciones estan orientadas a proteinas; no es un modelo multilingue de texto.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Recuperacion de homologos y busqueda estructural: usar el embedding de proteina (promedio de residuos) como vector de busqueda en un indice vectorial para recuperar proteinas con plegamiento similar; el recall@1 del 35,1 % en SCOPe-40 indica que funciona como recuperador pero con margen de mejora.
- Anotacion funcional por transferencia: anotar proteinas no caracterizadas a partir de sus vecinos mas cercanos en el espacio de embeddings.
- Ingenieria de proteinas asistida por MLM: enmascarar posiciones concretas de una secuencia y muestrear aminoacidos plausibles como sugerencias para mutagénesis dirigida.
- Referencia de ablacion en investigacion: reproducir el punto de control de solo MLM con el mismo presupuesto de computo para evaluar el beneficio de la prediccion latente (JEPA) en ProteinJEPA.
- Filtrado de calidad de secuencias en pipelines de metagenomica: detectar secuencias atipicas por baja verosimilitud (pseudo-log-likelihood) o por desviacion respecto a las representaciones de UniRef50.
- Representaciones para clasificadores aguas abajo: congelar el modelo y entrenar cabezas de clasificacion ligera para prediccion de localizacion subcelular o de familias de enzimas.
- Extraccion de features en entornos de investigacion con Transformers 5.5.0 y `trust_remote_code` para integrar el modelo en notebooks y pruebas de concepto.

## Benchmarks y rendimiento

Unico resultado publicado en la informacion disponible:

| Benchmark | Este modelo | Variante MLM + JEPA |
|---|---|---|
| SCOPe-40 recall@1 | 35,1 % | 43,9 % |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo de 575 M de parametros en precision de 32 bits: en torno a 2,3 GB de VRAM para los pesos, mas el estado de activaciones segun longitud de secuencia.
- En FP16/BF16 los pesos ocupan aproximadamente 1,2 GB, lo que caben con holgura en GPU consumer como RTX 4090, RTX 3090 o incluso RTX 4080/4070 Ti con secuencias moderadas.
- No hay datos publicados de cuantizacion ni de formato GGUF para este checkpoint, por lo que llama.cpp y Ollama no estan confirmados como opciones de despliegue.
- Despliegue recomendado: transformers 5.5.0 con `trust_remote_code=True`, codigo ESM++ fijado a revision, y `attn_implementation="eager"`.
- No se han publicado datos de latencia ni throughput.
- No se dispone de informacion sobre soporte en vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SCOPe-40 recall@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched | 575 M | no disponible | 35,1 % | mixed-upstream | Hub (50 descargas) |
| ProteinJEPA-ESMC600M-scratch-MLM-JEPA | no disponible | no disponible | 43,9 % | mixed-upstream | Hub, misma coleccion |
| ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched | no disponible | no disponible | no disponible | mixed-upstream | Hub, misma coleccion |
| ESM++ (Synthyra/ESMplusplus_large) | no disponible | no disponible | no disponible | MIT upstream | Hub |

La comparativa directa relevante es con la variante MLM + JEPA del mismo proyecto, que obtiene 8,8 puntos porcentuales mas de recall@1. No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un control experimental de investigacion, no un modelo afinado para produccion; los embedings son genericos y no supervisados.
- Cantidad de descargas muy baja (50) y sin validacion de la comunidad, por lo que no hay evidencia practica de robustez.
- Licencia `other` / mixed-upstream con aviso Cambrian: se debe revisar el archivo `NOTICE.txt` antes de cualquier uso comercial, ya que el aviso upstream es no comercial.
- Pseudo-log-likelihood y probabilidades de aminoacido no calibradas para umbrales automaticos; riesgo de falsos positivos al interpretar puntuaciones.
- No hay informacion sobre longitud de contexto soportada, por lo que no se pueden recomendar secuencias largas sin pruebas previas.
- El modelo es de secuencias de proteinas, no de texto: no soporta idiomas, dialogo ni instrucciones.
- Requiere `trust_remote_code=True` y una revision concreta del codigo; esto implica ejecutar codigo remoto no auditado en el pipeline.
- Riesgo de sobreinterpretar sus resultados: el recall@1 del 35,1 % indica una capacidad de recuperacion sensiblemente inferior a la variante con prediccion latente.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched)
- [Licencia](https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched/blob/main/LICENSE)
- [Aviso Cambrian](https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-compute-matched/blob/main/NOTICE.txt)
- [Coleccion ProteinJEPA](https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d)
- [Variante MLM + JEPA](https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA)
- [Variante MLM only step-matched](https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched)
- [Preprint en arXiv](https://arxiv.org/abs/2605.07554)
- [Articulo ICLR 2027 en OpenReview](https://openreview.net/forum?id=Y5mutDGK8R)
- [ESM++ (Synthyra/ESMplusplus_large)](https://huggingface.co/Synthyra/ESMplusplus_large)
