# dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8` es un checkpoint cuantizado en FP8 del modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario dakeldani en Hugging Face el 28 de diciembre de 2026. Se trata de un modelo de lenguaje conversacional con arquitectura MoE (los tags `qwen4_moe` y `moe` lo confirman) que soporta entradas de imagen y texto de forma conjunta (`image-text-to-text`) y genera texto como salida.

La nomenclatura del identificador indica que el modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones de parametros activos por token. La variante FP8 es una cuantizacion de precision reducida del checkpoint base, orientada a reducir el uso de memoria frente al formato original. El prefijo del repositorio sugiere un fine-tuning o variante de tipo "filibustero-cyber-red", aunque no se ha publicado informacion detallada al respecto.

Su relevancia practica radica en ser una extraccion FP8 de un modelo multimodal MoE grande con licencia Apache 2.0, pero el repositorio presenta cero descargas, cero likes, acceso restringido (gated) y no incluye una model card extensa con benchmarks, composicion de entrenamiento o estandares de idioma. El tamano completo del repo (61,0 GB) es notablemente superior al esperado para un checkpoint FP8 de 35B, lo que puede deberse a artefactos adicionales no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); tag `qwen4_moe` |
| Parametros totales | 35.000 millones (segun el identificador del modelo; no verificado) |
| Parametros activos | 3.000 millones (segun el identificador del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien compatible con libreria transformers) |

Nota: Hugging Face indica explicitamente que el recuento de parametros no esta verificado y solicita no inferir tamano de pesos ni VRAM a partir de los nombres.

## Arquitectura y entrenamiento

El repositorio declara el tag `qwen4_moe`, lo que implica una arquitectura de mezcla de expertos. Para un MoE de tipo Qwen con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, es razonable esperar una activacion dispersa de un numero reducido de expertos por token, aunque el numero exacto de expertos, el top-k, la dimension de las cabezas de atencion y el tipo de atencion (estandar, sliding window, GQA) no estan documentados en la informacion disponible.

El tag `image-text-to-text` indica capacidad multimodelo con entrada de vision y texto. El tag `fp8` y el campo `base_model:quantized:Qwen/Qwen4-35B-A3B` confirman que este checkpoint es una cuantizacion FP8 del modelo base, no un modelo entrenado desde cero. Los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF/DPO o preferencias) no estan disponibles en la informacion proporcionada. Tampoco hay informacion publicada sobre el proceso de cuantizacion FP8 (escala por canal, per-tensor o dinamica, calibracion).

## Capacidades

- Generacion de texto conversacional multi-turno (`conversational`, `text-generation`).
- Capacidad multimodelo con texto e imagen como entrada (`image-text-to-text`).
- Arquitectura MoE que reduce el coste por token pese al total de parametros.
- Precision FP8 para inferencia con menor huella de memoria.
- Compatibilidad con la libreria `transformers` y con la etiqueta `endpoints_compatible`, que sugiere alojamiento en infraestructura gestionada.
- No hay evidencia publicada sobre tool calling, function calling, modo de razonamiento extendido, agentes, matemáticas o generacion de codigo especifica para este checkpoint.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de chat multimodal en produccion: el modelo acepta imagenes y texto y puede gestionar conversaciones multi-turno; su activacion MoE de 3B parametros activos reduce el coste computacional frente a un modelo denso equivalente en inferencia.
- Inferencia en GPUs de memoria limitada: la cuantizacion FP8 permite cargar el checkpoint con menor huella que el formato original, facilitando el despliegue en plataformas con GPUs H100/L40S o A100 80 GB.
- Prototipado con transformers: es compatible con el pipeline `text-generation` y con `AutoModelForImageTextToText`, lo que permite integrarlo rapidamente en una aplicacion Python existente.
- Tareas de descripcion y analisis de imagenes: el soporte image-text-to-text permite generar descripciones, responder preguntas sobre imagenes o resumir capturas en un flujo de trabajo interno.
- Despliegue en endpoints gestionados: el tag `endpoints_compatible` indica que puede servirse via Hugging Face Inference Endpoints sin cambios de infraestructura.
- Experimentacion academica con MoE cuantizado: util como referencia para estudiar el impacto de FP8 en modelos MoE de 35B, comparando calidad frente al checkpoint original.
- Base para fine-tuning adicional: al ser Apache 2.0 y safetensors, es tecnica y legalmente posible aplicar adapters o LoRA en un dominio especifico, aunque no se documentan recetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 61,0 GB. Para un modelo de 35B en FP8 el peso esperado ronda los 35-40 GB, por lo que los ~20 GB extra del repositorio pueden deberse a ficheros adicionales (optimizador, tokenizer, variantes) no documentados.
- VRAM estimada para inferencia: no disponible de forma exacta; con cuantizacion FP8 y carga completa se situaria previsiblemente en el rango de 40-50 GB para activar el modelo, aunque no se ha verificado el recuento de parametros.
- GPU recomendadas: H100 80 GB, A100 80 GB, L40S 48 GB (esta ultima con margen ajustado), multiples GPUs con tensor parallelism si el total no cabe en un solo dispositivo.
- Cabe en GPU consumer: con activacion completa en FP8 probablemente no en RTX 4090 (24 GB) sin offloading; no se documenta configuracion de offloading a CPU.
- Opciones de despliegue: `transformers` (soporte confirmado), vLLM, TGI, llama.cpp/GGUF (no confirmado en el repo, dependera de si existen conversiones FP8 o de la participacion de los kernels cuantizados). Ollama no esta confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8 | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Cuantizacion FP8, repo de 61 GB, 0 descargas, gated |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 (segun el campo del repo) | Modelo base original; referencia para comparar calidad FP8 frente a precision completa |
| Alternativas MoE abiertas de tamano comparable | no disponible | no disponible | no disponible | No se proporcionan datos para una comparativa rigurosa |

Comparativa limitada a los datos disponibles. No hay informacion publicada en el repositorio sobre calidad, benchmarks ni idiomas que permita contrastar con otros modelos abiertos.

## Limitaciones y advertencias

- Acceso restringido (gated): para descargar el modelo es necesario aceptar condiciones en Hugging Face. No es un modelo de descarga directa sin autenticacion.
- Cero descargas y cero likes: no hay evidencia publica de uso ni validacion por parte de la comunidad.
- Recuento de parametros no verificado: el autor y la plataforma indican que el numero de parametros no esta comprobado; no se debe asumir 35B/3B sin verificacion.
- Tamano de repo (61 GB) superior al esperado para FP8 de 35B: puede contener artefactos no documentados o pesos en precisiones adicionales.
- Ausencia de model card detallada: no hay datos sobre datos de entrenamiento, sesgos, idiomas soportados, alineacion ni evaluacion de seguridad.
- La cuantizacion FP8 puede degradar calidad frente al modelo original en tareas de razonamiento, matematicas y generacion larga; no hay evaluaciones publicadas que cuantifiquen esta degradacion.
- Nombre del repositorio ("filibustero-cyber-red") sugiere un fine-tuning orientado a un dominio o estilo especifico, sin documentacion sobre el contenido o proposito.
- Riesgo de alucinacion: inherente a modelos de lenguaje; sin evaluaciones, no es cuantificable.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado es recomendable revisar tambien la licencia del modelo base y los terminos del autor del checkpoint cuantizado.
- Advertencia de produccion: no usar en entornos criticos sin evaluar previamente calidad, seguridad y sesgos mediante pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
