# klyce-ai/Clyx-A100M-Instruct

## Resumen

Clyx-A100M-Instruct es la variante conversacional e instruida de Clyx-A100M-Base, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa desarrollado desde cero por Klyce AI. Con 270,6 millones de parametros totales y 100,8 millones de parametros activos por token, el modelo activa solo 2 de sus 8 expertos en cada paso de generacion, lo que reduce de forma notable el coste computacional frente a un transformer denso de tamano equivalente.

El modelo emplea la arquitectura Mixtral (`MixtralForCausalLM`) con 12 capas, dimension de modelo 768, FFN de experto de 1024, atencion GQA con 12 cabezas de consulta y 4 de clave/valor, y una ventana de contexto de 2.048 tokens. Se ha preentrenado con 1.379,1 millones de tokens y ajustado con instrucciones sobre 64.996 conversaciones multi-turno (2 epocas, perdida calculada solo sobre el turno del asistente), alcanzando una perdida de validacion SFT de 1,7774.

Su relevancia actual reside en el nicho de inferencia ultra-ligera en CPU, portatiles y dispositivos edge: los pesos en GGUF Q4_K_M ocupan 165,2 MB y Q8_0 unos 275,6 MB, lo que permite ejecutarlo con `llama.cpp` u Ollama en hardware muy modesto. Esta publicado bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtral Sparse MoE (`MixtralForCausalLM`): 12 capas, 768d, FFN de experto 1024, 8 expertos con top-2, GQA 12Q/4KV |
| Parametros totales | 270.625.536 (~270,6M) |
| Parametros activos | 100.756.224 (~100,8M) por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 516,2 MB), GGUF Q8_0 (275,6 MB), GGUF Q4_K_M (165,2 MB), plantillas `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder-only con capas de mezcla de expertos dispersa al estilo Mixtral: 12 capas, dimension oculta de 768, 8 expertos por capa con FFN de 1024 y enrutamiento top-2, de modo que cada token recorre solo 2 expertos. La atencion usa Grouped-Query Attention con 12 cabezas de consulta y 4 de clave/valor. El preentrenamiento se realizo desde cero sobre 1.379,1 millones de tokens, segun indica la model card.

El ajuste de instrucciones (SFT) se llevo a cabo sobre 64.996 conversaciones multi-turno procedentes de los datasets `HuggingFaceTB/smoltalk` y `HuggingFaceH4/ultrachat_200k`, durante 2 epocas y con la perdida restringida al turno del asistente (assistant-only loss). El formato de chat es ChatML (`<|im_start|>role\n...<|im_end|>`). La model card no documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El modelo base es `klyce-ai/Clyx-A100M-Base`.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas naturales a saludos y conversacion cotidiana.
- Mantenimiento de contexto multi-turno dentro de la ventana de 2.048 tokens.
- Identidad definida: reconoce llamarse Clyx y diferenciarse de ChatGPT, Gemini, Claude y Llama.
- Instrucciones mediante prompt de sistema recomendado por el autor.
- Formato ChatML con plantilla de chat integrada en el checkpoint de transformers.
- Comportamiento restringido a lenguaje natural: el autor indica que no inventa comandos slash, plugins ni herramientas inexistentes.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes conversacionales en edge y dispositivos con CPU: el modelo cabe en 165,2 MB en Q4_K_M y activa solo 100,8M parametros por token, lo que permite ejecutar chat interactivo en portatiles o mini-PC sin GPU.
- Chatbot embebido en aplicaciones de escritorio o moviles: la integracion via `llama.cpp` u Ollama con el `Modelfile` incluido simplifica el despliegue en entornos sin acceso a servidores.
- Prototipado rapido de pipelines conversacionales: util para validar plantillas ChatML, prompts de sistema y flujos multi-turno antes de migrar a modelos mayores.
- Educacion e investigacion sobre arquitecturas MoE: su tamano reducido (12 capas, 8 expertos top-2) lo hace adecuado para estudiar enrutamiento de expertos y eficiencia de parametros activos.
- Filtrado o generacion de respuestas cortas en tareas de bajo coste: por ejemplo, reescritura de frases o respuestas breves en ingles en entornos con presupuesto computacional minimo.
- Demos locales y entornos sin conectividad: al ejecutarse completamente offline con Ollama o `llama.cpp`, sirve para demostraciones en ferias, aulas o dispositivos aislados.
- Evaluacion de cuantizacion: permite comparar Q4_K_M frente a Q8_0 y bfloat16 en calidad de respuesta y velocidad en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de entrenamiento reportada es la perdida de validacion SFT final de 1,7774.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en bfloat16 (516,2 MB de pesos), unos 0,28 GB en GGUF Q8_0 y unos 0,17 GB en GGUF Q4_K_M, mas el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Inferencia en CPU: es el escenario principal segun el autor, con `llama.cpp` u Ollama en CPU, portatiles y dispositivos edge.
- Opciones de despliegue: `transformers` (safetensors bfloat16), `llama.cpp` (GGUF Q8_0 y Q4_K_M), Ollama (`ollama run hf.co/klyce-ai/Clyx-A100M-Instruct:Q4_K_M` o `:Q8_0`), y `text-generation-inference` segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor afirma inferencia "ultra-rapida" en CPU gracias a los 100,8M parametros activos, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clyx-A100M-Instruct | 270,6M totales / 100,8M activos | 2.048 | Mixtral MoE (8E, top-2) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| SmolLM2-135M-Instruct | 135M | 8.192 | Densa | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Densa | Apache 2.0 | Hugging Face, GGUF, Ollama |

La comparativa con SmolLM2-135M-Instruct y Qwen2.5-0.5B-Instruct se ofrece como referencia de categoria (modelos instructivos pequenos, licencia permisiva y despliegue en edge). Los datos de contexto y parametros de estos modelos provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; no se dispone de benchmarks comparativos publicados para Clyx-A100M-Instruct.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Con 100,8M parametros activos, el autor advierte explicitamente que el modelo esta pensado para conversacion ligera y no para conocimiento especializado, matematicas complejas ni recuperacion factual; recomienda verificar hechos importantes de forma independiente.
- Riesgo de alucinacion elevado por su tamano reducido; la model card pide respuestas honestas ante desconocimiento, pero no hay evaluaciones publicadas de fidelidad.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; el autor indica que el modelo no debe fabricar comandos slash ni herramientas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar obligaciones de redistribucion.
- Modelo muy reciente (creado el 19 de diciembre de 2026) con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay validacion independiente de la comunidad.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klyce-ai/Clyx-A100M-Instruct
- Modelo base: https://huggingface.co/klyce-ai/Clyx-A100M-Base
- Repositorio de datasets: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Repositorio de datasets: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Perfil del autor: https://huggingface.co/klyce-ai
