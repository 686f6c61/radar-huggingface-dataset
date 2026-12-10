# mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-GGUF es la distribucion en formato GGUF de un modelo de lenguaje de la familia Qwen4, publicado por el usuario mradermacher a partir del modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3. Se trata de una variante "uncensored" (sin el alineamiento de seguridad habitual) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parametros nominales y 3 mil millones activos por token, segun se deduce de la nomenclatura A3B.

El modelo original es de tipo conversacional y multimodal, ya que el repositorio incluye ficheros mmproj (proyeccion multimodal) que permiten el procesamiento de imagenes junto con texto. La licencia declarada es Apache 2.0. Este repositorio concreto ofrece unicamente cuantizaciones estaticas en GGUF, pensadas para inferencia en CPU o GPU con llama.cpp y herramientas compatibles, sin incluir los pesos originales en safetensors.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de gran tamano en hardware de consumo gracias a las cuantizaciones de 2 a 8 bits, aunque con las advertencias propias de un modelo sin censura y de un proceso de cuantizacion de terceros. No se dispone de informacion detallada sobre la model card original, el contexto maximo ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (texto + vision via mmproj) |
| Parametros totales | 56.376.690.560 (dato safetensors del repo base); nominal 35B segun nomenclatura |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo base en safetensors/bf16 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo Mixture of Experts con atencion estandar, segun la nomenclatura Qwen4-35B-A3B: 35 mil millones de parametros totales con 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El repositorio incluye ficheros mmproj (Q8_0 y f16), lo que confirma capacidad multimodal de entrada (vision). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

Este repositorio es una cuantizacion estatica realizada por mradermacher sobre el modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, que a su vez es una variante sin alineamiento de seguridad del Qwen4-35B-A3B original. El proceso de cuantizacion usa el formato GGUF con tipos K-quant e IQ-quant; el autor indica que las cuantizaciones ponderadas con imatrix estan disponibles en un repositorio separado (sufijo i1). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento multimodal de entrada: imagenes junto con texto mediante los ficheros mmproj incluidos.
- Razonamiento y generacion de codigo (capacidad esperada de la familia Qwen4, no verificada en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles; el resto de idiomas no esta disponible.
- Modo "uncensored": el modelo base ha sido despues censurado, por lo que responde sin las restricciones de seguridad habituales del modelo original.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el caracter "uncensored" del modelo base lo hace adecuado para ficcion, guiones y narrativa que requieran tematicas que los modelos alineados rechazan, siempre que el despliegue cumpla la legalidad aplicable.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede extraer y describir informacion de capturas, diagramas o formularios escaneados en pipelines de digitalizacion.
- Asistente conversacional local en ingles: con cuantizaciones Q4_K_M (36,7 GB) puede ejecutarse en estaciones de trabajo con GPU de 48 GB o en configuraciones CPU con RAM suficiente, ofreciendo conversacion multi-turno sin dependencia de la nube.
- Investigacion sobre alineamiento y seguridad: util como modelo de referencia para estudiar el comportamiento de un modelo sin censura frente a su version alineada, comparando respuestas en tareas sensibles.
- Prototipado de aplicaciones de vision-lenguaje: con el mmproj en f16 o Q8_0 se puede integrar en demos de captioning, VQA o descripcion de imagenes usando llama.cpp.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (25,7 GB) permite probar el modelo en hardware modesto, aunque con perdida de calidad, para evaluar viabilidad antes de escalar.
- Generacion de codigo en local: si se confirma la herencia de capacidades de la familia Qwen4, puede usarse en entornos de desarrollo aislados donde no se permite enviar codigo a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto. Q2_K ~26 GB, Q4_K_M ~37 GB, Q8_0 ~60 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0; A100 40 GB, RTX 6000 Ada (48 GB) o L40S para Q4_K_M; RTX 4090 (24 GB) no cabe entero en Q4_K_M, requeriria offload parcial a RAM o cuantizaciones Q2_K con contexto reducido.
- Cabe en GPU de consumo: parcialmente. En RTX 4090 (24 GB) solo con Q2_K y offload parcial; en RTX 3090/4090 con 24 GB no es viable en cuantizaciones superiores sin dividir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, el throughput deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3 (este) | 35B nominales (56,4B reales) | 3B | no disponible | Apache 2.0 | GGUF | Variante sin censura, multimodal |
| Qwen4-35B-A3B (original) | 35B nominales | 3B | no disponible | Apache 2.0 | safetensors | Version alineada, con filtros de seguridad |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3 | 35B nominales | 3B | no disponible | Apache 2.0 | safetensors/bf16 | Modelo base de esta cuantizacion |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica los filtros de seguridad habituales, por lo que puede generar contenido ofensivo, ilegal o danino. El despliegue en produccion requiere moderacion externa y cumplimiento normativo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos sobre su tasa en la informacion disponible.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado y podria ser deficiente.
- Contexto maximo: no disponible, lo que impide planificar casos de uso con documentos largos.
- Cuantizacion de terceros: las cuantizaciones estaticas de mradermacher pueden degradar la calidad respecto al modelo base en bf16, especialmente en Q2_K y Q3_K.
- Licencia Apache 2.0: permite uso comercial, pero el caracter uncensored puede implicar responsabilidades legales adicionales segun la jurisdiccion.
- Datos incompletos: no se dispone de informacion sobre tool calling, agentes, modo thinking ni benchmarks, lo que limita la evaluacion para casos de uso avanzados.
- Fecha de creacion futura (2026): la ficha se basa en los metadatos disponibles; conviene verificar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3_3-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
