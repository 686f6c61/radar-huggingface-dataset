# 0x0xx/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario 0x0xx en Hugging Face. Se presenta como un modelo especializado para la arena `doc_parse-4b-general` de la plataforma Microtensor, un entorno de evaluación de modelos de lenguaje de pequeno tamano (SLM, small language model) orientado a tareas de parseo y extraccion de informacion de documentos. El modelo conserva la arquitectura y el tamano del modelo base, con 4.659.865.088 parametros segun los metadatos del Hub.

La relevancia de este modelo es limitada y muy especifica: se trata de una submission a una competicion o arena de evaluacion, no de un modelo de proposito general con documentacion extensa. La model card es minima y remite a los ficheros internos de entrenamiento (`training/recipe.json`) para conocer el metodo exacto, y a la ledger de la plataforma para consultar las puntuaciones. No se documentan idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion disponible.

El repositorio ocupa 9,3 GB y los pesos estan en formato safetensors. La licencia es `microtensor-submission`, con terminos enlazados a la web de Microtensor, lo que condiciona fuertemente su uso comercial. El modelo se carga mediante `AutoModelForImageTextToText`, lo que sugiere soporte de entradas multimodales (texto e imagen), aunque no se detalla el alcance de dicha capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.5-4B; tag `qwen3_5`) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (terminos en https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que el modelo deriva de Qwen/Qwen3.5-4B y que el tag del Hub lo clasifica como `qwen3_5`. El modelo se carga con `AutoModelForImageTextToText`, lo que indica que la clase de transformers esperada es la de modelos de texto e imagen, coherente con un modelo base multimodal. El numero de parametros (4.659.865.088) corresponde al tamano del checkpoint publicado.

En cuanto al entrenamiento, la model card indica que el metodo se documenta en `training/recipe.json` dentro del repositorio, y que el modelo se ha ajustado para la arena `doc_parse-4b-general`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). Toda la informacion sobre el procedimiento de entrenamiento queda remitida a los ficheros internos del repositorio, que la model card califica como registro requerido por los validadores y que no se puntua en la arena.

## Capacidades

- Generacion de texto y parseo de documentos: el modelo esta especializado en la tarea `doc_parse`, orientada a extraer y estructurar informacion a partir de documentos.
- Procesamiento de entradas de texto e imagen: la carga mediante `AutoModelForImageTextToText` sugiere capacidad para recibir imagenes ademas de texto, aunque no se detalla su alcance.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B: al ser un fine-tune, conserva las capacidades generales del base, si bien no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Extraccion de campos estructurados de facturas y albaranes: el modelo puede recibir el documento (texto o imagen) y devolver los campos clave en un formato estructurado, aprovechando su especializacion en `doc_parse`.
- Digitalizacion de formularios administrativos: convertir formularios escaneados en registros JSON o CSV para su volcado en bases de datos, reduciendo la intervencion manual.
- Procesamiento de contratos y documentos legales: identificar partes, fechas, clausulas y montos a partir de documentos largos, siempre que la longitud de contexto del modelo base lo permita (dato no confirmado).
- Pipeline de ingestion documental en empresas: integrar el modelo como paso de parseo dentro de un flujo ETL que recibe PDFs e imagenes y produce texto estructurado para etapas posteriores.
- Evaluacion comparativa en la arena Microtensor: usar el modelo como submission de referencia para medir su rendimiento frente a otros candidatos en la tarea `doc_parse-4b-general`.
- Prototipado de asistentes de back-office: construir demos de extraccion de datos de recibos, nominas o extractos bancarios en entornos de investigacion, dado su tamano moderado (4B) y su formato safetensors.
- Investigacion sobre fine-tuning de SLM multimodales: servir como caso de estudio de ajuste de un modelo base de 4B para una tarea concreta, consultando `training/recipe.json` para reproducir el metodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones se rellenan desde la ledger de Microtensor tras la primera epoca, pero no se incluyen valores en el repositorio ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.659.865.088 parametros, en precision completa (FP32) se requeririan aproximadamente 18,6 GB; en BF16/FP16, unos 9,3 GB (coincide con el tamano del repo); en cuantizacion de 8 bits, unos 4,7 GB; en 4 bits, unos 2,3 GB. Estas estimaciones son calculadas a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para BF16, una GPU con al menos 16 GB de VRAM (RTX 4090, A100 40 GB, H100). Para cuantizacion 4/8 bits, una RTX 3060 de 12 GB o superior podria ser suficiente.
- Cabe en consumer GPU: si, en configuraciones cuantizadas; en BF16 cabe en RTX 4090 y en GPUs de 16 GB o mas.
- Opciones de despliegue: al ser un modelo con clase `AutoModelForImageTextToText`, requiere un runtime que soporte modelos multimodales de transformers (vLLM, TGI o transformers con aceleracion). llama.cpp y Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4.659.865.088 | no disponible | microtensor-submission | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B (no confirmado) | no disponible | no disponible | Hugging Face |
| Alternativas de parseo documental de ~4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria. La unica comparacion fiable es con su modelo base, del que hereda arquitectura y capacidades generales, anadiendo la especializacion en `doc_parse`.

## Limitaciones y advertencias

- Documentacion minima: la model card no detalla idiomas, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de Microtensor; es imprescindible revisarlos antes de cualquier uso comercial.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores al parsear documentos, especialmente con entradas de baja calidad o fuera de distribucion.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base no auditado en esta ficha, pueden heredarse los del base.
- Limitaciones de contexto e idioma: no confirmadas; la ausencia de datos impide garantizar un rendimiento multilingue o con documentos muy largos.
- Es una submission de arena: su proposito principal es la evaluacion comparativa, no el despliegue en produccion; el autor no ofrece garantias de soporte ni mantenimiento.
- Sin descargas ni likes: el repositorio no tiene traccion en el Hub, lo que reduce la probabilidad de encontrar reportes de uso o incidencias resueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x0xx/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
