# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-D-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-D-3ep es un ajuste supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 bajo el paraguas del proyecto HexaShell y orientado a robótica. Su tarea concreta no es la generación de texto libre, sino predecir un valor escalar espacial seguido del token `<NUM>` para cada slot de una plantilla semántica de una llamada a herramienta (tool call) enmascarada, a partir de la escena visual y del prefijo de código Python ya generado.

El modelo forma parte de una arquitectura de inferencia dividida en roles: este checkpoint ("Point D") se empareja con HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep, que genera el esqueleto de código, mientras que Point-D resuelve los parámetros numéricos (posiciones, cantidades, coordenadas) que la plantilla deja sin especificar. El corpus de entrenamiento procede de 1.717 pares de tarea y semilla exitosos de la colección original LIBERO, con 11.268 ejemplos por epoch y 1.059 actualizaciones de optimizador en 3 epochs.

Es relevante ahora porque ilustra una tendencia creciente de 2025-2026: especializar modelos de fundación multilingües y multimodales de 4B parámetros en sub-tareas estrechas mediante SFT de bajo coste (encoders de visión congelados) para obtener controladores de robótica ejecutables en GPUs de consumo, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B) con encoder de visión y merger congelados durante el ajuste |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos en BF16; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), un transformer multimodal de ~4,54B parámetros con capacidad de imagen-texto. El ajuste se realizó con supervisión (supervised-fine-tuning) de un rol muy específico: dado un tool call enmascarado y un prefijo de código Python forzado que contiene los valores ya generados y ningún tag semántico, el modelo debe predecir el siguiente número espacial seguido de `<NUM>`. La instrucción de rol indica que las etiquetas `<SEM>kind|intent|target|relation</SEM>` describen los slots siguientes hasta la siguiente etiqueta, que un signo de interrogación significa "no especificado" y que el modelo debe usar la escena y el historial para resolver los valores.

Los datos de entrenamiento provienen de 1.717 pares de tarea y semilla exitosos de la colección original LIBERO, lo que dio 11.268 ejemplos por epoch durante 3 epochs, con 1.059 actualizaciones de optimizador, batch global de 32 y último batch parcial. El encoder de visión y el merger se mantuvieron congelados, de modo que el entrenamiento solo adapta la parte de lenguaje/razonamiento al protocolo de generación numérica.

## Capacidades

- Generación de valores numéricos espaciales uno a uno, siguiendo una plantilla semántica enmascarada y un prefijo de código Python.
- Comprensión de imagen y texto (pipeline image-text-to-text) para resolver referencias de escena.
- Interpretación de etiquetas `<SEM>kind|intent|target|relation</SEM>` para resolver slots subsiguientes.
- Manejo de slots no especificados mediante razonamiento sobre escena e historial.
- Diseñado para trabajar en tándem con el modelo Code-D del mismo proyecto (generación del esqueleto de código y sustitución de etiquetas semánticas).
- No es un chat generalista ni un modelo de código libre: no se documentan capacidades de razonamiento general, tool calling estándar, agentes multi-paso, matemáticas o multilingüismo.

## Casos de uso

- Ejecución de tareas robóticas en el simulador LIBERO: el modelo resuelve los parámetros numéricos de un plan de manipulación (posiciones, cantidades) a partir del prefijo de código generado por el modelo Code-D, permitiendo ejecutar el script Python en el entorno simulado.
- Generación de trayectorias de manipulación con parámetros numéricos: dado un tool call enmascarado con etiquetas semánticas, se obtienen los valores escalares secuencialmente para construir el script completo antes de validarlo en el simulador.
- Integración en pipelines de planificación robótica jerárquica: un planificador de alto nivel emite la plantilla semántica, Code-D produce el esqueleto Python y Point-D rellena los slots numéricos, todo con Qwen3.5-4B como columna vertebral.
- Evaluación y benchmarking de modelos robóticos: por su protocolo cerrado (los 1.717 pares LIBERO y los índices de estado inicial 25/26), es útil como referencia reproducible para medir la precisión de predicción de slots numéricos.
- Investigación sobre decodificación restringida: el formato fijo "número + `<NUM>`" es un caso de estudio para forzar la salida del modelo mediante gramáticas o prefijos forzados en transformers.
- Prototipado en GPU de consumo: con ~4,54B parámetros en BF16, es viable hacer inferencia en una RTX 4090 de 24 GB o similar, lo que permite experimentar con manipulación robótica sin acceso a clústeres.
- Pruebas de validación sintáctica: al descartarse las etiquetas semánticas y validar el Python completamente sustituido antes de su ejecución en el simulador, el modelo encaja en flujos de CI que verifican scripts generados antes de lanzarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de evaluación (por ejemplo, precisión de slot numérico, tasa de éxito en LIBERO o pérdidas de validación). Menciona que el corpus de entrenamiento contiene 66 episodios con índices de estado inicial 25 o 26 y advierte de interpretar las comparativas en el contexto de las tareas y entornos evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,1 GB en BF16 (4,54B parámetros × 2 bytes) más overhead de activaciones y del encoder de visión; en cuantización de 8 bits bajaría a ~4,5-5 GB, pero no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40GB/80GB, H100 para lotes grandes y throughput; RTX A6000 o L40S como alternativas de gama profesional.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16; en RTX 4070 Ti (12 GB) probablemente también en BF16 con lotes pequeños, aunque no está verificado por el autor.
- Opciones de despliegue: transformers (librería oficial declarada), endpoints_compatible en el Hub; llama.cpp, vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-D-3ep | 4,54B | no disponible | Predicción de slots numéricos robóticos | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,5B | no disponible | LLM/VLM generalista | no disponible en la informacion | Hugging Face |
| HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep | no disponible | no disponible | Generación de código Python del tool call | no disponible en la informacion | Hugging Face (modelo asociado) |

No se dispone de datos de rendimiento ni de contexto para los modelos comparados en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo altamente especializado: solo produce "número + `<NUM>`" siguiendo el protocolo de rol; fuera de ese protocolo no se garantiza ningún comportamiento útil.
- Requiere emparejarse con HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep y usar la misma revisión del modelo y del processor.
- El autor indica explícitamente que se deben descartar las etiquetas semánticas y validar el Python completamente sustituido antes de ejecutar en el simulador; cualquier uso en hardware real debe validarse primero en simulación.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación numérica en slots ambiguos: el protocolo permite "?" para valores no especificados, pero no se documenta la tasa de error.
- Limitaciones de contexto e idiomas: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia y términos del modelo base Qwen3.5-4B, cuya licencia no se detalla aquí.
- Caveats de producción: las métricas de éxito y la robustez fuera del dominio LIBERO no están documentadas; la card advierte sobre los índices de estado inicial 25/26 en 66 episodios del corpus, lo que puede sesgar comparativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-D-3ep
- Modelo asociado Code-D: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper, blog, repositorio y demos: no disponibles en la información proporcionada.
