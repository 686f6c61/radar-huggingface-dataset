# mradermacher/NuExtract-2.0-2B-INV-V2-GGUF

## Resumen

NuExtract-2.0-2B-INV-V2-GGUF es la version cuantizada en formato GGUF del modelo NuExtract-2.0-2B-INV-V2, desarrollado originalmente por NhatNam214 y convertido a GGUF por mradermacher. Se trata de un modelo especializado en extraccion de informacion estructurada a partir de documentos, con un total de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y capacidad multimodal, segun se deduce de la presencia de ficheros mmproj en el repositorio.

El modelo base fue entrenado mediante supervised fine-tuning (SFT) usando la libreria TRL, tal y como indican las etiquetas generated_from_trainer, sft y trl. Su proposito principal es la extraccion de datos estructurados (JSON) a partir de texto y posiblemente imagenes de documentos, una tarea critica en pipelines de procesamiento documental automatizado.

Esta version GGUF es relevante porque permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, con cuantizaciones que van desde Q2_K (0,8 GB) hasta f16 (3,2 GB), facilitando el despliegue local sin necesidad de GPUs de datacenter. La fecha de creacion del repositorio es el 17 de septiembre de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica la variante concreta) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Las etiquetas indican que fue entrenado mediante supervised fine-tuning (SFT) con la libreria TRL, lo que sugiere un proceso de ajuste supervisado sobre un modelo preentrenado. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La presencia de ficheros mmproj (multi-modal projector) en el repositorio GGUF indica que el modelo incorpora capacidades multimodales, probablemente vision-lenguaje, orientadas a la extraccion de informacion a partir de imagenes de documentos. El nombre "INV-V2" sugiere una version iterativa del modelo, aunque no se detalla que cambios introduce respecto a versiones anteriores.

## Capacidades

- Extraccion de informacion estructurada: el modelo esta especializado en convertir texto (y potencialmente imagenes de documentos) en JSON estructurado segun un esquema proporcionado.
- Procesamiento multimodal: la presencia de ficheros mmproj indica soporte para entrada de imagenes, probablemente para extraccion desde documentos escaneados o fotografias.
- Generacion de texto conversacional: la etiqueta "conversational" sugiere capacidad de mantener dialogos multi-turno.
- Fine-tuning supervisado: entrenado con SFT, lo que lo orienta a seguir instrucciones concretas de extraccion.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo puede recibir la imagen o el texto de una factura y devolver un JSON con campos como importe, fecha, emisor y conceptos, gracias a su especializacion en extraccion estructurada y su soporte multimodal.
- Procesamiento de curriculos: integrado en un pipeline de RRHH, el modelo puede extraer nombre, experiencia, formacion y habilidades de CV en formato PDF o imagen, devolviendo un JSON normalizado listo para base de datos.
- Digitalizacion de formularios medicos: a partir de documentos escaneados, el modelo extrae campos estructurados (diagnostico, medicacion, dosis) reduciendo la introduccion manual de datos en entornos clinicos.
- Enriquecimiento de bases de datos documentales: en un sistema de gestion documental, el modelo procesa lotes de documentos y genera metadatos estructurados que alimentan indices de busqueda y sistemas de recuperacion.
- Extraccion de clausulas contractuales: despachos juridicos pueden usar el modelo para identificar y estructurar clausulas clave (plazos, penalizaciones, partes) de contratos en texto, agilizando la revision.
- Procesamiento local en el borde: gracias a las cuantizaciones Q4_K_S (1,0 GB) y Q4_K_M (1,1 GB), el modelo puede desplegarse en portatiles o dispositivos con recursos limitados para extraccion de datos sin conexion, preservando la privacidad de los documentos.
- Automatizacion de onboarding documental: en una plataforma SaaS, el modelo extrae informacion de documentos de identidad y comprobantes para validar usuarios, usando su capacidad de procesar imagenes y devolver JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB con Q2_K, 1,0-1,1 GB con Q4_K_S/Q4_K_M, 1,7 GB con Q8_0 y 3,2 GB con f16. Los ficheros mmproj anaden 0,8 GB (Q8_0) o 1,4 GB (f16) si se usa la via multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4; para f16 se recomienda al menos 6 GB. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) e incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; al tratarse de un modelo de 1,5B parametros, se espera una latencia baja en hardware consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| NuExtract-2.0-2B-INV-V2-GGUF | 1,54B | no disponible | Si (mmproj) | no disponible | GGUF |
| NuExtract-2.0-2B-INV-V2 (base) | 1,54B | no disponible | Si | no disponible | safetensors |
| Alternativas de extraccion estructurada de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no especificada: al no indicarse la licencia, no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON de salida, especialmente con documentos de baja calidad o esquemas complejos; se recomienda validacion posterior.
- Contexto limitado: no se especifica la longitud de contexto, lo que impide garantizar el procesamiento de documentos muy largos.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad de extraccion; se recomienda Q4_K_M o superior para tareas de extraccion precisa.
- Modelo pequeno: con 1,5B parametros, su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores; esta disenado para tareas acotadas de extraccion.
- Repositorio con pocas descargas (41) y sin likes: senal de que el modelo no ha sido ampliamente validado por la comunidad.
- Fecha de actualizacion futura (2026-12-06): el metadato de actualizacion es posterior a la fecha actual, lo que puede indicar un error en el registro o una programacion; conviene verificar la integridad de los ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NuExtract-2.0-2B-INV-V2-GGUF
- Modelo base: https://huggingface.co/NhatNam214/NuExtract-2.0-2B-INV-V2
- Pagina de overview del cuantizador: https://hf.tst.eu/model#NuExtract-2.0-2B-INV-V2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
