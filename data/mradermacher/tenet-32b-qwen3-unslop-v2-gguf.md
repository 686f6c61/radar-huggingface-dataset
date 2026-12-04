# mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-32B-Qwen3-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-32B-Qwen3-Unslop-v2, un ajuste fino de la familia Qwen3 con 32.762.123.264 parametros (aproximadamente 32,8 mil millones). El modelo original lo desarrolla mr-andrey-isachenko y la cuantizacion corre a cargo de mradermacher, un perfil habitual en Hugging Face especializado en generar versiones GGUF de modelos abiertos. La ficha que nos ocupa documenta exclusivamente la version cuantizada, pensada para inferencia local con llama.cpp y herramientas compatibles.

El modelo se presenta como un derivado de Qwen3 orientado a razonamiento (modo thinking con etiquetas think), uso de herramientas, codigo y flujos agenticos, con un proceso declarado de GRPO y un ajuste de tipo "unslop" y "abliterated" que elimina ciertos rechazos del modelo base. Incorpora tambien etiquetas y datasets propios del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) que sugieren un entrenamiento centrado en contraste de respuestas, evaluacion tipo arena y generacion de SQL sobre incidentes.

La relevancia practica de esta publicacion es doble: por un lado ofrece un modelo de ~32B con licencia Apache 2.0 en una bateria completa de cuantizaciones (desde Q2_K de 12,4 GB hasta Q8_0 de 34,9 GB), lo que permite desplegarlo en hardware de consumo; por otro, la model card del repositorio cuantizado es muy escasa en detalles tecnicos, por lo que buena parte de las especificaciones (contexto, composicion del dataset, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3; detalles no disponibles) |
| Parametros totales | 32.762.123.264 (~32,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix ponderadas en repo aparte |
| Idiomas soportados | en, zh, ru (segun metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |
| Tamano del repo | 224,0 GB |
| Modelo base | mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2 |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-11-22 |
| Descargas | 2.292 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen Qwen3 y de los tags del repositorio, que apuntan a un transformer decoder-only con modo de razonamiento explicito (etiquetas think). El modelo base declara entrenamiento con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, y un proceso de "unslop" orientado a reducir respuestas genericas o excesivamente cautas. Tambien aparece la etiqueta "abliterated", que en la practica indica que se han atenuado las direcciones de rechazo del modelo, dando lugar a un comportamiento "uncensored".

Los datasets citados por el autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) sugieren un entrenamiento con pares o tripletes de contraste, evaluacion comparativa tipo arena y tareas de generacion SQL vinculadas a incidentes. No se especifica el numero de tokens de entrenamiento, la composicion exacta del corpus ni si hubo fases adicionales de SFT o DPO. La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando cuantizaciones estaticas; las versiones ponderadas con imatrix se publican en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito en modo thinking (etiquetas think), heredado de Qwen3.
- Generacion de codigo y tareas de programacion.
- Uso de herramientas y function calling (tag "tool-use").
- Flujos agenticos y razonamiento multi-paso (tag "agentic").
- Generacion de SQL, con entrenamiento especifico declarado sobre incidentes SQL (Tenet-Incident-SQL-RLVR).
- Multilingue limitado a ingles, chino y ruso segun los metadatos.
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar peticiones.
- Compatible con endpoints y despliegue en vLLM (segun tags del modelo base).

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (~19,9 GB) el modelo cabe en una GPU de 24 GB o en configuraciones multi-GPU de consumo, permitiendo autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Generacion y revision de SQL: el entrenamiento declarado sobre incidentes SQL lo hace adecuado para redactar consultas, diagnosticar errores en pipelines de datos y proponer correcciones en herramientas internas de analitica.
- Agentes con tool calling: su soporte de function calling y modo agentico permite construir asistentes que encadenan llamadas a APIs, consultas a bases de datos y pasos intermedios de razonamiento.
- Razonamiento asistido en investigacion: el modo thinking permite obtener trazas de razonamiento para tareas de matematicas, logica o analisis de documentos, util en prototipos academicos donde se quiere inspeccionar el proceso.
- Atencion al cliente automatizada multilingue (en/zh/ru): conversaciones multi-turno con contexto gestionado por el servidor de inferencia; la ventana exacta no esta disponible, por lo que conviene validarla en despliegue.
- Procesamiento de documentacion tecnica en ingles, chino y ruso: resumen, extraccion de entidades y traduccion asistida entre esos tres idiomas.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable con llama.cpp u Ollama, puede integrarse en infraestructura on-premise sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos, sin contar cache KV): Q2_K ~12,4 GB; Q3_K_S ~14,5 GB; Q3_K_M ~16,1 GB; Q3_K_L ~17,4 GB; IQ4_XS ~18,0 GB; Q4_K_S ~18,9 GB; Q4_K_M ~19,9 GB; Q5_K_S ~22,7 GB; Q5_K_M ~23,3 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB.
- GPU de consumo: Q4_K_M encaja en una RTX 3090 o RTX 4090 (24 GB) con contexto moderado; Q5 y Q6 requieren 24 GB con margen ajustado o 32 GB (RTX 5090). Q8_0 necesita ~35 GB, viable en dos GPU de 24 GB o en una A6000 de 48 GB.
- GPU profesionales: A100 40/80 GB, H100 80 GB y L40S 48 GB permiten cargar Q8_0 o F16 con contexto amplio.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base dispone de soporte para vLLM y endpoints compatibles (segun tags), aunque para vLLM conviene usar los pesos safetensors originales.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 (esta ficha) | ~32,8 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste "unslop"/abliterated sobre Qwen3, GRPO, tool use |
| Qwen3-32B (original) | ~32,8 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Base de la que deriva; comportamiento mas restrictivo |
| Gemma 3 27B | ~27 B | no disponible en esta ficha | Gemma license | safetensors, GGUF | Alternativa de tamano similar con licencia no Apache |
| Mistral Small 3 (24B) | ~24 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Menor tamano, licencia permisiva |

Los datos de contexto y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada; la comparacion se limita a tamano, licencia y formato.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no incluye informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones; no es posible certificar su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de ~32B, agravado por el ajuste "unslop"/abliterated, que reduce los rechazos y puede aumentar la probabilidad de respuestas inseguras o no verificadas.
- El etiquetado "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; requiere filtros y politicas de uso en produccion.
- Idiomas declarados limitados a ingles, chino y ruso; el rendimiento en castellano no esta documentado y debe validarse empiricamente.
- Longitud de contexto no disponible: no se puede asumir la ventana de Qwen3 sin verificarla en el tokenizer y la configuracion del modelo base.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y los datasets del autor deben revisarse por si imponen condiciones adicionales; la informacion disponible no detalla terminos de los datasets.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente el razonamiento y el codigo; para produccion se recomienda Q4_K_M o superior.
- No hay benchmarks publicados en la informacion disponible, por lo que las afirmaciones de rendimiento del autor no estan verificadas de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
