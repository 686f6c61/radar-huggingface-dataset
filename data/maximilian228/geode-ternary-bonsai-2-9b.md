# Maximilian228/Geode-Ternary-Bonsai-2-9B

## Resumen

Geode-Ternary-Bonsai-2-9B es un empaquetado de pesos en formato propietario de la aplicacion Geode para Android, desarrollado por Maximilian228 a partir del modelo Ternary Bonsai 2 9B de PrismML, que a su vez es una cuantizacion ternaria de Qwen3.5-9B. El modelo convierte cada peso en un valor ternario (-1, 0 o +1) multiplicado por una escala compartida por cada grupo de 64, lo que permite ejecutar un modelo denso de 9B parametros en aproximadamente 2,8 GB de almacenamiento en un telefono movil.

La relevancia principal es que demuestra inferencia completamente local en dispositivos moviles, sin nube ni cuenta de usuario, con capacidad de vision (image-text-to-text), ventana de contexto de hasta 262.144 tokens y aceleracion sobre la NPU Hexagon de Qualcomm. El pack incluye dos variantes: `T2/`, para telefonos de 64 bits con 8 GB o mas de RAM, y `NPU/`, disenada para ejecutar todo el modelo en la NPU Hexagon v73 o superior del Snapdragon.

Arquitectura hibrida Gated DeltaNet + atencion, mismo vocabulario que los demas modelos Qwen de Geode, y capa MTP (Multi-Token Prediction) de PrismML para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion (transformer con capas lineales), con capa MTP para drafting |
| Parametros totales | 9B (metadatos del Hub: 86.016; pesos ternarios comprimidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens (con cache de contexto de 8 bits o de 4 bits) |
| Tipos de cuantizacion | Ternaria (codigos de 2 bits, escala fp16 por grupo de 64); MTP en 8 bits (T2) o 4 bits (NPU); encoder de vision en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Geode (`geode.json`, `dense.bin`, `small.bin`, `model.v2dn`, `mtp.bin`, `embed.bin`, `tokenizer.bin`, `vision/vision.v2.bin`). No es GGUF y no carga en otros runtimes |
| Tamano del repositorio | 7,3 GB |
| Tamano de los packs | T2: 3,3 GB (2,6 GiB + 0,46 GiB vision); NPU: 3,0 GB (2,4 GiB + 0,43 GiB vision) |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-gguf y Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9B parametros con diseno hibrido que combina capas Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion clasica. Sobre esa base, PrismML aplica una cuantizacion ternaria: cada peso se representa con un codigo de 2 bits que toma valores -1, 0 o +1, acompanado de una escala fp16 compartida por cada grupo de 64 pesos. Ademas, PrismML anade una capa MTP (Multi-Token Prediction) que actua como modelo drafter para decodificacion especulativa, validando cada token propuesto antes de aceptarlo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los pesos ternarios se usan tal cual los distribuye PrismML, sin recuantizar, con las entradas rotadas por Hadamard incorporadas. En la variante NPU, los codigos ternarios se mantienen en 2 bits pero se multiplican en 4 bits mediante una escala de grupo de 3 bits como multiplo de una escala por fila, de modo que la unidad matricial de la NPU opere en enteros de 4 bits. La capa MTP en NPU usa GPTQ de 4 bits sobre entradas transformadas por los signos del modelo y una transformada de Hadamard.

## Capacidades

- Generacion de texto en ingles y codigo, con calidad cercana a la del modelo ternario en precision completa (KL 0,0039 y 97,8 % de coincidencia en el token superior segun la model card).
- Comprension de imagenes (pipeline image-text-to-text): el encoder de vision en 8 bits procesa fotos de 960 x 1056 en 0,84 s en un Snapdragon 8 Elite.
- Razonamiento multi-turno con contexto muy largo: hasta 262.144 tokens con cache de 8 o 4 bits.
- Decodificacion especulativa mediante la capa MTP, con una tasa de acierto de los drafts del 84 % en la variante de 4 bits.
- Ejecucion completamente local en Android, sin nube ni cuenta, con motor de inferencia propio de Geode.
- Modulo opcional "Fewer refusals" (desactivado por defecto): un vector de control de 4.096 valores por capa (capas 11-31) en formato llama.cpp que resta la direccion de rechazo del flujo residual, reduciendo las negativas del modelo (KL 0,016 y 95,7 % de coincidencia en el token superior frente al modelo base).
- Soporte de API local en Geode (parametro `"fewer_refusals": true` en las peticiones).
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente personal offline en Android: el modelo corre integramente en el telefono sin conexion ni cuenta, con conversaciones persistidas en almacenamiento y contexto de hasta 262K tokens, adecuado para usuarios que requieren privacidad total.
- Analisis de imagenes en movilidad: el encoder de vision en 8 bits permite describir, resumir o extraer informacion de fotos tomadas con el telefono en menos de un segundo por imagen en hardware Snapdragon 8 Elite.
- Generacion y revision de codigo en el dispositivo: el modelo hereda las capacidades de codigo de Qwen3.5-9B y puede usarse en editores moviles o terminales Android para autocompletado y explicacion de fragmentos.
- Prototipado de agentes locales: la ventana de 262K tokens y la decodificacion especulativa con MTP permiten mantener sesiones largas de razonamiento multi-paso en el telefono, aunque sin tool calling documentado.
- Investigacion sobre cuantizacion ternaria en produccion: el pack sirve como referencia reproducible de un modelo 9B ternario ejecutandose en NPU Hexagon, con metricas de KL y coincidencia de token superior documentadas frente a llama.cpp y frente a precision completa.
- Evaluacion de despliegue en NPU: el pack `NPU/` esta pensado para medir rendimiento y calidad en Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5, con cifras de 1.610 a 2.120 tokens/s de prompt y 35 a 44 tokens/s de respuesta.
- Reduccion de rechazos en asistentes: el add-on opcional de refusal steering permite ajustar el comportamiento del modelo en aplicaciones donde las negativas por defecto resultan excesivas, con un coste de calidad medido (KL 0,016).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta metricas internas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| KL frente a llama.cpp con GGUF de PrismML (codigo / ingles) | 0,00004 / 0,00010 |
| Coincidencia de token superior frente a llama.cpp (codigo / ingles) | 100 % / 98,4 % |
| Desviacion de pesos de la variante NPU frente a PrismML | 4,1 % |
| KL de la variante NPU frente al modelo ternario en precision completa | 0,0039 |
| Coincidencia de token superior de la variante NPU | 97,8 % |
| Error relativo de logits con cache de 8 bits / 4 bits | 1-3 % / 4,5-11 % |
| Acierto de drafts MTP de 4 bits | 84 % |
| Velocidad de prompt en Snapdragon 8 Elite (NPU) | 150-160 tokens/s (2.120 tokens/s en lectura por bloques de 1.024) |
| Velocidad de respuesta en Snapdragon 8 Elite | 12-14,5 tokens/s sin MTP; 14,4-15 tokens/s con MTP; 40-44 tokens/s en el pack NPU |
| Velocidad de prompt a 8K / 32K / 131K de contexto | 1.950 / 1.550 / 830 tokens/s |
| Velocidad en Snapdragon 8 Gen 2 | 1.610 tokens/s de prompt, 35 tokens/s de respuesta |
| Memoria en ejecucion | ~4,4 GB (incluida copia de pesos en NPU); ~18 MB por 1.000 tokens con cache de 8 bits, ~10 MB con 4 bits |

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 4,4 GB en ejecucion en el pack NPU (incluida la copia de pesos en la NPU); 2,3 GB para el modelo y 2,4 GB totales a 4K de contexto, 4,8 GB a 262K con cache de 4 bits.
- Requisitos del pack T2: telefonos de 64 bits con 8 GB de RAM o mas.
- Requisitos del pack NPU: Snapdragon con NPU Hexagon v73 o superior (8 Gen 2, 8 Gen 3, 8 Elite, 8 Elite Gen 5) y 8 MB de memoria VTCM de la NPU; el 8s Gen 3 con 3 MB no es compatible. Requiere Geode 0.10.38 o posterior.
- No cabe en GPU de consumo convencionales porque el formato es propietario de Geode y no carga en vLLM, llama.cpp, Ollama ni TGI. El modelo base GGUF de PrismML (prism-ml/Ternary-Bonsai-2-9B-gguf) si podria ejecutarse con llama.cpp en CPU o GPU, pero no se proporcionan requisitos de VRAM para ese formato.
- Latencia y throughput: 0,84 s por foto de 960 x 1056 en Snapdragon 8 Elite; respuestas a 40-44 tokens/s con MTP en el pack NPU y 12-15 tokens/s en el pack T2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecucion local en movil |
|---|---|---|---|---|---|
| Geode-Ternary-Bonsai-2-9B | 9B denso | 262.144 | Ternaria 2 bits + escalas | Apache 2.0 | Si, via app Geode en Android |
| prism-ml/Ternary-Bonsai-2-9B-gguf | 9B denso | No disponible | Ternaria 2 bits (GGUF) | No disponible | Si, via llama.cpp en CPU |
| Qwen/Qwen3.5-9B | 9B denso | No disponible | FP16/BF16 y cuantizaciones estandar | No disponible | Posible con cuantizacion agresiva, mayor huella de memoria |
| Modelos 7-9B en Q4 GGUF (p. ej. Llama 3.1 8B) | 8-9B denso | 8K-128K segun modelo | 4 bits | Variable | Si, pero con mayor tamano (~5 GB) y sin vision en muchos casos |

La ventaja diferencial del pack es el tamano reducido (2,8 GB de pesos ternarios) combinado con vision y contexto de 262K, a cambio de un formato propietario que solo funciona en Geode.

## Limitaciones y advertencias

- El formato de pesos es propietario de Geode (`geode.json` y ficheros `.bin`/`.v2dn`); no es GGUF y no se puede cargar en llama.cpp, vLLM, Ollama, TGI ni otros runtimes.
- La variante NPU solo funciona en Snapdragon con Hexagon v73 o superior y 8 MB de VTCM; en otros telefonos la app no ofrece descarga.
- La cuantizacion ternaria introduce degradacion medible: 4,1 % de desviacion de pesos en NPU, KL 0,0039 frente a precision completa y error relativo de logits de hasta 11 % con cache de 4 bits.
- El modulo "Fewer refusals" reduce las negativas del modelo pero altera las activaciones (KL 0,016), con riesgo de aumentar respuestas inapropiadas si se activa sin supervision.
- No hay informacion sobre idiomas soportados; la model card solo menciona ingles y codigo en las evaluaciones.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas funciones.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 9B cuantizado, es esperable un comportamiento inferior al de modelos mayores en tareas de razonamiento complejo.
- La licencia Apache 2.0 se aplica al pack, pero el modelo base Qwen3.5-9B y la cuantizacion de PrismML pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- El repositorio tiene solo 214 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-Ternary-Bonsai-2-9B
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicacion Geode: https://geode.tifu.xyz
