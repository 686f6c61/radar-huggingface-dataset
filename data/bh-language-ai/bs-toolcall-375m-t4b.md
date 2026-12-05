# BH-Language-AI/bs-toolcall-375m-t4b

## Resumen

bs-toolcall-375m-t4b es un modelo de lenguaje especializado en tool calling y function calling para bosnio, desarrollado por BH-Language-AI. Se trata de un modelo entrenado desde cero (from-scratch), no un fine-tuning de un modelo existente, con 442.549.248 parámetros totales (etiquetado comercialmente como "375m" por su tamaño nominal de diseño). Su propósito es acotado y explícito: recibir una petición de acción del usuario y devolver una llamada a herramienta estructurada en formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.

El modelo forma parte de una familia de tres repositorios: un modelo base (`bs-base-375m-t2b`, entrenado con 2.000 millones de tokens), este modelo especializado en tool calling con formato nativo y una variante equivalente con la clase estándar `LlamaForCausalLM` (`bs-toolcall-375m-t4b-llama`). Está entrenado sobre 6 herramientas concretas y su rendimiento cae drásticamente fuera de ese conjunto: en BosnianBench 2.0 obtiene un name_acc del 77,9 % con las 6 herramientas vistas, pero solo del 23 % en el test completo de 24 herramientas.

Es relevante como ejemplo de modelo pequeño y de dominio muy restringido, útil para pipelines de agentes en bosnio donde el coste de inferencia y el despliegue en hardware modesto son prioritarios. Su contexto es de solo 1024 tokens y su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia bs_llm, clase nativa propia; variante equivalente en `LlamaForCausalLM`) |
| Parametros totales | 442.549.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con `custom_code` en la variante nativa) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero, no derivado de ningún modelo preexistente. La familia se organiza en torno a un modelo base (`bs-base-375m-t2b`) entrenado con 2.000 millones de tokens, sobre el que se aplica un ajuste supervisado (SFT) para la tarea de tool calling. El nombre del repositorio (`t4b`) sugiere un entrenamiento de aproximadamente 4.000 millones de tokens, aunque este dato no se detalla explícitamente en la model card.

La innovación principal no es arquitectónica sino de especialización: los datos de SFT son 100 % tool-call, lo que explica tanto su buen rendimiento en el conjunto de 6 herramientas como su caída a 0 % en tareas de conversación general, clasificación, lectura comprensiva o tematización. El modelo devuelve las llamadas en un formato nativo con etiquetas `tool_call`; la variante `-llama` ofrece el mismo modelo con la clase estándar `LlamaForCausalLM` para facilitar la integración con el ecosistema transformers. No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de llamadas a herramientas en formato estructurado `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.
- Soporte de 6 herramientas concretas: `vremenska_prognoza` (previsión meteorológica), `posalji_email` (envío de correo), `prevedi_tekst` (traducción de texto), `otvori_aplikaciju` (abrir aplicación), `procitaj_fajl` (leer fichero) y `kalkulator` (calculadora).
- Comprensión de instrucciones en bosnio para desencadenar la llamada a herramienta correspondiente.
- Capacidad limitada en inglés (etiquetado como idioma soportado, sin métricas publicadas).
- No soporta tool calling fuera de las 6 herramientas vistas: devuelve la más cercana conocida.
- No soporta conversación general, clasificación, lectura comprensiva ni tematización (0 % en el benchmark para estas tareas).
- No se documentan capacidades de visión, audio, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Automatización de asistentes de voz o chat en bosnio: el modelo recibe la petición del usuario y devuelve la llamada estructurada a una de las 6 herramientas soportadas, que un orquestador externo ejecuta. Adecuado por su tamaño reducido y su formato de salida ya parseable.
- Enrutamiento de intenciones en un backend de agentes: dado un mensaje en bosnio, el modelo clasifica implícitamente la acción solicitada y emite la tool call correspondiente, con validación posterior del esquema JSON.
- Integración en pipelines de CI/CD o sistemas de automatización de tareas internas: apertura de aplicaciones, lectura de ficheros o cálculo de expresiones mediante las herramientas `otvori_aplikaciju`, `procitaj_fajl` y `kalkulator`.
- Prototipado rápido de agentes en bosnio: al ser un modelo pequeño (442 M parámetros) y con licencia Apache 2.0, permite experimentar con tool calling en hardware modesto antes de escalar a modelos mayores.
- Generación de correos y traducciones asistidas: las herramientas `posalji_email` y `prevedi_tekst` permiten construir flujos de automatización de comunicación en bosnio.
- Consultas meteorológicas automatizadas: la herramienta `vremenska_prognoza` habilita asistentes que responden a preguntas del tiempo en bosnio con una llamada estructurada a una API externa.
- Evaluación y benchmarking de tool calling en lenguas de bajos recursos: sirve como referencia para comparar modelos especializados frente a modelos generalistas en bosnio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0 (77 items, 6 herramientas vistas) | name_acc | 77,9 % |
| BosnianBench 2.0 (77 items, 6 herramientas vistas) | exact match | 31,2 % |
| BosnianBench 2.0 (test completo, 24 herramientas) | name_acc | 23 % |
| BosnianBench 2.0 (test completo, 24 herramientas) | exact match | 8 % |
| Tareas de conversación general, clasificación, lectura comprensiva y tematización | rendimiento | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,9 GB para los 442 M parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5 GB; en 4 bits: en torno a 0,3 GB (estimaciones, no publicadas oficialmente).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- GPU recomendadas para producción: cualquier GPU con al menos 2 GB de VRAM; para alto throughput, A100 o H100 no son necesarias dado el tamaño.
- Opciones de despliegue: transformers (nativo, con `custom_code` en la variante nativa), vLLM y TGI para servir; llama.cpp y Ollama requerirían conversión a GGUF, no documentada oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-toolcall-375m-t4b | 442 M | 1024 | Especializado en 6 herramientas en bosnio | Apache 2.0 | Hugging Face |
| bs-base-375m-t2b | no disponible | no disponible | No (modelo base) | no disponible | Hugging Face |
| bs-toolcall-375m-t4b-llama | 442 M | 1024 | Especializado en 6 herramientas en bosnio | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (tool calling en bosnio con tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo funciona bien con las 6 herramientas vistas; con herramientas desconocidas devuelve la más cercana conocida y su precisión cae al 23 % en name_acc.
- No sirve para conversación general, clasificación, lectura comprensiva ni tematización (0 % en benchmark).
- Inventa argumentos que no están en la petición (por ejemplo, fechas), por lo que no es fiable para ejecutar acciones sin validación externa.
- Puede seguir generando texto después de la llamada a herramienta; se debe usar la secuencia de parada `</tool_call>`.
- Contexto muy limitado: 1024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Riesgo de alucinación en argumentos y en la selección de herramienta fuera del conjunto entrenado.
- Advertencia crítica sobre el tokenizer: hasta el 2026-12-05 se distribuyó un tokenizer incorrecto (otro BPE, distinto orden de vocabulario) que producía salidas sin sentido. Si se descargó antes de esa fecha, hay que volver a descargar el modelo. El tokenizer corregido reporta `bpb 0,735` y bosnio coherente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se documentan sesgos conocidos más allá de la limitación idiomática y de dominio.

## Enlaces

- Hugging Face (modelo nativo): https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b
- Hugging Face (variante LlamaForCausalLM): https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Hugging Face (modelo base): https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
