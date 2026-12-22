# mradermacher/GoliathPT-OSS-GGUF

## Resumen

GoliathPT-OSS-GGUF es la version cuantizada en formato GGUF del modelo Grimxlock/GoliathPT-OSS, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje de aproximadamente 20.900 millones de parametros (20.914.757.184 segun los metadatos del Hub) orientado a generacion de codigo, razonamiento y tool calling, con etiquetas que lo vinculan a la familia gpt-oss. El repositorio ofrece cuantizaciones estaticas listas para usar con llama.cpp y herramientas compatibles, lo que facilita su despliegue en hardware de consumo y servidores sin GPU de gran memoria.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de ~21B con licencia Apache 2.0, algo especialmente interesante para desarrolladores que quieren integrar capacidades de razonamiento y llamada a herramientas sin depender de APIs externas. El repo ocupa 170,3 GB en total porque incluye todas las variantes de cuantizacion, desde Q2_K hasta Q8_0.

No se dispone de informacion detallada sobre el entrenamiento, la arquitectura interna ni el contexto maximo en la documentacion proporcionada, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas gpt-oss; transformer presumible) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors/bf16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Grimxlock/GoliathPT-OSS. Las etiquetas del repositorio indican que pertenece a la familia gpt-oss y que el modelo original se distribuye en bf16 y safetensors, con capacidades declaradas de coding, reasoning y tool-calling. No se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

El trabajo de mradermacher consiste exclusivamente en la cuantizacion estatica del modelo base a formato GGUF mediante su pipeline de conversion (quantize_version 2, convert_type hf). No hay innovaciones tecnicas propias del cuantizador mas alla de las derivadas del formato GGUF y de los metodos de cuantizacion K-quants e IQ-quants de llama.cpp. Existe ademas una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/GoliathPT-OSS-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas, segun las etiquetas reasoning del modelo.
- Generacion y asistencia en codigo, segun la etiqueta coding.
- Soporte de tool calling / function calling, segun la etiqueta tool-calling.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun el campo language.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores o CLIs para autocompletar, explicar y refactorizar codigo en ingles, ejecutandose en local con llama.cpp y cuantizaciones Q4_K_M o Q5_K_M.
- Agentes con tool calling: gracias a la etiqueta tool-calling, puede actuar como planificador que invoca funciones externas (APIs, busquedas, calculadoras) en pipelines de agentes, siempre que el framework soporte el formato de llamada del modelo.
- Razonamiento multi-paso en tareas tecnicas: util para descomponer problemas de logica o matematicas en pasos intermedios antes de dar una respuesta final, en un entorno controlado sin fuga de datos.
- Prototipado rapido en estaciones de trabajo: con cuantizaciones Q3_K_S o IQ4_XS (12-13 GB) puede ejecutarse en GPUs de consumo de 16 GB o en CPU con RAM suficiente, lo que permite experimentar con un modelo de ~21B sin infraestructura de datacenter.
- Servicio interno de chat en ingles: despliegue con llama.cpp server o vLLM (si soporta el formato) para atencion interna de documentacion tecnica en ingles, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el compromiso calidad/tamano en un caso real y elegir la mejor relacion para produccion.
- Generacion de codigo en pipelines de CI/CD: integrable como paso de revision o generacion de tests en ingles, siempre que se valide la salida antes de aplicarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K / Q3_K_S: ~12,2 GB.
  - IQ4_XS: ~12,3 GB.
  - Q3_K_M / Q3_K_L: ~13,0-13,4 GB.
  - Q4_K_S / Q4_K_M: ~14,8-15,9 GB.
  - Q5_K_S / Q5_K_M: ~16,0-17,0 GB.
  - Q6_K / Q8_0: ~22,3-22,4 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40 GB, H100 o similar. En GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) caben Q3_K_S, IQ4_XS y Q3_K_M con margen limitado para el contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones Q3/IQ4.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, kobold.cpp y servidores compatibles con GGUF. vLLM y TGI no son la via natural para GGUF, aunque pueden usarse con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa. Como referencia estructural, se puede senalar:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GoliathPT-OSS-GGUF | ~20,9B | no disponible | Apache 2.0 | GGUF | Cuantizaciones de Grimxlock/GoliathPT-OSS |
| Grimxlock/GoliathPT-OSS | ~20,9B | no disponible | Apache 2.0 | safetensors/bf16 | Modelo base |
| GoliathPT-OSS-i1-GGUF | ~20,9B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas |

No se identifican en la informacion proporcionada modelos comparables de terceros con datos verificables; por tanto, la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles; su rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de factualidad.
- Contexto maximo: no disponible, lo que impide planificar tareas de contexto largo con garantias.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Grimxlock/GoliathPT-OSS, ya que la ficha de cuantizacion no detalla restricciones adicionales.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- El repositorio ocupa 170,3 GB; descargar solo el archivo GGUF necesario, no el repo completo.
- No hay informacion sobre el proceso de entrenamiento ni sobre evaluaciones de seguridad; en produccion conviene anadir filtros y validacion de salidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GoliathPT-OSS-GGUF
- Modelo base: https://huggingface.co/Grimxlock/GoliathPT-OSS
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/GoliathPT-OSS-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#GoliathPT-OSS-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
