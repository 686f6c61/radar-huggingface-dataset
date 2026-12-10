# FlowingVector/plug-0-beta2

## Resumen

Plug-0-beta2 es un modelo de lenguaje conversacional de pequeno tamano (111.024.640 parametros) desarrollado por FlowingVector. Se trata de la segunda iteracion de la familia Plug y, segun el autor, no es un modelo nuevo sino una correccion de Plug-0-beta1: conserva los pesos preentrenados de beta1 y rehace unicamente el ajuste fino supervisado sobre un conjunto de conversaciones mas amplio y depurado. Su proposito declarado es la investigacion y el aprendizaje, no la produccion.

Arquitectura transformer decoder-only de estilo GPT-2 small: 12 capas, anchura 768, 12 cabezas de atencion y una longitud de contexto de 1.024 tokens. El vocabulario es un BPE a nivel de byte de 16.384 tokens. El modelo se distribuye en FP32 (safetensors) y en dos cuantizaciones GGUF (F16 y Q8_0), lo que permite ejecutarlo en hardware muy modesto.

Su relevancia es la de un caso de estudio reproducible: un modelo entrenado desde cero sobre unos 2.100-2.300 millones de tokens de FineWeb y ajustado en una sola RTX 3060, con pesos convertidos desde un checkpoint en C# y verificados contra la implementacion original. Es util para entender el ciclo completo de entrenamiento y despliegue de un SLM, no como sustituto de modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT-2 small): 12 capas, anchura 768, 12 cabezas |
| Parametros totales | 111.024.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP32 (safetensors), F16 (GGUF), Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32), GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la forma exacta de GPT-2 small: 12 capas, dimension 768 y 12 cabezas de atencion, con un vocabulario BPE a nivel de byte de 16.384 tokens y contexto de 1.024 tokens. La implementacion en PyTorch vive en un unico fichero `modeling.py` de unas 130 lineas y no carga mediante `transformers`; el tokenizador si es compatible con `AutoTokenizer.from_pretrained`. La capa de salida tiene un sesgo que las builds antiguas de llama.cpp ignoran, lo que degrada las respuestas.

El entrenamiento se divide en dos fases. Primero, un preentrenamiento desde cero sobre aproximadamente 2.100-2.300 millones de tokens, mayoritariamente de FineWeb, con contexto de 1.024 tokens; estos pesos son los mismos que los de Plug-0-beta1. Despues, un ajuste fino supervisado con optimizador nuevo: 3 epocas (29.064 actualizaciones) con 64 conversaciones por actualizacion, sobre una RTX 3060. Se uso AdamW con calentamiento de 200 actualizaciones hasta 5e-5 y decaimiento coseno hasta 5e-6, sin weight decay, pesos en FP32 con autocast BF16. Solo se entreno sobre el texto del asistente, su etiqueta de cierre y EOS. El conjunto de ajuste contiene 620.037 conversaciones (160,8 millones de tokens), mezcla de datasets publicos y conversaciones sinteticas, con predominio de logica (295.000) e instrucciones (155.501). Se eliminaron conversaciones cuya primera pregunta coincidia con un prompt de evaluacion, las que excedian el contexto y once con respuestas defectuosas verificadas.

Los pesos publicados provienen de un checkpoint en C# (`plug0-beta2.fvmodel`, sha256 `35b598d3...`) en FP32 sin estado de optimizador. Las matrices lineales se transpusieron al layout de PyTorch sin alterar valores, y el tokenizador original se reescribio en formato `tokenizers`. La conversion se valido contra la aplicacion original en 9 prompts de hasta 609 tokens: los IDs de tokens y las respuestas greedy de 96 tokens son identicos, y los logits finales difieren como maximo 0,0022.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con formato de chat basado en etiquetas `<system>`, `<user>` y `<assistant>`.
- Razonamiento logico basico, reforzado por las 295.000 conversaciones sinteticas de la categoria "logic" del conjunto de ajuste.
- Salida estructurada (structured output): 80.000 conversaciones de entrenamiento orientadas a formatos estructurados.
- Escritura de relatos y textos creativos (16.857 conversaciones de story writing).
- Respuestas de caracter empatico (12.136 conversaciones) y comportamiento de rechazo entrenado (9.876 conversaciones de refusal).
- Seguimiento de instrucciones y respuesta a preguntas de sentido comun y conocimiento abierto (CommonsenseQA, OpenBookQA).
- Capacidad de "needles": 1.881 conversaciones orientadas a recuperar informacion concreta dentro del contexto.
- No soporta vision, audio, tool calling ni function calling; no dispone de modo de razonamiento explicito ni de etiquetas think.
- Multilingue: solo ingles.

## Casos de uso

- Prototipado educativo de pipelines de chat: sirve para montar un asistente conversacional completo (tokenizador, plantilla de chat, generacion con streaming) en muy pocas lineas de Python, sin dependencia de `transformers`.
- Investigacion sobre ajuste fino de SLM: al ser reproducible en una RTX 3060 y con el conjunto de datos documentado por categoria, es util para estudiar el efecto de la mezcla de datos en un modelo de 111 millones de parametros.
- Pruebas de infraestructura de inferencia: sus ficheros GGUF F16 y Q8_0 permiten validar builds de llama.cpp, Ollama y LM Studio en entornos con requisitos de compatibilidad (necesita builds de noviembre de 2026 o posteriores).
- Generacion de salida estructurada en tareas de juguete: las 80.000 conversaciones de structured output lo hacen adecuado para experimentos de extraccion de campos en dominios acotados, siempre con validacion posterior.
- Demos y docencia sobre formatos de chat: su plantilla explicita con etiquetas de sistema, usuario y asistente es un ejemplo claro para ensenar como se construye un prompt de conversacion y donde se corta la generacion.
- Evaluacion comparativa de cuantizaciones: permite medir la degradacion entre FP32, F16 y Q8_0 en un modelo pequeno, con la referencia de que el autor verifico identidad de tokens frente a la implementacion original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K ni similares, y advierte que el modelo "a menudo se equivoca".

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,45 GB de pesos (111 millones de parametros x 4 bytes); en F16, unos 0,22 GB; en Q8_0, unos 0,11 GB. A ello hay que sumar la cache KV para 1.024 tokens, marginal en todos los casos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; el modelo se entreno en una RTX 3060 y el autor menciona ejecuciones en CPU y en GPU de Apple (MPS).
- Cabe en cualquier GPU de consumo, incluidas integradas y aceleradores de gama baja; tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf FlowingVector/plug-0-beta2:Q8_0`), Ollama (`ollama run hf.co/FlowingVector/plug-0-beta2:Q8_0`), LM Studio, y PyTorch nativo mediante `modeling.py` con `Load(folder, "cuda")` o `"mps"`. Requiere builds de llama.cpp de noviembre de 2026 o posteriores (Ollama 0.40.21 o el runtime 2.84 de LM Studio) para respetar el sesgo de la capa de salida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Plug-0-beta2 | 111 M | 1.024 | Apache-2.0 | Entrenado desde cero, solo ingles, sin benchmarks publicados |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia de forma identica; pesos publicos de OpenAI, ampliamente evaluado |
| SmolLM-135M | 135 M | 2.048 | Apache-2.0 | SLM de Hugging Face con entrenamiento a mayor escala y benchmarks publicados |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Varios ordenes de magnitud mayor; contexto y capacidades muy superiores |

La comparacion con GPT-2 small es la mas directa por compartir forma de red, aunque Plug-0-beta2 parte de un preentrenamiento mucho menor (unos 2.200 millones de tokens frente a los ~40.000 millones de GPT-2) y de un vocabulario distinto. SmolLM-135M y Qwen2.5-0.5B son alternativas practicas si se necesita calidad verificada y contexto mas largo; no hay datos de rendimiento de Plug-0-beta2 para comparar de forma cuantitativa.

## Limitaciones y advertencias

- El propio autor declara que el modelo es pequeno, que "a menudo se equivoca" y que no esta pensado para produccion.
- Alto riesgo de alucinacion: con 111 millones de parametros y un preentrenamiento de unos 2.200 millones de tokens, el conocimiento factual es muy limitado.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue.
- La decodificacion greedy tiende a repetirse; se recomienda muestreo con temperatura 0,6, top-k 25, top-p 0,9 y penalizacion de repeticion 1,15.
- Requiere builds recientes de llama.cpp (noviembre de 2026 o posteriores); versiones antiguas ignoran el sesgo de la capa de salida y responden mal.
- No es compatible con `transformers` para cargar el modelo; hay que usar `modeling.py` incluido en el repositorio.
- Licencia Apache-2.0: permite uso comercial, pero las condiciones de los datasets de ajuste se detallan en `NOTICE` y deben revisarse antes de un uso comercial.
- El modelo se identifica como "Plug0-beta2" (grafia anterior de la familia) en sus respuestas, lo que puede confundir en integraciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlowingVector/plug-0-beta2
- Repositorio de pesos y codigo (safetensors, GGUF, `modeling.py`, `chat.py`): incluido en la misma pagina de Hugging Face
- Dataset de referencia mencionado en el entrenamiento: FineWeb (Hugging Face)
- Herramientas de despliegue: llama.cpp, Ollama, LM Studio
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
