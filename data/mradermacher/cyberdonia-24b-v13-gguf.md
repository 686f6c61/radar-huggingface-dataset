# mradermacher/Cyberdonia-24B-v13-GGUF

## Resumen

Cyberdonia-24B-v13-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Cyberdonia-24B-v13, publicada por el usuario mradermacher (a traves de su proyecto de cuantizacion en Hugging Face). El modelo original, Cyberdonia-24B-v13, esta alojado en el repositorio 24B-Suite/Cyberdonia-24B-v13 y cuenta con 23.572.403.200 parametros (aproximadamente 23,6 mil millones), lo que lo situa en la categoria de modelos de ~24B orientados a conversacion.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo mediante llama.cpp y derivados (Ollama, LM Studio, etc.) al ofrecer cuantizaciones estaticas desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB), permitiendo ejecutar un modelo de 24B en hardware de consumo con distintos compromisos de calidad y memoria. La model card no aporta informacion sobre arquitectura interna, datos de entrenamiento, contexto o licencia, por lo que gran parte de las especificaciones tecnicas de esta ficha figuran como no disponibles.

Se trata de una publicacion reciente (creada el 24 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 161,4 GB en total, lo que refleja el conjunto completo de ficheros GGUF incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el pipeline de transformers; no confirmado en la model card) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix/weighted en el repo i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato Hugging Face/transformers |
| Modelo base | 24B-Suite/Cyberdonia-24B-v13 |
| Tamano del repo | 161,4 GB |
| Libreria | transformers |
| Pipeline | no disponible |
| Etiquetas | transformers, gguf, en, base_model:24B-Suite/Cyberdonia-24B-v13, base_model:quantized:24B-Suite/Cyberdonia-24B-v13, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura del modelo original ni su proceso de entrenamiento. Se sabe que el modelo base es 24B-Suite/Cyberdonia-24B-v13, con 23.572.403.200 parametros, y que la publicacion de mradermacher consiste exclusivamente en cuantizaciones estaticas (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) generadas a partir de ese modelo base. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El proceso de cuantizacion aplicado es el habitual de mradermacher: se generan ficheros GGUF con distintos niveles de compresion (Q2_K a Q8_0) para permitir la ejecucion en llama.cpp y ecosistemas compatibles. Ademas, se ofrece un repositorio separado con cuantizaciones ponderadas/imatrix (i1-GGUF) que suelen ofrecer mejor calidad a igual tamano que las cuantizaciones estaticas equivalentes. La model card incluye una grafica comparativa de perplejidad entre tipos de cuantizacion (enlace a nethype.de) y una referencia a las notas de Artefact2 sobre el tema.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno.
- Idiomas: solo ingles segun los metadatos (language: en). No se declara soporte multilingue.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Ejecucion local via GGUF: compatible con llama.cpp, Ollama, LM Studio y otras herramientas que consumen el formato GGUF.
- Tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB) para mantener conversaciones multi-turno en una estacion de trabajo con GPU de 16-24 GB de VRAM, sin depender de APIs externas.
- Prototipado de chatbots en entornos con requisitos de privacidad: al ejecutarse completamente en local, es adecuado para escenarios donde los datos de conversacion no pueden salir de la infraestructura propia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece diez niveles de cuantizacion, lo que permite medir el impacto de la compresion en calidad (perplejidad) y velocidad para un modelo de ~24B, util para calibrar despliegues en produccion.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp o servidores compatibles con la API de OpenAI, puede usarse para tareas de generacion de texto en ingles a gran escala en hardware propio.
- Experimentacion academica con modelos de ~24B: investigadores que necesiten un modelo de este tamano en formato GGUF pueden usar estas cuantizaciones para estudios de eficiencia, cuantizacion o comportamiento conversacional.
- Despliegue en entornos con VRAM limitada: las cuantizaciones Q2_K (9,0 GB) y Q3_K_S (10,5 GB) permiten ejecutar el modelo en GPUs de 12 GB, a costa de una perdida de calidad que debe validarse para la tarea concreta.
- Servicio mediante Inference Endpoints: el tag endpoints_compatible indica que el modelo puede desplegarse en la infraestructura gestionada de Hugging Face si se necesita una API sin mantener hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, con overhead adicional de contexto y KV cache):
  - Q2_K: ~9,0 GB de pesos; viable en GPUs de 12 GB con contexto moderado.
  - Q3_K_S: ~10,5 GB; viable en GPUs de 12 GB.
  - Q3_K_M: ~11,6 GB; viable en GPUs de 12-16 GB.
  - Q3_K_L: ~12,5 GB; viable en GPUs de 16 GB.
  - Q4_K_S: ~13,6 GB; recomendada por el autor como "fast, recommended".
  - Q4_K_M: ~14,4 GB; recomendada por el autor como "fast, recommended".
  - Q5_K_S: ~16,4 GB; viable en GPUs de 24 GB.
  - Q5_K_M: ~16,9 GB; viable en GPUs de 24 GB.
  - Q6_K: ~19,4 GB; viable en GPUs de 24 GB.
  - Q8_0: ~25,2 GB; requiere GPUs de 32 GB o superiores (A100 40GB, H100, etc.) o descarga parcial a RAM.
- GPUs recomendadas: para cuantizaciones Q4-Q5, GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB); para Q8_0, A100 40GB, H100 o similares. No se dispone de datos especificos del autor sobre GPUs probadas.
- Cabe en consumer GPU: si, en GPUs de 12 GB con cuantizaciones Q2-Q3, y en GPUs de 24 GB con cuantizaciones hasta Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere Inference Endpoints de Hugging Face). No se menciona soporte especifico de vLLM o TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural, se comparan caracteristicas objetivas con modelos de tamano similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Cyberdonia-24B-v13 (esta publicacion) | ~23,6B | no disponible | no disponible | Si (Q2_K a Q8_0) | Solo ingles; sin benchmarks publicados |
| Mistral Small 24B (referencia) | ~24B | no disponible en esta ficha | Apache 2.0 (segun su publicacion) | Si, disponible por terceros | Multilingue; con benchmarks publicados por el autor |
| Gemma 2 27B (referencia) | ~27B | no disponible en esta ficha | Gemma Terms of Use | Si, disponible por terceros | Multilingue; con benchmarks publicados por el autor |

Nota: los datos de Mistral Small 24B y Gemma 2 27B se incluyen solo como referencia de categoria; no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards antes de usarse en una decision tecnica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta sesgos del modelo base.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Limitaciones de idioma: el modelo declara unicamente ingles (en); su uso en castellano u otros idiomas no esta soportado oficialmente y puede degradar la calidad.
- Limitaciones de contexto: la longitud de contexto no esta documentada; no debe asumirse un valor concreto sin consultar la model card del modelo base.
- Restricciones de licencia: la licencia no esta disponible en los metadatos ni en la model card. Antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base (24B-Suite/Cyberdonia-24B-v13); sin ese dato, no se recomienda su uso en produccion comercial.
- Caveats de produccion: la publicacion tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validada por la comunidad. No hay benchmarks ni evaluaciones independientes. Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S y Q4_K_M como opciones "fast, recommended", y Q6_K como "very good quality".
- El repositorio ocupa 161,4 GB, lo que puede suponer un coste de almacenamiento y descarga considerable si se clonan todos los ficheros; se recomienda descargar solo la cuantizacion necesaria.
- El modelo base no esta identificado con un desarrollador conocido en la informacion proporcionada; la trazabilidad y el soporte del proyecto original son inciertos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonia-24B-v13-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v13
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Cyberdonia-24B-v13-i1-GGUF
- Pagina de resumen del modelo en el sitio de mradermacher: https://hf.tst.eu/model#Cyberdonia-24B-v13-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de nicoboss (colaborador en cuantizaciones imatrix): https://huggingface.co/nicoboss
