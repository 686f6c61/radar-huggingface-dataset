# narainad/qwen3-gst-tax-adapter

## Resumen

`narainad/qwen3-gst-tax-adapter` es un adaptador publicado en Hugging Face por el usuario narainad, derivado de la familia Qwen3 y orientado, por su nombre, a tareas de fiscalidad del GST (Goods and Services Tax, el impuesto sobre bienes y servicios de India y otros mercados). El repositorio contiene pesos en safetensors y GGUF, con 1.720.574.976 parametros totales segun los metadatos de safetensors, lo que situa el modelo base en el rango de aproximadamente 1,7 mil millones de parametros, coherente con la variante Qwen3-1.7B. El tamano del repositorio es de 1,9 GB.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, licencia, idiomas, evaluacion ni uso previsto. El autor no ha documentado el proceso de adaptacion, el dataset fiscal empleado ni las restricciones de uso. Con 18 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de baja traccion y sin validacion comunitaria.

Por tanto, esta ficha describe lo que puede inferirse de los metadatos tecnicos y del nombre del repositorio, y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no cubre. Cualquier evaluacion en produccion exige una validacion propia del adaptador y de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del modelo base Qwen3; no confirmada en la model card) |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repositorio incluye pesos GGUF, lo que sugiere cuantizaciones tipo Q4/Q5/Q8 sin confirmar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Libreria | transformers |
| Pipeline declarado | no disponible |
| Etiquetas | transformers, safetensors, gguf, arxiv:1910.09700, endpoints_compatible, region:us, conversational |
| Tamano del repositorio | 1,9 GB |
| Descargas / likes | 18 / 0 |
| Fechas | creado 2026-08-27, actualizado 2026-10-11 |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura en la model card. Por el identificador del repositorio y el recuento de parametros (1,72 mil millones), el modelo base mas probable es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 de Alibaba. El sufijo "adapter" sugiere una adaptacion de bajo rango (LoRA o similar) o un fine-tuning parcial sobre ese base, pero ni el tipo de adaptador, ni el rango, ni si los pesos publicados son deltas o del modelo fusionado estan documentados.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset fiscal, la existencia de RLHF/DPO ni hiperparametros. La etiqueta `arxiv:1910.09700` corresponde a Lacoste et al. (2019) sobre estimacion de emisiones de carbono y aparece en la plantilla por defecto de Hugging Face, no como referencia tecnica del modelo. No debe interpretarse como paper asociado.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` indica un uso previsto de dialogo multi-turno, presumiblemente en el dominio fiscal del GST.
- Razonamiento y respuesta sobre normativa fiscal: capacidad inferida del nombre del repositorio; no verificada ni documentada.
- Codigo y matematicas: heredadas potencialmente del modelo base Qwen3, sin confirmacion en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio GST sugiere ingles e hindi, pero no se confirma.
- Modo thinking: no disponible.
- Vision o audio: no disponible; no se declaran.

## Casos de uso

- Consulta de normativa GST en un asistente interno: el adaptador podria responder preguntas sobre tipos impositivos, exenciones y plazos de declaracion, siempre que se valide su exactitud contra la normativa vigente antes de exponerlo a usuarios.
- Clasificacion de transacciones y asignacion de tipos de GST: uso como componente de un pipeline que etiquete lineas de factura con la categoria fiscal correspondiente, con revision humana en los casos de baja confianza.
- Generacion de borradores de respuestas a requerimientos: redaccion asistida de contestaciones a notificaciones tributarias, con el modelo como primer borrador y validacion por un especialista.
- Extraccion y resumen de documentacion fiscal: sintesis de circulares y notas departamentales para alimentar una base de conocimiento interna.
- Soporte a desarrolladores de software fiscal: ayuda en la generacion de fragmentos de codigo para validacion de identificadores GSTIN o calculo de importes con impuestos, sujeto a pruebas unitarias propias.
- Prototipado de chatbots para portales de cumplimiento tributario: dado su tamano reducido, permite desplegar una demo en una unica GPU consumer antes de invertir en un modelo mayor.
- Filtrado y preetiquetado en anotacion de datasets fiscales: uso como modelo auxiliar para proponer etiquetas que luego revisan anotadores humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; presupuesto practico de 5-6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB de pesos, con un presupuesto practico de 3-4 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF): en torno a 1,1-1,3 GB de pesos, con un presupuesto practico de 2-3 GB.
- GPU consumer: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB en cuantizacion de 4 u 8 bits.
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para este tamano; resultan utiles para servir muchas instancias concurrentes.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, llama.cpp u Ollama a partir de los GGUF del repositorio, vLLM y TGI para servicio con batching. La etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| narainad/qwen3-gst-tax-adapter | 1,72 mil millones | no disponible | no disponible | Hugging Face, safetensors y GGUF | Adaptador de dominio fiscal sin documentar |
| Qwen3-1.7B (modelo base probable) | 1,7 mil millones | no disponible en esta ficha | Apache 2.0 (segun la familia Qwen3; verificar en el repo oficial) | Hugging Face, ampliamente distribuido | Base generalista, sin especializacion fiscal |
| Llama 3.2 1B | 1,24 mil millones | 128.000 tokens (segun documentacion de Meta) | Licencia comunitaria Llama 3.2 | Hugging Face, Ollama | Alternativa generalista de tamano comparable |
| Gemma 2 2B | 2,6 mil millones | 8.192 tokens (segun documentacion de Google) | Gemma Terms of Use | Hugging Face, Ollama | Alternativa generalista algo mayor |

La comparacion con el modelo base y con alternativas generalistas es orientativa: no hay datos de evaluacion del adaptador que permitan afirmar que mejora a su base en tareas fiscales.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, sesgos, evaluacion ni uso previsto; no es posible auditar el adaptador.
- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Riesgo elevado de alucinacion en materia fiscal: un modelo de 1,7 mil millones de parametros puede generar tipos, plazos o referencias normativas plausibles pero incorrectas; toda salida requiere verificacion contra la norma vigente.
- Ambito geografico ambiguo: "GST" puede referirse a India, Australia, Canada, Singapur o Nueva Zelanda; el autor no especifica la jurisdiccion, lo que invalida el uso cruzado sin comprobacion.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en lenguas distintas del ingles.
- Contexto no declarado: se desconoce la ventana efectiva; no planificar conversaciones largas sin medirla.
- Traccion minima: 18 descargas y 0 likes implican ausencia de validacion por terceros; no hay evidencia de calidad.
- Fecha de creacion futura en los metadatos (2026-08-27): conviene tratar las marcas temporales con escepticismo y priorizar la revision del contenido real del repositorio.
- Pesos GGUF sin ficha de cuantizacion: se desconoce que niveles se han generado y con que herramienta, lo que afecta a la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/narainad/qwen3-gst-tax-adapter
- Referencia citada en la etiqueta arxiv (plantilla de emisiones, no paper del modelo): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML mencionada en la plantilla: https://mlco2.github.io/impact
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
