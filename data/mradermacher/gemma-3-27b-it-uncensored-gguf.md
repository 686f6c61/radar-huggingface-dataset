# mradermacher/gemma-3-27b-it-uncensored-GGUF

## Resumen

mradermacher/gemma-3-27b-it-uncensored-GGUF es la version cuantizada en formato GGUF de braindao/gemma-3-27b-it-uncensored, un derivado de Gemma 3 27B IT de Google con el alineamiento de seguridad atenuado. El modelo original pertenece a la familia Gemma 3, una arquitectura transformer densa de 27.009.346.304 parametros publicada por Google en 2025, y esta variante ha sido reajustada para reducir los rechazos en conversaciones.

El repositorio lo mantiene mradermacher, cuantizador conocido por publicar amplios catalogos de GGUF para ejecucion local. Incluye cuantizaciones estaticas desde Q2_K hasta Q8_0 y ficheros mmproj (multi-modal supplement) que sugieren la presencia del codificador de vision heredado de Gemma 3. Con 693 descargas y 2 likes, es un paquete de nicho orientado a usuarios que quieren ejecutar un modelo de 27B en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

Su relevancia ahora radica en la combinacion de un tamano manejable para GPU consumer de gama alta, la disponibilidad de cuantizaciones muy comprimidas (Q2_K de 10,6 GB) y la eliminacion de filtros de seguridad, algo buscado por investigadores y desarrolladores que trabajan en generacion creativa sin restricciones o en entornos controlados de investigacion sobre seguridad y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3, 27B) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversion desde safetensors via transformers) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 27B IT de Google, una arquitectura transformer densa con 27.009.346.304 parametros. La variante braindao/gemma-3-27b-it-uncensored ha sido modificada para atenuar el alignment de seguridad del modelo instruct original, lo que se denomina habitualmente "uncensored": se reduce la probabilidad de que el modelo emita rechazos ante solicitudes sensibles. No se documentan en la informacion disponible los detalles del proceso de desafinado (si fue mediante fine-tuning adicional, merging o abliteration).

mradermacher se limita a publicar las cuantizaciones estaticas en GGUF generadas desde el checkpoint original en transformers, con un tipo de conversion "hf". Se ofrecen tambien los ficheros mmproj (Q8_0 y f16), que constituyen el complemento multimodal necesario para que el codificador de vision de Gemma 3 funcione dentro del formato GGUF en llama.cpp. No hay informacion disponible sobre datos de entrenamiento, uso de RLHF/DPO posterior, ni innovaciones tecnicas especificas de esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Capacidades de razonamiento, codigo y matematicas heredadas de Gemma 3 27B IT.
- Capacidades multimodales (vision) segun la presencia de ficheros mmproj, si bien la model card no lo detalla explicitamente.
- Uso como modelo conversacional (tag conversational en el Hub).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Comportamiento "uncensored": menor frecuencia de rechazos en consultas sensibles.
- Soporte de tool calling / agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de LLM (red-teaming): permite estudiar como un modelo sin alineamiento reforzado responde a prompts adversarios, sirviendo como linea base para evaluar tecnicas de jailbreak y mitigacion en entornos controlados.
- Generacion creativa sin restricciones: escritores que necesitan ficcion con tematicas adultas o violentas pueden beneficiarse de un modelo que no rechaza estas solicitudes, ejecutandolo en local con llama.cpp o LM Studio.
- Educacion e investigacion academica: el formato GGUF con cuantizacion Q4_K_M (16,6 GB) permite ejecutar el modelo en una RTX 4090 o A6000 para experimentos reproducibles sin depender de APIs externas.
- Desarrollo de prototipos en entornos air-gapped: al ser ejecutable localmente, encaja en laboratorios o infraestructuras sin conexion que requieren un LLM de 27B de calidad cercana a Gemma 3 IT sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: el repositorio cubre desde Q2_K a Q8_0 y un modelo i1 aparte (imatrix), lo que permite medir degradacion de calidad frente a tamano para investigaciones sobre cuantizacion.
- Analisis de imagenes (si el mmproj funciona): tareas de captioning o descripcion visual ejecutables con llama.cpp y el fichero mmproj-Q8_0 en un flujo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB con Q2_K (10,6 GB), 16 GB con Q4_K_M (16,6 GB), 20 GB con Q5_K_M (19,4 GB) y 29 GB con Q8_0 (28,8 GB). A estos numeros hay que sumar el espacio para la cache KV, cuya magnitud depende del contexto configurado.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 o RTX 6000 Ada para cuantizaciones Q8_0 y contextos largos; RTX 4090 (24 GB) es el punto dulce para Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) usando Q4_K_M o Q5_K_M; en GPUs de 16 GB como RTX 4060 Ti 16 GB o RTX 4080 con Q3_K_M/Q4_K_S y contexto corto; en 12 GB solo con cuantizaciones Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, KoboldCpp, text-generation-webui y otros clientes que consuman GGUF. vLLM y TGI no estan orientados a GGUF, aunque vLLM tiene soporte experimental.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-3-27b-it-uncensored-GGUF | 27B densos | no disponible | no disponible | GGUF en HF | Derivado uncensored de Gemma 3 27B IT |
| braindao/gemma-3-27b-it-uncensored | 27B densos | no disponible | no disponible | safetensors en HF | Modelo base del GGUF |
| Google Gemma 3 27B IT | 27B densos | no disponible | Gemma Terms of Use | HF, Vertex AI | Version oficial con alineamiento completo |
| mradermacher/gemma-3-27b-it-uncensored-i1-GGUF | 27B densos | no disponible | no disponible | GGUF con imatrix | Cuantizaciones de mayor calidad |

La comparativa detallada de rendimiento frente a otros modelos de 27B (por ejemplo Qwen 2.5 32B, Yi 34B o Mistral Small) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", puede generar contenido considerado sensible, ofensivo o peligroso sin los filtros habituales de Gemma 3 IT; no debe desplegarse en aplicaciones de cara al publico sin moderacion adicional.
- La licencia no esta indicada en el repo: procede verificar la licencia del modelo base (Gemma Terms of Use) porque, si no ha cambiado, restringe ciertos usos comerciales y exige aceptar terminos especificos.
- Riesgo de alucinacion propio de un modelo de 27B sin datos de evaluacion publicados en esta ficha.
- Solo idioma ingles declarado en los metadatos; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta publicada en los metadatos del repo; en la practica depende de la configuracion de llama.cpp y del espacio de cache KV disponible.
- Las cuantizaciones Q2_K y Q3_K_S pierden calidad de forma notable; se recomienda Q4_K_M o superior para tareas de razonamiento.
- No se documentan datos sobre tool calling ni soporte de agentes; no asumir su funcionamiento.
- El proceso de "uncensoring" puede degradar capacidades de seguimiento de instrucciones y aumentar la probabilidad de respuestas indeseadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-3-27b-it-uncensored-GGUF
- Modelo base: https://huggingface.co/braindao/gemma-3-27b-it-uncensored
- Variante con imatrix: https://huggingface.co/mradermacher/gemma-3-27b-it-uncensored-i1-GGUF
- Pagina de descarga de mradermacher: https://hf.tst.eu/model#gemma-3-27b-it-uncensored-GGUF
- Guia de uso de GGUF de TheBloke (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora: https://www.nethype.de/
