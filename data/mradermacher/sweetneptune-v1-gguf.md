# mradermacher/SweetNeptune-v1-GGUF

## Resumen

SweetNeptune-v1-GGUF es la distribucion en formato GGUF del modelo SweetNeptune-v1, un modelo de lenguaje conversacional de 2.533.539.840 parametros (aproximadamente 2,5 mil millones) desarrollado originalmente por KiwiHere y cuantizado por mradermacher. Se trata de un modelo derivado de la familia Granite (segun las etiquetas de la model card) y marcado como "abliterated", es decir, una variante en la que se ha aplicado la tecnica de abliteration para eliminar el direccionamiento de rechazo en el espacio de activaciones, lo que habitualmente reduce las negativas del modelo a responder determinadas peticiones.

La relevancia de esta ficha concreta reside en su empaquetado: mradermacher ofrece una bateria completa de cuantizaciones GGUF estaticas (desde Q2_K de 1,1 GB hasta f16 de 5,2 GB), lo que permite ejecutar un modelo de 2,5 mil millones de parametros en hardware de consumo modesto, incluidas GPUs con 4-8 GB de VRAM o incluso CPU. El modelo base esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La informacion disponible sobre el modelo base es muy limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks. La model card del repositorio GGUF se limita a listar las cuantizaciones proporcionadas y a remitir a la documentacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de la familia Granite, segun etiquetas; detalles no disponibles) |
| Parametros totales | 2.533.539.840 (aprox. 2,5 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base SweetNeptune-v1. Las etiquetas del repositorio indican que deriva de la familia Granite y que ha sido sometido a abliteration, una tecnica que identifica la direccion en el espacio de activaciones asociada al rechazo de peticiones y la proyecta fuera, de modo que el modelo deja de mostrar el comportamiento de negativa aprendido durante el ajuste. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El trabajo de cuantizacion realizado por mradermacher corresponde a cuantizaciones estaticas (no ponderadas ni con imatrix, segun indica el propio autor), generadas con el formato GGUF version 2 y conversion de tipo hf. El autor senala que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Modelo de tipo "abliterated": presenta una reduccion del comportamiento de rechazo respecto al modelo base, lo que afecta a la forma en que responde a peticiones sensibles.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (1,6 GB) el modelo cabe en GPUs de consumo de 4 GB o menos, lo que permite montar un chatbot de pruebas en un portatil sin depender de servicios en la nube.
- Experimentacion con tecnicas de abliteration: investigadores interesados en estudiar el efecto de la eliminacion del direccionamiento de rechazo pueden comparar esta variante con el modelo base Granite original en tareas de evaluacion de sesgos y seguridad.
- Despliegue en entornos con recursos muy limitados: las cuantizaciones Q2_K (1,1 GB) y Q3_K_S (1,2 GB) permiten ejecucion en CPU o en dispositivos de borde con memoria reducida, a costa de una perdida de calidad notable.
- Generacion de texto en ingles para tareas de reescritura, resumen o continuacion creativa en aplicaciones de escritorio, usando llama.cpp u Ollama como backend.
- Fine-tuning ligero sobre la version f16 o Q8_0: la licencia Apache 2.0 y el tamano reducido facilitan adaptaciones con LoRA en una sola GPU de 16-24 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta con un unico modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K), 1,6 GB (Q4_K_M), 2,2 GB (Q6_K), 2,8 GB (Q8_0) y 5,2 GB (f16), sin contar el espacio para el contexto KV cache.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para las cuantizaciones Q4 y superiores; RTX 3060, RTX 4060, RTX 4090 o superiores para margen holgado. Para f16 se recomienda una GPU con 8 GB o mas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 4 GB o mas con las cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SweetNeptune-v1-GGUF | 2,5 mil millones | no disponible | Apache 2.0 | GGUF | Variante abliterated de Granite |
| Granite 3.0 2B (IBM) | 2 mil millones | 128k (segun documentacion publica de IBM) | Apache 2.0 | safetensors, GGUF | Modelo base de referencia de la familia |
| Qwen2.5 3B | 3 mil millones | 32k (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Alternativa multilingue de tamano similar |

Nota: los datos de contexto y rendimiento de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La abliteration elimina el direccionamiento de rechazo, lo que puede provocar que el modelo genere contenido que el modelo base rechazaria; no es adecuado para aplicaciones en produccion sin filtros de seguridad externos.
- Riesgo de alucinacion propio de un modelo de 2,5 mil millones de parametros: la capacidad de razonamiento y de verificacion factica es limitada en comparacion con modelos de mayor tamano.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.
- Las cuantizaciones Q2_K y Q3_K_S conllevan una perdida de calidad significativa; el autor recomienda Q4_K_M o superiores para uso general.
- La licencia Apache 2.0 del repositorio GGUF se hereda del modelo base; conviene verificar que el modelo original KiwiHere/SweetNeptune-v1 mantiene la misma licencia y que la abliteration no introduce obligaciones adicionales.
- No hay resultados de benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas de forma objetiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SweetNeptune-v1-GGUF
- Modelo base: https://huggingface.co/KiwiHere/SweetNeptune-v1
- Pagina de descargas del autor: https://hf.tst.eu/model#SweetNeptune-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
