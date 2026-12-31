# mradermacher/WebThinker-R1-7B-GGUF

## Resumen

WebThinker-R1-7B-GGUF es la version cuantizada en formato GGUF del modelo WebThinker-R1-7B, desarrollado originalmente por el usuario lixiaoxi45 y convertido a cuantizaciones estaticas por mradermacher. Se trata de un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) orientado a tareas de razonamiento y pensamiento con acceso a web, derivado de la familia R1. El modelo base esta publicado bajo licencia Apache 2.0 y esta etiquetado como conversacional y compatible con endpoints.

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo mediante el ecosistema GGUF (llama.cpp, Ollama, LM Studio y similares), ofreciendo cuantizaciones desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que permite desplegarlo en hardware de consumo. El repositorio ocupa 68,1 GB en total y acumula 709 descargas y 1 like en el momento de la consulta.

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos de evaluacion en la documentacion proporcionada; la model card se limita a describir el proceso de cuantizacion y los ficheros disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 7,6B segun metadatos del Hub) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la documentacion disponible. Los metadatos del Hub indican un total de 7.615.616.512 parametros y la pertenencia a la familia R1-7B, lo que sugiere un transformer decoder-only de aproximadamente 7,6B, pero no se confirma el tipo exacto de atencion, la longitud de contexto ni si incorpora mecanismos de razonamiento extendido o decodificacion especulativa.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion: indica que las cuantizaciones son estaticas, generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, y que existen cuantizaciones con imatrix (ponderadas) en el repositorio hermano `mradermacher/WebThinker-R1-7B-i1-GGUF`.

## Capacidades

- Generacion de texto en ingles con etiqueta conversacional.
- Razonamiento y pensamiento extendido (el nombre R1 y la referencia a WebThinker sugieren capacidades de razonamiento y acceso a web, aunque no se detallan en la documentacion).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante el ecosistema GGUF.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Ejecucion local de un modelo de 7,6B en equipos de consumo: gracias a las cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB), el modelo puede cargarse en GPU con 8-12 GB de VRAM o incluso en CPU mediante llama.cpp, lo que permite experimentar con un modelo de razonamiento sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y el formato GGUF facilitan integrarlo en aplicaciones de chat locales con Ollama o LM Studio para pruebas de concepto.
- Investigacion sobre razonamiento con acceso a web: al derivar de WebThinker-R1, puede emplearse en entornos de investigacion que estudien estrategias de busqueda web asistida por el modelo, siempre que se complemente con el codigo y las herramientas del proyecto original.
- Despliegue en entornos con restricciones de conectividad o privacidad: la licencia Apache 2.0 y la disponibilidad de pesos GGUF permiten ejecutar el modelo en infraestructura propia sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (desde Q2_K hasta f16) junto con una version imatrix, lo que lo hace util para medir el impacto de la cuantizacion en calidad y velocidad sobre una misma tarea.
- Integracion en pipelines de generacion de texto por lotes en ingles: el modelo puede servir como generador base en tareas de resumen, reescritura o respuesta a preguntas dentro de flujos automatizados, usando llama.cpp o bindings de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~3,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~3,6-4,2 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~4,4-4,8 GB
  - Q5_K_S / Q5_K_M: ~5,4-5,5 GB
  - Q6_K: ~6,4 GB
  - Q8_0: ~8,2 GB
  - f16: ~15,3 GB
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, encaja en GPUs de consumo con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) usando cuantizaciones Q4/Q5; para Q8_0 o f16 se requiere hardware de gama superior.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con 6-8 GB de VRAM; Q6_K y Q8_0 requieren 8-10 GB; f16 requiere ~16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers. No consta soporte especifico de vLLM o TGI para esta version GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, cualquier transformer de ~7,6B en GGUF (por ejemplo, cuantizaciones de la familia Qwen2.5-7B o Llama-3.1-8B) comparte rango de tamano y requisitos de VRAM, pero no se han aportado numeros que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark |
|---|---|---|---|---|---|
| WebThinker-R1-7B-GGUF | 7,6B | no disponible | apache-2.0 | GGUF | no disponible |
| Alternativas de ~7-8B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta `language: en`; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks ni datos de evaluacion en la informacion disponible, por lo que el rendimiento real en tareas de razonamiento o codigo no esta verificado.
- Riesgo de alucinacion: no cuantificado en la documentacion; como modelo de 7,6B, es esperable que presente alucinaciones en tareas de conocimiento, especialmente si no se le proporciona acceso a herramientas web activas.
- La cuantizacion Q2_K y Q3_K_M estan marcadas por el autor como de calidad reducida ("lower quality" en Q3_K_M); se recomienda Q4_K_S, Q4_K_M o superiores para uso en produccion.
- La model card no describe el proceso de entrenamiento ni posibles sesgos; no hay informacion sobre filtrado de datos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una cuantizacion de terceros conviene verificar la licencia y condiciones del modelo base `lixiaoxi45/WebThinker-R1-7B` antes de desplegarlo.
- El repositorio ocupa 68,1 GB; descargar todas las variantes no es necesario y conviene seleccionar solo la cuantizacion deseada.
- No consta que el modelo incluya de serie las herramientas de acceso a web del proyecto WebThinker; el nombre puede inducir a esperar capacidades de navegacion que requieren codigo adicional.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/WebThinker-R1-7B-GGUF
- Modelo base: https://huggingface.co/lixiaoxi45/WebThinker-R1-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/WebThinker-R1-7B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#WebThinker-R1-7B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
