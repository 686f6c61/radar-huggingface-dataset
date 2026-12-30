# Kamalesh0081/tiny-gpt

## Resumen

tiny-gpt es un modelo de lenguaje de 18,88 millones de parámetros desarrollado por Kamalesh0081, construido íntegramente desde cero en PyTorch sin reutilizar código de `transformers` ni pesos preentrenados. Incluye tokenizador BPE propio de 16.384 tokens, optimizadores AdamW y Muon, bucle de entrenamiento, SFT, DPO/GRPO, caché KV, cuantización int8 y bucle de agente, todo escrito a mano y entrenado en GPUs Kaggle T4 gratuitas.

El modelo está diseñado como proyecto educativo para demostrar el ciclo completo de entrenamiento de un LLM: preentrenamiento sobre 1.000 millones de tokens (32,7 % TinyStories y 67,3 % FineWeb-Edu), ajuste supervisado con 37.112 conversaciones sintéticas y 200 pasos de GRPO orientados a recompensas de llamadas a herramientas. Emplea una arquitectura transformer de 8 capas, anchura 384, atención con consultas agrupadas (6 cabezas de consulta y 2 de clave-valor), embeddings rotatorios, SwiGLU, pre-RMSNorm y QK-norm, con una ventana de contexto de 1.024 tokens.

Es relevante ahora como referencia didáctica de bajo coste computacional: cabe en CPU, pesa 72 MB en fp32 y 18 MB en int8, y demuestra técnicas modernas (GRPO, Muon, atención con consultas agrupadas) en un modelo reproducible con licencia MIT. No obstante, el propio autor advierte de que no es un asistente útil: llama a cuatro herramientas, mantiene conversaciones breves, escribe historias simples y comete errores factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-RMSNorm, embeddings rotatorios, SwiGLU, atencion con consultas agrupadas (GQA) y QK-norm, sin sesgos |
| Parametros totales | 18,88 M (embedding y cabeza de salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | fp32 (72 MB) e int8 en tiempo de carga (18 MB, misma calidad medida) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch + config), `config.json`, `tokenizer.json`; no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 8 capas y anchura 384, con 6 cabezas de consulta y 2 cabezas de clave-valor (atencion con consultas agrupadas), embeddings rotatorios, normalizacion pre-RMSNorm, activacion SwiGLU, QK-norm y sin terminos de sesgo. Los embeddings de entrada y la cabeza de salida estan atados, lo que reduce el recuento de parametros a 18,88 millones. El tokenizador es un BPE a nivel de bytes propio con 16.384 tokens, que incluye tokens especiales de chat y de llamada a herramienta.

El preentrenamiento consume 1.000 millones de tokens mezclando TinyStories (32,7 %) y FineWeb-Edu (67,3 %), con una programacion de tasa de aprendizaje warmup-stable-decay y los optimizadores Muon y AdamW, completandose en 2,3 horas sobre dos T4. Las bits por byte de validacion fueron 0,533 en historias y 1,162 en texto web. El ajuste supervisado emplea 37.112 conversaciones (dialogos sinteticos de herramientas, peticiones de historias de TinyStoriesInstruct y chat cotidiano de SmolTalk), calculando la perdida solo sobre los turnos del asistente. Finalmente, se aplican 200 pasos de GRPO (optimizacion de politica relativa a grupo) con recompensas basadas en llamadas a herramientas; esta es la version publicada. Las conversaciones de SFT son publicas en Kaggle.

## Capacidades

- Generacion de texto en ingles y narracion de historias sencillas.
- Llamada a herramientas (tool calling) con formato `<|tool_call|>{"name": ..., "arguments": {...}}<|end|>`, gestionado por `agent/loop.py`.
- Cuatro herramientas integradas: `calculator`, conversion de unidades, `date` y una busqueda factual pequena integrada.
- Conversacion multiturno en ventana de 1.024 tokens con etiquetas de chat especiales.
- Razonamiento de varios pasos limitado a traves del bucle de agente.
- Soporte de inferencia en CPU, con opcion de pesos int8.
- No soporta vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Aprendizaje y docencia de entrenamiento de LLMs: sirve para estudiar de forma completa el ciclo preentrenamiento, SFT y GRPO con un modelo que cabe en un T4 y cuyo codigo es enteramente propio.
- Experimentacion con llamadas a herramientas en entornos controlados: el bucle de agente ejecuta el calculo y devuelve el resultado, ideal para investigar recompensas de GRPO sobre herramientas.
- Evaluacion de tecnicas de optimizacion: comparar Muon frente a AdamW, GQA frente a atencion multicabeza completa, o efectos de int8 frente a fp32 con un modelo de 18,9 M de parametros.
- Generacion de cuentos cortos y prototipos narrativos: entrenado con TinyStories, puede producir historias simples de una o varias frases.
- Agente educativo en prototipos de demostracion web: el Space `tiny-gpt-demo` permite probar chat y llamadas a herramientas sin instalacion.
- Pruebas de despliegue ligero en CPU: 18 MB en int8 hacen viable integrar el modelo en entornos sin GPU para pruebas de integracion de bucle de agente.
- Investigacion sobre fallos de alineacion: sus tasas conocidas de llamada erronea y de invocacion de herramientas innecesarias lo convierten en caso de estudio para analizar comportamiento de agentes pequenos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de llamadas a herramientas (proporcion de turnos con resultado correcto, una semilla, sobre historias de conversacion fijas):

| Conjunto | Solo SFT | SFT + GRPO (modelo publicado) |
|---|---|---|
| Formulaciones vistas en entrenamiento | 99,2 % | 98,8 % |
| Formulaciones nuevas | 67,6 % | 68,5 % |
| Tras una historia, formulaciones vistas | 86,6 % | 95,3 % |
| Tras una historia, formulaciones nuevas | 50,6 % | 64,9 % |

Ademas, se reportan bits por byte de validacion del preentrenamiento: 0,533 en historias y 1,162 en texto web. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (pesos de 72 MB) y menos de 0,5 GB en int8 (18 MB), mas la cache KV para 1.024 tokens.
- GPU recomendadas: no requiere GPU; es funcional en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (T4, RTX 3060, RTX 4090, A100, H100).
- Cabe en cualquier GPU de consumo, incluso integradas, por su tamano.
- Opciones de despliegue: script propio `scripts/chat.py` (con `--int8` para pesos int8); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no usa pesos ni arquitectura de `transformers`.
- Latencia y throughput estimados: no disponible. El autor indica que la cuantizacion int8 reduce memoria pero no aporta velocidad en PyTorch, y esta pendiente de kernels fusionados en C++/Rust.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| tiny-gpt (Kamalesh0081) | 18,88 M | 1.024 | MIT | Hugging Face + propio codigo PyTorch | Preentrenado, SFT y GRPO desde cero; tool calling integrado |
| TinyStories (~10-33 M) | ~10-33 M | 256-1.024 | CDLA-Sharing-1.0 (datos) | Hugging Face | Entrenado solo en TinyStories; generacion de cuentos |
| SmolLM-135M | 135 M | 2.048 | Apache-2.0 | Hugging Face, compatible con `transformers` | Mas grande y con soporte estandar de despliegue |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Hugging Face, vLLM/llama.cpp | Mucho mayor tamano y contexto; mejor rendimiento general |

La ventaja de tiny-gpt es la trazabilidad total del entrenamiento y un coste minino de despliegue; sus alternativas de mayor tamano ofrecen mejor calidad y compatibilidad con herramientas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado sin filtrado de seguridad ni alineacion; datos de FineWeb-Edu, SmolTalk y TinyStories pueden introducir sesgos no medidos.
- Alta tasa de error en formulaciones nuevas: aproximadamente 1 de cada 3 turnos de herramienta falla con frases distintas a las de entrenamiento.
- Llama a herramientas cuando deberia responder en texto: GRPO agravo este comportamiento (las respuestas correctas en texto plano cayeron del 77,8 % al 60,9 % en formulaciones nuevas).
- Riesgo elevado de alucinacion: las respuestas factuales no son fiables y las historias pierden el hilo.
- Limitacion de idioma y contexto: solo ingles y 1.024 tokens de ventana.
- Restricciones de licencia: los pesos y el codigo son MIT, pero los datos conservan sus licencias (TinyStories y TinyStoriesInstruct CDLA-Sharing-1.0, FineWeb-Edu ODC-BY 1.0, SmolTalk Apache-2.0); conviene revisarlas en uso derivado.
- No usar en produccion ni en aplicaciones con consecuencias reales; el propio autor lo describe como proyecto de aprendizaje y no como asistente util.
- No es compatible con `transformers`, vLLM ni llama.cpp, lo que limita su integracion en infraestructura estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kamalesh0081/tiny-gpt
- Demo en navegador: https://huggingface.co/spaces/Kamalesh0081/tiny-gpt-demo
- Codigo y experimentos: https://github.com/KAMALESH0081/tiny-gpt
- Dataset de conversaciones SFT: https://www.kaggle.com/datasets/kamal2026/tinygpt-sft-conversations
