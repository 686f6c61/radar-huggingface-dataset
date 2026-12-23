# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF

## Resumen

`ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` es un repositorio de cuantizaciones GGUF estáticas (formato K-quant) generadas con `llama.cpp` a partir del modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, que a su vez deriva de `google/gemma-3-1b-it`. Se trata, por tanto, de una versión de 1.000 millones de parámetros de la familia Gemma 3 en su variante de texto (`Gemma3ForCausalLM`, `gemma3_text`), con una ventana de contexto de 32.768 tokens y ajuste conversacional en formato de chat Gemma.

El interés del repositorio es doble: por un lado, ofrece pesos listos para ejecutar en entornos locales (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) sin necesidad de conversión; por otro, el modelo base ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) que reduce los comportamientos de negativa del modelo original, lo que lo hace relevante para proyectos que necesitan un modelo pequeño, sin filtros de contenido estrictos y ejecutable en hardware muy modesto.

Al tratarse de una cuantización y no de un modelo nuevo, no hay entrenamiento adicional ni datos de benchmarks propios: el rendimiento depende íntegramente del modelo base de DavidAU y de la pérdida introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma3ForCausalLM`, variante `gemma3_text`) |
| Parametros totales | 999.885.952 (~1.000 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF K-quant estáticas: Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado `-i1-GGUF`) |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | other (hereda la licencia del modelo base; no se detalla el texto) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 3 en su configuración de texto para 1B: un transformer decoder-only con atención multi-cabeza agrupada y normalización tipo RMSNorm, empaquetado en la clase `Gemma3ForCausalLM`. El modelo base `google/gemma-3-1b-it` fue entrenado por Google sobre un corpus multilingüe masivo y posteriormente afinado con instrucciones (SFT y preferencias) para uso conversacional. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de las fases de RLHF/DPO del modelo original.

Sobre esa base, `DavidAU` aplicó un proceso de abliteration (eliminación de la dirección de rechazo mediante edición de pesos) y un ajuste adicional que da lugar al modelo "heretic extreme uncensored". El repositorio de `ggufvault` no entrena nada: convierte los pesos a GGUF mediante cuantización estática K-quant con `llama.cpp`. La calibración declarada usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y código.

La plantilla de chat es la de Gemma (`<bos><start_of_turn>user ... <end_of_turn><start_of_turn>model`), con token de parada `<end_of_turn>` y compatibilidad con `--jinja`. Los valores por defecto de muestreo del `generation_config.json` son `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto conversacional en formato chat Gemma, con soporte de mensajes de sistema y turnos alternos usuario/asistente.
- Razonamiento de complejidad media y matemáticas básicas, apoyado por la inclusión de GSM8K en el corpus de calibración.
- Generación de código, con ejemplos de instrucciones Python en el corpus de calibración.
- Tool calling y function calling en la medida en que el modelo base lo soporte; la plantilla incluye el manejo de contenido estructurado, pero no hay documentación específica de herramientas en la model card.
- Comportamiento "uncensored": el proceso de abliteration reduce las negativas del modelo original ante peticiones sensibles.
- Ventana de contexto de 32.768 tokens, adecuada para conversaciones largas y documentos medianos.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en esta variante `gemma3_text`.

## Casos de uso

- **Asistente local en equipos de sobremesa**: con Q4_K_M o Q6_K el modelo cabe en unos 0,7-1,1 GB de VRAM/RAM, por lo que puede ejecutarse en cualquier portátil con CPU moderna o GPU integrada mediante Ollama o llama.cpp, sirviendo como chatbot privado sin conexión.
- **Generación de código en entornos con restricciones de red**: al soportar el formato de chat Gemma y estar calibrado con instrucciones Python, puede integrarse en editores o scripts de autocompletado local para tareas de generación de fragmentos y explicación de código.
- **Procesamiento de documentos largos**: la ventana de 32.768 tokens permite resumir o extraer información de artículos, contratos o informes de decenas de páginas en una sola pasada, algo poco habitual en modelos de 1B.
- **Prototipado de agentes y pipelines de tool calling**: la plantilla de chat estructurada y la compatibilidad con `--jinja` facilitan probar flujos multi-paso con llamadas a funciones antes de escalar a modelos mayores.
- **Investigación sobre abliteration y seguridad en LLM**: el repositorio es útil como material de estudio para comparar el comportamiento del modelo original `google/gemma-3-1b-it` frente a la variante abliterated en tareas de rechazo, sesgo y utilidad.
- **Evaluación de cuantizaciones**: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, permite medir la degradación de calidad por nivel de cuantización en un modelo de 1B, un caso de estudio frecuente en ingeniería de despliegue.
- **Chat multi-turno con memoria de conversación**: el formato Gemma con roles alternos y token de parada bien definido simplifica la implementación de historiales largos en aplicaciones de atención al cliente o asistentes personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos; únicamente describe el corpus de calibración empleado para la cuantización, que no equivale a una evaluación de rendimiento.

## Requisitos de hardware

- **VRAM/RAM estimada**: Q8_0 en torno a 1,1 GB; Q6_K aproximadamente 1,01 GB (tamaño de fichero recomendado por el autor); Q5_K_M y Q4_K_M por debajo de 1 GB. Hay que sumar el espacio del contexto KV cache, que crece con la longitud de la secuencia (32K tokens exigen varios cientos de MB adicionales).
- **GPU recomendadas**: cualquier GPU con 2 GB o más de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin aprovechar su capacidad. En CPU, un procesador con AVX2 ejecuta el modelo a velocidad interactiva.
- **Consumer GPU**: sí, cabe holgadamente en GPU integradas, en tarjetas de gama de entrada y en móviles con llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI mediante `llama-server`. También es posible cargarlo con `transformers` si se dispone de los pesos originales.
- **Latencia y throughput**: no disponibles en la información proporcionada; en un modelo de 1B cuantizado a Q6_K se espera un rendimiento muy alto en GPU y decenas de tokens por segundo en CPU, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` | ~1.000 M | 32.768 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante abliterated de Gemma 3 1B |
| `google/gemma-3-1b-it` | ~1.000 M | 32.768 | Gemma Terms of Use | Safetensors y GGUF de terceros | Modelo original con filtros de seguridad |
| `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` | ~1.000 M | 32.768 | other | Safetensors | Modelo base sin cuantizar del que deriva este repo |
| `Qwen2.5-1.5B-Instruct` | ~1.500 M | 32.768 | Apache 2.0 | Safetensors y GGUF | Alternativa de tamaño similar con licencia permisiva |
| `Llama-3.2-1B-Instruct` | ~1.200 M | 128.000 | Llama 3.2 Community License | Safetensors y GGUF | Mayor contexto, licencia con restricciones |

La comparativa se basa en datos públicos de los modelos citados; no hay benchmarks del modelo de este repositorio que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- **Sesgos y contenido**: el proceso de abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido sensible, ofensivo o inseguro. No se han publicado evaluaciones de sesgo ni de seguridad para esta variante.
- **Alucinación**: al tratarse de un modelo de 1B parámetros, la tasa de alucinación es alta en tareas de conocimiento factual; no debe usarse como fuente de verdad sin verificación.
- **Calidad tras cuantización**: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión perceptible en modelos pequeños; se recomienda Q6_K o Q8_0 para tareas de razonamiento.
- **Idiomas**: la model card no declara idiomas soportados; el modelo base de Gemma 3 es multilingüe, pero no hay garantía documentada de rendimiento en castellano ni en otros idiomas distintos del inglés.
- **Licencia**: la licencia figura como `other` sin texto detallado; es necesario consultar los términos del modelo base de DavidAU y, en última instancia, los Gemma Terms of Use de Google antes de cualquier uso comercial.
- **Contexto**: aunque la ventana es de 32.768 tokens, en modelos de 1B la calidad degrada notablemente en posiciones lejanas; el uso de contextos muy largos debe validarse empíricamente.
- **Tool calling**: no hay documentación específica que confirme el soporte real de function calling; la plantilla de chat lo permite estructuralmente, pero el comportamiento debe probarse.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-3-1b-it
- Variante iQuant: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q6_K recomendado: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF/resolve/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF/resolve/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-Q8_0.gguf
