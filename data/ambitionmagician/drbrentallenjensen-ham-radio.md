# ambitionmagician/drbrentallenjensen-ham-radio

## Resumen

drbrentallenjensen-ham-radio es un modelo especializado en radioaficion (ham radio) derivado de SmolLM3-3B-Base de HuggingFaceTB mediante la fusión de un adaptador de ajuste fino y su posterior cuantización a GGUF Q4_K_M. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-ham-radio` en Hugging Face.

El modelo cubre temas concretos de operación de radioaficionado: propagación ionosférica, diseño de antenas, líneas de alimentación, ROE (SWR), repetidores, comparación de modos como FT8 y CW, y práctica operativa para operadores con licencia. Su propuesta principal es ejecutarse completamente en local, sin nube ni cuentas, en hardware convencional, con un único archivo GGUF de unos 1,9 GB.

Es relevante ahora por su enfoque de "un tema por modelo": un especialista compacto y offline, cuantizado en Q4_K_M y compatible con llama.cpp y Ollama, pensado como ayuda de estudio y consulta para radioaficionados en lugar de un asistente generalista. El autor reporta una mejora de F1 en un examen sintético sellado, aunque advierte de que ese dato demuestra aprendizaje sobre una distribución sintética, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base) con adaptador de ajuste fino fusionado |
| Parametros totales | 3.075.098.624 (aproximadamente 3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B-Base, un transformer decoder-only de unos 3,08 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino mediante un adaptador que, según la model card, se fusionó en los pesos y después se cuantizó a GGUF con el método Q4_K_M, dando lugar al archivo de aproximadamente 1,9 GB que se distribuye.

La model card describe el entrenamiento como un conjunto de preguntas y respuestas sintéticas variadas, no como ejercicios con plantilla. El autor publica un "recibo" de evaluación sellado y congelado antes del entrenamiento: sobre un examen sintético de ham radio, el modelo base obtiene un F1 de 0,2129 y el modelo ajustado un F1 de 0,3504, con un delta de +0,1374 en F1 de conjuntos de tokens, superando el umbral establecido de +0,05. El propio autor señala que este delta prueba aprendizaje sobre esa distribución sintética y no conocimiento real de la materia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto en inglés sobre temas de radioaficionado: propagación, antenas, líneas de alimentación, ROE, repetidores y práctica operativa.
- Respuesta a preguntas técnicas concretas, como por qué la banda de 40 metros se abre de noche, cuánto cuesta en potencia un SWR de 3:1 o la comparación entre FT8 y CW con señales débiles.
- Planificación operativa: ayuda a leer pronósticos de propagación, diseñar dipolos y planificar contactos por repetidor con offset y subtono.
- Funcionamiento totalmente offline, sin nube ni cuenta.
- Compatibilidad con runners derivados de llama.cpp y con Ollama mediante el identificador `ambitionmagician/drbrentallenjensen-ham-radio`.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Ayuda de estudio para la obtención de licencias: el modelo puede responder preguntas de examen y explicar conceptos de propagación y operación, lo que encaja con el enfoque de "education/study aid" declarado por el autor.
- Diseño orientativo de antenas: a partir de preguntas como la longitud de un dipolo o su curva de ROE estimada, sirve para obtener una primera propuesta antes de pasar a simuladores o mediciones.
- Interpretación de pronósticos de propagación: útil como primera lectura para decidir bandas y horarios de apertura, siempre que el operador verifique los datos con fuentes primarias.
- Planificación de contactos por repetidor: puede recordar offset, subtono y práctica operativa para principiantes con un HT antes de salir a operar.
- Formación en modos digitales y CW: comparaciones entre FT8 y CW en condiciones de señal débil para introducir a nuevos operadores en la elección de modo.
- Despliegue en entornos desconectados: al ejecutarse offline en local con un GGUF de 1,9 GB, resulta adecuado para estaciones de radio o talleres sin conexión.
- Punto de partida para especialización propia: al estar bajo Apache-2.0 y basado en SmolLM3-3B-Base, otros operadores pueden adaptar el enfoque a otros subdominios.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio de conjuntos de tokens en examen de ham radio sellado | 0,2129 | 0,3504 | +0,1374 |

El examen fue sellado y congelado antes del entrenamiento, con un umbral de mejora de delta >= +0,05. Según el autor, los datos son preguntas y respuestas sintéticas variadas, por lo que la mejora no equivale a dominio real de la materia. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la inferencia completa cabe con holgura en GPUs con 4 GB o más de VRAM.
- Cabe en GPUs de consumo: sí, en tarjetas tipo RTX 3050, RTX 3060, RTX 4060 o superiores; también en CPU con memoria suficiente, dado que Q4_K_M es un formato orientado a llama.cpp.
- GPUs recomendadas para mayor velocidad: una RTX 3060 o superior ya aprovecha el modelo; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamaño.
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF, Ollama (`ollama run ambitionmagician/drbrentallenjensen-ham-radio`), y servidores compatibles con endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Despliegue offline: el autor destaca que funciona sin conexión ni cuenta en hardware convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-ham-radio | ~3,08 B | No disponible | Especialista en ham radio, GGUF Q4_K_M | Apache-2.0 | Hugging Face, Ollama |
| SmolLM3-3B-Base | ~3,08 B | No disponible en esta ficha | Base generalista multilingüe de HuggingFaceTB | Apache-2.0 | Hugging Face |
| Otros modelos especializados de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con SmolLM3-3B-Base, su modelo de partida: comparten arquitectura y tamaño, pero este especialista añade el ajuste de dominio en ham radio y la cuantización Q4_K_M orientada a ejecución local. La model card no ofrece comparaciones con otros modelos especializados de radioafición, por lo que no hay datos disponibles de alternativas equivalentes en esta categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo especialista compacto que puede ser fluido y a la vez equivocarse; cualquier dato crítico debe verificarse con fuentes primarias.
- La mejora de rendimiento se ha medido sobre datos sintéticos; no hay evidencia publicada de dominio real de la materia.
- Está declarado como ayuda de estudio o educativa: las decisiones de transmisión deben cumplir los privilegios de la licencia y las regulaciones locales, además de las prácticas de seguridad de RF y antenas.
- Idioma: solo inglés, lo que limita su uso con usuarios en castellano.
- No hay información sobre sesgos conocidos ni sobre la tasa de alucinación; por el tamaño (3,08 B) y el dominio técnico son riesgos a tener en cuenta en producción.
- La licencia Apache-2.0 permite uso comercial y modificación sin restricciones adicionales relevantes, pero la responsabilidad sobre la exactitud de las respuestas recae en el operador.
- El modelo no ha reportado datos de longitud de contexto; conviene verificarla antes de usarlo en conversaciones largas.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, sin historial de uso ni evaluaciones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ham-radio
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ham-radio
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits del autor: https://drbrentallenjensen.gumroad.com
- Radical Blueprinting Research: mencionado en la model card, sin URL disponible
