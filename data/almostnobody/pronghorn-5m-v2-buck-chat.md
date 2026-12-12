# AlmostNobody/Pronghorn-5M-v2-Buck-Chat

## Resumen

Pronghorn-5M-v2-Buck-Chat es un modelo de lenguaje conversacional de escala minima (5,49 millones de parametros) publicado por el usuario AlmostNobody en Hugging Face. Se trata de un fine-tune del modelo base Pronghorn-5M-v2-Buck, un transformer decoder-only preentrenado sobre relatos cortos y orientado originalmente a la continuacion de texto narrativo. Esta version traslada el comportamiento hacia turnos conversacionales breves mediante un ajuste supervisado sobre un dataset propio de aproximadamente 10.000 ejemplos en formato JSONL.

El modelo emplea una arquitectura transformer de 8 capas, dimension oculta de 192, 6 cabezas de atencion y una ventana de contexto de solo 256 tokens, con un tokenizador BPE a nivel de byte de 4.000 entradas. Su relevancia no reside en el rendimiento bruto, sino en su valor como banco de pruebas reproducible para experimentos de fine-tuning conversacional de bajo coste: se entreno durante 2 epocas en una unica GPU T4 con precision mixta fp16, lo que lo convierte en un caso de estudio accesible para quienes quieran entender el ciclo completo de adaptacion de un modelo pequeno.

La licencia MIT y el formato de pesos en PyTorch (archivo `model_weights.pt` junto con el tokenizador) facilitan su inspeccion y reutilizacion. No obstante, sus capacidades son deliberadamente limitadas: responde a saludos, expresiones de animo y preguntas simples con un tono jugueton, pero no esta disenado para razonamiento, codigo ni recuperacion fiable de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementacion propia `modeling_pronghorn`) |
| Parametros totales | 5.489.856 (~5,49 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16/fp32 PyTorch; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (no se declara cobertura multilingue; los ejemplos de la model card estan en ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_weights.pt`) + tokenizador Byte-Level BPE (`tokenizer_4k.json`) |

Especificaciones adicionales: 8 capas, dimension oculta 192, 6 cabezas de atencion, dimension feed-forward 768, vocabulario de 4.000 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con 8 capas, 192 dimensiones ocultas y 6 cabezas de atencion, con una capa feed-forward de 768 unidades y un vocabulario de 4.000 tokens generado mediante Byte-Level BPE. La ventana de contexto de 256 tokens limita estructuralmente cualquier conversacion a pocos turnos y descarta tareas que requieran memoria extendida. La implementacion se distribuye como codigo Python propio (`modeling_pronghorn.py`) dentro del repositorio, cargable con `torch.load` y `load_state_dict`.

El preentrenamiento del modelo base se realizo sobre relatos cortos, de ahi su tendencia original a continuar narrativas. El fine-tune conversacional se ejecuto durante 2 epocas sobre aproximadamente 9.930 ejemplos de entrenamiento y 522 de validacion, con `lr = 1.5e-4`, `batch_size = 16`, `max_len = 256` y precision mixta fp16 en una unica GPU T4. Se aplico enmascaramiento de perdida sobre los turnos de usuario (etiquetas `-100`), de modo que solo se supervisan las respuestas del asistente. Las perdidas observadas fueron 0,1083 y 0,0345 en entrenamiento (epocas 1 y 2) y 0,0467 y 0,0420 en validacion, lo que sugiere un ajuste rapido con cierta senal de sobreajuste en la segunda epoca.

## Capacidades

- Generacion de texto conversacional breve en formato `User:` / `Assistant:`.
- Respuesta a saludos, preguntas de identidad y expresiones emocionales simples.
- Conversacion casual y banters ligero con una personalidad juguetona y compacta.
- Continuacion narrativa residual heredada del modelo base (cuando se le pide una historia).
- Generacion con parametros de muestreo configurables (temperatura 0,6-0,85, top-k 40).
- Parada limpia mediante token `<|endoftext|>` o deteccion de nuevo turno `\nUser:`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; los ejemplos disponibles estan en ingles.

## Casos de uso

- Banco de pruebas de fine-tuning conversacional: sirve para reproducir el ciclo completo (preentrenamiento en narrativa, ajuste supervisado con enmascaramiento de turnos, evaluacion de perdida) en una sola GPU T4 y en pocas horas, lo que lo hace util para docencia o validacion de pipelines.
- Prototipado de interfaces de chat minimas: permite montar un endpoint de generacion de texto con un modelo de 5 MB de pesos para probar integraciones de UI, streaming y formateo de prompts antes de escalar a modelos mayores.
- Experimentos de personalidad y tono: al estar entrenado sobre un dataset conversacional propio, es un caso practico para estudiar como un fine-tune de ~10k ejemplos desplaza el comportamiento de un modelo base narrativo hacia respuestas breves y con caracter.
- Evaluacion de sobreajuste en modelos diminutos: con 5,49 M de parametros y 10k ejemplos, el modelo muestra frases comodin repetidas (la "obsesion por el tomate" citada en la model card), lo que lo convierte en un ejemplo didactico de como detectar y medir overfitting.
- Generacion de respuestas de relleno en demos offline: para aplicaciones de demostracion sin conectividad ni GPU, el modelo puede ejecutarse en CPU y producir respuestas conversacionales cortas con latencia muy baja.
- Estudio de tokenizadores de vocabulario reducido: el BPE de 4.000 tokens permite analizar el impacto del tamano de vocabulario en la calidad de generacion y en la longitud efectiva de contexto.
- Pruebas de robustez ante entradas fuera de distribucion: util para medir como un modelo pequeno degrada hacia frases memorizadas cuando recibe prompts ambiguos o ruidosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de entrenamiento y validacion (train 0,1083 -> 0,0345; val 0,0467 -> 0,0420) y no incluye evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (5,49 M de parametros x 4 bytes ≈ 22 MB de pesos, mas activaciones y cache de atencion para 256 tokens); en fp16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; se entreno en una T4 y funciona en GPUs consumer de gama baja (GTX 1050, RTX 3050) e incluso en CPU.
- Cabe holgadamente en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: al no disponer de pesos en formatos estandar (GGUF, safetensors) ni de integracion con frameworks de servido, el despliegue se realiza cargando el `state_dict` con PyTorch y el codigo `modeling_pronghorn.py` incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo, la generacion de decenas de tokens en CPU deberia completarse en fracciones de segundo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pronghorn-5M-v2-Buck-Chat | 5,49 M | 256 | MIT | Hugging Face (PyTorch) | Fine-tune conversacional de un modelo narrativo |
| Pronghorn-5M-v2-Buck (base) | 5,49 M | 256 | MIT | Hugging Face | Preentrenado en relatos; continuador de historias |
| TinyStories-1M / 33M (Microsoft) | 1 M - 33 M | 512-2048 | MIT | Hugging Face | Modelos pequenos para generacion de cuentos; referencia habitual en experimentos de escala |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Referencia clasica de modelo pequeno; mucho mayor en parametros y contexto |

La comparacion con alternativas de la misma categoria es limitada porque no se han publicado metricas comparativas en la informacion disponible. Frente a TinyStories o GPT-2 small, Pronghorn-5M-v2-Buck-Chat ofrece un tamano mucho menor y un contexto muy restringido, a cambio de una licencia permisiva y un coste de inferencia practicamente nulo.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: no admite conversaciones multi-turno con memoria real ni documentos largos.
- Vocabulario de 4.000 tokens: menor eficiencia de compresion y mayor dificultad para representar terminologia tecnica o idiomas distintos del ingles.
- Sobreajuste leve documentado por el autor: el modelo recurre a frases comodin (la linea sobre el tomate) ante entradas ambiguas o fuera de distribucion.
- Riesgo elevado de alucinacion en cualquier consulta factual; no debe usarse para recuperacion de informacion fiable.
- Sin capacidades de razonamiento, codigo, matematicas ni tool calling; no es apto para tareas agenticas.
- Idiomas soportados no declarados; los ejemplos disponibles solo estan en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias ni soporte; el autor lo describe explicitamente como un "juguete experimental" y banco de pruebas de fine-tuning.
- Sin integracion con frameworks de servido estandar (vLLM, TGI, llama.cpp), lo que complica su despliegue en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-5M-v2-Buck-Chat
- Modelo base: https://huggingface.co/AlmostNobody/Pronghorn-5M-v2-Buck
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
