# barozp/Qwen3.8-27B-Uncensored-MTPLX-3bit

## Resumen

Qwen3.8-27B-Uncensored-MTPLX-3bit es una cuantizacion de 3 bits en formato MLX de un modelo derivado de Qwen/Qwen3.8-27B, publicada por el usuario barozp. El modelo parte de la variante "Uncensored" de orcarouter, que a su vez aplica una tecnica de abliteration sobre el modelo base Qwen3.8-27B para eliminar los mecanismos de rechazo entrenados. Sobre esa base se aplica una cuantizacion de 3 bits optimizada para MLX, el framework de Apple para ejecutar modelos en silicio unificado (M-series).

La relevancia de esta ficha es doble. Por un lado, demuestra el ecosistema de derivados que se genera alrededor de modelos grandes: abliteration, cuantizacion agresiva y empaquetado para hardware de consumo. Por otro, incorpora la etiqueta MTPLX (multi-token prediction), que sugiere decodificacion especulativa integrada para acelerar la inferencia. El resultado es un modelo multimodal (image-text-to-text) de gran tamano ejecutable en un Mac con memoria unificada suficiente, algo que no seria viable con los pesos originales en bf16.

El repo ocupa 13,6 GB y esta en acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, heredada del modelo base. Los idiomas soportados declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag qwen3_5), multimodal image-text-to-text |
| Parametros totales | 27B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX); el repo solo publica esta variante |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B pertenece a la familia Qwen3.5 y es un transformer multimodal capaz de procesar imagen y texto como entrada (pipeline image-text-to-text). Sobre el se aplico abliteration, una tecnica que identifica la direccion en el espacio de activaciones responsable del comportamiento de rechazo y la proyecta fuera de los pesos, dando lugar a la variante Uncensored de orcarouter. Posteriormente barozp cuantizo los pesos a 3 bits en formato MLX y anadio el sufijo MTPLX, asociado a multi-token prediction y decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detalla el proceso exacto de cuantizacion (grupo de cuantizacion, calibracion, capas preservadas en mayor precision). La etiqueta speculative-decoding indica que el paquete incluye componentes para decodificacion especulativa, pero no se especifica la arquitectura del draft model ni el factor de aceleracion esperado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Procesamiento de imagenes como entrada (image-text-to-text): descripcion, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo base declinaria, incluyendo contenido sensible.
- Decodificacion especulativa via MTP para reducir latencia por token en hardware Apple.
- Razonamiento y generacion de codigo heredados del modelo base (sin benchmarks publicados en esta ficha).
- Ejecucion local en silicio unificado Apple mediante MLX.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Procesamiento local de documentos con imagenes en un Mac: el modelo puede recibir capturas, facturas escaneadas o paginas de PDF renderizadas y extraer texto estructurado, sin enviar datos a la nube. La cuantizacion de 3 bits lo hace viable en memoria unificada de 32-64 GB.
- Asistente conversacional privado en escritorio: al ejecutarse con MLX sobre Apple Silicon, permite conversaciones multi-turno con datos sensibles que no pueden salir de la maquina del usuario.
- Analisis de imagenes medicas o tecnicas en entornos con restricciones de confidencialidad, donde el envio a APIs externas no es aceptable y el comportamiento abliterated evita rechazos en dominios especializados.
- Prototipado de pipelines multimodales en investigacion: util para comparar el efecto de la cuantizacion a 3 bits frente al modelo en bf16 en tareas de vision-lenguaje, midiendo la degradacion introducida.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial que el modelo base rechazaria por politica de contenido.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio para medir como la eliminacion de la direccion de rechazo afecta a capacidades generales y a la coherencia en un modelo de 27B cuantizado.
- Inferencia acelerada por decodificacion especulativa: banco de pruebas para medir el speedup de MTP en MLX frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 13,6 GB, por lo que la inferencia en 3 bits requiere aproximadamente 14-16 GB de memoria unificada, mas el espacio para KV cache y el modelo draft de decodificacion especulativa.
- Hardware objetivo: Apple Silicon con memoria unificada. Un Mac con 24 GB (M4 Pro base) es el minimo practico; 32 GB o mas da margen para contexto largo y vision.
- No esta pensado para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estandar de transformers.
- Opciones de despliegue: mlx-lm y mlx-vlm para inferencia en Python; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia reducir la latencia por token frente a decodificacion estandar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MTPLX-3bit | 27B (no verificado) | no disponible | 3-bit MLX | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | bf16 | Apache 2.0 | Publico en HF |
| orcarouter/Qwen3.8-27B-Uncensored | 27B | no disponible | bf16 | Apache 2.0 | Publico en HF |

La comparativa se limita a las tres variantes de la misma familia porque no se dispone de datos de rendimiento que permitan contrastar con modelos de otros desarrolladores. La diferencia practica entre las tres es el formato: el base y el abliterated en bf16 requieren del orden de 54 GB de memoria, mientras que la variante 3-bit MLX baja a unos 14-16 GB a costa de una perdida de precision no cuantificada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma notable en modelos de este tamano; se esperan errores en razonamiento complejo, matematicas y generacion de codigo frente al bf16.
- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sexualmente explicito. No debe desplegarse en aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion, agravado por la cuantizacion agresiva y por la falta de benchmarks que permitan calibrar la fiabilidad.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion y para la redistribucion.
- El recuento de parametros no esta verificado por Hugging Face; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de la etiqueta del nombre.
- La licencia Apache 2.0 se hereda del modelo base, pero la cadena de derivados (abliteration, cuantizacion) puede introducir obligaciones adicionales no documentadas; conviene revisar las condiciones del repo gated antes de uso comercial.
- No hay garantia de mantenimiento: el repo tiene 11 descargas y 5 likes, lo que indica baja validacion por parte de la comunidad.
- Compatibilidad limitada al ecosistema MLX; migrar a otros runtimes requiere conversion y puede no preservar los componentes de decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Uncensored-MTPLX-3bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante uncensored de origen: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
