# cloudmark/cloudmark-voice-qwen3-14b

## Resumen

cloudmark-voice-qwen3-14b es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen3-14B-Base, desarrollado por el usuario cloudmark. Su funcion es reescribir prosa neutra en el estilo de un autor concreto, en este caso el del blog cloudmark.github.io. No es un modelo de proposito general, sino un artefacto de transferencia de estilo entrenado con pares de parrafos: una parafrasis neutra generada por un modelo de chat como entrada y el parrafo original del autor como objetivo.

El adaptador continua el entrenamiento de YixuanEvenXu/Qwen3-14B-Base-HIP-adapter, vinculado al trabajo de Xu et al. "Base Models Look Human To AI Detectors" (2026). Esta es la segunda version del adaptador: la primera se entreno con 328 pares y esta la reemplaza con 1.259 pares de entrenamiento y 159 de validacion, extraidos de documentos que el autor escribio antes de la existencia de los modelos de chat (79.367 palabras en los pares de entrenamiento).

La relevancia del modelo es acotada y experimental: sirve para estudiar transferencia de estilo y deteccion de texto generado por IA. El propio autor advierte que su uso previsto es la investigacion y que no debe emplearse para evadir sistemas de integridad academica, autoria o procedencia. El repositorio tiene 50 descargas y ningun "like" en el momento de la consulta, lo que refleja su caracter niche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B-Base |
| Parametros totales | no disponible (el adaptador ocupa 4,1 GB en safetensors; el modelo base Qwen3-14B-Base tiene 14 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-14B-Base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, entrenados en float32) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 aplicado sobre Qwen3-14B-Base, un transformer decoder-only de 14 mil millones de parametros. El entrenamiento consistio en una sola pasada con tasa de aprendizaje 5e-5, schedule coseno, 3% de warm-up, batch efectivo de 4 y precision de 32 bits sobre una GPU de Apple, con una duracion total de 22 minutos. El dataset se construyo a partir de 1.259 pares de entrenamiento y 159 de validacion, con parrafos de entre 25 y 160 palabras; los mas largos se dividieron en fronteras de frase y se descartaron los compuestos mayoritariamente por formulas, referencias, pies de foto o enlaces.

La perdida sobre los 159 pares de validacion fue de 1,014 antes del entrenamiento, 0,807 tras la primera pasada, 0,823 tras la segunda y 0,968 tras la tercera; se publica la primera pasada. Sobre los 50 parrafos de blog reservados para probar la primera version, la perdida fue de 0,797 (la primera version obtuvo 0,808). No se documenta uso de RLHF ni DPO; el entrenamiento es puramente supervisado sobre pares de parafrasis y original.

## Capacidades

- Reescritura de prosa neutra en el estilo de un autor concreto (transferencia de estilo).
- Parafrasis de parrafos de 25 a 160 palabras.
- Generacion de texto condicionada por plantilla con etiquetas source_text y target_text.
- Generacion con muestreo multiple (num_return_sequences) para producir varias candidatas por entrada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio de transferencia de estilo: el adaptador permite analizar como un modelo de 14B puede aproximar la voz de un autor concreto a partir de pares de parafrasis, util para investigacion en procesamiento de lenguaje natural.
- Investigacion sobre deteccion de texto generado por IA: el autor documenta experimentos con GPTZero dentro de un pipeline con guardas, lo que permite estudiar la robustez de los detectores frente a reescrituras estilisticas.
- Generacion de variantes de un mismo parrafo: con temperature 1.0, top_p 0.95 y cinco secuencias por entrada, se obtienen varias reescrituras candidatas para comparar o seleccionar.
- Experimentos de evaluacion de perdida: los pares de validacion permiten medir la perdida del adaptador frente al modelo base y frente a versiones anteriores.
- Docencia sobre LoRA y PEFT: el repositorio incluye el codigo de uso con peft y transformers, lo que lo convierte en un ejemplo practico de adaptador de bajo coste (22 minutos de entrenamiento).
- Analisis de sesgo estilistico: la model card reporta la frecuencia de "we" (21,8 por 1.000 palabras frente a 5,1 del texto fuente y 29,5 del autor), lo que permite estudiar como el adaptador aproxima rasgos estilisticos medibles.
- Reproduccion de experimentos de autoria: util para replicar el trabajo de Xu et al. sobre adaptadores de estilo sobre modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de validacion y resultados de un detector de IA:

| Metrica | Resultado |
|---|---|
| Perdida en validacion (159 pares), antes del entrenamiento | 1,014 |
| Perdida en validacion, tras pasada 1 (publicada) | 0,807 |
| Perdida en validacion, tras pasada 2 | 0,823 |
| Perdida en validacion, tras pasada 3 | 0,968 |
| Perdida en 50 parrafos de blog reservados (primera version) | 0,797 |
| Perdida en 50 parrafos de blog reservados (version anterior) | 0,808 |
| Frecuencia de "we" por 1.000 palabras (adaptador) | 21,8 |
| Frecuencia de "we" por 1.000 palabras (texto fuente) | 5,1 |
| Frecuencia de "we" por 1.000 palabras (autor) | 29,5 |
| GPTZero, una pasada sin guardas | 100% IA |
| GPTZero, pipeline con guardas (12 parrafos, 5 ejecuciones) | 89, 80, 66, 81 y 97% humano (media 83%, desviacion tipica 11,5) |
| GPTZero, diez pasadas sin comprobacion final (4 ejecuciones) | 89, 74, 0 y 96% |
| GPTZero, cinco pasadas | 43 y 0% |

## Requisitos de hardware

- El adaptador ocupa 4,1 GB en safetensors, pero requiere cargar el modelo base Qwen3-14B-Base para funcionar.
- VRAM estimada para inferencia: no disponible de forma explicita; con el modelo base de 14B en float16 se necesitan aproximadamente 28 GB solo para los pesos, mas el adaptador y la cache de activaciones.
- GPU recomendadas: A100, H100 o GPUs con al menos 40 GB de VRAM para el modelo base en float16; el autor menciona ejecucion en MPS (Apple GPU) o CUDA.
- En GPU de consumo: no cabe en tarjetas de 8-16 GB sin cuantizacion del modelo base; no se documenta una version cuantizada del adaptador.
- Opciones de despliegue: peft junto con transformers (el autor muestra el codigo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento duro 22 minutos en una GPU de Apple, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cloudmark-voice-qwen3-14b | adaptador LoRA sobre 14B | no disponible | Adaptador de estilo | apache-2.0 | Hugging Face, 50 descargas |
| YixuanEvenXu/Qwen3-14B-Base-HIP-adapter | adaptador LoRA sobre 14B | no disponible | Adaptador de estilo (predecesor) | no disponible | Hugging Face |
| Qwen/Qwen3-14B-Base | 14 mil millones | no disponible | Modelo base | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador cambia hechos: la model card advierte explicitamente que se comprueben todos los numeros y afirmaciones contra el texto fuente.
- Una sola pasada fue puntuada como 100% IA por GPTZero; los resultados favorables dependen de un pipeline con guardas (diez pasadas, cinco candidatos, comprobacion de numeros, longitud y terminos clave, y retroceso a una pasada anterior si hay errores).
- Las cifras de GPTZero provienen de un unico detector y un texto corto, por lo que no son generalizables.
- Riesgo de alucinacion: al ser un modelo de reescritura estilistica, puede introducir afirmaciones no presentes en el texto fuente.
- Sesgos conocidos: no documentados de forma explicita; la frecuencia de "we" sugiere una aproximacion imperfecta al estilo del autor (21,8 frente a 29,5 por 1.000 palabras).
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto del adaptador.
- Restricciones de licencia: la licencia es apache-2.0, pero los autores del adaptador de partida solicitan no usarlo para evadir sistemas de integridad academica, autoria o procedencia, ni para presentar texto maquina como propio.
- Uso previsto limitado a investigacion y estudio de transferencia de estilo y deteccion de texto generado por IA.
- No se documenta soporte para tool calling, agentes ni despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloudmark/cloudmark-voice-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Adaptador de partida: https://huggingface.co/YixuanEvenXu/Qwen3-14B-Base-HIP-adapter
- Blog del autor: https://cloudmark.github.io
- Paper de referencia: Xu et al., "Base Models Look Human To AI Detectors", 2026 (no se proporciona URL directa en la informacion disponible)
