# DRUPEs/CherryPit-1.3-2B-GGUF

## Resumen

CherryPit-1.3-2B-GGUF es la versión cuantizada en formato GGUF de CherryPit, un modelo de lenguaje causal de aproximadamente 2.000 millones de parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems). Se construye sobre MiniCPM5-2B de OpenBMB mediante una fusión de pesos (weight merge) con el fine-tune matemático Caldalis/MiniCPM5-2B-Math, seguida de un ajuste fino sobre datos propios verificados y una mezcla 75/25 con la línea CherryPit-1.1. El resultado es un modelo pequeño orientado a matemáticas, desarrollo web, código y seguimiento de instrucciones, pensado para ejecución local.

La propuesta de valor es doble. Por un lado, mejora sustancialmente el rendimiento matemático respecto a la versión 1.1 (AIME 2025+2026 de 67,5 a 79,2 y MATH-500 de 87,2 a 91,8) sin aumentar parámetros ni alterar la arquitectura. Por otro, introduce una cuantización Q4_K_M con redondeo tipo GPTQ (consciente de la matriz Hessiana) escrita dentro del formato estándar, lo que la acerca a la precisión completa (KL media 0,026 frente a 0,058 del redondeo estándar) manteniendo compatibilidad con llama.cpp, Ollama y LM Studio.

El modelo mantiene la longitud de contexto de 128K tokens de la base, soporta tool calling a través de su plantilla de chat y dispone de modo "thinking" activable. La licencia Apache 2.0 y su reducido tamaño lo hacen adecuado para despliegue en dispositivo (on-device) y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estándar tipo Llama |
| Parametros totales | 2.516.756.480 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | Q2 (desaconsejada), Q4_K_S, Q4_K_M (recomendada), Q4_K_L, IQ4_XS, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors bf16 en DRUPEs/CherryPit-1.2-2B |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar de tipo Llama, sin innovaciones estructurales respecto a la base MiniCPM5-2B. El proceso de construcción combina tres etapas: primero, una fusión por promedio de pesos entre CherryPit-1.0 y Caldalis/MiniCPM5-2B-Math (fine-tune matemático Apache 2.0 de la misma base); segundo, un ajuste fino sobre datos propios verificados (aplicaciones web, Python, seguimiento de instrucciones y respuestas de código que superaron sus tests); y tercero, una mezcla 75/25 con un modelo de la línea CherryPit-1.1. No se añadieron parámetros: el tamaño y la arquitectura son idénticos a los de la versión 1.1.

Según la model card, ninguno de los benchmarks reportados se usó para entrenamiento. Las tareas de aplicaciones web se generaron internamente y el entrenamiento de código empleó problemas antiguos de LiveCodeBench publicados antes del conjunto de test v6. La ratio de mezcla 75/25 se fijó antes de medir resultados. La cuantización Q4_K_M emplea redondeo consciente de la Hessiana (estilo GPTQ) integrado en el formato estándar, lo que reduce la divergencia respecto a bf16 sin cambiar el soporte de herramientas.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático con modo "thinking" activable (hasta 32K tokens nuevos en problemas tipo AIME).
- Generación de código en Python y otros lenguajes, con evaluación en LiveCodeBench v6, HumanEval+ y MBPP+.
- Desarrollo web: generación de componentes React con una a cuatro funcionalidades combinadas (WebApp1K).
- Tool calling / function calling a través de la plantilla de chat integrada.
- Seguimiento de instrucciones estrictas (evaluado con IFEval en modo strict a nivel de prompt).
- Modo thinking on/off controlable mediante `--chat-template-kwargs '{"enable_thinking":false}'` en llama.cpp o el toggle correspondiente en otras aplicaciones.
- Identidad controlada: sin system prompt solo se presenta cuando se le pregunta quién es.
- Ejecución on-device gracias a su tamaño y a las cuantizaciones de 4 bits.

## Casos de uso

- Asistente matemático local: con el modo thinking activado y presupuesto de hasta 32K tokens, puede resolver problemas de competición (AIME, MATH-500) en un portátil o estación de trabajo sin GPU dedicada, usando el archivo Q4_K_M de 1,56 GB.
- Generación de componentes React: la evaluación WebApp1K (84,6 en una funcionalidad, 52,7 en dos, 49,7 en tres, 35,0 en cuatro) lo hace útil para prototipado rápido de interfaces con varias features en un solo componente, invocado desde un editor o un pipeline de generación de código.
- Autocompletado y revisión de código en IDE: su rendimiento en HumanEval+ (84,1) y MBPP+ (68,8) permite integrarlo en asistentes locales tipo Continue o similares vía llama-server con API compatible con OpenAI.
- Agentes con tool calling: la plantilla de chat soporta function calling, lo que permite construir agentes multi-paso que consulten APIs o ejecuten herramientas en entornos con presupuesto de memoria ajustado.
- Enrutamiento y tareas de instrucción estricta: con IFEval strict de 87,2 puede usarse como modelo de extracción, clasificación o transformación de texto que deba respetar formatos y restricciones concretas.
- Despliegue en dispositivos de borde: al caber en cuantización Q4_K_M en menos de 2 GB, es viable en mini-PC, Raspberry Pi con suficiente RAM o portátiles sin GPU para tareas de asistencia offline.
- Servicio local compatible con OpenAI: mediante `llama-server` se expone en `http://localhost:8080` un endpoint `/v1/chat/completions` que facilita integrarlo en aplicaciones existentes sin cambios de cliente.

## Benchmarks y rendimiento

Datos reportados en la model card, comparando CherryPit-1.1 con CherryPit-1.2 (misma arquitectura y tamaño; 1.3 se presenta como la versión GGUF de esta línea). Medición con pesos bf16 en vLLM, un token de inicio de texto, mismos ítems, prompts y semillas.

| Benchmark | Configuración | CherryPit-1.1 | CherryPit-1.2 |
|---|---|---:|---:|
| AIME 2025 + 2026 | thinking, 32K, 2 muestras | 67,5 | 79,2 |
| MATH-500 | no thinking, greedy | 87,2 | 91,8 |
| WebApp1K-React, 1 feature | no thinking, 1.000 tareas | 83,2 | 84,6 |
| WebApp1K Duo, 2 features | no thinking, 1.000 tareas | 48,3 | 52,7 |
| WebApp1K Trio, 3 features | no thinking, 1.000 tareas | 45,7 | 49,7 |
| WebApp1K Quartet, 4 features | no thinking, 1.000 tareas | 29,5 | 35,0 |
| LiveCodeBench v6 | thinking, 8K, media de 2 | 47,7 | 45,7 |
| LiveCodeBench v6 | no thinking, media de 4 | 38,4 | 36,0 |
| HumanEval+ | no thinking, greedy | 84,8 | 84,1 |
| MBPP+ | no thinking, greedy | 68,3 | 68,8 |
| IFEval | strict, a nivel de prompt | 86,1 | 87,2 |

Las diferencias en LiveCodeBench y HumanEval+ se describen como no significativas. En AIME, el análisis por problema (test de signos unilateral, p = 0,008) indica que 1.2 resuelve 22 problemas que 1.1 falla y falla 8 que 1.1 acierta. Sobre la cuantización Q4_K_M, al descomprimirla a bf16 y reevaluar, no perdió rendimiento en LiveCodeBench con thinking (+1,7, dentro del ruido) y cedió 0,6 puntos en IFEval.

No se han publicado resultados de benchmarks específicos para la versión 1.3 en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa 1,56 GB en disco; con overhead de contexto se recomienda al menos 3-4 GB de memoria disponible. Q6_K y Q8_0 requieren aproximadamente 2,5-3,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para Q4_K_M con contexto amplio; A100/H100 no son necesarias pero permiten mayor throughput y contextos de 128K completos.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más en cuantización Q4_K_M, y en CPU con 4 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/DRUPEs/CherryPit-1.2-2B-GGUF:Q4_K_M`), LM Studio (búsqueda en Discover), y servidor compatible con OpenAI en el puerto 8080.
- Muestreo recomendado: temperatura 1,0, top_p 0,95.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CherryPit-1.3-2B (este) | ~2B | 128K | Apache 2.0 | Merge orientado a matemáticas y web; Q4_K_M casi sin pérdida |
| MiniCPM5-2B (base) | ~2B | 128K | no disponible en la información | Modelo base de OpenBMB; sin el ajuste matemático ni el merge |
| Caldalis/MiniCPM5-2B-Math | ~2B | no disponible en la información | Apache 2.0 | Fine-tune matemático de la misma base; uno de los padres del merge |
| CherryPit-1.1-2B | ~2B | 128K | Apache 2.0 | Versión anterior; peor en matemáticas (AIME 67,5 vs 79,2) |

No se dispone de datos de benchmarks de MiniCPM5-2B ni de Caldalis/MiniCPM5-2B-Math en la información proporcionada para una comparación cuantitativa completa.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Alucinación: como todo modelo de 2B, tiende a inventar hechos y referencias; el modo thinking reduce respuestas precipitadas en matemáticas, pero no elimina el riesgo.
- Contexto: aunque la ventana es de 128K, el rendimiento en contextos muy largos no está documentado; los benchmarks usan hasta 32K tokens nuevos.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de MiniCPM5-2B y de datos generados internamente, puede heredar sesgos de la base y de los datos de ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias de los modelos base.
- Cuantizaciones Q2: la propia model card desaconseja los archivos Q2 por pérdida de calidad.
- Plantilla de chat: si se renderiza manualmente y se envía a `/completion` de llama-server, hay que eliminar el `<s>` inicial para evitar duplicación; el endpoint `/v1/chat/completions` lo gestiona automáticamente.
- Producción: el modelo está pensado para ejecución local y tareas acotadas; para cargas de alta concurrencia o razonamiento complejo conviene evaluar modelos mayores.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/DRUPEs/CherryPit-1.3-2B-GGUF
- Pesos en precisión completa (bf16 safetensors): https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Versión anterior: https://huggingface.co/DRUPEs/CherryPit-1.1-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Fine-tune matemático usado en el merge: https://huggingface.co/Caldalis/MiniCPM5-2B-Math
