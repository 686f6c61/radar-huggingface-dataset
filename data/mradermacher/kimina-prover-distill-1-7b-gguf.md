# mradermacher/Kimina-Prover-Distill-1.7B-GGUF

## Resumen

Kimina-Prover-Distill-1.7B-GGUF es la version cuantizada en formato GGUF del modelo project-numina/Kimina-Prover-Distill-1.7B, un modelo especializado en demostracion formal de teoremas y razonamiento matematico generado por distillation. La cuantizacion la realiza mradermacher, un actor conocido en el ecosistema open source por publicar versiones GGUF de modelos populares para su uso en entornos con recursos limitados.

El modelo original cuenta con aproximadamente 2.030 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos (1.7B nominales). Esta disenado para generar y verificar pruebas formales, una tarea donde el razonamiento paso a paso y la precision logica son criticas. Su relevancia actual radica en la posibilidad de ejecutar un modelo de razonamiento matematico especializado en hardware de consumo gracias a las cuantizaciones disponibles (desde Q2_K de 1.0 GB hasta Q8_0 de 2.3 GB).

Esta ficha cubre la version cuantizada de mradermacher; los datos de arquitectura, entrenamiento y capacidades provienen de la informacion disponible en el Hub y la model card del cuantizador, que remite al modelo base de project-numina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base; no detallada en la informacion disponible) |
| Parametros totales | 2.031.739.904 (~2.03B segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors via transformers |
| Cuantizador | mradermacher |
| Modelo base | project-numina/Kimina-Prover-Distill-1.7B |
| Tamano del repositorio | 18.6 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion disponible. Por los metadatos del Hub (tags `transformers`, `chat`, `base_model:quantized`), se trata de un modelo transformer con capacidad conversacional, derivado por destilacion de un modelo de mayor tamano orientado a la demostracion formal de teoremas. El nombre "Kimina-Prover" y el sufijo "Distill" sugieren un proceso de destilacion desde un prover de mayor capacidad hacia una variante compacta de 1.7B.

La version distribuida aqui es una cuantizacion estatica realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, generada a partir de la conversion de pesos Hugging Face a GGUF. Existe tambien una variante con cuantizaciones ponderadas/imatrix (i1-GGUF) publicada por el mismo autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion con formato de chat (`chat`, `conversational`).
- Razonamiento matematico y demostracion formal de teoremas (proposito principal del modelo base Kimina-Prover).
- Generacion de pruebas paso a paso, adecuada para tareas de interpretacion de lenguaje natural a lenguajes formales de demostracion.
- Soporte multilingue limitado al ingles.
- Capacidad de ejecucion local via GGUF en multiples backends.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Demostracion formal de teoremas en entornos educativos: el modelo puede asistir en la generacion de pruebas formales verificables, ejecutandose localmente en un portatil mediante llama.cpp u Ollama con cuantizaciones Q4_K_M o superiores.
- Investigacion en razonamiento matematico con recursos limitados: investigadores sin acceso a clusters GPU pueden experimentar con un modelo de prover compacto usando Q8_0 (2.3 GB) para minimizar la perdida de calidad.
- Integracion en pipelines de verificacion de pruebas: sirve como generador de candidatos de demostracion que luego se validan con un verificador formal externo, aprovechando su bajo coste de inferencia.
- Prototipos de asistentes de matematicas en aplicaciones de escritorio: el modelo de 1.7B cabe en GPU de consumo y puede empaquetarse en aplicaciones de escritorio con llama.cpp.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite estudiar la degradacion de calidad frente al modelo base.
- Despliegue en dispositivos edge o CPU: las cuantizaciones Q2_K (1.0 GB) y Q3_K_S (1.1 GB) permiten ejecucion en entornos sin GPU dedicada, aunque con perdida de calidad notable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~1.0 GB; Q3_K_S ~1.1 GB; Q4_K_S ~1.3 GB; Q4_K_M ~1.4 GB; Q5_K_M ~1.6 GB; Q6_K ~1.8 GB; Q8_0 ~2.3 GB; f16 ~4.2 GB (tamanos de fichero; la VRAM real incluira overhead del contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM libre para cuantizaciones Q4/Q5; RTX 3060 6GB, RTX 4060, RTX 4090 (ampliamente sobredimensionada para este modelo) son suficientes. En el segmento profesional, cualquier A100/H100 esta sobredimensionada; el modelo esta pensado para hardware modesto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos 5-6 anos con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base puede usarse con transformers y vLLM/TGI si se prefiere formato safetensors, aunque la informacion disponible no confirma compatibilidad probada con dichos servidores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kimina-Prover-Distill-1.7B-GGUF (este) | ~2.03B | No disponible | Apache 2.0 | GGUF | Cuantizacion comunitaria; especializado en prover |
| project-numina/Kimina-Prover-Distill-1.7B | ~2.03B | No disponible | Apache 2.0 | Safetensors | Modelo base oficial, no cuantizado |
| DeepSeek-Prover-V1.5 (referencia de categoria) | No disponible | No disponible | No disponible en esta informacion | No disponible | Otro prover formal de codigo abierto, no comparado aqui por falta de datos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- La model card del cuantizador no describe el comportamiento del modelo; las capacidades y limitaciones reales deben consultarse en la model card del modelo base (project-numina/Kimina-Prover-Distill-1.7B).
- Las cuantizaciones Q2_K y Q3_K introducen perdida de calidad significativa; para tareas de demostracion formal donde la precision es critica, se recomienda Q6_K o Q8_0.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en demostracion formal cualquier paso erroneo invalida la prueba, por lo que se recomienda validacion externa.
- El modelo esta entrenado principalmente en ingles; el soporte de castellano no esta garantizado.
- No se documenta la longitud de contexto; no asumir ventanas largas para pruebas extensas.
- La licencia Apache 2.0 permite uso comercial, pero las licencias y condiciones del modelo base deben respetarse (en este caso tambien Apache 2.0 segun el Hub).
- El modelo tiene una comunidad pequena (313 descargas, 0 likes en el momento de la consulta), por lo que el soporte y la validacion comunitaria son limitados.
- No se documentan mecanismos de seguridad o alineacion especificos en la informacion disponible.

## Enlaces

- [Hugging Face: mradermacher/Kimina-Prover-Distill-1.7B-GGUF](https://huggingface.co/mradermacher/Kimina-Prover-Distill-1.7B-GGUF)
- [Modelo base: project-numina/Kimina-Prover-Distill-1.7B](https://huggingface.co/project-numina/Kimina-Prover-Distill-1.7B)
- [Cuantizaciones i1/imatrix del mismo autor](https://huggingface.co/mradermacher/Kimina-Prover-Distill-1.7B-i1-GGUF)
- [Pagina de resumen de descargas del autor](https://hf.tst.eu/model#Kimina-Prover-Distill-1.7B-GGUF)
- [Model requests / FAQ del cuantizador](https://huggingface.co/mradermacher/model_requests)
- [Referencia de uso de GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Analisis de cuantizaciones de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
