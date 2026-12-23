# FoxVuk/FoxVukLLM-Alpha-1.0

## Resumen

FoxVukLLM Alpha 1.0 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por FoxVuk, publicado en Hugging Face como un paquete autocontenido que incluye los pesos (`model.pt`), el codigo de inferencia y scripts de arranque para Windows y Linux/macOS. El modelo cuenta con 100,7 millones de parametros totales y 22,1 millones activos por token, con 8 capas, dimension de modelo d=512, 12 expertos con enrutado top-2 y una ventana de contexto de 512 tokens.

Su relevancia practica es limitada: se trata de un modelo muy pequeno entrenado sobre un corpus sintetico de 4.472 dialogos (6.257 replicas, 772k tokens), orientado a conversacion corta en ruso e ingles, explicaciones basicas y ejemplos sencillos de codigo. No es un modelo de proposito general ni compite con modelos de frontera; su interes es mas bien educativo o de demostracion de una arquitectura MoE compacta con un flujo de chat integrado.

La ficha se elabora a partir de la informacion disponible en la model card y en los metadatos de Hugging Face; cualquier dato no documentado se indica explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT con capas FFN sustituidas por Mixture of Experts (MoE) |
| Parametros totales | 100,7M |
| Parametros activos | 22,1M por token |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso e ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) |

Datos adicionales de arquitectura: 8 capas, d=512, 12 expertos con enrutado top-2, vocabulario de 2.048 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo estilo GPT en el que unicamente las capas de feed-forward (FFN) se sustituyen por un bloque Mixture of Experts con 12 expertos y enrutado top-2. Segun la propia model card, "se almacenan 100M y se computan como 22M", es decir, la diferencia entre parametros totales y activos proviene de los expertos no seleccionados en cada token. La dimension de modelo es d=512, con 8 capas y un vocabulario reducido de 2.048 tokens, lo que explica el tamano compacto del repositorio (0,5 GB).

El entrenamiento se realizo sobre un corpus sintetico de 4.472 dialogos y 6.257 replicas, con un total de 772k tokens. La model card reporta una perdida de validacion de 0,0123 sobre su propio split del corpus. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se detalla la composicion del dataset mas alla de su caracter sintetico y conversacional. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en dialogos cortos en ruso e ingles, con un contexto maximo de 512 tokens.
- Respuestas a preguntas generales dentro de los temas aprendidos, con comportamiento explicito de "no lo se" ante preguntas sobre clima, cotizaciones, noticias, futuro o contrasenas ajenas.
- Generacion de ejemplos pequenos de codigo en Python, JavaScript y C++.
- Explicaciones conceptuales basicas, incluida la explicacion de que es un MoE.
- Control de acceso basado en contrasena mediante comandos de chat (`/unlock`, `/key`, `/creator`, `/reset`), con un "modo creador" para temas personales del autor.
- Comandos de utilidad integrados: `/lang ru|en` para cambiar de idioma, `/stats` para informar del tamano del modelo, `/help` y `/exit`.
- Rechazo de peticiones daninas, segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Demostracion educativa de una arquitectura MoE compacta: el paquete incluye codigo de modelo y chat, por lo que sirve para ilustrar como se implementa un transformer GPT con FFN sustituidas por 12 expertos top-2 y comparar parametros totales frente a activos.
- Chatbot de proposito muy acotado en local: puede gestionar conversaciones cortas en ruso o ingles sobre temas predefinidos, con la ventaja de ejecutarse en CPU o en GPU de gama baja gracias a sus 22,1M parametros activos.
- Asistente de ejemplos de codigo para principiantes: genera fragmentos pequenos en Python, JavaScript y C++, adecuado para entornos de aprendizaje donde no se requiere correccion ni ejecucion de codigo.
- Prototipado de flujos de autenticacion conversacional: los comandos `/unlock`, `/key` y `/creator` permiten experimentar con un "cerrojo conductual" basado en contrasena dentro de una interfaz de chat, aunque no ofrece garantias criptograficas.
- Pruebas de robustez y evaluacion de alucinacion en modelos pequenos: su tendencia documentada a admitir desconocimiento y su corpus sintetico lo convierten en un caso de estudio para medir comportamiento fuera de dominio.
- Entorno de aprendizaje de despliegue con PyTorch: el arranque mediante `python -m foxvukllm` con solo `pip install torch` sirve para practicar la puesta en marcha de un modelo propio sin infraestructura adicional.
- Evaluacion de tecnicas de enrutado MoE en modelos de menos de 100M de parametros, comparando el coste computacional de 22,1M activos frente a un modelo denso equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es una perdida de validacion de 0,0123 sobre su propio split del corpus sintetico, que no es comparable con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 100,7M de parametros en `model.pt` y un repositorio de 0,5 GB, la huella en memoria es del orden de cientos de megabytes en precision completa y menor si se cuantiza, aunque no se documentan formatos de cuantizacion.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en cualquier GPU consumer moderna e incluso en CPU, pero el autor no especifica hardware objetivo.
- Cabe en GPU consumer: si, por el reducido numero de parametros totales y activos; no se indican modelos concretos.
- Opciones de despliegue: el paquete incluye scripts `start.bat` (Windows) y `start.sh` (Linux/macOS) y se ejecuta con `python -m foxvukllm` tras instalar PyTorch (`pip install torch`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificables de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, se puede senalar que FoxVukLLM Alpha 1.0 se situa en la categoria de modelos MoE de menos de 100M de parametros con contexto de 512 tokens y vocabulario de 2.048 tokens, una configuracion muy por debajo de los modelos open source habituales de chat, pero no se aportan cifras de terceros para contrastar.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxVukLLM Alpha 1.0 | 100,7M | 22,1M | 512 | no disponible | Hugging Face (repo de 0,5 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeno (100,7M totales, 22,1M activos) entrenado sobre un corpus sintetico de 772k tokens: fuera de los temas aprendidos puede equivocarse con facilidad.
- No conoce hechos recientes ni tiene acceso a internet; la model card indica que responde "no lo se" ante clima, cotizaciones, noticias, futuro o contrasenas ajenas.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Vocabulario de 2.048 tokens, lo que limita la cobertura linguistica y la eficiencia de codificacion.
- Idiomas soportados limitados a ruso e ingles; no se documenta soporte de castellano.
- El mecanismo de contrasena es un "cerrojo conductual", no una proteccion criptografica, segun el propio autor.
- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificacion o redistribucion.
- No se documentan tecnicas de alineacion (RLHF, DPO) ni evaluaciones independientes de sesgo o seguridad.
- El pipeline de Hugging Face no esta definido y no se ofrecen formatos estandar como GGUF o safetensors, lo que complica la integracion con herramientas habituales de inferencia.
- Riesgo de alucinacion relevante en un modelo de este tamano, especialmente al salir del dominio conversacional sintetico de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/FoxVuk/FoxVukLLM-Alpha-1.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
