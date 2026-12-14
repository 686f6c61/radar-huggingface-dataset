# mentriaai/Qwen3.5-0.8B-mentria

## Resumen

Qwen3.5-0.8B-mentria es una distribucion cuantizada del modelo base Qwen/Qwen3.5-0.8B, publicada por mentriaai y empaquetada especificamente para mentria-engine, un runtime propio basado en WebGPU que ejecuta el modelo integramente en el navegador. El modelo resuelve el problema de desplegar inferencia multimodal (texto e imagen) en dispositivos sin GPU dedicada, incluyendo telefonos, mediante pesos en formato Q4_0 safetensors de aproximadamente 450 MB para el modelo de lenguaje y 60 MB para la torre de vision.

La arquitectura del modelo base es hibrida: 18 capas DeltaNet, 6 capas de atencion GQA y MLP SwiGLU, con 24 capas totales y 0,8 mil millones de parametros. Incorpora una torre de vision de 12 capas ViT con hidden de 768, patch de 16 y merge espacial de 2, que proyecta a embeddings de texto de 1024 dimensiones. El tokenizador BPE de Qwen3.5 maneja un vocabulario de 248.320 tokens.

La relevancia actual del modelo reside en su enfoque on-device: carga en frio de unos 510 MB en la primera visita y cacheo en IndexedDB para visitas posteriores, con licencia Apache 2.0 que permite uso comercial. Incluye ademas un adaptador LoRA intercambiable en caliente (r=16, alpha=32) especializado en generacion de citas motivacionales, y forma parte de una escalera de modelos (0.8B, 2B, 4B) donde este nivel es el que corre en cualquier dispositivo compatible con WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas DeltaNet + 6 capas GQA Attention + SwiGLU MLP, 24 capas |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (group size 32, escala F16 por bloque K, escalas MSE-optimal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout Q4_0 especifico de mentria-engine) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida que combina 18 capas DeltaNet (atención lineal de estado recurrente) con 6 capas de atencion GQA, sobre un total de 24 capas, con MLP SwiGLU. La torre de vision es un ViT de 12 capas con hidden de 768, patch de 16 y merge espacial de 2, que proyecta sus salidas a embeddings de texto de 1024 dimensiones. El tokenizador es BPE de Qwen3.5 con 248.320 tokens.

Los pesos publicados no son un entrenamiento nuevo, sino una conversion offline desde el checkpoint BF16 original de Qwen, aplicando cuantizacion Q4_0 con escalas por bloque optimizadas para error cuadratico medio (MSE-optimal) en lugar de min-max simple. El autor reporta que este esquema recupera aproximadamente un 5,6% del error de cuantizacion frente a Q4_0 min-max convencional. La variante por defecto usa embedding y lm_head atados (tied), de modo que la tabla de embeddings se comparte con la proyeccion de salida y se envia una sola vez, reduciendo el tamano a unos 450 MB; existe una variante legacy sin atar de unos 602 MB.

El adaptador LoRA incluido (rank 16, alpha 32, dropout 0.05, LR 2e-4 con decaimiento coseno, AdamW, prompt-masked) se entreno sobre citas motivacionales curadas en formato chat. Los modulos objetivo cubren `mlp.{down,gate,up}_proj` y `self_attn.{q,k,v,o,a,b,g}_proj`, es decir, fine-tune de cobertura completa. El autor indica que una version mas diversa del dataset degrada la coherencia a escala 0.8B, por lo que este nivel mantiene deliberadamente un estilo de plantilla rigido.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comprension de imagenes (image-text-to-text): VQA, descripcion de imagenes y respuesta a preguntas visuales.
- Razonamiento basico sobre contenido textual y visual.
- Generacion de citas motivacionales mediante el LoRA intercambiable en caliente.
- Ejecucion integra en navegador via WebGPU, sin servidor ni GPU dedicada.
- Cacheo del modelo en IndexedDB para carga instantanea en visitas posteriores.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales: vision (torre ViT Q4), modo thinking: no disponible.

## Casos de uso

- Chat con vision en navegador: el modelo puede responder preguntas sobre imagenes subidas por el usuario directamente en la pagina, sin enviar datos a un servidor, gracias a la torre de vision de 12 capas y a los pesos Q4 de 60 MB.
- Generador de citas motivacionales: el LoRA de citas se carga en caliente sobre el modelo base para producir frases en un estilo de plantilla controlado, adecuado para una app de bienestar o productividad.
- Demostraciones educativas de IA on-device: util para talleres y guias que muestran como ejecutar un LLM multimodal en el navegador con WebGPU, con carga inicial de unos 510 MB y cacheo posterior.
- Procesamiento privado de documentos con imagenes: al no salir los datos del dispositivo, sirve para extraer informacion de capturas o formularios en entornos con requisitos de privacidad estrictos.
- Prototipado rapido de interfaces conversacionales: desarrolladores pueden integrar el modelo en aplicaciones web sin infraestructura de servidor, usando el runtime mentria-engine y el chat template incluido.
- Asistente ligero en movil: al ser el nivel por defecto de la escalera 0.8B/2B/4B, es la opcion que corre en telefonos y dispositivos con WebGPU limitada, mientras los dispositivos mas capaces reciben un nivel superior.
- Clasificacion y filtrado de imagenes en cliente: la evaluacion POPE-adversarial (0,825 de precision) sugiere uso en tareas de verificacion visual donde se requiere descartar alucinaciones sobre objetos presentes o ausentes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una suite de 129 tareas (24 VQA, 20 razonamiento, 5 captioning, 80 POPE-adversarial de VQA publica), decodificacion greedy a 128 tokens, comparando BF16 base frente a esta cuantizacion Q4:

| Metrica | BF16 base | Q4 (escalas MSE) |
|---|---|---|
| Precision VQA | 0,792 | 0,792 |
| Precision en razonamiento | 0,60 | 0,65 |
| Precision POPE-adversarial | 0,850 | 0,825 |
| F1 de captioning (lexico) | 0,666 | 0,693 |
| Acuerdo de grado con el base | — | 0,895 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en el navegador sobre WebGPU. Carga en frio de aproximadamente 510 MB (LM atado + vision) o 450 MB (solo LM atado).
- GPU recomendadas: cualquier dispositivo con soporte WebGPU; el autor indica que corre en telefonos. No se especifican modelos de GPU de escritorio concretos.
- Cabe en GPU de consumo: si, al ser un modelo de 0,8B cuantizado a Q4; el requisito es soporte WebGPU en el navegador, no una GPU dedicada.
- Opciones de despliegue: mentria-engine (runtime WebGPU propio). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato Q4_0 safetensors esta pensado especificamente para mentria-engine.
- Latencia y throughput: el autor remite a su guia de "Run an LLM in your browser" para velocidades medidas, pero no se incluyen cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-mentria | 0,8B | no disponible | Texto + imagen | Apache 2.0 | mentria-engine (WebGPU, navegador) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Texto + imagen | Apache 2.0 | Frameworks estandar (BF16) |
| Qwen3.5-2B-mentria | 2B | no disponible | Texto + imagen | Apache 2.0 | mentria-engine (WebGPU, navegador) |
| Qwen3.5-4B-mentria | 4B | no disponible | Texto + imagen | Apache 2.0 | mentria-engine (WebGPU, navegador) |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del modelo; el rendimiento en castellano no esta garantizado.
- El formato de pesos es propietario de mentria-engine (layout Q4_0 safetensors con escalas MSE-optimal); no es directamente cargable en llama.cpp, vLLM u otros runtimes sin conversion.
- La cuantizacion Q4 introduce degradacion medible: POPE-adversarial baja de 0,850 a 0,825 y el acuerdo de grado con el base es 0,895, no 1,0.
- Riesgo de alucinacion en tareas visuales y de razonamiento, especialmente con objetos ausentes en la imagen (naturaleza del benchmark POPE-adversarial).
- El LoRA de citas usa un estilo de plantilla rigido porque el dataset mas diverso degrada la coherencia a 0,8B; la variedad de salida es limitada.
- No hay datos publicados sobre longitud de contexto, sesgos conocidos ni soporte de tool calling; conviene validar estos aspectos antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de conversion deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mentriaai/Qwen3.5-0.8B-mentria
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Nivel 2B de la escalera: https://huggingface.co/mentriaai/Qwen3.5-2B-mentria
- Nivel 4B de la escalera: https://huggingface.co/mentriaai/Qwen3.5-4B-mentria
- Dataset de citas motivacionales: https://huggingface.co/datasets/mentriaai/motivational-quotes
- Demo de chat con texto y vision: https://mentria.ai/tools/ai-chat/
- Demo de generador de citas: https://mentria.ai/tools/quote/
- Guia para ejecutar un LLM en el navegador: https://mentria.ai/guides/run-llm-in-browser/
- Sitio del proyecto: https://mentria.ai
