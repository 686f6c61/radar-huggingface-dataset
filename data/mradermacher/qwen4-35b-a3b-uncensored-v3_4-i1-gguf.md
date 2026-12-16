# mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF es la version cuantizada en formato GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4, un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4. El trabajo de cuantizacion lo firma mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar conversiones GGUF de modelos populares con tecnicas de cuantizacion ponderada por imatrix. El modelo base tiene 56.376.690.560 parametros totales segun los metadatos del Hub, y la nomenclatura "35B-A3B" indica que se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

La relevancia de esta publicacion radica en que ofrece el modelo en un formato directamente ejecutable con llama.cpp, Ollama o cualquier runtime compatible con GGUF, con un abanico amplio de niveles de cuantizacion que van desde 20,1 GB (i1-IQ1_S) hasta 51,8 GB (i1-Q6_K). Esto permite desplegar el modelo en hardware de consumo o en servidores con GPU de gama alta segun el compromiso calidad/tamano deseado. La model card indica que se trata de un modelo de vision, por lo que los ficheros mmproj, si existen, se alojan en el repositorio estatico asociado. La licencia declarada es Apache 2.0 y el idioma listado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura "35B-A3B" |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | ~3.000 millones (inferido de "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas por imatrix) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la nomenclatura del nombre del modelo, que apunta a un transformer Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Los metadatos del Hub confirman 56.376.690.560 parametros totales, cifra que probablemente incluye embeddings y otras componentes no expertas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

La innovacion tecnica destacable de esta publicacion es el uso de cuantizacion ponderada por imatrix (matriz de importancia) para generar los ficheros GGUF. Este metodo permite asignar mas bits a los tensores mas sensibles y menos a los menos relevantes, mejorando la calidad frente a cuantizaciones estaticas del mismo tamano. La model card incluye una tabla comparativa de calidad percibida y recomienda i1-Q4_K_M (36,7 GB) como opcion rapida y recomendada, e i1-Q4_K_S (35,3 GB) como optima en relacion tamano/velocidad/calidad. Tambien se incluye el fichero imatrix (0,5 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags del repositorio ("conversational", "text-generation").
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Razonamiento y codigo: no se documentan capacidades especificas en la model card, aunque la familia Qwen4 suele cubrir estas areas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo "uncensored": el nombre del modelo base sugiere que se ha reducido o eliminado el filtrado de contenido, aunque no se detalla el metodo.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante la infraestructura de Hugging Face.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones i1-Q4_K_S (35,3 GB) e i1-Q4_K_M (36,7 GB), el modelo puede ejecutarse en GPUs con 48 GB de VRAM o en configuraciones multi-GPU, manteniendo una calidad cercana al modelo original en bf16.
- Investigacion sobre modelos sin filtrado: el caracter "uncensored" del modelo base lo hace adecuado para estudios academicos sobre sesgos, seguridad y comportamiento de modelos sin alineamiento restrictivo, siempre que se cumplan las politicas eticas del entorno de investigacion.
- Prototipado de asistentes conversacionales en ingles: el tag "conversational" y el formato GGUF permiten integrarlo rapidamente en aplicaciones con llama.cpp u Ollama para pruebas de concepto.
- Inferencia en servidores con GPU A100/H100: las cuantizaciones de mayor calidad (i1-Q5_K_M, i1-Q6_K) ofrecen un equilibrio adecuado para entornos de produccion con requisitos de fidelidad altos.
- Procesamiento de imagenes en pipelines multimodales: al ser un modelo de vision, puede integrarse en flujos que combinen texto e imagen, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Generacion de codigo y texto tecnico: aunque no se documenta explicitamente, la familia Qwen4 suele rendir bien en tareas de codigo; el modelo puede usarse como base para autocompletado o generacion de documentacion tecnica en ingles.
- Fine-tuning posterior: el fichero imatrix y las cuantizaciones intermedias permiten a desarrolladores generar versiones adaptadas a dominios concretos o con requisitos de tamano especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,1 GB (i1-IQ1_S) y 51,8 GB (i1-Q6_K) solo para los pesos; hay que anadir el overhead de contexto KV cache, que depende de la longitud de contexto no documentada.
- GPU recomendadas: para cuantizaciones Q4_K_M (36,7 GB) se recomienda una GPU con 48 GB de VRAM (A6000, L40S, A40) o dos GPUs de 24 GB (RTX 4090, RTX 3090) en configuracion tensor parallel. Para Q6_K (51,8 GB) se necesita una A100 80GB, H100 o configuracion multi-GPU.
- Cabe en GPU de consumo: si, en cuantizaciones bajas (IQ1_S a IQ3_M, entre 20 y 28 GB) cabe en una RTX 4090 de 24 GB o en una RTX 3090 de 24 GB, aunque con perdida de calidad notable en los niveles mas bajos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere soporte en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 (base) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (bf16) | Hugging Face |
| mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF (estatico) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al tratarse de un modelo "uncensored", es previsible que presente menos rechazos ante solicitudes sensibles, lo que puede aumentar el riesgo de generar contenido inapropiado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, existe riesgo de generar informacion falsa o inventada.
- Limitaciones de contexto o idioma: el idioma soportado es unicamente ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el caracter "uncensored" puede implicar responsabilidades legales y eticas adicionales en produccion.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_*) degradan notablemente la calidad; la model card recomienda explicitamente Q4_K_M o superiores para uso real. El tamano del repositorio (687,6 GB) implica costes de almacenamiento y descarga considerables. No se proporcionan datos de benchmarks que permitan validar el rendimiento frente al modelo base en bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
