# mradermacher/OpenSkydive-Qwen3.5-4B-GGUF

## Resumen

OpenSkydive-Qwen3.5-4B-GGUF es la version cuantizada en formato GGUF del modelo Traly/OpenSkydive-Qwen3.5-4B, publicada por el usuario mradermacher. Se trata de un modelo multimodal orientado a streaming continuo (full-duplex) de video y a tareas de agente GUI (computer use), construido sobre la arquitectura Qwen 3.5 de 4.000 millones de parametros. La cuantizacion en GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y motores compatibles.

El modelo base incorpora etiquetas que apuntan a capacidades de streaming multimodal y control de interfaces graficas, lo que lo posiciona en el nicho de agentes que observan una pantalla o flujo de video y actuan sobre ella en tiempo real. La version GGUF de mradermacher ofrece un abanico amplio de niveles de cuantizacion (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB) junto con los ficheros mmproj necesarios para el proyector multimodal, lo que facilita su despliegue en entornos locales y en pipelines de inferencia ligera.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, tamano reducido (factible en GPU de 8-16 GB de VRAM) y orientacion a agentes GUI y streaming, un area en la que la mayoria de modelos de 4B no ofrecen soporte nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), multimodal con proyector mmproj |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es Traly/OpenSkydive-Qwen3.5-4B, una variante de la familia Qwen 3.5 con 4.205.751.296 parametros. Se trata de un transformer multimodal que incorpora un proyector de vision separado (los ficheros mmproj en Q8_0 y f16) para procesar entradas visuales. Las etiquetas del modelo (full-duplex, gui-agent, computer-use, video-streaming, multimodal-streaming) indican que ha sido ajustado para operar sobre flujos de video y pantallas en modo continuo, no solo sobre imagenes estaticas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de la orientacion a streaming full-duplex y al uso como agente GUI. La cuantizacion GGUF la realiza mradermacher con un pipeline estandar (convert_type: hf, quantize_version 2), y existe una version adicional con cuantizaciones ponderadas/imatrix en el repositorio hermano OpenSkydive-Qwen3.5-4B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas visuales mediante proyector multimodal (mmproj).
- Soporte de streaming multimodal y video en modo full-duplex, segun las etiquetas del modelo.
- Capacidades de agente GUI (computer use): interpretacion y accion sobre interfaces graficas.
- Integracion con endpoints compatibles (tag endpoints_compatible) para despliegue como servicio.
- No hay evidencia en la informacion disponible de soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agente de automatizacion de escritorio: el modelo puede observar capturas o flujos de pantalla y decidir acciones sobre la GUI, gracias a su entrenamiento especifico como gui-agent y a su proyector multimodal. Encaja en tareas RPA de bajo coste en equipos locales.
- Asistente de soporte con observacion de video: en escenarios donde un operador comparte pantalla o un flujo de video, el modelo puede interpretar el contenido visual y responder en tiempo real; la orientacion full-duplex permite procesar flujos continuos.
- Prototipado de agentes de computer use en estaciones de trabajo: con cuantizacion Q4_K_M (2,8 GB) puede ejecutarse en GPU de consumo, lo que facilita iterar sobre politicas de control de interfaces sin infraestructura de servidor.
- Monitorizacion de interfaces en tiempo real: el modelo puede analizar un flujo de video de una aplicacion y detectar estados o errores visuales, aprovechando las etiquetas de video-streaming.
- Evaluacion comparativa de agentes GUI: al ser un modelo de 4B con licencia Apache 2.0, sirve como linea base ligera frente a modelos mayores en experimentos academicos de computer use.
- Despliegue empaquetado en aplicaciones de escritorio: los GGUF con llama.cpp permiten embarcar el modelo en herramientas nativas sin dependencias de nube, manteniendo el proyector mmproj junto al modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin contar KV cache ni proyector): Q2_K ~2,1 GB; Q4_K_M ~2,8 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Anadir ~0,5-0,8 GB para el mmproj.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090) permite Q4_K_M o Q8_0 con holgura; para f16 se recomienda 12-16 GB (RTX 4080, RTX 4090, A10, L4).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 en tarjetas de 8 GB o mas; Q2_K y Q3 permiten incluso GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI requeririan el modelo base en formato safetensors, no la version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-Qwen3.5-4B-GGUF | ~4,2B | No disponible | Agente GUI / streaming multimodal | Apache 2.0 | GGUF en HF |
| Qwen 3.5 4B base | ~4B | No disponible | Texto/multimodal general | Apache 2.0 (segun familia Qwen) | HF (safetensors) |
| Modelos de computer use de 7B+ | 7B+ | No disponible | Agente GUI | Variables | Varios |

No se dispone de datos suficientes para establecer comparativas numericas con modelos concretos de la misma categoria; las alternativas de agentes GUI suelen ser de mayor tamano (7B o superior) y con licencias mas restrictivas.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo language; el rendimiento en castellano no esta garantizado.
- No hay resultados publicados de benchmarks, por lo que no se puede validar su rendimiento frente a alternativas.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de control de interfaz donde una accion erronea tiene consecuencias reales.
- La longitud de contexto no esta documentada; el uso con flujos de video largos puede verse limitado por el KV cache y por la ausencia de datos sobre ventana efectiva.
- Las cuantizaciones agresivas (Q2_K, Q3_K) degradan la calidad; se recomiendan Q4_K_M o superiores para tareas de agente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base hereda de Qwen 3.5, por lo que conviene revisar la licencia de la familia subyacente antes de produccion.
- La model card es minima y generada automaticamente por el cuantizador; no detalla datos de entrenamiento, sesgos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-i1-GGUF
- Lista de descargas/vision general: https://hf.tst.eu/model#OpenSkydive-Qwen3.5-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
