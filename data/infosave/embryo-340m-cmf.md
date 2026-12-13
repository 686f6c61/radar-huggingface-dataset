# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M-cmf es un modelo de lenguaje de 340 millones de parámetros (170 millones activos por token) desarrollado por infosave bajo una arquitectura y un formato de fichero propios, denominados respectivamente CMF y cortiq. Se entrenó desde cero sobre 38.000 millones de tokens, sin pesos heredados de otros modelos, y está diseñado específicamente como núcleo de comandos de un agente: llama a herramientas en formato OpenAI, recupera tarjetas de referencia y delega la aritmética exacta en el motor de ejecución.

Su rasgo diferencial es el consumo de memoria constante: 20,1 MB de estado por secuencia con independencia de la longitud del contexto, de modo que el proceso completo crece solo 6 MB al pasar de 512 a 131.072 tokens. Esto permite decodificación sostenida de 195–227 tok/s en un MacBook Air M4 sin ventilador, un escenario en el que modelos transformer convencionales de tamaño similar degradan su rendimiento al crecer la ventana.

La versión publicada es un test alpha: destaca en formato, llamadas a herramientas y seguimiento de instrucciones estructuradas, pero es débil en conocimiento factual y razonamiento largo. Se distribuye con licencia Apache 2.0 en cuatro variantes de cuantización propietaria (q8_2f y f16, con y sin la tarea de herramientas), y requiere el runtime cortiq para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propietaria CMF (cortiq), con attention tipo o1-attention, resonance-routing y task-router; detalles internos no disponibles |
| Parametros totales | 340 millones |
| Parametros activos | 170 millones por token |
| Longitud de contexto | Hasta 131.072 tokens (memoria de estado constante de 20,1 MB por secuencia) |
| Tipos de cuantizacion | q8_2f (cuantización propietaria de 8 bits con formato de 2 ficheros) y f16 |
| Idiomas soportados | Inglés y ruso (el ruso con respuestas más cortas y menos fiables) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propietario de cortiq); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura propia definida por Oleg Kirichenko, ejecutada sobre el runtime cortiq y almacenada en el formato de fichero CMF. La model card menciona componentes como o1-attention, resonance-routing y un task-router que lee el turno de sistema y la petición para derivar las solicitudes con herramientas a una tarea especializada entrenada sobre el núcleo congelado. El resultado es que las instrucciones, las tareas de agente y la perplejidad del núcleo se mantienen idénticas a las del modelo base cuando no hay herramientas implicadas, y en CPU la latencia del primer token no se ve penalizada por el router.

El entrenamiento partió de cero sobre 38.000 millones de tokens, sin inicialización a partir de pesos de terceros. La model card no detalla la composición del dataset ni si hubo fases de RLHF o DPO; sí indica que las capacidades de function calling se adquirieron mediante un entrenamiento específico de herramientas (BFCL v4 pasó del 25,7 % al 37,8 % tras esa fase). El modelo incorpora un bloque de razonamiento previo a la respuesta, con etiquetas think, que el servidor devuelve por separado en el campo `reasoning_content`.

## Capacidades

- Generación de texto en inglés y ruso, con calidad notablemente superior en inglés.
- Function calling en formato OpenAI: emite llamadas dentro de etiquetas `<tool_call>` con nombre y argumentos en JSON.
- Decisión de no llamar a herramienta: responde en texto plano cuando ninguna herramienta encaja, con una tasa del 73,8 % de acierto en esas peticiones (2,1 % antes del entrenamiento de herramientas).
- Uso de tarjetas de referencia mediante `lookup`: recupera una tarjeta, rellena su plantilla y ejecuta el comando con `terminal`; devuelve `NONE` cuando ninguna tarjeta es aplicable.
- Delegación de cálculo exacto: las operaciones `calc` y `table` se ejecutan en el motor cortiq y el modelo solo especifica qué computar.
- Razonamiento breve en un bloque think en el idioma de la pregunta; en ruso razona en ruso en las 250 preguntas de MGSM evaluadas.
- Seguimiento de instrucciones estructuradas (IFEval prompt-level strict: 24,8 % en inglés, 23,8 % en ruso).
- Capacidad de agente multi-paso limitada: fuerte en formatos y encadenamiento de comandos, débil en razonamiento largo.

## Casos de uso

- Automatización de agentes de escritorio: el modelo actúa como núcleo de comandos que traduce peticiones en lenguaje natural a llamadas de herramientas del sistema (volumen, ficheros, terminal) con formato JSON validable, lo que simplifica el parseo en el orquestador.
- Ejecución de operaciones aritméticas en asistentes financieros o de inventario: al delegar `calc` y `table` en el motor cortiq, los resultados son exactos y no dependen de la precisión numérica del modelo, lo que evita errores de redondeo en producción.
- Enrutamiento de peticiones en pipelines de agentes: el task-router integrado permite separar solicitudes con herramientas de conversación general sin coste adicional de latencia en CPU, útil en pasarelas que deben decidir si invocar un plugin.
- Despliegue en dispositivos de borde y portátiles sin GPU: con 20,1 MB de estado por secuencia y 195–227 tok/s en un M4 sin ventilador, encaja en asistentes locales que deben mantener conversaciones largas sin crecimiento de memoria.
- Servicio de chat compatible con OpenAI: el servidor de cortiq expone `/v1/chat/completions` con soporte de `tool_calls`, lo que permite sustituir el backend en aplicaciones existentes sin cambiar el cliente.
- Generación de comandos de terminal a partir de tarjetas de referencia: en herramientas de administración de sistemas, el modelo recupera la tarjeta adecuada, rellena los parámetros y ejecuta el comando, con rechazo explícito cuando no hay tarjeta válida.
- Prototipado de investigación en arquitecturas con memoria constante: sirve como banco de pruebas para estudiar attention lineal y enrutamiento de tareas en modelos pequeños con contexto largo.

## Benchmarks y rendimiento

| Metrica | embryo-340m-alpha-tools-q8_2f | embryo-340m-alpha-tools-f16 | embryo-340m-alpha-q8_2f | embryo-340m-alpha-f16 |
|---|---|---|---|---|
| BFCL v4 | 37,7 | 37,8 | 33,1 | 34,4 |
| Decodificación en GPU M4 (tok/s) | 323 | 245 | 324 | 234 |
| Decodificación en CPU M4 (tok/s) | 225 | 174 | 192 | 137 |
| Perplejidad (4.096 tokens de texto técnico en inglés) | 22,95 | 22,89 | 22,95 | 22,89 |
| Tamano del fichero | 672 MB | 1.322 MB | 348 MB | 685 MB |

Otras métricas reportadas en la model card: IFEval prompt-level strict del 24,8 % en inglés (8,0 % antes del entrenamiento) y 23,8 % en ruso sobre los mismos 541 prompts; BFCL v4 sobre 1.298 llamadas; 39 de 40 preguntas sobre salida de comandos respondidas de forma exacta; 250 de 250 preguntas de MGSM en ruso razonadas en ruso.

## Requisitos de hardware

- VRAM estimada: el fichero q8_2f con herramientas ocupa 672 MB y el f16 con herramientas 1.322 MB; la variante alpha q8_2f baja a 348 MB. El estado por secuencia es de 20,1 MB con independencia del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre para la variante f16 con herramientas; el autor reporta 245–324 tok/s en una GPU Apple M4 integrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU Apple M4 con 24 GB de memoria unificada.
- Opciones de despliegue: exclusivamente el runtime cortiq (CLI `cortiq run` y servidor `cortiq serve` con API compatible con OpenAI); no hay soporte de vLLM, llama.cpp, Ollama ni TGI al no publicarse pesos en safetensors ni GGUF.
- Latencia y throughput: 195–227 tok/s en decodificación sobre MacBook Air M4 sin ventilador con contexto de 512 a 131.072 tokens; el proceso completo crece solo 6 MB en ese rango. La variable `CMF_EMBRYO_RESIDENT=1` activa el modo residente en GPU y `CMF_GPU=0` fuerza CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Function calling | Licencia | Formato |
|---|---|---|---|---|---|
| Embryo-340M-cmf | 340 M (170 M activos) | 131.072 | BFCL v4 37,8 % | Apache 2.0 | CMF (cortiq) |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 | Soporte nativo | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Limitado | Apache 2.0 | safetensors, GGUF |
| Functionary-small | 7 B | 8.192 | Especializado | MIT | safetensors, GGUF |

La comparación con modelos de la misma categoría es aproximada: no se han publicado resultados de BFCL v4 para Qwen2.5-0.5B-Instruct ni SmolLM2-360M-Instruct en la información disponible, por lo que no es posible establecer una comparación numérica directa. La ventaja principal de Embryo-340M es su contexto de 131.072 tokens con memoria constante y su formato de despliegue ligero; su desventaja es la dependencia exclusiva del runtime cortiq y la ausencia de ecosistema de herramientas estándar.

## Limitaciones y advertencias

- Test alpha: el propio autor lo describe como una versión temprana; es fuerte en formatos y llamadas a herramientas, pero débil en conocimiento factual y razonamiento largo.
- Riesgo de alucinación en conocimiento factual: el modelo se entrenó para responder `NONE` cuando no tiene una tarjeta adecuada, pero fuera de ese flujo puede inventar contenido.
- Calidad en ruso inferior al inglés: las respuestas en ruso son más cortas y menos fiables, aunque el razonamiento interno se produzca en ruso.
- Dependencia total del runtime cortiq: no se distribuyen pesos en formatos estándar (safetensors, GGUF), lo que impide usar vLLM, llama.cpp, Ollama o TGI y limita la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el formato CMF y el runtime cortiq son tecnologías propietarias de Oleg Kirichenko; conviene revisar los términos del runtime antes de un despliegue en producción.
- Contexto largo soportado por la arquitectura, pero la calidad de recuperación en ventanas muy extensas no se ha evaluado en la información disponible.
- Sin datos publicados sobre sesgos demográficos, toxicidad o robustez frente a prompt injection.
- El chat libre es el punto más débil del modelo; no está pensado como asistente conversacional general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Demo en Spaces: https://huggingface.co/spaces/infosave/embryo-340m
- Fichero q8_2f con herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-tools-q8_2f.cmf
- Fichero f16 con herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-tools-f16.cmf
- Fichero q8_2f sin herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-q8_2f.cmf
- Fichero f16 sin herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-f16.cmf
