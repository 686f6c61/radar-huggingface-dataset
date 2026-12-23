# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 dentro del proyecto HexaShell, orientado a robótica y manipulacion. El modelo no es un asistente conversacional general: es un componente especializado que, dado un template semantico enmascarado, una llamada a herramienta parcialmente oculta y un prefijo de codigo Python, predice el siguiente valor numerico espacial (un escalar seguido del token `<NUM>`) que completa el slot correspondiente.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo consume imagenes de escena junto con texto. El entrenamiento parte de Qwen3.5-4B con el codificador de vision y el merger congelados, y se realizo sobre 1.717 pares tarea-semilla de la coleccion LIBERO, con 11.268 ejemplos por epoca y 353 actualizaciones de optimizador en 1 epoca (batch global de 32). El resultado es un modelo BF16 de 4.539.265.536 parametros (aproximadamente 4,54 mil millones) con licencia Apache 2.0.

Su relevancia es acotada pero concreta: demuestra un patron de descomposicion de tareas roboticas en roles especializados (en este caso, el rol "Point D", emparejado con el modelo Code-D-1ep del mismo autor) donde cada modelo resuelve una parte del protocolo de generacion de acciones, en lugar de intentar cubrir todo el flujo con un unico modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, con codificador de vision y merger congelados durante el ajuste) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un transformer de lenguaje acoplado a un codificador de vision con un modulo merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. Durante el ajuste fino supervisado, tanto el codificador de vision como el merger permanecieron congelados, de modo que el entrenamiento solo actualizo los parametros del componente de lenguaje. No se documentan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o mecanismos hibridos.

El corpus de entrenamiento proviene de 1.717 pares de tarea y semilla exitosos de la coleccion LIBERO, con 11.268 ejemplos por epoca y 353 actualizaciones de optimizador en 1 epoca con batch global de 32 (incluyendo un ultimo batch parcial). El protocolo de entrenamiento es de tipo SFT puro: no se menciona RLHF, DPO ni otra fase de alineacion. El autor advierte que el corpus incluye 66 episodios con indices de estado inicial 25 o 26, lo que debe tenerse en cuenta al interpretar comparaciones en tareas y entornos concretos. El rol entrenado ("Point D") predice un escalar seguido de `<NUM>` para cada slot en orden, a partir de un template semantico completo con etiquetas `<SEM>kind|intent|target|relation</SEM>` y un prefijo Python forzado que contiene los valores ya generados pero sin etiquetas semanticas.

## Capacidades

- Prediccion de valores numericos espaciales: dado un template semantico enmascarado, una llamada a herramienta parcialmente oculta y un prefijo de Python, genera el siguiente escalar seguido de `<NUM>`.
- Resolucion de slots con etiquetas semanticas `<SEM>kind|intent|target|relation</SEM>`, donde un signo de interrogacion indica valor no especificado.
- Consumo de imagenes de escena junto con texto (pipeline `image-text-to-text`), aprovechando el codificador de vision congelado de Qwen3.5-4B.
- Uso de historial y escena para resolver valores ambiguos, segun la instruccion de rol del autor.
- Generacion restringida al formato de salida esperado (solo el numero y `<NUM>`), lo que facilita el parseo determinista en pipelines.
- No se documentan capacidades de tool calling general, razonamiento multi-paso autonomo, agentes ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Planificacion de acciones roboticas en simulacion: el modelo completa los slots numericos de una llamada a herramienta ya estructurada, usando la imagen de escena y el historial; su salida se sustituye en el codigo Python y se valida en el simulador antes de ejecutar. Es adecuado porque el formato de salida es estricto (escalar + `<NUM>`) y el parseo es trivial.
- Emparejamiento con el modelo Code-D-1ep: el flujo de dos roles (Code-D para la estructura de codigo, Point-D para los valores numericos) permite generar acciones completas sin que un unico modelo tenga que cubrir ambos formatos; util en pipelines donde se quiere separar responsabilidades.
- Evaluacion de generalizacion en LIBERO: el modelo sirve como punto de comparacion para estudiar el efecto de los indices de estado inicial 25 y 26 (66 episodios del corpus) en el rendimiento por tarea y entorno.
- Prototipado de interfaces lenguaje-robot: permite convertir descripciones semanticas de tareas en parametros numericos concretos (posiciones, orientaciones, distancias) que alimentan un controlador de bajo nivel.
- Investigacion en descomposicion de roles: util como caso de estudio de SFT especializado sobre un modelo base multimodal, con vision congelada, para medir cuanto puede aportar el ajuste solo del componente de lenguaje.
- Validacion previa a hardware: al generar solo valores numericos insertables en Python, el modelo encaja en flujos donde toda accion debe pasar por simulacion antes de tocar un robot real, tal como recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo de pesos (4,54 B parametros x 2 bytes), mas overhead de activaciones y del codificador de vision; en la practica se recomienda al menos 16-24 GB para trabajar con comodidad.
- Cuantizacion: no se documentan versiones cuantizadas en el repositorio; en BF16 cabe en GPUs consumer de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB) y en GPUs profesionales (A100 40/80 GB, H100).
- En GPUs consumer de 16 GB (por ejemplo RTX 4080) el modelo en BF16 queda muy justo; no hay pesos GGUF publicados para reducir huella.
- Opciones de despliegue: al ser un modelo de `transformers` con safetensors, es compatible con vLLM y TGI; llama.cpp u Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep | 4,54 B | no disponible | Prediccion de slots numericos en robótica (rol Point D) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| HexaShell-Qwen3.5-4B-Opus1717-Code-D-1ep | no disponible (mismo base Qwen3.5-4B) | no disponible | Rol complementario de generacion de codigo | Apache 2.0 (segun el mismo proyecto) | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4,54 B (aproximado, mismo base) | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Modelos generalistas de 4 B (por ejemplo familia Qwen3.5) | aproximadamente 4 B | no disponible | Conversacion, codigo, vision general | Apache 2.0 | Hugging Face |

La comparativa relevante es frente al modelo base Qwen3.5-4B: este ajuste sacrifica capacidades generales para especializarse en un formato de salida muy concreto (escalar + `<NUM>`) dentro de un protocolo de dos roles. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo produce el formato escalar + `<NUM>` segun la instruccion de rol; no debe usarse como asistente general ni como generador de codigo completo.
- Depende de un protocolo estricto: requiere el template semantico enmascarado, el prefijo Python y la instruccion de rol exacta; fuera de ese contexto el comportamiento no esta documentado.
- Riesgo de alucinacion en valores numericos: al predecir escalares para slots, puede generar valores plausibles pero incorrectos; el autor exige validar en simulacion antes de cualquier uso en hardware.
- Sesgo del corpus: entrenado solo con 1.717 pares de LIBERO, con 66 episodios de indices de estado inicial 25 o 26; el rendimiento puede degradarse fuera de esas tareas y entornos.
- Idiomas no documentados; la instruccion de rol esta en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de robustez en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de mantenimiento posterior.
- No se publican benchmarks, contexto maximo ni cuantizaciones, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep
- Modelo complementario (rol Code D): https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-D-1ep
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
