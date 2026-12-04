# mradermacher/Qwen3.8-27B-ARA-heretic-GGUF

## Resumen

Qwen3.8-27B-ARA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen3.8-27B-ARA-heretic, un derivado "abliterated" (eliminacion de rechazos) del modelo base Qwen3.8-27B. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, y distribuye el modelo en multiples niveles de compresion (desde Q2_K hasta Q8_0) para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo subyacente pertenece a la familia Qwen3.8, con aproximadamente 26.900 millones de parametros (26,9 B) en formato safetensors. La variante "heretic" implica que se ha aplicado una tecnica de eliminacion de rechazos (refusal removal) para que el modelo no decline peticiones que el modelo original rechazaria, lo que lo orienta a investigacion en seguridad de IA, red-teaming y evaluacion. El autor original, Richard J. Young, lo libera con acceso restringido (gated) y lo publica bajo licencia Apache 2.0, aunque con condiciones de uso orientadas a investigacion.

La relevancia actual radica en que ofrece un modelo de ~27 B en formato GGUF listo para desplegar en estaciones de trabajo con GPU de consumo, con soporte multimodal (se incluyen ficheros mmproj) y una ventana de contexto no especificada en la informacion disponible. Es una opcion practica para quienes necesitan un modelo sin filtros de rechazo para pruebas de robustez y evaluacion de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles especificos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) segun la model card; resto no disponible |
| Licencia | apache-2.0 (con acceso restringido/gated en el modelo base) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-27B (numero de capas, dimensiones, tipo de atencion, etc.). Se sabe que es un transformer de aproximadamente 26,9 B de parametros y que el modelo original ha sido sometido a un proceso de "abliteration" o eliminacion de rechazos por parte de richardyoung, que da lugar a la variante "heretic". Este proceso tipicamente implica modificar los pesos para suprimir la direccion de activacion asociada a rechazos, sin reentrenar desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1) y se ofrecen tambien cuantizaciones con imatrix en un repositorio separado (i1-GGUF). La presencia de ficheros mmproj indica soporte multimodal (vision) en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones sin filtros de rechazo (modelo "uncensored"/"abliterated").
- Capacidades multimodales (vision) segun la presencia de ficheros mmproj en el repositorio.
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles; resto no disponible.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Investigacion en seguridad de IA: el modelo, al tener eliminados los rechazos, permite estudiar como responde ante peticiones que el modelo original declinaria, facilitando analisis de alineamiento y robustez.
- Red-teaming y evaluacion: util para generar respuestas adversariales controladas y medir la eficacia de filtros de seguridad en pipelines de moderacion.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (16,6 GB) y Q5_K_M (19,3 GB), puede ejecutarse en GPUs de consumo con 24 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado de asistentes conversacionales sin restricciones: para entornos de investigacion donde se necesita explorar respuestas sin sesgo de rechazo, con la advertencia de que requiere supervision humana.
- Procesamiento multimodal en local: los ficheros mmproj permiten experimentar con entrada de imagenes junto a texto en entornos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir el impacto de la compresion en calidad (perplejidad) para un modelo de ~27 B.
- Docencia y cursos sobre modelos de lenguaje: permite a estudiantes ejecutar un modelo grande en hardware asequible y estudiar tecnicas de cuantizacion y abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero y overhead de contexto):
  - Q2_K: ~11-12 GB
  - Q3_K_M: ~14-15 GB
  - Q4_K_M: ~17-18 GB
  - Q5_K_M: ~20-21 GB
  - Q6_K: ~23-24 GB
  - Q8_0: ~29-30 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 5090 (si dispone de 32 GB) para cuantizaciones Q4 y Q5; en GPUs de 16 GB solo caben Q2_K y Q3_K_S con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con endpoints (tag endpoints_compatible). Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-ARA-heretic-GGUF (este) | ~26,9 B | no disponible | apache-2.0 (gated en base) | GGUF | Variante sin rechazos, multimodal |
| Qwen3.8-27B (base) | ~26,9 B | no disponible | apache-2.0 | safetensors | Modelo original con rechazos |
| Otras variantes heretic de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminacion de rechazos puede producir respuestas daninas, sesgadas o inapropiadas; no debe desplegarse en produccion sin filtros y supervision.
- Acceso restringido en el modelo base: el repositorio original exige solicitud manual y aceptacion de condiciones de uso (investigacion en seguridad, red-teaming, docencia, experimentacion personal).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia: Apache 2.0 en la cuantizacion, pero el modelo base tiene condiciones adicionales (gated) que deben respetarse.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero las condiciones del autor original orientan el uso a investigacion; consultar antes de un despliegue comercial.
- Sin benchmarks publicados: no hay datos objetivos de calidad que permitan comparar con alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-ARA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-ARA-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-ARA-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-ARA-heretic-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- CV del autor original: https://cv.deepneuro.ai
- Perfil del autor original: https://huggingface.co/richardyoung
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
