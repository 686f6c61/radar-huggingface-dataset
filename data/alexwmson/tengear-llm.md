# alexwmson/TenGear-llm

## Resumen

TenGear GPT-2 es un modelo de generacion de texto de 162.373.248 parametros entrenado desde cero por el desarrollador independiente alexwmson mediante el paquete `tengear`, una implementacion en JavaScript/TypeScript publicada en npm. Se trata de una reproduccion a pequena escala del diseno GPT-2 (transformer causal con normalizacion previa, RoPE y embeddings no atados) pensada como ejercicio de entrenamiento end-to-end y como modelo base para experimentacion, no como un modelo de proposito general competitivo.

El entrenamiento se divide en dos fases: un preentrenamiento de 2.000.000 de pasos sobre la muestra sample-10BT de FineWeb-Edu (aproximadamente 8.192 millones de tokens) y un ajuste supervisado posterior de 200.000 pasos sobre Smol-SmolTalk (819,2 millones de tokens), partiendo de los pesos de la fase anterior. El checkpoint publicado corresponde al paso 200.000 de la segunda fase, convertido de float32 a float16.

Su relevancia es fundamentalmente didactica y de investigacion: demuestra que es posible ejecutar un pipeline completo de preentrenamiento y SFT con herramientas fuera del ecosistema Python habitual, y ofrece un modelo de 162M con contexto de 1.024 tokens que cabe en cualquier GPU de consumo. No obstante, sus capacidades estan muy limitadas por el tamano, el volumen de datos y la ventana de contexto, y solo esta entrenado en ingles. La licencia no esta declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), pre-norm residual con LayerNorm (ε = 1e-5) y GELU exacta |
| Parametros totales | 162.373.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors float16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float16, convertidos desde float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: 12 capas, ancho 768, 12 cabezas de atencion, vocabulario de 50.304 entradas y contexto de 1.024 tokens. La atencion usa proyecciones separadas con sesgo para Q, K, V y salida, con RoPE aplicado a Q y K (θ = 10.000, rotate-half sobre la dimension completa de cabeza). Los embeddings de entrada (`embed.table`) y la cabeza de salida no estan atados. La tokenizacion es byte-pair encoding de GPT-2, con el token 50256 como `<|endoftext|>` y los identificadores 50257-50303 sin uso. La inicializacion es normal con desviacion estandar 0,02, escalando las proyecciones residuales por 1/sqrt(2 × 12).

El preentrenamiento uso AdamW (β₁ = 0,9, β₂ = 0,95, ε = 1e-8, weight decay 0,01) con pico de learning rate 6e-4, 10.000 pasos de warmup y decaimiento coseno hasta 6e-5, sobre lotes de 4 secuencias de 1.024 tokens con acumulacion de gradientes variable por trimestre ([8, 16, 32, 64]). La fase de ajuste supervisado reinicio el estado del optimizador y el scheduler, con pico 6e-5, 4.000 pasos de warmup, decaimiento hasta 6e-6 y acumulacion fija de 8. La perdida de SFT se calcula solo sobre tokens del asistente, excluyendo cabeceras de rol, texto de usuario y saltos de linea entre turnos. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, con formato de conversacion aprendido: el modelo produce texto tras la marca `assistant` y tiende a cerrar el turno por si mismo.
- Seguimiento de instrucciones basicas y respuestas conversacionales de un solo turno, adquiridas mediante el ajuste sobre Smol-SmolTalk.
- Continuacion de texto libre y generacion condicionada por prompt.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- Multilingue: no, unicamente ingles.
- Ventana de contexto muy reducida (1.024 tokens), lo que limita el dialogo multi-turno largo.

## Casos de uso

- Prototipado de pipelines de entrenamiento: sirve como referencia reproducible para validar la implementacion `tengear` y comparar curvas de perdida frente a las publicadas (2,934 en FineWeb-Edu y 1,423 en Smol-SmolTalk).
- Experimentacion academica con modelos pequenos: util para estudiar el efecto del preentrenamiento en datos educativos filtrados (FineWeb-Edu) seguido de SFT, con un coste computacional bajo.
- Generacion de texto de relleno o sintetico en ingles para pruebas de sistemas downstream (formularios, maquetas, tests de UI) donde no se requiere precision factual.
- Chatbot de demostracion en local: con 162M de parametros en float16 (unos 0,3 GB) se puede ejecutar en CPU o en cualquier GPU de consumo para demos de formato conversacional.
- Base para fine-tuning especifico de dominio en ingles: al ser un checkpoint denso de 12 capas, se puede adaptar con LoRA en una sola GPU para tareas acotadas como clasificacion generativa o resumen de textos cortos.
- Ensenanza de arquitecturas transformer: el modelo card documenta forma, inicializacion, optimizador y schedule con suficiente detalle para usarlo como caso de estudio en cursos.

## Benchmarks y rendimiento

| Fase | Tokens | Perdida de validacion | HellaSwag (validacion completa) |
|---|---|---|---|
| FineWeb-Edu | 8.192 millones | 2,934 | 0,319 |
| Smol-SmolTalk | 819,2 millones | 1,423 | 0,317 |

La perdida de validacion en FineWeb-Edu es next-token loss sobre el shard 013 (slice reservado de sample-10BT); en Smol-SmolTalk es perdida sobre tokens del asistente en el split de test oficial. La columna HellaSwag corresponde al conjunto completo de validacion; las curvas registradas cada 10.000 pasos usan una muestra de 512 ejemplos. No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en float16 para los pesos; en la practica, menos de 1 GB contando activaciones y cache KV para 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona en GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo, e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: al publicarse solo en safetensors, requiere un runtime que cargue pesos Hugging Face (PyTorch/Transformers con `trust_remote_code` no necesario, o vLLM/TGI si el modelo es compatible con la arquitectura GPT-2). No hay conversion oficial a GGUF, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TenGear GPT-2 | 162,37 M | 1.024 | No disponible | Hugging Face (safetensors) | Entrenado con `tengear` (JS/TS); solo ingles; HellaSwag 0,319 |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face, multiples runtimes | Referencia historica; ampliamente soportado en llama.cpp, vLLM, etc. |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 | Apache 2.0 | Hugging Face, GGUF, Ollama | Entrenado con datos web curados; soporte multilingue parcial |
| Pythia-160M (EleutherAI) | 160 M | 2.048 | Apache 2.0 | Hugging Face | Enfoque de investigacion con checkpoints intermedios publicados |

La comparacion de rendimiento directo no esta disponible porque TenGear solo publica HellaSwag; no se han divulgado resultados de MMLU, ARC ni otros conjuntos que permitan situarlo frente a GPT-2 small, SmolLM-135M o Pythia-160M.

## Limitaciones y advertencias

- Modelo de 162M de parametros entrenado con unos 9.000 millones de tokens en total: la calidad factual y la coherencia en textos largos seran limitadas, con alta propension a alucinaciones.
- Ventana de contexto de 1.024 tokens: no admite documentos largos ni conversaciones multi-turno extensas; el historial se trunca rapidamente.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- No se documenta la licencia, por lo que no se puede asumir permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- El ajuste SFT se hizo exclusivamente sobre Smol-SmolTalk, un dataset pequeno y sintetico; el modelo puede reproducir sesgos presentes en FineWeb-Edu y en las respuestas generadas por el modelo profesor de Smol-SmolTalk.
- El formato conversacional depende de marcas literales (`user`, `assistant`); prompts fuera de ese esquema degradan la calidad de la respuesta.
- No hay garantias de soporte en frameworks de inferencia estandar (vLLM, TGI) ni conversiones a GGUF; la integracion requiere verificacion manual.
- El repositorio tiene 0 descargas y 1 like, sin validacion externa de la comunidad; tratarlo como artefacto experimental, no como modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexwmson/TenGear-llm
- Paquete `tengear` en npm: https://www.npmjs.com/package/tengear
- Repositorio de scripts de entrenamiento: https://github.com/ten-gear/llmtraining
- Dataset de preentrenamiento FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste supervisado Smol-SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
