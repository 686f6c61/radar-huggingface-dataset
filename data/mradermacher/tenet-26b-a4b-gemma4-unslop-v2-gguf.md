# mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por mr-andrey-isachenko y publicado originalmente en Hugging Face. Esta ficha corresponde a la version cuantizada en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en entornos de inferencia local con llama.cpp y herramientas compatibles. El modelo parte de una base Gemma 4 y ha sido afinado con tecnicas de RL (GRPO) y datos orientados a uso agentico, tool calling y generacion de codigo.

Con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones) y un diseno A4B (4 mil millones de parametros activos por token), el modelo busca un equilibrio entre capacidad y coste computacional. Incorpora capacidades multimodales segun los ficheros mmproj incluidos en el repositorio, y esta disenado para flujos de trabajo con agentes, llamadas a funciones y tareas de codigo en produccion.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en la disponibilidad de cuantizaciones GGUF de diversos tamanos (desde 10,7 GB en Q2_K hasta 27,0 GB en Q8_0), lo que facilita su despliegue tanto en GPU de consumo como en servidores. El modelo declara soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base Gemma 4, transformer |
| Parametros totales | 25.233.142.046 (aprox. 25,2 B) |
| Parametros activos | 4 B (designacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) construida sobre la familia Gemma 4, con 25,2 mil millones de parametros totales y 4 mil millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. La model card del autor original referencia el uso de GRPO (Group Relative Policy Optimization) como tecnica de aprendizaje por refuerzo, asi como datasets propios orientados a contraste y anclaje triple (Tenet-Contrast-TriAnchor), evaluacion tipo arena (Tenet-Unslop-Arena-Bench) y razonamiento SQL para respuesta a incidentes (Tenet-Incident-SQL-RLVR).

El proceso de cuantizacion realizado por mradermacher genera cuantizaciones estaticas en formato GGUF, e incluye ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que confirma que el modelo base incorpora capacidades multimodales (vision). No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada. Existe tambien una version con cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agentico y multi-paso (etiquetas think para modo de razonamiento).
- Tool calling y function calling, segun los tags agentic y tool-use.
- Generacion de codigo y tareas de programacion.
- Capacidades multimodales (vision) mediante los ficheros mmproj incluidos.
- Razonamiento sobre SQL y respuesta a incidentes (dataset Tenet-Incident-SQL-RLVR).
- Soporte multilingue limitado a ingles, chino y ruso.
- Compatibilidad con endpoints y despliegue en vLLM (tag vllm) y OpenRouter (tag openrouter).
- Formato conversacional nativo para transformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, estado de cuenta) gracias a su naturaleza agentica y su soporte de function calling.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD como asistente de revision de codigo o generacion de tests, aprovechando su entrenamiento en tareas de coding y su bajo coste de inferencia (4 B activos).
- Agentes autonomos de resolucion de incidencias: el entrenamiento especifico en SQL y respuesta a incidentes permite usarlo para diagnosticar y proponer consultas de remediacion en sistemas de monitorizacion.
- Asistente de analisis de documentos con vision: los ficheros mmproj permiten procesar imagenes junto a texto, util para extraer informacion de capturas, diagramas o formularios escaneados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (15,6 y 16,9 GB) caben en GPU de consumo de 24 GB, permitiendo asistentes privados sin conexion a la nube.
- Backend de agentes en OpenRouter: el tag openrouter y la compatibilidad con endpoints facilitan su uso como modelo subyacente en plataformas de orquestacion de agentes.
- Razonamiento multilingue (en/zh/ru): util para equipos distribuidos o documentacion tecnica en esos tres idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: 10,7 GB.
  - Q3_K_S: 12,3 GB; Q3_K_M: 13,4 GB; Q3_K_L: 13,9 GB.
  - IQ4_XS: 14,2 GB; Q4_K_S: 15,6 GB; Q4_K_M: 16,9 GB.
  - Q5_K_S: 18,1 GB; Q5_K_M: 19,2 GB.
  - Q6_K: 22,7 GB; Q8_0: 27,0 GB.
  - mmproj (vision): 0,9 GB (Q8_0) o 1,3 GB (f16) adicionales.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q6_K; A100 40/80 GB o H100 para Q8_0 y fp16; multiples GPU para el modelo completo en precision alta.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, vLLM (segun tag), y servidores compatibles con endpoints de OpenAI. Para el modelo base en safetensors, transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 25,2 B | 4 B | no disponible | Apache 2.0 | GGUF, safetensors |
| Gemma 4 (base) | no disponible | no disponible | no disponible | Gemma license | safetensors, GGUF |
| Modelos MoE de ~25 B con 4 B activos | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 4 y de datasets propios, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo de razonamiento (etiquetas think) no elimina la posibilidad de fabricar datos, especialmente en SQL o codigo.
- Limitaciones de contexto e idioma: solo se declaran ingles, chino y ruso; no hay datos sobre la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4, que puede imponer terminos adicionales sobre obras derivadas.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_M degradan la calidad; para uso en produccion se recomienda Q4_K_M o superior. La version GGUF es una cuantizacion estatica; para mejor calidad por tamano, considerar las versiones imatrix del repositorio i1-GGUF.
- El modelo tiene pocas descargas (5407) y cero likes, lo que sugiere una validacion comunitaria limitada; conviene evaluar su comportamiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
