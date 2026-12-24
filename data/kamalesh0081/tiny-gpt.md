# Kamalesh0081/tiny-gpt

## Resumen

tiny-gpt es un modelo de lenguaje de tipo GPT de 18,88 millones de parametros entrenado integramente desde cero por Kamalesh0081 en PyTorch, sin codigo de `transformers` ni pesos preentrenados. Incluye todas las etapas escritas a mano: tokenizador BPE a nivel de byte, arquitectura, optimizadores AdamW y Muon, bucle de entrenamiento, SFT, DPO/GRPO, cache KV, cuantizacion int8 y el bucle de agente. Su objetivo no es competir con modelos de produccion, sino servir como proyecto educativo reproducible de un pipeline completo de LLM.

El modelo combina 1.000 millones de tokens de TinyStories (32,7 %) y FineWeb-Edu (67,3 %), seguido de SFT sobre 37.112 conversaciones y 200 pasos de GRPO centrados en recompensas de llamadas a herramientas. Soporta cuatro herramientas integradas (calculadora, conversion de unidades, fecha y busqueda de hechos) mediante un protocolo propio basado en `<|tool_call|>` y etiquetas de cierre personalizadas.

Es relevante ahora por su transparencia y bajo coste: se entreno en 2,3 horas sobre dos GPU Kaggle T4 y se distribuye bajo licencia MIT, lo que permite inspeccionar y reutilizar cada componente para investigacion educativa sobre entrenamiento, alineamiento con RL y agentes de herramientas en modelos muy pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT con pre-RMSNorm, embeddings rotatorios (RoPE), SwiGLU, grouped-query attention (GQA) y QK-norm, sin sesgos |
| Parametros totales | 18,88 M (embedding y cabeza de salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | fp32 (72 MB) e int8 en carga (18 MB, misma calidad medida) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch `model.pt` (`{"model": state_dict, "config": {...}}`, compatible con `torch.load(..., weights_only=True)`) y `config.json`; tokenizador en `tokenizer.json` |

Detalles de forma: 8 capas, ancho 384, 6 cabezas de consulta y 2 cabezas key-value, tokenizador BPE a nivel de byte propio con 16.384 tokens en el vocabulario.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico con optimizaciones modernas: normalizacion RMS previa a cada subcapa, embeddings rotatorios para posicion, activacion SwiGLU en las MLP, atencion grouped-query con 6 cabezas de consulta y 2 de key-value, y QK-norm. No hay sesgos en las proyecciones y los pesos del embedding de entrada estan atados con la cabeza de salida, lo que reduce el recuento de parametros. La inferencia puede ejecutarse por completo en CPU y se distribuye un cache KV propio.

El entrenamiento se organiza en tres fases. La fase de preentrenamiento consumio 1.000 millones de tokens con una mezcla del 32,7 % de TinyStories y un 67,3 % de FineWeb-Edu, usando Muon y AdamW con un schedule warmup-stable-decay durante 2,3 horas en dos T4. La perdida de validacion medida fue de 0,533 bits por byte en historias y 1,162 bits por byte en texto web. La fase de SFT se realizo sobre 37.112 conversaciones sinteticas (dialogos con herramientas, peticiones de historias de TinyStoriesInstruct y chat cotidiano de SmolTalk), aplicando la perdida unicamente en los turnos del asistente. La fase final aplico 200 pasos de GRPO con recompensas de llamada de herramienta, siendo esta la version publicada.

El protocolo de herramientas es textual: el modelo emite `<|tool_call|>{"name": ..., "arguments": {...}}<|end|>` y un bucle agente en `agent/loop.py` ejecuta la llamada y devuelve el resultado al contexto. Las cuatro herramientas son calculadora, conversion de unidades, fecha y una busqueda de hechos integrada de escassa cobertura.

## Capacidades

- Generacion de texto en ingles, con vocabulario de 16.384 tokens y ventana de 1.024 tokens.
- Llamada a cuatro herramientas mediante un formato textual especifico: `calculator`, `convert`, `date` y `search` (hechos pequeno integrado).
- Ejecucion dentro de un bucle agente multi-paso implementado en `agent/loop.py`.
- Conversacion breve de uso cotidiano y generacion de microrrelatos simples.
- Escritura de codigo: no disponible documentada; el modelo no esta entrenado de forma especifica para programacion.
- Razonamiento matematico: limitado a lo que cubre la herramienta de calculadora; no hay cadena de pensamiento ni modo thinking.
- Multilingue: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Aprendizaje de pipelines completos de LLM: el propio autor lo describe como proyecto educativo; sirve para estudiar tokenizador BPE propio, bucle de entrenamiento, SFT, GRPO, cache KV, int8 y bucle de agente sobre un modelo que cabe en cualquier portatil.
- Experimentacion con RL de bajo coste: 200 pasos de GRPO sobre un modelo de 18,88 M con recompensas programaticas permiten probar rapidamente variantes de recompensa o de curriculum en una GPU T4 o incluso en CPU por la anchura de 384 y 8 capas.
- Prototipado de agentes con tool calling educativo: integrar el bucle `agent/loop.py` en un cuaderno para ensenar como se disena un protocolo textual de llamada a herramientas y como se realimenta el resultado.
- Evaluacion comparativa de cuantizacion: comparar manualmente `model.pt` fp32 (72 MB) con int8 en carga (18 MB) usando los conjuntos de evaluacion publicados en la model card, para medir la degradacion en un modelo pequeno.
- Generacion de historias muy cortas en aplicaciones de demostracion: los datos de TinyStories permiten respuestas narrativas simples, utiles para tutoriales de interfaz de chat sin coste de API.
- Investigacion sobre fallos de generalizacion en frases nuevas: la model card documenta tasas de exito del 67,6-68,5 % en formulaciones no vistas, convirtiendolo en un corpus util para estudiar como el SFT con plantillas sinteticas sobreajusta a la redaccion.
- Ensenanza de infraestructura de inferencia: el plan pendiente de kernels C++/Rust y kernels int8 fusionados, mas las metricas PyTorch ya disponibles, permiten disenar ejercicios de optimizacion de inferencia con un modelo de 18,88 M.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son las tasas de exito por turno de llamada a herramienta (proporcion de turnos cuyo resultado es correcto, con una semilla, sobre historias de conversacion fijas):

| Conjunto | Solo SFT | SFT + GRPO (modelo publicado) |
|---|---|---|
| Formulaciones vistas en entrenamiento | 99,2 % | 98,8 % |
| Formulaciones nuevas | 67,6 % | 68,5 % |
| Tras una historia, formulaciones vistas | 86,6 % | 95,3 % |
| Tras una historia, formulaciones nuevas | 50,6 % | 64,9 % |

Ademas, la model card indica que en formulaciones nuevas la tasa de respuestas correctas en texto plano cayo del 77,8 % al 60,9 % tras GRPO (el modelo tiende a llamar a herramientas cuando deberia responder solo).

Perdida de validacion de preentrenamiento: 0,533 bits por byte en historias y 1,162 bits por byte en texto web. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 72 MB con pesos fp32 y 18 MB con int8 en carga; la model card indica que una CPU es suficiente y no se requiere GPU.
- GPU recomendadas: el entrenamiento se realizo en dos Kaggle T4; cualquier GPU con al menos 1 GB de VRAM basta para inferencia; no hay necesidades de H100 o RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual (y tambien en CPU, que es el uso recomendado en la documentacion).
- Despliegue: no funciona con `transformers` porque usa codigo propio; se ejecuta mediante `scripts/chat.py` del repositorio y un servidor HTTP esta planificado pero no construido. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El plan pendiente de kernels C++/Rust e int8 fusionados confirma que el int8 actual ahorra memoria pero no acelera en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kamalesh0081/tiny-gpt | 18,88 M | 1.024 tokens | MIT | Hugging Face + GitHub, formato PyTorch propio |
| GPT-2 small (referencia) | 124 M | 1.024 tokens | MIT | Hugging Face, `transformers` |
| TinyStories-1M | 1 M | no disponible | MIT (Small LMs) | Hugging Face, `transformers` |
| SmolLM-135M | 135 M | no disponible | Apache 2.0 | Hugging Face |

Comparativa de rendimiento cuantitativo: no disponible, ya que los unicos datos publicados de tiny-gpt son las tasas de llamada a herramienta, que ninguno de los modelos alternativos documenta en la misma metrica. tiny-gpt se distingue de los tres por incorporar tool calling, un protocolo de agente y un entrenamiento de SFT + GRPO; y se distingue de GPT-2 small por pesar 6,5 veces menos y usar un codebase completamente propio.

## Limitaciones y advertencias

- El autor lo describe explicitamente como proyecto educativo, no como asistente util. Llamadas a herramientas en redacciones nuevas fallan aproximadamente 1 de cada 3 veces.
- Tendencia a invocar herramientas cuando procede responder en texto plano: el propio GRPO empeora este aspecto segun la model card (del 77,8 % al 60,9 % en redacciones nuevas).
- Respuestas factuales poco fiables; las historias pierden el hilo narrativo.
- Solo ingles; no hay soporte multilingue.
- Sin filtrado de seguridad ni alineamiento mas alla de SFT + GRPO; no debe usarse en casos con impacto real.
- Riesgo de alucinacion alto en preguntas factuales; la herramienta `search` es de cobertura limitada.
- Contexto corto (1.024 tokens), lo que limita conversaciones de mas de unos pocos turnos con historial extenso.
- El codigo de inferencia es propio y no se integra con el ecosistema `transformers`; no hay todavia servidor HTTP ni soporte LangChain.
- Licencia MIT para pesos y codigo, pero los datos de entrenamiento conservan sus licencias: TinyStories y TinyStoriesInstruct (CDLA-Sharing-1.0), FineWeb-Edu (ODC-BY 1.0) y SmolTalk (Apache-2.0). La mitigacion de esas obligaciones en usos derivados debe revisarse antes de redistribuir.
- Repositorio con 0 descargas y 1 like en Hugging Face; no existe validacion comunitaria independiente de las metricas publicadas.
- Los kernels optimizados en C++ y Rust estan planificados pero no implementados, por lo que no hay rendimiento de inferencia medido que compita con el ecosistema de alto rendimiento.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/Kamalesh0081/tiny-gpt
- Repositorio de codigo, decisiones de diseno y experimentos: https://github.com/KAMALESH0081/tiny-gpt
- Conversaciones SFT publicas: https://www.kaggle.com/datasets/kamal2026/tinygpt-sft-conversations
- Datos de preentrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Datos de instrucciones de historias: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
- Datos web: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Datos de chat cotidiano: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
