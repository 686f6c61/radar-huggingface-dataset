# hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-4bit es una cuantizacion en 4 bits para MLX de una version "abliterated" del modelo Qwen4-35B-A3B de Alibaba Qwen. La abliteracion es una tecnica de modificacion de pesos que elimina o atenua la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo resultante responde a peticiones que la version original rechazaria. El autor de esta conversion es el usuario hiyori-akane, que publica el resultado en formato MLX (Apple Silicon) con pesos safetensors.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parametros nominales y 3B parametros activos por token, segun la nomenclatura del ID. No obstante, el recuento real de parametros en los safetensors es de 55.964.637.075, es decir, unos 56B totales, lo que sugiere que la etiqueta "35B" del nombre no coincide con el numero efectivo de pesos almacenados. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidades multimodales de vision.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo reciente de Qwen, y por otro ilustra el ecosistema de conversiones MLX para equipos Apple Silicon. El acceso esta restringido (gated) en Hugging Face y el repositorio no registra descargas ni likes en el momento de la consulta, por lo que se trata de una publicacion muy reciente y de baja difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (~56B segun safetensors; el nombre indica 35B) |
| Parametros activos | 3B (segun nomenclatura A3B del ID) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), tal como indica el tag qwen4_moe. La variante aqui publicada es una cuantizacion en 4 bits realizada con la libreria MLX de Apple, pensada para ejecucion en hardware Apple Silicon (chips M-series). El pipeline image-text-to-text confirma que el modelo acepta imagenes y texto como entrada y genera texto, es decir, incorpora un codificador visual ademas del tronco de lenguaje.

Sobre el proceso de abliteracion no se dispone de detalles tecnicos en la informacion proporcionada: no se especifica que capas se modificaron, que metodo se empleo (proyeccion de la direccion de rechazo, edicion de pesos, etc.) ni si hubo recalibracion posterior. Tampoco hay datos sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus ni si se aplicaron fases de RLHF o DPO. Toda esta informacion debe consultarse en la model card del modelo base Qwen/Qwen4-35B-A3B, que no se ha proporcionado. La cuantizacion a 4 bits introduce una perdida de precision adicional respecto al modelo original que no esta cuantificada en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Procesamiento de imagenes junto con texto (image-text-to-text), lo que permite tareas de descripcion, respuesta a preguntas sobre imagenes y dialogos multimodales.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se detallan en la informacion disponible.
- Comportamiento sin censura: la abliteracion elimina o reduce los rechazos del alineamiento original, de modo que el modelo responde a solicitudes que la version base declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (no se mencionan etiquetas think).
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazo y a la calidad de las respuestas, comparandolo con el modelo base en el mismo hardware Apple Silicon.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo alineado rechazaria, ejecutandose localmente en un Mac con MLX.
- Procesamiento de imagenes en local: descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y dialogos sobre contenido visual, sin enviar datos a la nube gracias al despliegue MLX en Apple Silicon.
- Prototipado rapido en equipos Apple: desarrolladores que trabajan en Mac pueden cargar el modelo en 4 bits con MLX para experimentar con un MoE multimodal sin necesidad de GPUs dedicadas.
- Analisis de conversaciones multilingues japones-ingles: traduccion y resumen de interacciones en ambos idiomas, aprovechando el soporte declarado de ja y en.
- Evaluacion de cuantizacion 4-bit: comparar la calidad de esta conversion MLX frente al modelo base en tareas de razonamiento y generacion para medir la degradacion introducida por la cuantizacion.
- Base para fine-tuning posterior: al estar en formato MLX y con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 32,1 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos, mas overhead para el contexto y el codificador visual.
- Hardware objetivo: Apple Silicon con MLX. Un Mac con 36 GB o 48 GB de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) es el minimo practico; 64 GB o mas ofrece margen para contextos largos.
- GPU dedicadas (NVIDIA/AMD): no aplica directamente, ya que el formato es MLX y no se distribuyen pesos GGUF ni safetensors estandar en este repositorio.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere memoria unificada de Apple Silicon, no VRAM de tarjeta grafica.
- Opciones de despliegue: MLX (libreria mlx), mlx-lm y utilidades equivalentes para Apple Silicon. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-MLX-4bit (este) | ~56B totales, 3B activos | no disponible | MLX 4-bit | apache-2.0 | Abliterated, multimodal, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | ~56B totales, 3B activos | no disponible | safetensors | no disponible | Version alineada original, con rechazos |
| Otras conversiones abliterated de la familia Qwen | no disponible | no disponible | GGUF / MLX | variable | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con alternativas concretas no puede completarse con rigor porque no se han proporcionado datos de benchmarks ni especificaciones del modelo base. Se recomienda consultar la model card oficial de Qwen/Qwen4-35B-A3B para establecer la referencia.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ofensivo o ilegal sin filtro. No es apto para despliegues publicos sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la cuantizacion a 4 bits y por la modificacion de pesos de la abliteracion, que puede degradar la coherencia en tareas de razonamiento.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion 4-bit introduce perdida de precision respecto al modelo base no cuantificado; no se han publicado evaluaciones de esa degradacion.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El formato MLX limita el uso a hardware Apple Silicon; no es portable a GPUs NVIDIA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El recuento real de parametros (~56B) no coincide con el "35B" del nombre, lo que puede inducir a error al planificar requisitos de memoria.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia de pruebas independientes de calidad o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/
