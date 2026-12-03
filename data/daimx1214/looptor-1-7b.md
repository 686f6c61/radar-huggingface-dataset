# Daimx1214/looptor-1.7b

## Resumen

LoopTor-1.7B es un ajuste fino mediante LoRA del modelo Qwen3-1.7B en su variante de modo pensamiento (thinking mode), desarrollado por el usuario Daimx1214 en el contexto del Qwen Local Hackathon 2026 (Qwen Pakistan). El objetivo del modelo es corregir un problema concreto y bien documentado de los modelos pequeños con razonamiento extendido: la tendencia a entrar en bucles de pensamiento, re-verificando el mismo paso de forma repetida, cuestionando una respuesta ya correcta o repitiendo frases completas hasta agotar el límite de tokens sin llegar a emitir una respuesta final.

El modelo parte de la arquitectura transformer de Qwen3-1.7B, con 1.720.574.976 parámetros totales, y se distribuye como adaptador LoRA (rango 16, alpha 32) sobre el modelo base, además de en formato GGUF Q4_K_M para su uso directo con Ollama. La ventana de contexto heredada del modelo base es de 32.768 tokens, ampliable, aunque la model card no detalla este dato de forma explícita.

Su relevancia reside en que aborda un fallo práctico muy frecuente en despliegues locales de modelos pequeños: el consumo innecesario de tokens por bucles de razonamiento. Según los resultados publicados por el autor en su propio benchmark LoopBench, el ajuste reduce la tasa de bucles del 0,56 al 0,415 en el conjunto de test y del 0,85 al 0,77 en el conjunto de estrés, al tiempo que mejora ligeramente la precisión y reduce el número de tokens medianos por respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B; no confirmada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; el adaptador LoRA se puede fusionar y cuantizar a otros formatos GGUF |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen3 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en `adapter/`), GGUF (Qwen3-1.7B.Q4_K_M.gguf) |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 1,2 GB |
| Configuracion LoRA | r=16, alpha=32, todas las capas lineales |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen3-1.7B, un transformer decoder-only denso de 1.700 millones de parametros con modo de pensamiento. El entrenamiento se realizo sobre el modelo base cuantizado a 4 bits con Unsloth, con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales, durante 3 epocas con tasa de aprendizaje 2e-4 y calculo de perdida unicamente sobre las respuestas (no sobre los tokens de prompt). Todo el entrenamiento se ejecuto en una GPU T4 gratuita de Kaggle.

El conjunto de datos consta de 1.263 ejemplos construidos mediante un pipeline propio denominado LoopBench, con cuatro componentes: 215 trazas correctas y sin bucles seleccionadas por Best-of-N (muestreo con rechazo sobre el propio modelo base, 600 prompts de entrenamiento, N=6, temperatura 0,8), 700 trazas concisas generadas de forma programatica, 240 ejemplos de recuperacion de bucles y 108 ejemplos de respuesta directa. La innovacion tecnica principal no reside en la arquitectura sino en la estrategia de datos: ensenar al modelo a pensar en proporcion al problema, verificar una sola vez y responder, en lugar de re-derivar cadenas de razonamiento de forma redundante. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con modo de pensamiento (etiquetas think).
- Razonamiento de sentido comun y cadenas de comparacion simples (por ejemplo, relaciones transitivas de altura).
- Razonamiento matematico basico y aritmetico, heredado de Qwen3-1.7B.
- Generacion de codigo, con enmascaramiento de bloques de codigo en la evaluacion de bucles para no penalizar repeticiones legitimas.
- Reduccion de la verbosidad: menor numero de tokens medianos por respuesta (1.170 frente a 1.295 en test).
- Mayor tasa de terminacion: reduce la no-terminacion del 0,10 al 0,045 en test y del 0,52 al 0,39 en estres.
- Despliegue local via Ollama y llama.cpp gracias al GGUF Q4_K_M.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades de agente multi-paso: no documentadas especificamente.

## Casos de uso

- Razonamiento local en portatiles: el modelo corre en CPU (probado en una VM cloud con ~1,5 vCPU y 7 GB de RAM a unos 4 tokens/s) y en cualquier portatil moderno, lo que permite desplegar un modelo de razonamiento sin GPU dedicada.
- Asistentes conversacionales con presupuesto de tokens ajustado: al reducir los bucles y los tokens medianos, encaja en aplicaciones donde el coste por respuesta o el limite de contexto es critico, como chatbots embebidos o edge computing.
- Generacion de codigo en pipelines locales: puede integrarse en flujos de desarrollo que requieran un modelo pequeno para autocompletado o explicacion de codigo, con menor riesgo de repetir bloques hasta agotar el limite.
- Educacion y tutoria automatica: su capacidad para explicar cadenas de comparacion de forma concisa y estructurada (como en el ejemplo de alturas de la model card) lo hace util para generar explicaciones paso a paso sin divagaciones.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/Daimx1214/looptor-1.7b` permite probar el modelo en minutos, adecuado para experimentacion e investigacion sobre tecnicas anti-bucle.
- Evaluacion de tecnicas de mitigacion de bucles: sirve como referencia para investigadores que estudien el fenomeno de repeticion en modelos de razonamiento pequenos, ya que publica resultados crudos (`results/score_base.json` y `results/score_tuned.json`) y el pipeline LoopBench.
- Procesamiento de texto en entornos con recursos limitados: al caber en 7 GB de RAM en cuantizacion Q4_K_M, es viable en contenedores o dispositivos con poca memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor en LoopBench (detector de bucles congelado, prompts no vistos). Definicion de bucle: cualquier 8-grama repetido 3 o mas veces, o cualquier frase de 10 o mas palabras repetida 3 o mas veces, o no terminacion al alcanzar el limite de tokens. Bloques de codigo enmascarados.

| Split | Metrica | Qwen3-1.7B base | LoopTor |
|---|---|---|---|
| Test (n=200) | Tasa de bucles | 0,56 | 0,415 |
| Test (n=200) | Precision | 0,9032 | 0,9355 |
| Test (n=200) | Tokens medianos | 1295 | 1170 |
| Test (n=200) | No terminacion | 0,10 | 0,045 |
| Estres (n=100, trampas de bucle) | Tasa de bucles | 0,85 | 0,77 |
| Estres (n=100) | Precision | 0,2833 | 0,3333 |
| Estres (n=100) | No terminacion | 0,52 | 0,39 |

Ademas, el autor reporta una comprobacion local con Ollama sobre 20 prompts: el modelo base entro en bucle en 9 de 20 casos frente a 8 de 20 del ajustado, con tokens medianos de 1605 frente a 1328. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa aproximadamente 1,1 GB; con overhead de contexto, cabe en menos de 2 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Ollama (recomendado por el autor), llama.cpp, y cualquier runtime compatible con GGUF; el adaptador LoRA en safetensors permite fusion con el modelo base para usar vLLM o TGI.
- Latencia y throughput estimados: aproximadamente 4 tokens/s en CPU (AMD EPYC compartido, ~1,5 vCPU, 7 GB RAM); en GPU consumer se espera un throughput muy superior, aunque el autor no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopTor-1.7B | 1,72 B | 32.768 (heredado) | Anti-bucle sobre Qwen3-1.7B | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-1.7B (base) | 1,72 B | 32.768 | Razonamiento general | Apache 2.0 | Hugging Face, Ollama |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 (aprox.) | Razonamiento destilado | MIT | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Instrucciones generales | Llama 3.2 Community | Hugging Face |

La comparacion con alternativas se limita a datos de parametros y contexto; no hay resultados de benchmarks comunes publicados en la informacion disponible que permitan una comparacion cuantitativa directa con DeepSeek-R1-Distill-Qwen-1.5B o Llama-3.2-1B-Instruct. La ventaja diferencial de LoopTor es especifica: la mitigacion de bucles de razonamiento, no el rendimiento general.

## Limitaciones y advertencias

- Idioma: la model card declara soporte unicamente de ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior al del modelo base.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base y de los datos de entrenamiento (1.263 ejemplos generados por el propio modelo y de forma programatica).
- Alucinacion: no se han publicado metricas de factualidad; el ajuste prioriza concision y terminacion, lo que podria aumentar la confianza en respuestas incorrectas en dominios especializados.
- Precision en escenarios adversos: en el conjunto de estres la precision es de solo 0,3333 (frente a 0,2833 del base), lo que indica un rendimiento bajo en prompts disenados como trampas de bucle.
- Evaluacion limitada: los benchmarks son propios (LoopBench) y no han sido replicados de forma independiente; el detector de bucles es una heuristica basada en n-gramas.
- Contexto: la longitud de 32.768 tokens se asume del modelo base, pero no se confirma en la model card; el ajuste se realizo con ejemplos cortos, por lo que el comportamiento en contextos largos no esta validado.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Madurez: modelo creado en noviembre de 2026, con 152 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion por terceros.
- Formato: el adaptador LoRA requiere fusionarse con el modelo base para su uso en runtimes que no soporten adaptadores; el GGUF publicado esta en Q4_K_M, sin otras cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daimx1214/looptor-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Resultados crudos: `results/score_base.json` y `results/score_tuned.json` (incluidos en el repositorio del modelo)
- Ejemplo completo de comparacion: `results/pair-test-017/base.json` y `results/pair-test-017/tuned.json` (incluidos en el repositorio del modelo)
- Repositorio del proyecto LoopBench: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
