# danyloooah/reax-g2-w3avg3

## Resumen

reax-g2-w3avg3 es un modelo de lenguaje publicado en Hugging Face por el usuario danyloooah bajo licencia Apache 2.0. El nombre y las etiquetas (`reax`, `gemma4`) sugieren que se trata de un modelo derivado o fusionado a partir de la familia Gemma de Google, probablemente mediante alguna tecnica de merging de pesos (el sufijo `w3avg3` apunta a un promedio ponderado de tres checkpoints). El repositorio tiene acceso restringido (gated) y fue creado el 1 de diciembre de 2026.

El dato mas solido disponible es el recuento de parametros obtenido de los pesos en safetensors: 31.273.088.876 parametros, es decir, aproximadamente 31,3 mil millones. Esto lo situa en la franja de modelos de tamano medio-grande, comparable a Gemma 2 27B o Gemma 3 27B. El tamano del repositorio (62,6 GB) es coherente con pesos en precision bf16/fp16 para ese numero de parametros.

La relevancia de esta ficha es limitada por la escasez de documentacion: no hay model card publica con detalles de entrenamiento, benchmarks ni idiomas soportados. Se trata, por tanto, de un modelo experimental de la comunidad, no de un lanzamiento oficial, y debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only derivada de Gemma) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna mas alla de las etiquetas del repositorio. La etiqueta `gemma4` indica que el modelo parte de la familia Gemma, y el sufijo `w3avg3` sugiere una fusion de pesos (weight averaging) de tres variantes, una tecnica habitual en la comunidad para combinar checkpoints afinados con distintos objetivos. No obstante, no hay confirmacion oficial de esta interpretacion.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Al ser un modelo derivado de Gemma, es plausible que herede parte del preentrenamiento y del alineamiento del modelo base, pero esto no puede confirmarse con la informacion disponible. No se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto: capacidad esperada por herencia de la familia Gemma, aunque no verificada en este checkpoint.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (el campo de idiomas aparece vacio).
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

Dado que no existe model card ni ejemplos de uso, ninguna de estas capacidades puede darse por confirmada sin evaluacion propia.

## Casos de uso

- Evaluacion comparativa de merges: usar el modelo como referencia en experimentos de fusion de pesos para medir si el promedio de tres checkpoints mejora respecto a los originales en tareas de generacion abierta.
- Investigacion sobre herencia de alineamiento: comprobar si un modelo fusionado conserva las salvaguardas y el estilo de respuesta del Gemma base, util para estudiar como se degrada el alineamiento tras el merging.
- Generacion de texto en prototipos internos: con 31,3 B de parametros y licencia Apache 2.0, puede servir para pruebas de generacion en entornos controlados donde no se exige soporte oficial.
- Fine-tuning posterior: al estar en safetensors y con licencia permisiva, es candidato para ajuste supervisado en dominios concretos, siempre que se valide primero su calidad base.
- Benchmarking de infraestructura: util para medir throughput y latencia de despliegues con vLLM o TGI en GPUs de 80 GB con pesos bf16.
- Estudio de licencias y trazabilidad: caso practico para analizar como se aplica Apache 2.0 a un modelo derivado de otro con terminos propios (Gemma), lo que exige revisar la compatibilidad.

Ninguno de estos casos esta respaldado por documentacion oficial; se derivan del tamano, el formato y la licencia del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de cache KV; en la practica requiere GPUs de 80 GB (A100 80GB, H100 80GB) para contexto moderado.
- Cuantizacion a 8 bits: en torno a 32-35 GB, viable en una A100 40GB o en dos RTX 4090.
- Cuantizacion a 4 bits: en torno a 16-18 GB, posible en una RTX 4090 (24 GB) o RTX 3090, con perdida de calidad no evaluada.
- Despliegue: vLLM o TGI para serving en GPUs; llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles; dependeran del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reax-g2-w3avg3 | ~31,3 B | no disponible | Apache 2.0 | Gated en HF, 7 descargas |
| Gemma 2 27B | 27 B | 8K | Gemma Terms | Publico en HF |
| Gemma 3 27B | 27 B | 128K | Gemma Terms | Publico en HF |
| Qwen2.5 32B | 32,5 B | 128K | Apache 2.0 | Publico en HF |

La comparativa es orientativa: no hay datos de rendimiento de reax-g2-w3avg3 que permitan contrastarlo con estas alternativas. Ademas, la licencia Apache 2.0 declarada en el repo puede entrar en conflicto con los terminos de Gemma si el modelo deriva de ella, lo que conviene verificar antes de un uso comercial.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones.
- Riesgo elevado de alucinacion y comportamiento impredecible al ser un merge no documentado.
- Idiomas soportados desconocidos; no se garantiza un buen rendimiento en castellano.
- Contexto maximo desconocido, lo que impide planificar usos con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- Posible incompatibilidad de licencia: Apache 2.0 sobre un derivado de Gemma puede no ser valido segun los terminos del modelo original.
- Sin cuantizaciones oficiales ni integracion en frameworks; el soporte depende del usuario.
- Comunidad practicamente nula (7 descargas, 0 likes): sin validacion externa ni issues reportados.

## Enlaces

- Hugging Face: https://huggingface.co/danyloooah/reax-g2-w3avg3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
