# mradermacher/LongWriter-llama3.1-8b-abliterated-GGUF

## Resumen

LongWriter-llama3.1-8b-abliterated-GGUF es la version cuantizada en formato GGUF del modelo wangrongsheng/LongWriter-llama3.1-8b-abliterated, un ajuste fino del Llama 3.1 de 8.000 millones de parametros orientado a la generacion de texto largo. Las cuantizaciones han sido producidas por mradermacher, un conocido repositorio de conversion a GGUF para su uso con llama.cpp y ecosistemas compatibles (Ollama, LM Studio, text-generation-webui).

El modelo original parte de LongWriter (proyecto orientado a superar el limite habitual de unos 2.000 tokens en la generacion de texto de los modelos base) y le aplica una tecnica de "abliterated", es decir, una modificacion de pesos que elimina la direccion de rechazo del modelo para reducir las negativas a ciertas peticiones. El resultado es un modelo de 8B con ventana de contexto heredada de Llama 3.1 (128.000 tokens nominales) y foco en generacion de textos extensos, aunque sin filtros de seguridad efectivos.

Su relevancia practica es doble: por un lado, ofrece una alternativa ejecutable en hardware de consumo para tareas de escritura larga; por otro, la combinacion de generacion extendida y abliteration plantea riesgos serios de uso indebido y de calidad que deben considerarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1 8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens nominales (heredada de Llama 3.1; no verificada tras el ajuste) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en); el Llama 3.1 base soporta mas idiomas, pero la model card solo declara ingles |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 71,8 GB con todas las variantes); el modelo base original usa safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atencion por grupos (GQA), activacion SwiGLU y normalizacion RMSNorm. Sobre esa base, el proyecto LongWriter (Wang et al., 2024) aplica un ajuste fino supervisado (SFT) con datos de escritura larga para permitir salidas de miles de palabras coherentes; tecnicamente, el modelo base se entrena con el objetivo LoRA que amplia el limite de longitud de generacion, y las instrucciones permiten indicar explicitamente la longitud deseada ("write 5000 words").

No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO o RLAIF. Tampoco hay detalles sobre el procedimiento exacto de abliteration aplicado por wangrongsheng (habitualmente se identifica la direccion de rechazo en los pesos y se proyecta ortogonalmente para eliminarla). No se mencionan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto extenso: al disponer de prompt de longitud, puede producir textos de miles de palabras en una sola completitud (capacidad clave de LongWriter).
- Generacion de texto general, resumen y reescritura de documentos largos.
- Razonamiento basico y escritura creativa de longitud media y larga.
- Siguiendo Llama 3.1 de base, soporte potencial de tool calling y function calling, aunque no esta verificado tras el ajuste LongWriter ni documentado en esta ficha.
- Soporte potencial de agentes y razonamiento multi-paso heredado de Llama 3.1, no verificado.
- Capacidades multilingues limitadas: la model card indica solo ingles; el Llama 3.1 original tiene soporte oficial de 8 idiomas, pero el ajuste puede degradar idiomas distintos del ingles.
- Reduccion significativa de rechazos (abliteration): la principal diferencia respecto al modelo original, que puede ser tanto una funcionalidad indeseada como un riesgo de seguridad.

## Casos de uso

- Generacion de articulos y contenidos editoriales de gran longitud: indicando una longitud objetivo en el prompt, el modelo puede generar capitulos o documentos completos sin encadenar multiples llamadas, gracias a su mecanismo de extension de longitud de generacion.
- Creacion de libros blancos y documentacion tecnica extensa: util para redactar informes de decenas de paginas a partir de un esquema, reduciendo la necesidad de pipelines de "continuar generacion".
- Redaccion de guiones y narrativa (capitulos de novela, guiones largos): el foco en generacion larga permite producir secciones de miles de palabras con coherencia estructural, si bien la calidad depende de la evaluacion del usuario.
- Generacion de contenido sin filtros de seguridad discutibles: la abliteration permite escribir ficcion con temas sensibles o contenido adulto que otros modelos rechazan. Advertencia: esta capacidad conlleva riesgo legal y de reputacion y no es recomendable para productos comerciales.
- Evaluacion de tecnicas de abliteration y comparativas de seguridad: investigadores pueden medir el impacto de la eliminacion de rechazos sobre calidad y alineacion frente al LongWriter original.
- Prototipado local de asistentes de escritura en hardware de consumo: las cuantizaciones Q4_K_M (5 GB) permiten ejecutarlo en tarjetas graficas de 8 GB o portatiles, util para demostrar productos sin infraestructura cloud.
- Pruebas de pipeline de inferencia GGUF: sirve como modelo de referencia en pruebas de llama.cpp, Ollama o text-generation-webui con un modelo de 8B de generacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del archivo mas overhead de contexto y KV cache): Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. Con contexto de 128k tokens el KV cache anade decenas de GB adicionales, por lo que el contexto completo exige offload o cuantizacion del KV cache.
- GPU recomendadas: para cuantizaciones Q4 y menores, qualquer GPU de 8 GB o mas (RTX 3060 8GB, RTX 4060 8GB, RTX 4070, RTX 4090). Para Q8_0 o f16 se recomienda 12-16 GB (RTX 4060 Ti 16GB, RTX 4090 24GB, A10G, L4, A100 40GB si se necesita contexto largo).
- Cabe en GPU de consumo: si, con Q4_K_M o Q5 y contexto moderado; Q8_0 cabe en tarjetas de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; tambien vLLM y TGI tras convertir o cargando el modelo base en safetensors (no se distribuye en este repo).
- Latencia y throughput estimados: no disponibles. En una RTX 4090 con Q4_K_M, un modelo 8B suele situarse en el orden de decenas de tokens por segundo, pero no hay mediciones publicadas para esta cuantizacion concreta.
- Tamanos por encima de Q4_K_M (~5 GB) pueden funcionar en CPU con offload parcial, a costa de latencia muy alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongWriter-llama3.1-8b-abliterated-GGUF (este) | 8,03 B | 128k nominal | Sin benchmarks publicados | No disponible | Hugging Face (mradermacher) |
| LongWriter-llama3.1-8b (original, sin abliterar) | 8,03 B | 128k nominal | Sin benchmarks publicados en la informacion disponible; el paper de LongWriter reporta mejoras en generacion >10k palabras | No disponible en la informacion (probablemente Llama 3.1 Community) | Hugging Face (proyecto LongWriter) |
| Llama 3.1 8B Instruct | 8,03 B | 128k | MMLU ~68,4; HumanEval ~62,2 (cifras publicadas por Meta) | Llama 3.1 Community License | Hugging Face, repos oficiales |
| Mistral 7B Instruct v0.3 | 7,24 B | 32k | MMLU ~60,1 (cifras publicadas) | Apache 2.0 | Hugging Face |

La comparativa de rendimiento de LongWriter frente a Llama 3.1 8B Instruct no esta disponible en la informacion proporcionada; la ventaja principal de LongWriter es la longitud de generacion, no necesariamente el rendimiento estándar en benchmarks.

## Limitaciones y advertencias

- Alucinacion: como modelo generativo de 8B, puede producir hechos inexactos, especialmente en textos extensos; el foco en longitud puede aumentar el riesgo de divagacion.
- Abliteration: la eliminacion de la direccion de rechazo puede degradar la coherencia, aumentar la toxicidad y permitir contenido dañino o ilegal; no es un modelo seguro para productos orientados al consumidor sin moderacion externa.
- Licencia no especificada en el repo GGUF: el modelo base deriva de Llama 3.1 (licencia Community de Meta) y del proyecto LongWriter (licencia no disponible en esta informacion); verificar la licencia del modelo base antes de cualquier uso comercial.
- Idioma: la model card declara solo ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y puede ser pobre.
- Contexto: los 128k tokens nominales corresponden a Llama 3.1 sin garantia de que el ajuste LongWriter los mantenga; la eficacia real a contextos muy largos no esta verificada.
- Cuantizaciones bajas (Q2_K, Q3_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Gran consumo de VRAM y disco: el repo completo ocupa 71,8 GB; descargar solo el archivo necesario segun la cuantizacion elegida.
- El modelo no esta ajustado para seguir instrucciones criticas de seguridad ("no generes X") tras la abliteration; no debe usarse en ese rol.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LongWriter-llama3.1-8b-abliterated-GGUF
- Repositorio con cuantizaciones ponderadas/imatrix (i1): https://huggingface.co/mradermacher/LongWriter-llama3.1-8b-abliterated-i1-GGUF
- Modelo base abliterado: https://huggingface.co/wangrongsheng/LongWriter-llama3.1-8b-abliterated
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#LongWriter-llama3.1-8b-abliterated-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Ideas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web del proyecto LongWriter: no disponible en la informacion proporcionada
