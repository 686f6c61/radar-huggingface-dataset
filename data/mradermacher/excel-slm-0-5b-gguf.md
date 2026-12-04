# mradermacher/excel-slm-0.5b-GGUF

## Resumen

Excel-SLM-0.5b es un modelo de lenguaje pequeno (SLM) especializado en la generacion de formulas y operaciones para hojas de calculo, desarrollado originalmente por el usuario propenster y cuantizado a formato GGUF por mradermacher. El modelo parte de una base de 0,5 mil millones de parametros (494.032.768 exactamente) y ha sido ajustado mediante LoRA sobre el dataset Sheetpedia_xlsx, un corpus de hojas de calculo en formato Excel. Su proposito es resolver la tarea de traduccion de lenguaje natural a formulas (nl2formula) en el contexto de hojas de calculo.

La relevancia de este modelo radica en su especializacion vertical y su reducido tamano, que lo hacen desplegable en hardware modesto, incluso en CPU, gracias a las cuantizaciones GGUF que van desde 0,4 GB (Q2_K) hasta 1,1 GB (f16). No obstante, se trata de un modelo experimental con cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados, y con una licencia que remite a una seccion no especificada del repositorio original.

La ficha se centra en la version GGUF producida por mradermacher, que facilita el uso del modelo mediante llama.cpp y herramientas compatibles, y que constituye el unico artefacto disponible publicamente en el repositorio referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un modelo base de 0,5B, ajustada con LoRA; detalles no disponibles) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other (remite a "see-license-section"; condiciones no especificadas) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 5,4 GB |
| Dataset de ajuste | tianzl66/Sheetpedia_xlsx |
| Modelo base | propenster/excel-slm-0.5b |
| Metodo de ajuste | LoRA (segun tags: unsloth, lora) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 494 millones de parametros, derivado de un modelo base de 0,5B (propenster/excel-slm-0.5b) y ajustado mediante LoRA, segun indican las etiquetas del repositorio (unsloth, lora). El ajuste se realizo sobre el dataset tianzl66/Sheetpedia_xlsx, compuesto por hojas de calculo en formato Excel, orientado a la tarea de traduccion de lenguaje natural a formulas (nl2formula). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no reside en la arquitectura, sino en la especializacion: el modelo esta enfocado en un dominio estrecho (hojas de calculo) y se distribuye en cuantizaciones GGUF estaticas que abarcan desde 0,4 GB hasta 1,1 GB, lo que permite su despliegue en entornos con recursos limitados. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de formulas para hojas de calculo a partir de descripciones en lenguaje natural (nl2formula).
- Generacion de texto conversacional (el repositorio incluye la etiqueta "conversational").
- Procesamiento de instrucciones en ingles exclusivamente.
- Especializacion en el dominio de Excel y hojas de calculo.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue (solo ingles).
- No se ha documentado vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia en la creacion de formulas de Excel: el usuario describe en ingles lo que quiere calcular (por ejemplo, sumar un rango condicionado) y el modelo genera la formula correspondiente, aprovechando su ajuste especifico sobre Sheetpedia_xlsx.
- Automatizacion de plantillas de hojas de calculo: integrado en un script que recibe descripciones de columnas y genera formulas para rellenar celdas, reduciendo el trabajo manual en la construccion de plantillas.
- Educacion y formacion: como herramienta de apoyo para ensenar formulas de Excel, generando ejemplos a partir de explicaciones en lenguaje natural.
- Preprocesamiento en pipelines de datos: generacion de formulas de transformacion para hojas de calculo antes de su carga en sistemas de analisis, con la ventaja de su reducido tamano (0,4-0,6 GB en cuantizaciones habituales).
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, puede ejecutarse en portatiles o contenedores sin GPU para tareas de generacion de formulas en lote.
- Prototipado rapido de asistentes de hoja de calculo: gracias a su formato GGUF y a su compatibilidad con llama.cpp, sirve para validar ideas de producto antes de invertir en modelos mayores.
- Filtrado o clasificacion de consultas sobre hojas de calculo: el modelo puede generar respuestas conversacionales breves en ingles sobre el dominio, util como componente en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB para cuantizaciones Q2_K a Q5_K_M; 0,6 GB para Q6_K y Q8_0; 1,1 GB para f16. El modelo completo en safetensors ocupa alrededor de 1 GB (494M parametros a 16 bits).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles; por el tamano reducido, se espera una latencia baja en hardware moderno, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| excel-slm-0.5b-GGUF (este) | 494M | no disponible | Formulas de Excel (nl2formula) | other (ver licencia) | GGUF en HF |
| Modelos generales de 0,5B (p. ej. Qwen2.5-0.5B, SmolLM-360M) | 360M-500M | 32K (Qwen2.5) / no disponible | Proposito general | Apache 2.0 / otras | Multiples formatos |
| Modelos especializados en codigo de menor tamano | variable | variable | Codigo general | variable | variable |

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y disponibilidad; los modelos generales de tamano similar ofrecen mayor cobertura de tareas pero no estan especializados en formulas de Excel.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en produccion.
- Sin benchmarks publicados: no se puede verificar su calidad en la tarea nl2formula frente a alternativas.
- Solo soporta ingles; no se ha documentado capacidad multilingue.
- Licencia "other" que remite a una seccion no especificada ("see-license-section"); es imprescindible revisar el repositorio original (propenster/excel-slm-0.5b) antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, especialmente en formulas complejas o fuera del dominio de Sheetpedia_xlsx.
- Longitud de contexto no documentada; puede ser insuficiente para hojas de calculo grandes o descripciones extensas.
- Entrenado sobre un unico dataset (tianzl66/Sheetpedia_xlsx); posible sesgo hacia los patrones de ese corpus y escasa generalizacion a otras convenciones de hojas de calculo.
- El ajuste mediante LoRA sobre una base de 0,5B limita la capacidad de razonamiento complejo.
- No se ha documentado soporte de tool calling ni de agentes, lo que restringe su integracion en pipelines automatizados avanzados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/excel-slm-0.5b-GGUF
- Modelo base: https://huggingface.co/propenster/excel-slm-0.5b
- Dataset de ajuste: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#excel-slm-0.5b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
