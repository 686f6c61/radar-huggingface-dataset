# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-C-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-C-3ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B, desarrollado por el usuario jungwook2358 bajo el marco de trabajo "HexaShell" orientado a robótica. El modelo se especializa en una subtarea muy concreta dentro de un pipeline de control robótico: leer una plantilla Python enmascarada junto con el prefijo de código ya generado y predecir un valor escalar espacial seguido del terminador `<NUM>`. No es un modelo conversacional generalista, sino un componente especializado ("rol Point C") que debe utilizarse junto con el modelo complementario Code 3ep.

El ajuste se realizó sobre 1.717 pares de tarea y semilla exitosos extraídos del corpus original LIBERO, con 11.268 ejemplos por época y 1.059 actualizaciones de optimizador a lo largo de tres épocas, partiendo de Qwen3.5-4B con el codificador visual y el merger congelados. El resultado se distribuye en BF16 con su processor asociado y licencia Apache 2.0.

Su relevancia radica en mostrar un caso real de especialización extrema de un VLM de 4B parámetros para una tarea de robótica de muy bajo nivel (predicción de parámetros espaciales dentro de llamadas a herramientas Python), lo que permite evaluar cómo se comportan los modelos multimodales actuales cuando se adaptan a dominios de control físico con datos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) basada en Qwen3.5-4B, con codificador visual y merger congelados durante el ajuste |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha del modelo; los pesos se distribuyen en BF16 y pueden cuantizarse externamente a GGUF o AWQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB, incluye processor) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un transformer de ~4.500 millones de parámetros con un codificador visual acoplado mediante un módulo merger que proyecta las características de imagen al espacio de tokens del LLM. Durante el ajuste supervisado se congelaron tanto el codificador visual como el merger, de modo que el entrenamiento solo actualizó los pesos del lenguaje para aprender la tarea específica de predicción de un escalar espacial seguido del terminador `<NUM>`.

El corpus de entrenamiento procede de 1.717 pares de tarea y semilla exitosos del conjunto LIBERO original, lo que generó 11.268 ejemplos por época durante tres épocas, con 1.059 actualizaciones de optimizador, batch global de 32 (con último batch parcial). El corpus incluye 66 episodios con índices de estado inicial 25 o 26, un detalle relevante para interpretar comparativas. No se documentan fases de RLHF o DPO, ni innovaciones de decodificación específicas; el protocolo de generación debe respetarse tal cual (instrucción de rol + plantilla enmascarada + prefijo Python + terminador `<NUM>`).

## Capacidades

- Predicción de parámetros espaciales numéricos (escalares) a partir de una plantilla Python enmascarada y un prefijo de código, cerrando la generación con el terminador `<NUM>`.
- Comprensión de entradas multimodales imagen-texto heredada de Qwen3.5-4B, explotada aquí para interpretar el estado visual del entorno robótico.
- Generación de texto estructurado compatible con llamadas a herramientas Python (tool calling) en el formato específico definido por HexaShell.
- Razonamiento multi-paso dentro de un pipeline mayor: este modelo actúa como "rol Point C", uno de varios componentes coordinados con Code 3ep.
- Capacidades multilingües: no disponibles (el autor no las documenta y el ajuste es sobre una tarea técnica en inglés).
- Capacidad especial: protocolo de rol con instrucción literal *"Use the complete masked Python tool call and supplied Python prefix to predict the next spatial number followed by `<NUM>`."*

## Casos de uso

- Control robótico en simulación LIBERO: el modelo completa los parámetros espaciales (por ejemplo, coordenadas de destino o puntos de agarre) de una llamada a herramienta Python generada por el modelo Code 3ep, permitiendo ejecutar la acción en el simulador.
- Generación de trayectorias de agarre en manipulación de objetos: a partir de la imagen del entorno y el prefijo de código, predice el escalar espacial que define la posición objetivo del efector final.
- Automatización de tareas de pick-and-place: integrado en un bucle de planificación donde el VLM observa el estado visual y completa los argumentos numéricos de cada primitiva antes de pasar el script al simulador.
- Evaluación de modelos multimodales para robótica: sirve como referencia para medir la capacidad de un VLM de 4B ajustado con datos limitados (1.717 pares) en tareas de predicción numérica condicionada por imagen.
- Investigación en flujos de tool calling multimodal: permite estudiar cómo se comporta un fine-tune con codificador visual congelado frente a la versión base en tareas estructuradas con terminadores explícitos.
- Prototipado de pipelines HexaShell: el modelo está pensado para combinarse con el modelo complementario Code 3ep y su protocolo exacto de instrucciones, útil para reproducir experimentos o construir nuevas variantes del pipeline.
- Validación previa en simulación antes de transferir a hardware: el autor advierte explícitamente de validar el código Python completo en simulador antes de cualquier uso real, lo que encaja con flujos de verificación en bucle cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: en BF16 (formato de distribución) el modelo de 4,54B parámetros ronda los 9-10 GB; en cuantización de 8 bits, ~4,8 GB; en 4 bits, ~2,5-3 GB.
- GPU recomendadas para BF16: A100 40 GB, H100 80 GB, L40S 48 GB, o RTX 4090/5090 (24-32 GB) si se deja headroom suficiente para el codificador visual y el contexto.
- En GPU de consumo: sí cabe en cuanto se cuantiza (por ejemplo, RTX 4090, RTX 3090, RTX 4070 Ti o superiores con 8-16 GB en 4 bits). La cuantizacion no viene preempaquetada, hay que generarla con herramientas estándar.
- Opciones de despliegue: transformers (librería de referencia indicada por el autor, con el processor del mismo repo), vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF. El repo no publica variantes GGUF.
- Latencia y throughput: no disponibles. A título orientativo, un modelo de 4,5B en BF16 sobre una A100 corre en régimen de decenas de tokens por segundo, pero el autor no publica mediciones para esta tarea concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-C-3ep | 4,54 B | no disponible | SFT multimodal para robótica (rol Point C) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-4B (base) | ~4 B | no disponible | VLM generalista | Apache 2.0 (heredada) | Hugging Face |
| HexaShell Code 3ep (complementario) | no disponible | no disponible | SFT multimodal para robótica (rol Code) | no disponible | no disponible |
| Otros VLM robóticos (por ejemplo, variantes de OpenVLA / Pi0) | varía (2-7 B) | varía | VLA para control robótico | varía (MIT, Apache) | Hugging Face / GitHub |

No hay datos publicados de rendimiento que permitan comparar cuantitativamente; la comparativa debe leerse como diferencias de enfoque y licencia, no de calidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo es útil dentro del protocolo HexaShell y junto con Code 3ep. Fuera de ese contexto su comportamiento no está documentado.
- No debe emplearse directamente en hardware: el autor exige validar todo el código Python generado en simulador antes de ejecutarlo en robots reales.
- Sesgos: los datos proceden de 1.717 pares LIBERO originales, incluidos 66 episodios con índices de estado 25 o 26; cualquier conclusión debe contextualizarse en esas tareas y entornos concretos, con riesgo de sobreajuste a esa distribución.
- Riesgo de alucinación numérica: la tarea es predecir escalares; sin validación, el modelo puede generar valores plausibles pero incorrectos.
- Idiomas y contexto: no disponibles en la información; no se garantiza soporte multilingüe ni una ventana de contexto concreta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios términos que conviene revisar.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de calidad fuera de lo declarado en la model card.
- El modelo no se publica en cuantizaciones (GGUF, AWQ, GPTQ); todas las variantes de despliegue ligeras han de generarse por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-C-3ep
- Modelo base Qwen3.5-4B (revisión referenciada en la model card): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- LIBERO (benchmark de robótica citado como origen del corpus): no se incluye enlace directo en la información disponible, buscar en Hugging Face/GitHub como "LIBERO"
