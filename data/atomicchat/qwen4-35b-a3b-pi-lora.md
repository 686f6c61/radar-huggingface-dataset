# AtomicChat/Qwen4-35B-A3B-Pi-LoRA

## Resumen

`AtomicChat/Qwen4-35B-A3B-Pi-LoRA` es un adaptador LoRA (PEFT) entrenado por el equipo de Atomic Chat sobre el modelo base `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del identificador. El adaptador se ha entrenado mediante aprendizaje por refuerzo dentro del agente de programación Pi (harness-adapter), con el objetivo de mejorar el comportamiento del modelo en tareas de agente autónomo sobre terminal: ejecución de comandos, edición de ficheros y resolución de tareas de ingeniería de software de varios pasos.

La versión publicada corresponde al paso 070 del entrenamiento y se distribuye en dos formatos: como adaptador LoRA independiente (librería PEFT, pesos safetensors) y como cinco builds GGUF autónomos con el adaptador ya fusionado a escala 1, en cuantizaciones desde IQ1 hasta Q6_K. La relevancia práctica es directa: el autor reporta una mejora de 79/96 a 85/96 intentos superados en 32 tareas retenidas de UltraTerminal y una reducción del 32,9 % en tiempo total de agente en un piloto de SWE-bench Pro, lo que lo convierte en un ajuste orientado a producción para pipelines de agentes de código sin necesidad de reentrenar el modelo base.

El repositorio ocupa 204,3 GB en total (adaptador más los GGUF) y acumula 652.664 descargas y 64 likes en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (Qwen/Qwen4-35B-A3B); arquitectura interna del base no disponible |
| Parametros totales | No disponible para el adaptador; el identificador del base indica 35B totales (dato no verificado en la información proporcionada) |
| Parametros activos | No disponible; el identificador del base indica A3B (3B activos), no verificado |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 16384` (16.384 tokens) |
| Tipos de cuantizacion | GGUF: AD-IQ1-Quality, AD-IQ2-Quality-v3, AD-IQ4_XS, AD-Q4-Quality, AD-Q6_K; adaptador LoRA en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (builds fusionados) |

Tamaños de los builds GGUF publicados (GB decimales en disco):

| Quant | Tamano en disco | Ficheros |
|---|---:|---|
| AD-IQ1-Quality | 21,20 GB | 1 |
| AD-IQ2-Quality-v3 | 23,39 GB | 2 shards |
| AD-IQ4_XS | 34,80 GB | 1 |
| AD-Q4-Quality | 35,92 GB | 2 shards |
| AD-Q6_K | 53,51 GB | 1 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (librería `peft`) acoplado al modelo base `Qwen/Qwen4-35B-A3B`, cuya arquitectura concreta (transformer denso, MoE con enrutado top-k, atención lineal, etc.) no se detalla en la información disponible. El entrenamiento se realizó con aprendizaje por refuerzo dentro del harness del agente Pi, lo que sitúa el ajuste en la categoría de *harness adapter*: no se persigue mejorar el conocimiento factual del modelo, sino su política de actuación cuando opera como agente con herramientas de terminal.

Según la model card, el adaptador actualiza dos proyecciones del modelo base. En los builds GGUF esas dos proyecciones ya están fusionadas, de modo que cargar un adaptador adicional encima aplicaría la actualización dos veces. El autor no publica el número de tokens de entrenamiento, la composición del dataset de RL ni la configuración de hiperparámetros (rango LoRA, alpha, tasa de aprendizaje) en la información disponible. La evaluación se hizo sobre 32 tareas nuevas de UltraTerminal congeladas antes de generar respuestas, filtradas mediante una revisión de nueve puntos del dataset y excluyendo grupos de tareas de entrenamiento y desarrollo ya registrados y ficheros de entrada duplicados.

## Capacidades

- Ejecución de tareas de agente sobre terminal: el adaptador está entrenado específicamente para el bucle de herramientas del agente Pi (comandos de shell, edición de ficheros, iteración multi-paso).
- Razonamiento multi-paso orientado a resolución de tareas: la evaluación en UltraTerminal y SWE-bench Pro mide éxito en tareas completas, no en respuestas de un solo turno.
- Edición y manipulación de código en repositorios: el piloto de SWE-bench Pro incluye tareas de la librería Open Library.
- Soporte de tool calling vía el harness del agente: las herramientas las aporta el entorno Pi, no se documenta un formato de function calling nativo del adaptador.
- Capacidades generales de generación de texto y razonamiento del modelo base Qwen4-35B-A3B: no detalladas en la información disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (*thinking*): no disponible en la información proporcionada.

## Casos de uso

- Agentes de programación autónomos en terminal: el caso de uso principal para el que se entrenó el adaptador. Se integraría como política del agente Pi sobre un servidor `llama-server` con el GGUF fusionado, resolviendo tareas de varios pasos con edición de ficheros y ejecución de comandos; el autor reporta 85/96 intentos superados frente a 79/96 del base en 32 tareas retenidas.
- Automatización de tareas de oficina en entorno de escritorio: la evaluación UltraTerminal cubre tareas de oficina retenidas, por lo que el adaptador es adecuado para flujos que combinan terminal, ficheros y aplicaciones de escritorio.
- Resolución de incidencias en repositorios (issue-to-patch): el piloto de SWE-bench Pro, con cuatro tareas de Open Library superadas por ambos modelos y un 32,9 % menos de tiempo de agente con el adaptador, apunta a su uso en pipelines que reciben una incidencia y deben producir un parche.
- Reducción de coste y latencia en pipelines de CI/CD con agentes: al recortar el tiempo total de agente (27 min 59 s frente a 41 min 42 s en el piloto), el adaptador disminuye el consumo de tokens y de tiempo de GPU por tarea, lo que abarata la ejecución de agentes en integración continua.
- Despliegue local en estaciones de trabajo con GPU de consumo: los builds IQ1 (21,20 GB) e IQ2 (23,39 GB) permiten ejecutar el modelo fusionado en equipos con 24 GB de VRAM, útil para desarrolladores que quieren un agente de código sin depender de API externas.
- Servicio de agente compartido en servidor: con el build AD-Q4-Quality (35,92 GB) o AD-Q6_K (53,51 GB) y `llama-server`, se puede exponer un endpoint compatible con el harness Pi para un equipo pequeño, manteniendo el adaptador fusionado y evitando la doble aplicación.
- Evaluación comparativa de políticas de agente: el par adaptador/base con el mismo modelo cuantizado y las mismas herramientas permite medir el efecto aislado del ajuste por RL en un harness concreto, útil para investigación en agentes.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Con adaptador Pi step 070 | Notas |
|---|---:|---:|---|
| UltraTerminal (32 tareas retenidas, 3 semillas, 96 intentos) | 79/96 | 85/96 | Tareas congeladas antes de generar respuestas; revisión de nueve puntos |
| SWE-bench Pro, piloto Open Library (4 tareas) | 4/4 | 4/4 | Ambos superan todas las tareas |
| Tiempo total de agente en el piloto SWE-bench Pro | 41 min 42 s | 27 min 59 s | Reducción del 32,9 % |

El autor advierte que las dos evaluaciones usaron ajustes de razonamiento y presupuestos distintos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del build. Los tamaños en disco van de 21,20 GB (AD-IQ1-Quality) a 53,51 GB (AD-Q6_K); a estos hay que sumar la caché KV del contexto, que no se cuantifica en la información disponible. Con `-c 16384` el margen adicional es apreciable.
- GPU recomendadas: no disponibles de forma explícita. Por tamaño de pesos, los builds IQ1 e IQ2 encajan en GPUs de 24 GB; AD-IQ4_XS y AD-Q4-Quality requieren del orden de 40-48 GB de VRAM; AD-Q6_K requiere GPUs de 80 GB (A100/H100) o reparto entre varias.
- GPU de consumo: sí es viable con los builds IQ1 e IQ2 en tarjetas de 24 GB (por ejemplo, RTX 4090), siempre que el contexto se mantenga moderado. El adaptador LoRA por separado sobre el base sin cuantizar no cabe en consumer GPU.
- Opciones de despliegue: `llama-server` (llama.cpp) con el GGUF fusionado y la opción `--jinja`, como muestra el ejemplo del autor con `-ngl 99 -c 16384`; carga del adaptador LoRA separado mediante PEFT sobre el modelo base. No se documentan recetas para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no se publican tokens por segundo. El único dato de rendimiento temporal es el tiempo total de agente en el piloto SWE-bench Pro (27 min 59 s con adaptador frente a 41 min 42 s con base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-LoRA (step 070) | Adaptador sobre base 35B-A3B | No disponible | 85/96 UltraTerminal; 27 min 59 s en piloto SWE-bench Pro | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Qwen4-35B-A3B (base) | 35B totales / A3B (segun identificador, no verificado) | No disponible | 79/96 UltraTerminal; 41 min 42 s en piloto SWE-bench Pro | Apache 2.0 | Hugging Face; GGUF y MLX 4-bit de Atomic Chat |
| Qwen4-35B-A3B-Uncensored-GGUF | Base 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (Atomic Chat) |

No se dispone de datos de benchmarks de terceros ni de otros adaptadores de agente comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base publicadas por el autor.

## Limitaciones y advertencias

- El adaptador está especializado en el harness del agente Pi: fuera de ese bucle de herramientas su ventaja frente al modelo base no está medida y podría no transferirse.
- Las mejoras reportadas provienen de evaluaciones del propio autor (32 tareas de UltraTerminal y un piloto de 4 tareas de SWE-bench Pro); son muestras pequeñas y con ajustes de razonamiento y presupuestos distintos entre sí, por lo que deben interpretarse con cautela.
- Riesgo de alucinación: no se documenta de forma específica para el adaptador; aplica el comportamiento del modelo base, no disponible en la información.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos fusionados antes de redistribuir.
- En los builds GGUF el adaptador ya está fusionado: cargar además el LoRA por separado aplicaría la actualización dos veces y degradaría el resultado.
- Los builds partidos en dos shards deben mantenerse en el mismo directorio y abrirse desde el shard 00001.
- El repositorio ocupa 204,3 GB; descargar el conjunto completo no es necesario si solo se quiere un build concreto.
- Los tamaños indicados son en disco en GB decimales; el consumo real de memoria depende del contexto, del modo de offload y del backend.
- El recuento de parámetros del adaptador no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparar con modelos fuera de la familia Qwen4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local de Qwen4-35B-A3B: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Builds GGUF del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- MLX 4-bit para Apple silicon: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Variante Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Qwen4 de Atomic Chat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Manifiesto SHA-256 y detalles de los builds: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA/blob/86746bec456cbd620937955a76e72e7c0565cf34/gguf/step-070/index.json
- Repositorio de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- Sitio de Atomic Chat: https://atomic.chat/
