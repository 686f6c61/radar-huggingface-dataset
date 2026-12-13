# JMNI-Labs/DeepSeek-V4.1-Flash-1017-TrellisMX-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-FLARE es un paquete de despliegue (Flare package) publicado por JMNI-Labs para servir el checkpoint comunitario `brandonmusic/DeepSeek-V4.1-Flash-1017-TrellisMX-K2-Mix`, una variante cuantizada del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` de DeepSeek. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de inferencia empaquetado con pesos, sidecars de expertos en formato TrellisMX y tablas Engram en 4 bits, diseñado específicamente para ejecutarse en dos nodos DGX Spark con paralelismo tensorial TP2.

El paquete resuelve un problema concreto: permitir servir un modelo de gran tamaño con capacidades multimodales (pipeline image-text-to-text) en hardware de escritorio de NVIDIA, sacrificando precisión numérica a cambio de viabilidad de memoria. Mantiene la atención, los expertos compartidos, el módulo MTP (multi-token prediction), la visión y el tokenizador del modelo oficial, mientras que los expertos enrutados se sustituyen por flujos sidecar K2/K3/K4.

Es relevante ahora porque demuestra la viabilidad de servir modelos tipo DeepSeek V4 en clústeres de dos estaciones DGX Spark mediante cuantización agresiva (el 87,6 % de los expertos en 2 bits) y decodificación especulativa con hasta cinco tokens borrador verificados. La revisión documentada es `gb10-tp2-202611181217` y el paquete pesa 259 GiB firmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DeepSeek V4.1 con expertos enrutados (MoE), expertos compartidos, MTP y torre de visión; expertos enrutados como sidecars TrellisMX K2/K3/K4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, sin cifra publicada) |
| Longitud de contexto | 1.048.576 tokens por petición (sujeto a memoria KV); 16,6 millones de tokens de KV agregados en el par |
| Tipos de cuantizacion | Expertos enrutados en 2/3/4 bits (TrellisMX), tablas Engram en 4 bits K4; checkpoint base FP8 como referencia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-*.safetensors`), sidecars TrellisMX, directorio `engram/*`; paquete Flare firmado |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) que conserva del checkpoint oficial la atención, los expertos compartidos, el módulo de predicción multi-token (MTP), la torre de visión y el tokenizador. La modificación principal del paquete TrellisMX consiste en reemplazar los expertos enrutados por flujos sidecar cuantizados K2/K3/K4 (el 87,6 % de los expertos quedan en 2 bits) y almacenar las tablas Engram en 4 bits K4. El motor de inferencia es `spark-local-inference` (rama main `238817ca` más el PR #161), con `flashinfer-python[b12x]` fijado en `4fd836dc`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo base de DeepSeek y no se detallan en la información proporcionada. La innovación técnica destacable es el uso de decodificación especulativa MTP con hasta cinco tokens borrador verificados, trozos de prefill de 8192 tokens, 16 ranuras de petición concurrentes y un esquema de partición de cabezas Engram con `row_mapping`. La fidelidad del pack reportada por el autor es de 0,1306 nats de KLD medio y 87,56 % de top-1 frente al modelo de referencia.

## Capacidades

- Generación de texto multimodal: pipeline image-text-to-text, con torre de visión conservada del modelo oficial.
- Razonamiento y respuesta a preguntas de conocimiento (evaluado en GPQA Diamond).
- Predicción multi-token (MTP) con decodificación especulativa de hasta cinco tokens borrador.
- Soporte de tool calling / function calling (la validación funcional incluye una comprobación de llamada forzada a herramienta).
- Capacidades de agente y razonamiento multi-paso mediante API compatible con OpenAI.
- Contexto extremadamente largo: hasta 1.048.576 tokens por petición, verificado con una prueba de aguja en 256K (245.590 tokens).
- Concurrencia de hasta 16 peticiones simultáneas con 32 verificadas en pruebas de carga.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con una ventana de hasta 1.048.576 tokens por petición, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extracción.
- Asistentes con memoria de largo plazo: el paquete asigna unos 14 GiB de KV en total (16,6 millones de tokens agregados en el par), lo que permite mantener sesiones multi-turno muy largas en un despliegue de dos nodos.
- Procesamiento multimodal de imágenes y texto: al conservar la torre de visión, puede emplearse en tareas de descripción de imágenes, extracción de datos de capturas o documentos escaneados combinados con consultas textuales.
- Automatización de agentes con tool calling: la API compatible con OpenAI (`/v1/chat/completions`) permite integrarlo en frameworks de agentes existentes que esperan ese contrato, con soporte de llamadas a funciones.
- Inferencia por lotes en laboratorio: con throughput de prefill de 2.562 a 2.747 tok/s entre 8K y 128K, es adecuado para procesar lotes de documentos en entornos de investigación con hardware DGX Spark.
- Servicio de chat interactivo de baja concurrencia: con 32,2 tok/s a concurrencia 1 y 151,7 tok/s a concurrencia 16, cubre desde prototipos interactivos hasta servicios internos con varias decenas de usuarios.
- Evaluación de técnicas de cuantización: como artefacto reproducible con digests fijados para LUT y permutaciones 16x16, sirve para estudiar el impacto de la cuantización 2-bit en expertos sobre la calidad final.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GPQA Diamond, C16 | 44,44 % (88/198), IC 95 % Wilson 37,69-51,41 %; 43,94 % con MTP desactivado |
| GPQA Diamond, FP8 TP4 de referencia (stock) | 93,4 % |
| Fidelidad del pack (autor) | 0,1306 nats KLD medio, 87,56 % top-1; 87,6 % de expertos en 2 bits |
| Decodificación LIL 8K, C1/C2/C4/C8/C16 | 32,2 / 50,1 / 75,3 / 99,0 / 151,7 tok/s |
| Prefill LIL 8K/16K/32K/64K/128K | 2.562 / 2.592 / 2.625 / 2.718 / 2.747 tok/s |
| Aguja fría en 256K | correcta, 245.590 tokens, TTFT 101 s |
| Concurrencia 1/4/8/16/32 | todas limpias |
| Suite funcional (7 comprobaciones) | 6/7; falla la llamada forzada a herramienta (temperatura 1) |
| Suite CPU enfocada | 249 pasadas, 39 omitidas, 37 deseleccionadas; cuatro fallos preexistentes en main |
| Bring-up del primer paquete (PR #161) | prefill 2.644 / 2.833 / 2.964 tok/s en 8K / 64K / 128K; decodificación 33,0 / 88,6 / 116,3 / 178,1 tok/s en C1 / C4 / C8 / C16 |

## Requisitos de hardware

- Dos nodos DGX Spark (GB10/SM121, 48 SMs cada uno) con DGX OS basado en Ubuntu 24.04, drivers NVIDIA operativos y ConnectX-7 RoCE.
- Disco de checkpoint: 180,7 GiB en el rango 0 y 163,2 GiB en el rango 1, ambos en la misma ruta absoluta; el rango 0 necesita además acceso a la caché de Hugging Face.
- Disco del paquete: unos 259 GiB en el rango 0; el rango 1 recibe una cuota de 81,5 GiB en el primer arranque (unos 128 GiB en disco según la validación).
- Memoria unificada: el servicio reserva unos 14 GiB de KV en total y deja el resto de la memoria unificada de cada Spark disponible.
- Puertos: TCP 29900 entre nodos, TCP 29800 en el primer Spark y TCP 8000 para clientes.
- No cabe en GPU de consumo convencional: requiere el clúster de dos DGX Spark con TP2; no se documenta soporte para RTX 4090, A100 o H100.
- Despliegue mediante el runtime `flare` (rama `ds41-trellismx`, PR #161) con `uv sync --locked --extra prepare` y el overlay `patches/vendor-ds41-trellismx-20261118.tgz` (sha256 `795e7958c9c416e97fe283de6fdb81466c1ed93896e4ff5e48e46d2d690b149d`).
- No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible; la API expuesta es compatible con OpenAI en `http://FIRST_SPARK:8000/v1`.
- Latencia y throughput: TTFT de 101 s en una aguja fría de 256K; decodificación de 32,2 a 151,7 tok/s según concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-TrellisMX-FLARE (este paquete) | no disponible (MoE) | 1.048.576 | MIT | Dos DGX Spark, runtime flare | Cuantización TrellisMX 2/3/4 bits; GPQA 44,44 % |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MIT | Requiere hardware de mayor escala | Referencia oficial; sin cuantización TrellisMX |
| brandonmusic/DeepSeek-V4.1-Flash-1017-TrellisMX-K2-Mix | no disponible | no disponible | MIT | Checkpoint comunitario | Fuente del pack; este paquete lo empaqueta para TP2 |
| Referencia stock FP8 TP4 | no disponible | no disponible | MIT | Cuatro rangos TP4 | GPQA Diamond 93,4 % frente al 44,44 % del pack |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización degrada gravemente el rendimiento: GPQA Diamond cae del 93,4 % (FP8 TP4) al 44,44 % (TrellisMX C16), con un IC 95 % amplio (37,69-51,41 %).
- El paquete lleva firma de desarrollo (`local-development`); es obligatorio usar `--dangerously-approve-key` y `--dangerously-accept-publisher` hasta que exista una firma de producción.
- Requiere la rama del motor `ds41-trellismx` (PR #161); una versión estándar de `flare-inference` anterior a ese PR no puede cargarlo.
- El paquete no incluye el prefill/atención con sharding por filas (PR #282-#284) ni la lectura anticipada de Engram (PR #267), que siguen como PR abiertos.
- Riesgo de alucinación: no cuantificado en la información disponible; la fidelidad del pack es de 0,1306 nats KLD medio, lo que implica divergencia respecto al modelo de referencia.
- La comprobación funcional de llamada forzada a herramienta falla (6/7), lo que supone un caveat para pipelines de agentes en producción.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- El despliegue exige hardware específico (dos DGX Spark con ConnectX-7) y una configuración de red y disco concreta; no es portable a otros entornos sin trabajo adicional.
- La licencia es MIT, pero el autor indica revisar y aceptar la licencia del modelo antes de usarlo.
- El rendimiento en lotes medios y altos es un 13-16 % inferior al del primer paquete, atribuido al motor y a `b12x` más recientes.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-TrellisMX-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint comunitario: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1017-TrellisMX-K2-Mix
- PR del parche TrellisMX: https://github.com/NVIDIA/spark-local-inference/pull/161
- Repositorio del motor: https://github.com/NVIDIA/spark-local-inference
