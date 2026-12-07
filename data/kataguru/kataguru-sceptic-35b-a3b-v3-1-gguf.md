# kataguru/Kataguru-Sceptic-35B-A3B-v3.1-GGUF

## Resumen

Kataguru-Sceptic-35B-A3B-v3.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 35.247.133.824 parametros totales, publicado por el colectivo kataguru bajo licencia Apache 2.0. Segun los metadatos de Hugging Face, esta orientado a tareas de tipo image-text-to-text y declara soporte para ingles y fines. La nomenclatura "A3B" sugiere aproximadamente 3.000 millones de parametros activos por token, aunque el dato exacto de parametros activos no aparece confirmado en la informacion disponible.

El modelo se distribuye en formato GGUF con un tamano de repositorio de 45,1 GB, lo que lo hace apto para inferencia local en llama.cpp, LM Studio u Ollama. Su modelo base es la version sin cuantizar kataguru/Kataguru-Sceptic-35B-A3B-v3.1. Es relevante sobre todo por su enfasis declarado en finlandes y en capacidades multilingues dentro de una arquitectura MoE de tamano medio.

No obstante, la model card oficial marca esta release como **deprecated**: los pesos han sido retirados del Hub para centrar el catalogo en arquitecturas mas recientes, y el autor recomienda migrar a Vipunen-35B-A4B (flagship finlandes/multilingue con top_k=10) o a Polyglot-274E-v3.2 (que unifica los 10 idiomas del ecosistema). Cualquier evaluacion o despliegue nuevo deberia partir de esas alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura A3B; detalles no disponibles |
| Parametros totales | 35.247.133.824 |
| Parametros activos | aproximadamente 3.000 millones por token (inferido de "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo es GGUF; se desconoce la lista exacta de quants) |
| Idiomas soportados | en, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); modelo base en safetensors |
| Modelo base | kataguru/Kataguru-Sceptic-35B-A3B-v3.1 |
| Pipeline declarado | image-text-to-text |
| Tamano del repositorio | 45,1 GB |
| Estado | deprecated |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que se trata de un modelo MoE de 35.247 millones de parametros totales, con una designacion "A3B" que apunta a un regimen de activacion de aproximadamente 3.000 millones de parametros por token. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y salida de texto, aunque no se detalla el codificador visual ni el esquema de fusion modal.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card de esta release se limita al aviso de deprecacion y a la redireccion a los modelos sucesores; no incluye informacion de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y finlandes.
- Procesamiento de entrada de imagen con salida de texto (pipeline image-text-to-text declarado).
- Arquitectura MoE con activacion parcial, orientada a reducir coste de inferencia frente a un modelo denso del mismo tamano total.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, fi).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento explicito (thinking mode), audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Asistencia en finlandes para atencion al cliente: el modelo declara soporte nativo de finlandes, por lo que puede gestionar conversaciones en ese idioma en sectores como servicios publicos o comercio electronico. La ventana de contexto no esta confirmada, asi que habria que validarla antes de usarlo con historiales largos.
- Procesamiento de documentos con imagen en entorno local: al declarar pipeline image-text-to-text y distribuirse en GGUF, permite extraer y resumir texto de capturas o escaneos en estaciones de trabajo sin conexion.
- Despliegue en portatil o estacion con GPU de consumo: con 35.247 millones de parametros totales y activacion parcial de aproximadamente 3.000 millones, es candidato para inferencia local con llama.cpp u Ollama usando cuantizaciones agresivas.
- Prototipado de asistentes bilingues ingles-finlandes: util para equipos que necesitan un unico modelo que cubra ambos idiomas en demos y pruebas internas.
- Traduccion y adaptacion de contenido entre ingles y finlandes: el par de idiomas declarado encaja con tareas de localizacion editorial o tecnica.
- Investigacion sobre arquitecturas MoE: el modelo sirve como referencia para estudiar el equilibrio entre parametros totales y activos en un rango de 35B, aunque su estado deprecated limita su valor como linea base reproducible.
- Evaluacion comparativa de cuantizaciones GGUF: el repo de 45,1 GB permite medir degradacion de calidad y throughput entre niveles de cuantizacion en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo MoE de 35.247 millones de parametros totales requiere almacenar todos los pesos; en cuantizacion de 4 bits el peso ronda los 18-20 GB, y en 8 bits unos 35 GB. Estas cifras son estimaciones de calculo, no datos del autor.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria esperar un funcionamiento comodo en A100 40/80 GB, H100 y L40S; en consumer, RTX 4090 (24 GB) solo con cuantizaciones de 4 bits o inferiores y posible offload a RAM.
- Cabe en GPU de consumo: probablemente si, en GPUs de 24 GB con cuantizacion de 4 bits y descarga parcial de capas a CPU; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama, segun las recomendaciones de la propia model card para la release sucesora; transformers figura como libreria declarada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-v3.1 | 35.247 millones | aproximadamente 3.000 millones (inferido) | no disponible | Apache 2.0 | deprecated |
| kataguru/Vipunen-35B-A4B | no disponible | no disponible (top_k=10) | no disponible | no disponible | activo, sucesor recomendado |
| kataguru/Kataguru-Sceptic-35B-A3B-Polyglot-274E-v3.2 | no disponible | no disponible | no disponible | no disponible | activo, sucesor recomendado |

No se dispone de datos de rendimiento comparativo entre estas variantes. La comparativa se limita a la informacion de la model card y de los metadatos del Hub.

## Limitaciones y advertencias

- Modelo marcado como deprecated: los pesos han sido retirados del Hub y el autor redirige a Vipunen-35B-A4B y Polyglot-274E-v3.2. No es una base recomendada para nuevos despliegues en produccion.
- Cobertura idiomatica reducida: solo ingles y finlandes declarados; el rendimiento en castellano no esta garantizado ni documentado.
- Ausencia de datos de entrenamiento: sin informacion sobre dataset, alineamiento (RLHF/DPO) ni filtros de seguridad, no es posible evaluar sesgos conocidos.
- Riesgo de alucinacion: no cuantificado por el autor; debe asumirse el riesgo habitual de los modelos generativos y validar salidas en dominios criticos.
- Capacidades multimodales declaradas pero no documentadas: el pipeline image-text-to-text no viene acompanado de detalles sobre resolucion de imagen, tareas soportadas ni limites.
- Longitud de contexto desconocida: impide planificar casos de uso con documentos largos o conversaciones extensas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al tratarse de una release retirada conviene revisar los terminos de los modelos sucesores antes de migrar.
- Trazabilidad limitada: con 1 like y sin benchmarks publicos, la validacion externa del modelo es practicamente inexistente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1-GGUF
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Sucesor recomendado para GGUF local: https://huggingface.co/kataguru/Vipunen-35B-A4B-GGUF
- Release complementaria Polyglot: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Polyglot-274E-v3.2-GGUF
- Catalogo del autor: https://huggingface.co/kataguru
