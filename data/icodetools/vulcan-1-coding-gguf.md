# Icodetools/Vulcan-1-coding-GGUF

## Resumen

Vulcan-1-Coder es un modelo de lenguaje de 2,5 mil millones de parametros especializado en generacion de codigo y razonamiento matematico, publicado por Icodetools en formato GGUF. Se construye como un merge derivado de CherryPit 1.2-2B (DRUPEs), una base orientada a codigo, y se distribuye bajo licencia Apache 2.0 con soporte exclusivo para ingles.

Su principal singularidad es el metodo de creacion: en lugar de un entrenamiento convencional, el autor aplica una tecnica propia denominada "Integer Space Artificial Selection", un proceso de seleccion evolutiva sobre pesos cuantizados que se ejecuto en un portatil con GPU de 6 GB de VRAM en una sola tarde. El resultado es un modelo pequeno, optimizado para ejecucion local y en dispositivo, que el autor presenta como competitivo en tareas de matematicas y codigo frente a modelos de mayor tamano.

La relevancia actual reside en su enfoque de cuantizacion: el archivo Q4_K_M es el que gano la "selection league" del autor y, segun sus pruebas, rinde mejor que cuantizaciones de mayor precision como Q8_0, algo poco habitual y que el propio autor atribuye al proceso de seleccion sobre pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de CherryPit 1.2-2B; etiquetas del Hub mencionan MiniCPM) |
| Parametros totales | 2.516.756.480 (aproximadamente 2,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas de AIME usan hasta 24K tokens con thinking activado) |
| Tipos de cuantizacion | Q4_K_M (archivo principal); el autor indica que otras cuantizaciones no funcionan correctamente |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version safetensors anunciada como "coming soon") |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. El modelo es un merge de CherryPit 1.2-2B, un modelo de 2,5 B orientado a codigo, y las etiquetas del repositorio incluyen referencias a MiniCPM, lo que sugiere una base de esa familia, aunque no se confirma explicitamente. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el metodo de "Integer Space Artificial Selection": un proceso de seleccion sobre pesos en espacio entero, con el que el autor genero y evaluo aproximadamente 30 modelos (12 en la misma clase) en una tarde, usando herramientas propias y una GPU de 6 GB de VRAM. Segun la model card, el metodo "selecciona" informacion ya presente en el modelo base en lugar de entrenar sobre mas datos, y solo anade mediante parches y entrenamientos cortos aquello que falta. El archivo Q4_K_M es el que gano la liga de seleccion, y el autor advierte que recuantizar a otros tamanos degrada el rendimiento porque el proceso de seleccion se hizo sobre esa cuantizacion concreta.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo y resolucion de problemas de programacion (etiquetas: code, coding).
- Razonamiento matematico, con modo de pensamiento (thinking) activable y hasta 24K tokens de generacion en las pruebas.
- Razonamiento multi-paso y tareas agenticas (la selection league incluye tareas agenticas, aunque no se detalla el soporte de tool calling).
- Capacidades de conocimiento general y razonamiento evaluadas en la selection league.
- Compatibilidad con llama.cpp, LM Studio y Ollama.
- No se documentan capacidades de vision, audio ni soporte multilingue fuera del ingles.

## Casos de uso

- Asistente de codigo en local: el modelo cabe en cuantizacion Q4_K_M (1,56 GB) y puede ejecutarse en portatiles sin GPU dedicada o con GPU de gama baja, ofreciendo autocompletado y explicacion de codigo en entornos sin conexion.
- Resolucion de problemas matematicos con razonamiento: el modo thinking con hasta 24K tokens permite abordar problemas de competicion (AIME) de forma iterativa, util en herramientas educativas o de estudio personal.
- Integracion en pipelines de CI/CD: al ser un GGUF compatible con llama.cpp, puede desplegarse en contenedores ligeros para revisiones de codigo automatizadas o generacion de tests unitarios sin depender de APIs externas.
- Prototipado rapido en LM Studio u Ollama: su tamano reducido permite iterar sobre prompts y evaluar respuestas en cuestion de segundos en un equipo de desarrollo.
- Evaluacion de tecnicas de cuantizacion: el modelo y su imatrix incluida sirven como caso de estudio para investigadores que analizan el impacto de la cuantizacion en modelos pequenos.
- Educacion en IA open source: por su licencia Apache 2.0 y su documentado proceso de creacion, es adecuado para experimentos academicos sobre merges y seleccion de pesos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| AIME 2025 | 21/30 = 70,0 % | Thinking activado, hasta 24K tokens, temperatura 1.0, 1 muestra, Q8_0 (export BF16 anterior), sin herramientas |
| AIME 2026 (run 1) | 23/30 = 76,7 % | Thinking activado, hasta 24K tokens, temperatura 1.0, 1 muestra, Q4_K_M, sin herramientas |
| AIME 2026 (run 2) | 21/30 = 70,0 % | Thinking activado, hasta 24K tokens, temperatura 1.0, 1 muestra, Q8_0 (export BF16 anterior), sin herramientas |
| Selection league | Primer puesto | Preguntas propias de codigo, matematicas, agenticas y razonamiento, Q4_K_M, temperatura 1.0 |

El autor indica que no se han publicado resultados de benchmarks de codigo (HumanEval, MBPP u otros) y que estos "podrian llegar pronto". Las metricas de cuantizacion del archivo principal son: tamano 1,56 GB, KL medio de 0,0615 frente a precision completa y 91,6 % de acuerdo top-1, medido sobre 40 x 512 tokens reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB con Q4_K_M (archivo de 1,56 GB) mas overhead de contexto; el autor lo genero y probo en una GPU de 6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (etiquetas del repositorio) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Vulcan-1-Coder | 2,5 B | No disponible (pruebas hasta 24K) | Apache 2.0 | GGUF en Hugging Face | Merge de CherryPit 1.2-2B; AIME 2026 76,7 % en Q4_K_M |
| CherryPit 1.2-2B | 2,5 B | No disponible | No disponible | Hugging Face (DRUPEs) | Modelo base; linea base de la selection league, por debajo de Vulcan |
| Alternativas de 2-3 B orientadas a codigo | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El autor reconoce que el modelo "no ha sido completamente probado ni entrenado adicionalmente tras la seleccion" y que puede presentar fallos, como la generacion de secuencias de simbolos sin sentido en alguna ocasion.
- Solo funciona correctamente en Q4_K_M: recuantizar a otros tamanos empeora el rendimiento de forma sistematica, lo que limita la flexibilidad de despliegue.
- Los benchmarks publicados son de matematicas (AIME) con una sola muestra y temperatura 1.0; no hay datos de codigo ni de evaluaciones estandarizadas de seguridad o sesgos.
- La selection league se basa en preguntas generadas por el propio autor y por modelos, no en benchmarks oficiales, por lo que sus resultados no son directamente comparables con evaluaciones publicas.
- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- La arquitectura y los datos de entrenamiento no estan documentados, lo que dificulta auditar su procedencia y comportamiento.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 2,5 B, es esperable una fiabilidad inferior a modelos de mayor tamano en tareas abiertas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (CherryPit 1.2-2B) tiene condiciones no detalladas en esta informacion; conviene verificar la licencia del modelo base antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Icodetools/Vulcan-1-coding-GGUF
- Modelo base CherryPit 1.2-2B: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Analisis de Q4_K_M citado en la model card: https://huggingface.co/MisasAI/Vulcan-1-small-GGUF#analysis
