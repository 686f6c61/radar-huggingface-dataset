# mradermacher/OCHRE-1.7B-GGUF

## Resumen

OCHRE-1.7B-GGUF es la version cuantizada en formato GGUF del modelo OCHRE-1.7B, desarrollado originalmente por el usuario lbuess y convertido a GGUF por mradermacher. Se trata de un modelo de 1.720.574.976 parametros orientado a radiologia y, mas concretamente, a la generacion de informes radiologicos y a tareas de evaluacion en el ambito medico. Esta pensado para un publico de investigacion y desarrollo que necesita ejecutar un modelo medico de tamano contenido en hardware de consumo.

El modelo base se distribuye con licencia Apache 2.0 y entrenado para ingles (`en`), con etiquetas que lo identifican como modelo conversacional (`conversational`) compatible con endpoints. La relevancia de esta version GGUF radica en que permite ejecutar el modelo con llama.cpp, Ollama u otros motores compatibles con GGUF en GPUs de consumo, con cuantizaciones desde Q2_K (0,9 GB) hasta f16 (3,5 GB), algo impracticable con el original en precision completa para muchos equipos.

La ficha se centra en la version GGUF de mradermacher; gran parte de los datos de arquitectura, entrenamiento y evaluacion del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; presumiblemente transformer decoder-only, sin detalle en la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original del modelo base presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La model card de esta version GGUF no detalla la arquitectura del modelo base OCHRE-1.7B: solo indica que el modelo original se distribuye via la libreria `transformers` y que esta version es una cuantizacion estatica (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`). El recuento de parametros (1.720.574.976) es coherente con un modelo transformer de 1,7B, pero no se especifica tipo de atencion, numero de capas, dimensiones ni uso de tecnicas como GQA o decodificacion especulativa.

Tampoco hay informacion disponible sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas. La model card solo aporta las etiquetas tematicas: radiologia, generacion de informes radiologicos, evaluacion y dominio medico. La cuantizacion GGUF se ha realizado con el pipeline habitual de mradermacher y no se ofrecen cuantizaciones ponderadas con imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles orientada al dominio medico y radiologico.
- Generacion de informes radiologicos segun las etiquetas de la model card (`radiology-report-generation`).
- Soporte conversacional (`conversational`) compatible con endpoints.
- Tareas de evaluacion en contexto medico segun la etiqueta `evaluation`.
- No se documentan capacidades de vision, audio, tool calling, uso de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento ni etiquetas think.
- Multilingue: solo ingles segun los metadatos.

## Casos de uso

- Generacion asistida de borradores de informes radiologicos: a partir de texto descriptivo del estudio, el modelo puede producir un borrador estructurado de informe en ingles, dado que esta especializado en `radiology-report-generation`.
- Revision y evaluacion de informes existentes: la etiqueta `evaluation` sugiere uso en tareas de valoracion de calidad o adecuacion de informes, como apoyo en auditorias internas.
- Prototipos de investigacion clinica en local: al caber en GPUs de consumo con cuantizaciones Q4_K_M (1,2 GB), permite experimentar con modelos medicos sin acceso a infraestructura de gran porte.
- Sistemas de ayuda a la codificacion en radiologia: uso como componente conversacional para normalizar terminologia o reescribir hallazgos en formato formal.
- Entornos con requisitos de privacidad de datos: la ejecucion local con GGUF permite procesar textos clinicos sin enviarlos a servicios en la nube, aunque esto no exime de cumplir la normativa aplicable.
- Docencia y formacion: simulacion de casos de generacion de informes para practicas de residentes en entornos controlados y no asistenciales.
- Evaluacion comparativa de modelos medicos de tamano pequeno: servir como base de referencia en estudios que comparan calidad de informes entre modelos de 1-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 0,9-1,1 GB para Q2_K y Q3_K; 1,2 GB para Q4_K_S y Q4_K_M (recomendadas por el autor por rapidez); 1,3-1,5 GB para Q5 y Q6; 1,9 GB para Q8_0; 3,5 GB para f16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M con contexto moderado; no se requiere A100 ni H100. El modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien en Apple Silicon con memoria unificada.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; con Q2_K o Q3_K podria ejecutarse incluso en equipos con 2-3 GB dedicados.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y motores compatibles con GGUF; la model card menciona compatibilidad con endpoints. TGI y vLLM no soportan GGUF de forma directa en todas sus versiones, por lo que habria que usar el modelo base en safetensors para esos motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con un modelo de 1,7B en Q4_K_M en una RTX 4090 se espera una generacion muy rapida (del orden de varios cientos de tokens por segundo), pero no hay mediciones oficiales.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables concretos en la informacion proporcionada. Como referencia estructural, OCHRE-1.7B-GGUF comparte categoria (modelos de 1-2B cuantizados en GGUF para ejecucion local) con otros modelos pequenos genericos como Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct, pero no hay datos que permitan comparar calidad en el dominio radiologico. Comparativa de disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Especialidad |
|---|---|---|---|---|---|
| OCHRE-1.7B-GGUF | 1,72B | no disponible | Apache 2.0 | Si (12 cuantizaciones) | Radiologia / informes medicos |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Apache 2.0 | Si | Generico |
| Llama-3.2-1B-Instruct | 1,2B | no disponible en esta ficha | Licencia Llama | Si | Generico |

Los datos de contexto y rendimiento de los modelos de la tabla no estan verificados en la informacion disponible de esta busqueda y no deben usarse como comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio medico: no debe usarse como sistema asistencial sin validacion clinica, supervision profesional y cumplimiento regulatorio; errores en informes radiologicos pueden tener consecuencias graves.
- Riesgo de alucinacion: al ser un modelo pequeno (1,7B) y orientado a generacion de texto medico, es esperable que produzca hallazgos o terminologia no respaldados por la entrada; no hay evaluacion publicada de tasas de alucinacion.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Sin datos sobre longitud de contexto: no es posible planificar ventanas largas de forma fiable.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M.
- No hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion.
- La licencia Apache 2.0 permite uso comercial, pero las responsabilidades derivadas del uso medico recaen en el usuario.
- Descargas y likes en el Hub: 0 en el momento de la consulta; sin validacion comunitaria.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni de evaluaciones de seguridad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/OCHRE-1.7B-GGUF
- Modelo base: https://huggingface.co/lbuess/OCHRE-1.7B
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#OCHRE-1.7B-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH (agradecimiento en model card): https://www.nethype.de/
