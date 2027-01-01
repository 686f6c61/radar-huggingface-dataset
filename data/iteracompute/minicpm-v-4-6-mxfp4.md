# IteraCompute/MiniCPM-V-4.6-MXFP4

## Resumen

MiniCPM-V-4.6-MXFP4 es una cuantizacion MXFP4 de pesos publicada por IteraCompute sobre el modelo multimodal open source MiniCPM-V-4.6 de OpenBMB. Se trata de un modelo vision-language de arquitectura hibrida DeltaNet mas torre de vision, orientado a entornos de inferencia con memoria muy limitada: la cuantizacion deja el repositorio en 1,74 GiB frente a los 2,42 GiB del checkpoint BF16 original, un 28,1% menos.

La propuesta tecnica no es una cuantizacion agresiva uniforme, sino una cuantizacion arquitectura-consciente con `compressed-tensors` y perfil OCP MXFP4 (W4A4/W4A16): se han comprimido 150 matrices lineales y se han mantenido intactos en BF16/FP32 aquellos modulos sensibles a la degradacion, como la torre de vision, el merger multimodal, las compuertas DeltaNet y las normas y embeddings (1,50 GiB protegidos). El resultado esta pensado para ejecutarse en una unica GPU de 2 a 4 GB, lo que abre la inferencia multimodal local en portatiles y hardware de borde.

Su relevancia practica viene de que el modelo base es un VLM de alta adopcion (el autor declara mas de 128.000 descargas mensuales y 880 likes en el repositorio upstream) y de que esta variante facilita desplegarlo en GPU asequibles y en servidores con vLLM. La licencia Apache-2.0, heredada del upstream, permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido DeltaNet + torre de vision (`MiniCPMV4_6ForConditionalGeneration`) |
| Parametros totales | no disponible (el autor no publica recuento de parametros para esta variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con `compressed-tensors`, perfil OCP MXFP4 (W4A4 / W4A16), 150 matrices lineales cuantizadas y 1,50 GiB de modulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada de openbmb/MiniCPM-V-4.6) |
| Formato de pesos | safetensors (un unico shard, 1,74 GiB / 1,87 GB) |

Nota: la model card indica que la cuantizacion es *weight-only*, con SQNR medio de reconstruccion de pesos de 18,925 dB (minimo 18,20 dB, equivalente a un RMSE del 11,32%). El formato esta disenado para su consumo por vLLM y por el ecosistema `compressed-tensors`.

## Arquitectura y entrenamiento

El modelo base es `MiniCPMV4_6ForConditionalGeneration`, un VLM de tipo hibrido que combina bloques DeltaNet (atencion lineal con estado recurrente, con compuertas explícitas `in_proj_a`, `in_proj_b`, `conv1d` y `A_log`) con una torre de vision y un modulo merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. IteraCompute no reentrena el modelo: parte de la revision fijada `97328f3c2d70c4645b6a35594807eb6932068635` del repositorio upstream y aplica una cuantizacion post-entrenamiento.

La cuantizacion identifica que modulos toleran FP4 y cuales no. Las matrices lineales de las capas del lenguaje se cuantizan a MXFP4, mientras que la torre de vision, el merger, las compuertas DeltaNet, los embeddings y las normas permanecen en BF16/FP32 para evitar la perdida de precision que produciria un gran deterioro en tareas visuales. El autor declara verificacion estructural (formas de tensores de escala correctas, ausencia de valores NaN e Inf y sumas SHA256 para comprobar integridad de ficheros).

No hay datos publicados sobre el corpus de preentrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. Tampoco se especifica el metodo de calibracion utilizado por IteraCompute (solo se indica que la evaluacion se ha hecho mediante SQNR de reconstruccion por tensor offline).

## Capacidades

- Generacion de texto conversacional y multimodal a partir de imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes: descripcion, respuesta a preguntas sobre contenido visual y OCR implícito, con la precision heredada del modelo base; el autor recomienda validar tareas visuales en hardware destino.
- Razonamiento visual en varios pasos, si bien no se publiciten evaluaciones de este repositorio.
- Capacidad de inferencia en dispositivos de borde, gracias a la reduccion del peso a 1,74 GiB.
- Idiomas: ingles y chino; no se anuncia cobertura multilingue adicional.
- Integracion con el ecosistema de inferencia de vLLM mediante `compressed-tensors`, incluyendo soporte de endpoints compatibles.
- Compatibilidad con la API de transformers (`library_name: transformers`, tag `endpoints_compatible`).
- No se anuncia soporte explicito de tool calling, agentes, modo thinking, audio o codigo como capacidades diferenciales en la informacion disponible.

## Casos de uso

- Inferencia multimodal local en portatiles y mini-PCs: el checkpoint ocupa 1,74 GiB en disco y esta pensado para una GPU de 2 a 4 GB, por lo que se puede ejecutar un VLM en equipos sin GPU discretas de gama alta y sin depender de la nube.
- Gestion documental con fotos y capturas: clasificacion y extraccion de informacion de imagenes de documentos, etiquetas o recibos en un flujo de escritorio, donde la variante cuantizada reduce el coste de mantener el modelo residente en memoria.
- Asistentes de borde para accesibilidad: descripcion de imagenes en tiempo real dentro de aplicaciones de escritorio o moviles con un unico modelo de 2-4 GB, siempre que el usuario requiera baja latencia en local.
- Procesamiento por lotes en servidores modestos con vLLM: al soportar el formato `compressed-tensors`, se puede desplegar en un endpoint compatible con OpenAI/Anthropic usando menos memoria por instancia, lo que permite mayor densidad de replicas.
- Prototipado rapido de aplicaciones VLM con la libreria transformers: el uso de safetensors en un unico shard simplifica la carga y facilita pruebas de concepto antes de escalar a un despliegue con vLLM.
- Investigacion en cuantizacion: util como referencia reproducible de cuantizacion arquitectura-consciente (MXFP4 con modulos sensibles protegidos) para comparar con NVFP4 u otras variantes del mismo modelo.
- Soluciones de privacidad en local: procesamiento de imagenes confidenciales (documentos medicos, material interno) sin salida a la nube, al ejecutarse integramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card declara explicitamente que no se afirma ninguna mejora de precision respecto al modelo upstream y que la verificacion se limita a SQNR de reconstruccion de pesos, integridad estructural y comprobaciones de NaN/Inf. El unico dato numerico de calidad disponible es:

| Metrica de cuantizacion | Valor |
|---|---|
| Reconstruccion SQNR media | 18,925 dB |
| Reconstruccion SQNR minima | 18,20 dB |
| RMSE equivalente | 11,32% |
| Matrices lineales cuantizadas | 150 (0,25 GiB empaquetados) |
| Modulos protegidos para BF16/FP32 | 1,50 GiB |

Para evaluar tareas descendentes el autor recomienda ejecutar evaluaciones sobre el hardware objetivo.

## Requisitos de hardware

- VRAM estimada: el autor fija como objetivo minimo 1 GPU de 2-4 GB. El peso en disco es 1,74 GiB y hay 1,50 GiB de modulos en BF16/FP32, por lo que el estado completo del modelo (pesos mas KV/estado DeltaNet) debe reservar movilizacion extra sobre esos 2 GB.
- GPU recomendadas: gama de borde de 2-4 GB (portatiles, mini-PCs, plataformas integradas); funciona tambien en GPU de escritorio con mas memoria. No se publica lista de modelos concretos como A100, H100 o RTX 4090, pero cualquiera con 4 GB o menos de memoria disponible en teoria deberia poder alojar los pesos.
- Cabida en GPU de consumo: si, al estar disenado para el segmento de 2-4 GB; no obstante, la memoria efectiva debe cubrir pesos (1,74 GiB) mas estado de inferencia y picos de activaciones, por lo que tarjetas por debajo de 2 GB dara error con casi toda certeza.
- Opciones de despliegue: transformers (`library_name`), vLLM (soportado por el formato `compressed-tensors` y el tag `vllm`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible; al ser un formato FP4 y no GGUF, la ruta practica pasa por vLLM o por transformers con el soporte correspondiente.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.6-MXFP4 (este) | no disponible | no disponible | MXFP4 (`compressed-tensors`), 1,74 GiB | Apache-2.0 | Hugging Face, IteraCompute API |
| openbmb/MiniCPM-V-4.6 (base) | no disponible | no disponible | BF16 nativo, 2,42 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM-V-4.6-NVFP4 | no disponible | no disponible | NVFP4 | Apache-2.0 (heredada) | Hugging Face |
| Otros VLM de borde comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El contraste mas directo es con el modelo base: misma arquitectura y licencia, pero el repositorio MXFP4 reduce el espacio de pesos un 28,1% a costa de una cuantizacion de 150 matrices lineales. La variante NVFP4 del mismo autor es la alternativa si se dispone de hardware NVIDIA con soporte nativo FP4 en servidor (no se ofrecen detalles de tamano ni SQNR de esa variante en la informacion disponible).

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: el SQNR medio de 18,925 dB y el RMSE equivalente del 11,32% indican una reconstruccion aproximada de los pesos; el autor no garantiza que la precision en tareas visuales o de texto iguale a la del modelo BF16.
- Sin evaluaciones de tareas: no hay benchmarks publicados (MMLU, HumanEval, GSM8K, tareas VQA u OCR), por lo que cualquier requisito de calidad en produccion exige evaluacion propia previa al despliegue.
- Cobertura de idiomas limitada: solo ingles y chino. No hay garantia de calidad en castellano ni en otras lenguas, a pesar de ser un modelo de pipeline conversacional.
- Alucinacion: como todo VLM generativo, puede inventar contenido sobre imagenes ambiguas o de baja resolucion; no se dispone de datos especificos de tasa de alucinacion.
- Sesgos: no se publica informacion sobre sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Restricciones de licencia: Apache-2.0 heredada; el uso comercial esta permitido con atribucion y manteniendo el aviso de licencia. Si se accede a traves de la plataforma IteraCompute API, la model card menciona una comision no reembolsable del 8% por servicio de pago.
- Compatibilidad de formatos: al ser `compressed-tensors` con FP4, no es un GGUF; los flujos basados en llama.cpp u Ollama requieren conversion externa o no estan soportados.
- Tamano de pesos no verificado: la model card advierte de que el recuento de parametros del repositorio no esta verificado y que no se debe inferir tamano de pesos ni VRAM a partir de el.
- Repositorio muy reciente: 0 descargas y 0 likes en el momento de la ficha; la validacion por la comunidad es inexistente, lo que aumenta el riesgo de problemas no detectados en despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-V-4.6-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Variante NVFP4: https://huggingface.co/IteraCompute/MiniCPM-V-4.6-NVFP4
- Hub de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- Precios y comisiones: https://iteracompute.com/pricing/
- Enrutamiento automatico: https://iteracompute.com/auto/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Formato compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Imagen de portada: https://huggingface.co/IteraCompute/MiniCPM-V-4.6-MXFP4/resolve/main/assets/iteracompute-cover.png
