# indranildev/friday-mini-66m

## Resumen

friday-mini-66m es un modelo de lenguaje causal de tipo Llama, con 66.084.480 parametros, desarrollado por el autor independiente indranildev (Indranil Bhattacharya) y publicado en Hugging Face bajo licencia CC BY-SA 4.0. Su particularidad es que ha sido construido integramente desde cero en PyTorch puro sobre una unica GPU de consumo de 4 GB (NVIDIA GTX 1650 Ti), sin reutilizar pesos preentrenados ni capas de alto nivel de la libreria estandar: las matrices, la normalizacion, las rotaciones posicionales, el tokenizador y el optimizador estan escritos a mano.

El modelo se entrena sobre aproximadamente 32 millones de tokens de contenido tematico de Marvel (Wikipedia, Gemini y Fandom) y esta especializado en responder preguntas sobre ese universo narrativo. No es un modelo de proposito general: es una pieza educativa y de investigacion que permite inspeccionar un transformer completo y reproducible, con paridad verificada entre la implementacion en PyTorch y su exportacion a GGUF para llama.cpp y Ollama.

Con 66 millones de parametros, una ventana de contexto de 1.024 tokens y un tokenizador SentencePiece propio de 8.000 piezas, se situa en la categoria de los modelos pequenos de nicho. Su relevancia actual es doble: sirve como referencia docente de como se entrena un transformer desde cero con recursos minimos y como banco de pruebas para verificar la fidelidad de la conversion a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal estilo Llama, escrito a mano en PyTorch puro |
| Parametros totales | 66.084.480 (66,08 M), embeddings de entrada y salida compartidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en preentrenamiento, 1.024 en SFT multi-turno y exportacion |
| Tipos de cuantizacion | FP16 (GGUF sin cuantizar); no se documentan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (LlamaForCausalLM), GGUF (f16), tokenizer.model (SentencePiece) |

## Arquitectura y entrenamiento

La arquitectura es un decoder causal estilo Llama con 12 bloques, 10 cabezas de atencion, dimension de modelo 640 y dimension de feed-forward 1.792 con activacion SwiGLU. Usa RMSNorm con epsilon 1e-5 y Rotary Position Embeddings con theta 10.000. El tokenizador es un SentencePiece BPE propio de 8.000 piezas, con BOS=1, EOS=2 y UNK=0. El optimizador es un AdamW desacoplado escrito a mano con schedule de warmup coseno, entrenado en fp32 (el autor midio que fp16 resultaba cuatro veces mas lento en la GTX 1650 Ti TU117).

El preentrenamiento consta de 4.050 pasos sobre 32,08 millones de tokens ponderados de tematica Marvel, provenientes de Wikipedia, Gemini y Fandom, con una perdida de validacion minima de 2,9830. Posteriormente se aplico un ajuste supervisado (SFT) multi-turno que amplio el contexto de 512 a 1.024 tokens y fijo el formato de prompt con etiquetas ASCII planas (`Question: ... Answer: ...`). La innovacion tecnica destacable es la paridad verificada entre la implementacion cruda en PyTorch y la exportacion GGUF: las salidas greedy coinciden caracter por caracter entre ambas rutas y los logits del safetensors presentan una tolerancia de 1e-4 frente al modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre tematica Marvel (personajes, tramas, reparto de las peliculas del MCU).
- Respuesta a preguntas de un solo turno y conversacion multi-turno con el formato `Question: ... Answer:`.
- Razonamiento factual limitado al corpus de entrenamiento; no se documentan capacidades de codigo ni matematicas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no, unicamente ingles.
- Sin modo de razonamiento extendido, vision ni audio.
- Inferencia reproducible en llama.cpp y Ollama con decodificacion greedy.

## Casos de uso

- Estudio de arquitectura transformer: el codigo fuente permite inspeccionar cada componente (RMSNorm, RoPE, SwiGLU, atencion) sin abstracciones de framework, ideal para docencia y aprendizaje.
- Verificacion de pipelines de conversion a GGUF: el modelo sirve como caso de prueba de paridad numerica entre PyTorch y llama.cpp, con criterios de aceptacion documentados (coincidencia caracter a caracter en greedy y atol de 1e-4 en logits).
- Demostracion de entrenamiento con hardware minimo: reproduce un ciclo completo de preentrenamiento y SFT en una GPU de 4 GB, util para calibrar expectativas de coste y velocidad en proyectos pequenos.
- Chatbot tematico de Marvel para entornos controlados: responde preguntas sobre el universo Marvel con decodificacion greedy, adecuado para demos y prototipos de bajo coste.
- Banco de pruebas de tokenizadores personalizados: su SentencePiece de 8.000 piezas permite experimentar con vocabularios reducidos y medir su impacto en la calidad de generacion.
- Base para experimentos de ajuste fino: al ser un modelo pequeno y con licencia abierta, se puede reentrenar o adaptar a otros dominios cerrados con recursos modestos.
- Evaluacion de robustez en modelos diminutos: util para estudiar deriva de la primera palabra con temperatura alta y el efecto de la decodificacion determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida de validacion del preentrenamiento (2,9830) y la verificacion de paridad entre implementaciones; no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (pesos de 132,2 MB en safetensors y 132,4 MB en GGUF f16), con margen adicional para el contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entreno y ejecuto en una NVIDIA GTX 1650 Ti de 4 GB. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo actual (GTX 1650, RTX 3060, RTX 4090) y en placas integradas con suficiente memoria del sistema.
- Opciones de despliegue: transformers con LlamaForCausalLM, llama.cpp mediante el GGUF incluido, Ollama con el Modelfile proporcionado y text-generation-inference (el modelo declara compatibilidad con endpoints).
- Latencia y throughput estimados: no disponibles de forma numerica; el autor solo indica que el entrenamiento en fp16 resulto cuatro veces mas lento que en fp32 en la GTX 1650 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| friday-mini-66m | 66,08 M | 1.024 | CC BY-SA 4.0 | Desde cero, tematico Marvel, educativo |
| friday-qwen2.5-1.5b (mismo autor) | 1.500 M | No disponible | No disponible | QLoRA 4-bit sobre Qwen2.5-1.5B-Instruct, chatbot de uso general |
| Modelos tipo TinyLlama / SmolLM | 100-1.500 M | 2.048-8.192 | Apache 2.0 u otras | Preentrenados a gran escala, proposito general |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que no se han publicado benchmarks del modelo. La diferencia principal frente a modelos pequenos convencionales es su naturaleza didactica y su especializacion tematica, no su calidad de generacion general.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus se limita a fuentes de tematica Marvel (Wikipedia, Gemini, Fandom), por lo que el modelo carece de conocimiento fuera de ese dominio y puede reproducir los sesgos de esas fuentes.
- Riesgo de alucinacion elevado: con 66 millones de parametros y 32 millones de tokens de entrenamiento, la fidelidad factual es limitada; el autor advierte que temperaturas altas provocan deriva hacia contenido no relacionado.
- Limitacion de contexto: 1.024 tokens como maximo, insuficiente para documentos largos o conversaciones extensas.
- Limitacion de idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que condiciona su uso en productos comerciales cerrados.
- Caveat de produccion: la decodificacion debe mantenerse en greedy (temperatura 0.0, top_k 1) segun el Modelfile; no esta pensado para cargas de trabajo de alta concurrencia ni para tareas de proposito general.
- Sin garantias de calidad: es un proyecto personal de investigacion con 41 descargas y 1 like en el momento de la consulta, sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/indranildev/friday-mini-66m
- Repositorio GitHub del proyecto: https://github.com/IndranilBhattacharya/friday-mini
- Modelo complementario del mismo autor: https://huggingface.co/indranildev/friday-qwen2.5-1.5b
