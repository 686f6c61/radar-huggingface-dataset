# MEN22/haredi-gemma4-e2b-gguf

## Resumen

haredi-gemma4-e2b-gguf es un ajuste fino (LoRA + DPO) del modelo google/gemma-4-E2B-it, publicado por el usuario MEN22 en formato GGUF cuantizado en Q4_K_M. Su objetivo es ofrecer un modelo de lenguaje en hebreo que responda en hebreo estándar con un estilo adecuado al público jaredí (ultraortodoxo), filtre contenidos considerados prohibidos y funcione como agente de código mediante tool calling en el formato de Gemma 4.

El modelo está pensado para ejecutarse en local con LM Studio o llama.cpp sobre un ordenador convencional con 16 GB de memoria y sin tarjeta gráfica. La versión publicada es la "rápida": ocupa 3,4 GB y es aproximadamente el doble de rápida que la variante de mayor calidad, a costa de una ligera pérdida de calidad.

Los metadatos del Hub indican 4.647.450.147 parámetros totales en los pesos y una licencia Gemma, lo que implica que hereda las condiciones de uso de la familia Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | he (hebreo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E2B-it y se ha ajustado mediante LoRA con rango 32 sobre datos en hebreo. Según la model card, el conjunto de entrenamiento incluye conocimiento procedente de la enciclopedia "HaMikhlol" (המכלול), junto con ejemplos de filtrado de contenidos y ejemplos de agente de código. Posteriormente se aplicó DPO (Direct Preference Optimization) sobre pares de preferencia recogidos a partir de errores del propio modelo.

El ajuste se orienta a tres comportamientos concretos: respuesta en hebreo estándar con registro adaptado al público jaredí, rechazo de temas prohibidos (con una frase fija de reproche ante intentos de jailbreak, aunque no siempre exacta) y uso de herramientas en el formato de Gemma 4, con una sola llamada a herramienta por mensaje. El agente se entrenó sobre el sistema KtavAgent. La model card indica explícitamente que la decodificación especulativa (MTP) no está soportada en este modelo.

## Capacidades

- Generación de texto en hebreo: conversación, explicaciones, redacción y resumen.
- Filtrado de contenidos: rechazo de temas considerados prohibidos, con sesgo deliberadamente conservador (prefiere un rechazo de más a una respuesta indebida).
- Respuesta ante jailbreak: intento de responder con una frase fija de reproche; en algunos casos se limita a un rechazo genérico.
- Agente de código: tool calling en formato Gemma 4, con una llamada a herramienta por mensaje.
- Integración con LM Studio y llama.cpp (endpoints compatibles según los tags del Hub).
- Capacidad conversacional (tag `conversational`).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso más allá del uso de herramientas.

## Casos de uso

- Asistente conversacional en hebreo para entornos jaredíes: el modelo responde en hebreo estándar con registro adaptado y aplica filtrado de contenidos, lo que permite desplegarlo como chat local en una institución o comunidad con requisitos estrictos de moderación.
- Agente de código local en Windows: junto con el instalador MEN22/ktavagent-windows, el modelo puede ejecutar llamadas a herramientas en formato Gemma 4 desde un equipo sin GPU, cubriendo tareas de asistencia a la programación en un entorno de escritorio.
- Despliegue en equipos sin tarjeta gráfica: al estar en GGUF Q4_K_M y ocupar 3,4 GB, funciona en un ordenador con 16 GB de RAM mediante LM Studio o llama.cpp, lo que facilita su uso en portátiles y estaciones de trabajo modestas.
- Filtrado de contenidos en pipelines propios: el ajuste DPO sobre ejemplos de bloqueo permite usarlo como capa de moderación en hebreo, rechazando solicitudes prohibidas antes de que lleguen a otro sistema.
- Resumen y redacción de textos en hebreo: la model card declara capacidades de escritura y resumen, útiles para tareas documentales internas en hebreo.
- Prototipado de agentes con tool calling: sirve como banco de pruebas para validar flujos de agente con una única llamada a herramienta por turno, con coste de cómputo bajo.
- Evaluación de ajustes DPO en idiomas de bajos recursos: el modelo y su receta (LoRA r=32 + DPO con pares generados por el propio modelo) son un caso reproducible para investigadores interesados en alineación en hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 3,4 GB; la model card indica que se ejecuta en un ordenador con 16 GB de memoria sin tarjeta gráfica.
- GPU recomendadas: no disponibles en la información proporcionada; el caso de uso declarado es CPU.
- Compatibilidad con GPU de consumo: no se especifica, pero el tamaño del archivo (3,4 GB) es compatible con GPUs de consumo con 8 GB o más de VRAM.
- Opciones de despliegue: LM Studio y llama.cpp (formatos y herramientas mencionados en la model card y en los tags); también compatible con endpoints según los tags del Hub.
- Latencia y throughput: no disponibles; la model card solo indica que esta versión es aproximadamente el doble de rápida que la variante de mayor calidad.
- Nota: la decodificación especulativa (MTP) no está soportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MEN22/haredi-gemma4-e2b-gguf | 4.647.450.147 | no disponible | he | gemma | GGUF (Q4_K_M) |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | gemma | no disponible |
| Alternativas en hebreo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada; la única referencia directa es el modelo base google/gemma-4-E2B-it, del que este ajuste hereda arquitectura y licencia.

## Limitaciones y advertencias

- Alucinación: la model card advierte de que el modelo puede inventar referencias bibliográficas, nombres y hechos religiosos; no debe usarse como fuente y requiere verificación contra el original.
- Filtrado excesivo: el bloqueo es deliberadamente conservador y puede rechazar solicitudes legítimas.
- Frase de reproche ante jailbreak: no siempre es exacta; en algunos casos el modelo solo emite un rechazo genérico.
- Ámbito lingüístico: el ajuste está orientado al hebreo; no se documenta rendimiento en otros idiomas.
- Tool calling limitado: una sola llamada a herramienta por mensaje, en el formato de Gemma 4.
- Sin decodificación especulativa (MTP).
- Licencia: el modelo deriva de Gemma y está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial de dicha licencia antes de desplegarlo en producción.
- Calidad: la versión publicada es la "rápida" (Q4_K_M), con calidad inferior a la variante de mayor tamaño del mismo autor.
- Datos de contexto y benchmarks no disponibles, lo que dificulta dimensionar su ventana efectiva y su rendimiento comparado.

## Enlaces

- Hugging Face: https://huggingface.co/MEN22/haredi-gemma4-e2b-gguf
- Modelo base: google/gemma-4-E2B-it (referenciado en los metadatos del Hub)
- Agente de código para Windows: https://huggingface.co/MEN22/ktavagent-windows
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
