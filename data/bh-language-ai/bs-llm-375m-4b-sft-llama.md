# BH-Language-AI/bs-llm-375m-4b-sft-llama

## Resumen

bs-llm-375m-4b-sft-llama es un modelo de lenguaje de 375 millones de parámetros entrenado desde cero para el bosnio, desarrollado por BH-Language-AI. Su propósito no es la conversación general, sino actuar como especialista en invocación de herramientas (tool calling) en bosnio: recibe una petición del usuario y devuelve una llamada estructurada con el nombre de la función y sus argumentos en formato JSON. Es, por tanto, un componente de enrutamiento para pipelines de agentes en un idioma de bajos recursos, donde la mayoría de modelos disponibles rinden de forma deficiente.

El modelo se ha afinado mediante SFT sobre un conjunto de datos compuesto íntegramente por ejemplos de tool calling con seis herramientas concretas: consulta meteorológica, envío de correo, traducción de texto, apertura de aplicaciones, lectura de ficheros y calculadora. Esta especialización extrema explica tanto su buen comportamiento en ese dominio acotado (77,9 % de acierto en el nombre de la herramienta sobre 77 ítems de BosnianBench 2.0) como su nula competencia en tareas generales, que el propio autor desaconseja explícitamente.

La relevancia del modelo es doble. Por un lado, demuestra que un LM de 375M entrenado desde cero puede resolver una tarea de enrutamiento estructurado en un idioma con pocos recursos con una ventana de contexto de solo 1024 tokens. Por otro, su model card documenta un incidente relevante para reproducibilidad: hasta el 5 de diciembre de 2026 el repositorio incluía un tokenizer incorrecto que producía salidas incoherentes, corregido y verificado con un bits-per-byte de 0,735. La versión actual, con pesos en safetensors y licencia Apache 2.0, es la única que debe usarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Llama (`LlamaForCausalLM`) |
| Parámetros totales | 375 440 384 (≈375M) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; repo de 1,5 GB) |
| Idiomas soportados | bosnio (bs), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de la familia Llama en configuración densa, empaquetada como `LlamaForCausalLM` para máxima compatibilidad con el ecosistema transformers. Forma parte de una familia de tres repositorios: un modelo base (`bs-base-375m-t2b`) entrenado con 2 000 millones de tokens, el modelo nativo en formato propio (`bs-toolcall-375m-t4b`) y esta variante con el formato estándar de Llama. El sufijo "4b" del identificador hace referencia a la fase de entrenamiento con 4 000 millones de tokens, no a un tamaño de 4B parámetros.

El entrenamiento consta de dos etapas: un preentrenamiento desde cero sobre texto bosnio y una fase de SFT (supervised fine-tuning) cuyo dataset estaba compuesto al 100 % por ejemplos de tool calling con las seis herramientas mencionadas. No se documenta en la información disponible el uso de RLHF, DPO ni de datos de instrucciones generales, lo que concuerda con el hecho de que el modelo obtenga un 0 % en tareas de clasificación o comprensión lectora en el benchmark del autor. La innovación técnica principal no está en la arquitectura, sino en el formato de salida nativo: el modelo genera la llamada envuelta en etiquetas `tool_call` con un objeto JSON de nombre y argumentos, lo que permite parsearla directamente con una stop sequence.

## Capacidades

- Generación de llamadas a herramientas en bosnio con salida JSON estructurada dentro de etiquetas `tool_call`.
- Cobertura de seis herramientas específicas: `vremenska_prognoza`, `posalji_email`, `prevedi_tekst`, `otvori_aplikaciju`, `procitaj_fajl` y `kalkulator`.
- Soporte de function calling en el sentido de enrutamiento a una función predefinida con extracción de argumentos del enunciado del usuario.
- Capacidad multilingüe limitada a bosnio e inglés, con el bosnio como idioma principal de entrenamiento.
- Generación determinista viable (decodificación greedy) para reducir variabilidad en el enrutamiento.
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso autónomo.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat en bosnio: el modelo recibe la transcripción del usuario y devuelve la herramienta adecuada con sus argumentos, actuando como primera capa de un pipeline de agente donde un componente posterior ejecuta la acción y valida los parámetros.
- Automatización de correo en aplicaciones empresariales bosnias: ante frases como "pošalji mejl Amini", el modelo extrae destinatario y cuerpo y emite la llamada a `posalji_email`, que el backend traduce en una petición SMTP o de API.
- Integración en asistentes de escritorio o móviles para apertura de aplicaciones y lectura de ficheros locales: la ventana de 1024 tokens es suficiente para comandos cortos, y el formato de salida fijo simplifica el parseo en el cliente.
- Preprocesado de comandos en sistemas de atención al cliente con volumen alto: al ser un modelo de 375M, el coste por inferencia es bajo y permite clasificar y enrutar miles de peticiones por hora en una sola GPU consumer.
- Componente de traducción asistida por comando: la herramienta `prevedi_tekst` permite construir un flujo donde el modelo detecta la petición de traducción y delega en un motor especializado, separando la comprensión de la intención de la ejecución.
- Base para investigación en tool calling de bajos recursos: sirve como punto de partida para fine-tuning con nuevas herramientas o para estudiar el comportamiento de modelos pequeños en formatos estructurados, dado que el autor publica la familia completa base y SFT.
- Prototipado rápido de agentes en entornos con recursos limitados: con 1,5 GB de pesos y contexto corto, se puede desplegar en CPU o en GPU de gama baja para validar pipelines antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| BosnianBench 2.0 (77 ítems, 6 herramientas vistas) | name_acc | 77,9 % |
| BosnianBench 2.0 (77 ítems, 6 herramientas vistas) | exact match | 31,2 % |
| BosnianBench 2.0 completo (24 herramientas) | name_acc | 23 % |
| BosnianBench 2.0 completo (24 herramientas) | exact match | 8 % |
| Tareas generales (clasificación, comprensión lectora, tema) | accuracy | 0 % |

La caída de 77,9 % a 23 % en precisión de nombre al pasar de 6 a 24 herramientas refleja que el modelo no generaliza a funciones no vistas: ante una herramienta desconocida devuelve la más cercana de las seis que aprendió. El exact match bajo (31,2 % incluso en el conjunto visto) indica que la generación de argumentos es el punto débil, coherente con la advertencia del autor sobre invención de argumentos ausentes en la petición. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para los pesos, más overhead de activaciones y KV cache; en fp16 se reduce a unos 0,75 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para despliegue en servidor, una T4 o L4 cubre el caso con holgura.
- Cabe en GPU consumer y también en CPU: con 375M de parámetros, la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el repo incluye el tag), llama.cpp u Ollama previa conversión a GGUF, y vLLM para servir con throughput alto.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera latencia de decenas de milisegundos por petición en GPU y throughput de cientos a miles de peticiones por segundo en hardware de servidor, aunque estas cifras no están verificadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tool calling | Licencia |
|---|---|---|---|---|---|
| bs-llm-375m-4b-sft-llama | 375M | 1024 | bs, en | Especializado en 6 herramientas | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 494M | 32 768 | multilingüe (incluye bs de forma limitada) | General, no especializado | Apache 2.0 |
| SmolLM2-360M-Instruct | 360M | 8192 | principalmente en | General, no especializado | Apache 2.0 |
| Llama-3.2-1B-Instruct | 1,2B | 131 072 | multilingüe | General | Llama 3.2 Community |

Frente a los modelos pequeños generalistas, este modelo ofrece una ventaja clara en enrutamiento de herramientas en bosnio dentro de su conjunto de seis funciones, a cambio de una ventana de contexto mucho menor y de una competencia nula fuera de ese dominio. Los modelos generalistas multilingües cubren más idiomas y tareas, pero su rendimiento en bosnio para formatos estructurados no está documentado con la misma granularidad. No se dispone de comparaciones directas publicadas entre estos modelos en BosnianBench 2.0.

## Limitaciones y advertencias

- No es apto para conversación general, clasificación, comprensión lectora ni detección de tema: el SFT se compuso al 100 % de tool calling y estas tareas puntúan 0 % en el benchmark del autor.
- No generaliza a herramientas no vistas: con 24 herramientas en el test, el acierto de nombre cae al 23 % porque devuelve la función conocida más próxima.
- Tiende a inventar argumentos que no aparecen en la petición (por ejemplo, fechas), por lo que no debe ejecutar acciones sin validación posterior de los parámetros.
- Puede continuar generando texto después de la llamada a la herramienta; es imprescindible usar la stop sequence de cierre de la etiqueta `tool_call` para truncar la salida.
- La ventana de contexto es de solo 1024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- El tokenizer fue incorrecto hasta el 5 de diciembre de 2026; cualquier descarga anterior a esa fecha produce salidas incoherentes y debe repetirse. Las copias espejo en GitCode, CSDN y sitios similares no se actualizan y pueden contener la versión defectuosa.
- El soporte de inglés está declarado, pero el entrenamiento y la evaluación se centran en bosnio; no hay métricas publicadas para inglés.
- La licencia Apache 2.0 permite uso comercial, pero la fiabilidad del modelo en producción exige capas de validación de esquema y de argumentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-llm-375m-4b-sft-llama
- Modelo base de la familia: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Modelo con formato nativo: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b
- Repositorio del tokenizer corregido: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
