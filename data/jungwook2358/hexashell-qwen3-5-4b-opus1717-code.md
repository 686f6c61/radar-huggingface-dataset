# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Code es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358. Su propósito declarado es la robótica: el modelo actúa como "modelo Code" dentro de un sistema denominado HexaShell, generando salidas con marcadores `<NUM>` que un modelo complementario ("Point") debe sustituir por valores escalares espaciales concretos antes de ejecutar acciones.

El entrenamiento parte de un corpus de 1.717 pares de tarea y semilla exitosos de la colección LIBERO, con 13.183 ejemplos procesados en 412 actualizaciones de optimizador (una época, batch global de 32). El encoder de visión y el merger permanecen congelados durante el ajuste. El repositorio contiene los pesos finales en BF16 y el procesador, con 4.539.265.536 parámetros totales y un tamaño de 9,1 GB.

Su relevancia es acotada: no es un modelo generalista, sino un componente especializado y experimental dentro de un pipeline robótico concreto. Las métricas de descargas y likes son cero y no hay datos publicados de benchmarks, por lo que debe tratarse como material de investigación reproducible más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; encoder de visión y merger congelados durante el SFT |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un backbone de lenguaje transformer con un encoder de visión y un módulo merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. Durante el ajuste fino supervisado, tanto el encoder de visión como el merger se mantuvieron congelados, de modo que el entrenamiento solo actualiza el resto de los parámetros.

El corpus de entrenamiento consta de 1.717 pares de tarea y semilla exitosos procedentes de la colección original LIBERO. Con esa base se construyeron 13.183 ejemplos, procesados en 412 actualizaciones de optimizador durante una época, con batch global de 32 y un último batch parcial. El corpus incluye 66 episodios con índices de estado inicial 25 o 26, un detalle que el autor advierte explícitamente al interpretar comparativas. No se mencionan fases de RLHF, DPO ni decodificación especulativa. La innovación principal no es arquitectónica sino de protocolo: el modelo emite un marcador `<NUM>` por cada escalar espacial seleccionado y requiere un modelo "Point" para la sustitución final de esos valores.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Generación de código orientado a robótica: produce secuencias de acciones o comandos con marcadores `<NUM>` para valores espaciales.
- Integración en un protocolo de dos roles: el modelo "Code" genera la estructura y el modelo "Point" completa los escalares.
- Ajuste supervisado sobre tareas robóticas de manipulación del benchmark LIBERO.
- Conversacional según los tags del repositorio, aunque no se detalla el formato de diálogo.
- Soporte de tool calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Planificación de acciones en simulación robótica: el modelo genera secuencias de comandos con marcadores `<NUM>` que un modelo Point completa con coordenadas escalares; encaja en entornos LIBERO donde las tareas de manipulación están parametrizadas espacialmente.
- Evaluación de políticas de manipulación en investigación: sirve como componente de generación de código de bajo nivel dentro de un pipeline de simulación, permitiendo comparar variantes de ajuste sobre el mismo corpus de 1.717 pares.
- Generación asistida de scripts de control para brazos manipuladores en simulación: el modelo traduce instrucciones en lenguaje natural e imágenes del entorno a comandos estructurados, siempre validados antes de su ejecución.
- Estudio de ajuste fino multimodal con encoder congelado: el repositorio documenta hiperparámetros (412 actualizaciones, batch 32, una época) que lo convierten en una referencia reproducible para experimentos de SFT sobre Qwen3.5-4B.
- Prototipado de sistemas de dos etapas con sustitución de parámetros: el esquema Code/Point es aplicable a otros dominios donde la salida deba separar estructura y valores numéricos.
- Docencia y reproducción de experimentos de robótica con LIBERO: al partir de un modelo base abierto con licencia Apache 2.0, permite reproducir el ajuste y analizar el efecto de los índices de estado inicial 25 y 26 incluidos en el corpus.
- No se recomienda su uso en atención al cliente, generación de código generalista ni producción sin validación en simulación, dado que el ajuste está orientado a un protocolo específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54 mil millones de parámetros a 2 bytes), más memoria para el encoder de visión, el procesador y las cachés de atención; en la práctica se recomienda al menos 12-16 GB.
- En cuantización de 8 bits: alrededor de 4,5-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en BF16 sin problemas; GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) pueden ser suficientes con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 y en GPUs de 12 GB o menos con cuantización, siempre que se disponga de una implementación compatible con Qwen3.5 multimodal.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Code | 4,54 mil millones | no disponible | SFT multimodal para robótica (LIBERO) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4 mil millones aprox. | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Otros ajustes LIBERO sobre modelos de 4B | no disponible | no disponible | Robótica simulada | variable | no disponible |

El único comparable directo identificable es el modelo base Qwen/Qwen3.5-4B, del que este repositorio es un ajuste fino. No se dispone de datos de rendimiento comparativo ni de otros ajustes equivalentes documentados en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un protocolo concreto (HexaShell Code/Point) y no funciona de forma autónoma: requiere el modelo Point y las instrucciones de rol y protocolo de generación correspondientes.
- El autor advierte explícitamente de que las acciones generadas deben validarse en simulación antes de cualquier uso en hardware real.
- El corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que puede sesgar comparativas si no se controla ese factor.
- No hay datos publicados de benchmarks, idiomas soportados, longitud de contexto ni evaluación de sesgos.
- Riesgo de alucinación en la generación de comandos y valores espaciales: los marcadores `<NUM>` deben sustituirse por valores verificados por el modelo Point.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base Qwen3.5-4B y las dependencias del pipeline deben cumplir sus propias condiciones.
- Repositorio con cero descargas y cero likes, creado y actualizado el mismo día (22 de diciembre de 2026): madurez y mantenimiento no verificables.
- No se documenta soporte de cuantización ni de motores de inferencia de alto rendimiento, lo que limita su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
