# cahlen/confrac-320m-base

## Resumen

Confrac-320M v1.2 Base es un modelo de lenguaje para codigo y texto en ingles desarrollado por cahlen, construido sobre una arquitectura hibrida denominada Confrac (Convergent Continued-Fraction Networks) que combina un scan de espacio de estados con transiciones SVD O(2) no abelianas, una red feed-forward basada en fracciones continuas de Stieltjes y recurrencia con pesos compartidos. El modelo cuenta con 247,7 millones de parametros totales (214,2 millones sin embeddings) y 495,5 MB en BF16 sin cuantizar, y se ha entrenado de principio a fin en una unica NVIDIA RTX 5090 sobre 13,15 mil millones de tokens acumulados (7,00B de base en 32 lenguajes, 1,65B de mid-training en Python y 4,50B de annealing con texto algoritmico y razonamiento matematico).

La relevancia de este modelo radica en que demuestra que una arquitectura disenada con garantias formales de estabilidad (verificadas en Lean 4) puede alcanzar resultados competitivos en generacion de codigo con un presupuesto de datos muy reducido: obtiene un 12,20% de pass@1 en HumanEval en modo zero-shot greedy, frente al 7,84% de TinyStarCoderPy (entrenado con 100B tokens) y cerca del 12,8% de CodeGen-350M-mono (577B tokens), con 44 veces menos datos. Ademas, la recurrencia con pesos compartidos permite obtener 38 o 56 capas efectivas con los mismos 247,7M de parametros, sin coste adicional en memoria de pesos.

Se trata de un modelo base, sin SFT ni RLVR, orientado a investigacion en arquitecturas eficientes, entrenamiento en una sola GPU y modelos pequenos de codigo. El autor publica tambien una variante instruct (28,66% HumanEval / 48,25% MBPP) y un conjunto de especialistas en enjambre como continuacion de esta linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Confrac: estado espacial con scan SVD O(2) no abeliano (3:1) + FFN de fracciones continuas de Stieltjes (CF4) + recurrencia con pesos compartidos (R en {2, 3}) |
| Parametros totales | 247.728.258 (247,7M); 214,2M sin embeddings |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica 495,5 MB en BF16 sin cuantizar) |
| Idiomas soportados | Codigo y ingles (tags: code, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

Confrac integra tres mecanismos verificados formalmente. El primero es un scan de espacio de estados hibrido 3:1 en el que cada bloque de transicion aplica una SVD exacta 2x2 con segundo valor singular con signo en (-0,999, 0,999), lo que permite reflexiones no abelianas en O(2) y garantiza de forma incondicional que la norma espectral de la matriz de transicion sea menor que 1 y que el horizonte sea estable (BIBO) para cualquier longitud de secuencia mediante la cota de la norma del estado oculto en funcion de la cota de entrada y el maximo valor singular. El segundo es una FFN de fraccion continua de Stieltjes de profundidad 4 con fusion de registros, verificada sin polos en todo R mediante Lean 4.16 y Mathlib, lo que asegura salidas y gradientes adjuntos acotados globalmente. El tercero es una recurrencia convergente con pesos compartidos: bloques de entrada y salida envuelven un nucleo interno de 18 capas que se itera R veces en inferencia con puertas residuales aprendidas, produciendo 2 + 18R capas efectivas (38 con R=2, 56 con R=3) a partir de los mismos pesos y sin parametros adicionales.

El entrenamiento acumula 13,15B de tokens (7,00B base en 32 lenguajes, 1,65B de mid-training en Python y 4,50B de annealing con libros de texto de Python algoritmico y razonamiento matematico). Segun la model card, el modelo no ha pasado por SFT ni por RLVR: es un checkpoint base entrenado de principio a fin en una sola RTX 5090, con el dataset de entrenamiento publicado como verificacion de fuga cero. La innovacion clave para evaluacion es que la profundidad efectiva puede elevarse en tiempo de inferencia (R=2 frente a R=3) sin cargar pesos adicionales.

## Capacidades

- Generacion autoregresiva de texto y codigo, con especializacion en Python tras el mid-training y el annealing.
- Modelado de lenguaje de codigo en un vocabulario de 32 lenguajes en la fase base, con foco posterior en Python.
- Razonamiento algoritmico y matematico reforzado mediante 4,50B de tokens de annealing con texto de libros de Python y razonamiento matematico.
- Profundidad de computo configurable en inferencia: R=2 (38 capas efectivas) o R=3 (56 capas efectivas) con los mismos pesos.
- Decodificacion greedy zero-shot evaluada para generacion de codigo; no se reportan capacidades de tool calling, function calling ni agentes.
- No se menciona soporte multilingue fuera de ingles y codigo, ni capacidades de vision, audio o modo de razonamiento explicito.
- Adaptado a despliegue en una sola GPU por su tamano (495,5 MB en BF16).

## Casos de uso

- Evaluacion de arquitecturas en investigacion: servir como referencia reproducible para estudiar el efecto de la profundidad recurrente (R=2 frente a R=3) sobre perplejidad y pass@1 sin cambiar los pesos.
- Generacion de esqueletos de funciones Python: el modelo completa firmas, bucles y estructuras basicas en un tamano que cabe en cualquier GPU, util en herramientas de autocompletado locales y prototipado.
- Benchmarking de eficiencia de datos: con 13,15B de tokens frente a los 577B de CodeGen-350M-mono, sirve como punto de comparacion en estudios de calidad de corpus y annealing algoritmico.
- Experimentos de entrenamiento reproducible en un solo equipo: la receta completa en una RTX 5090 permite replicar el pipeline en laboratorios con recursos limitados.
- Base para fine-tuning posterior: al ser un checkpoint base sin SFT, es un punto de partida para ajustar con instrucciones, tool calling o tareas concretas de dominio a coste bajo.
- Analisis de estabilidad numerica: sus transiciones SVD acotadas y su FFN polo-libre lo hacen adecuado para validar implementaciones de modelos con garantias formales y para reproducir las pruebas de Lean 4.
- Filtrado y puntuacion de codigo de baja calidad: la perplejidad baja en validacion de Stack-v3 Python (2,994 con R=3) permite usar el modelo como scorer ligero en pipelines de curacion de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo | HumanEval (zero-shot greedy, R=3) | pass@1 (R=3, 56 capas efectivas) | 12,20% |
| Generacion de codigo | HumanEval (zero-shot greedy, R=2) | pass@1 (R=2, 38 capas efectivas) | 11,59% |
| Modelado de lenguaje | Held-Out Stack-v3 Python Validation | Perplejidad (R=3) | 2,994 |
| Modelado de lenguaje | Held-Out Stack-v3 Python Validation | Perplejidad (R=2) | 3,053 |

Comparaciones mencionadas en la model card (no incluidas en el model-index): TinyStarCoderPy 7,84% en HumanEval con 100B tokens, y CodeGen-350M-mono 12,8% con 577B tokens. El autor informa tambien de 28,66% en HumanEval y 48,25% en MBPP greedy para la variante instruct, fuera del alcance de esta ficha base.

## Requisitos de hardware

- VRAM para inferencia: alrededor de 0,5 GB de pesos en BF16 (495,5 MB), mas overhead de activaciones y contexto; el repositorio ocupa 1,6 GB en disco.
- Cabe holgadamente en GPU de consumo: RTX 5090 (equipo de entrenamiento del autor), asi como RTX 4090, RTX 3090, RTX 4060 Ti o incluso GPUs con 6-8 GB en BF16 o cuantizacion si se dispone de ella.
- GPU de datacenter como A100 o H100 no son necesarias; el modelo esta pensado para despliegue single-GPU.
- Opciones de despliegue: transformers con `trust_remote_code` (requiere `custom_code`); el soporte en llama.cpp, Ollama, vLLM o TGI no figura en la informacion disponible y, al tratarse de una arquitectura personalizada, no debe asumirse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La variable R permite escalar el coste computacional por token (R=3 frente a R=2) sin cambiar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | HumanEval zero-shot greedy | Contexto | Licencia |
|---|---|---|---|---|---|
| Confrac-320M v1.2 Base | 247,7M | 13,15B | 12,20% (pass@1, R=3) | No disponible | Apache 2.0 |
| CodeGen-350M-mono | 350M (cifra del nombre) | 577B | 12,8% | No disponible en la fuente | No indicada en la fuente |
| TinyStarCoderPy | No disponible en la fuente | 100B | 7,84% | No disponible en la fuente | No indicada en la fuente |
| Qwen2.5-Coder-0.5B Base | 0,5B (cifra del nombre) | No disponible en la fuente | No disponible en la fuente | No disponible en la fuente | No indicada en la fuente |

La comparacion se limita a los datos citados en la model card del autor; el resto de celdas no se han encontrado en la informacion proporcionada. Confrac destaca por igualar aproximadamente el rendimiento de CodeGen-350M-mono con 44 veces menos tokens de entrenamiento y por superar con claridad a TinyStarCoderPy en un tamano similar.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni RLVR: no esta alineado para seguir instrucciones, mantener formato de dialogo ni para uso directo en aplicaciones conversacionales; el propio autor remite a la variante instruct para eso.
- Rendimiento absoluto moderado: 12,20% de pass@1 en HumanEval significa que la mayoria de programas generados no superan las pruebas, por lo que no es apto para generacion de codigo en produccion sin validacion.
- La evaluacion de benchmarks pblicada esta marcada como no verificada (`verified: false`) y procede del propio autor; conviene reproducirla antes de sacar conclusiones.
- Riesgo de alucinacion alto en un modelo de este tamano entrenado solo en texto y codigo, sin conciencia del estado del mundo ni de APIs externas no vistas.
- Idiomas limitados a ingles y codigo; no se declara soporte de castellano ni de otros idiomas naturales.
- Longitud de contexto y comportamiento en secuencias largas no disponibles; aunque la arquitectura garantiza estabilidad teorica de sus transiciones, no se reportan pruebas empiricas de contexto extendido.
- Requiere `custom_code` y `trust_remote_code` en transformers, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de emplazarlo en produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el estado base sin alineacion hara necesaria validacion y, previsiblemente, fine-tuning antes de cualquier implementacion comercial.
- No consta soporte de tool calling, agentes ni multimodalidad, por lo que no debe asignarse a flujos que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/confrac-320m-base
- Repositorio GitHub (codigo, pruebas Lean 4, pre-print): https://github.com/cahlen/confrac
- Sitio del proyecto: https://cahlen.github.io/confrac/
- Coleccion Hugging Face Confrac-320M Apache 2.0: https://huggingface.co/collections/cahlen/confrac-320m-apache-20-6b3855b0dd64fcecef9215c6
- Demo interactivo (modelo individual y enjambre de 4 agentes): https://huggingface.co/spaces/cahlen/confrac-320m-demo
- Variante instruct: https://huggingface.co/cahlen/confrac-320m-instruct
- Especialistas en enjambre: https://huggingface.co/cahlen/confrac-320m-swarm-specialists
- Dataset de entrenamiento verificado: https://huggingface.co/datasets/cahlen/confrac-distill-verified-v12
- Experimento en BigCompute.Science: https://bigcompute.science/experiments/confrac-320m/
- Hallazgo sobre entrenamiento single-GPU: https://bigcompute.science/findings/confrac-320m-single-gpu/
- Pagina del autor: https://cahlenhumphreys.com/confrac.html
- Defensa de pesos abiertos (OSAI): https://osaidefense.org/
