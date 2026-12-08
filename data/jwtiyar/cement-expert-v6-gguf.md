# jwtiyar/cement-expert-v6-gguf

## Resumen

cement-expert-v6-gguf es un modelo de lenguaje especializado en ingenieria del cemento, desarrollado por el usuario jwtiyar como proyecto personal de entrenamiento y ajuste fino. Se construye sobre Qwen3-8B mediante un proceso de dos etapas que combina QLoRA SFT de 4 bits y GRPO (optimizacion de politica con recompensas deterministas), y se distribuye en formato GGUF cuantizado Q4_K_M para su ejecucion local con Ollama. El modelo aborda la resolucion de problemas de quimica del cemento, calculos de mezclas crudas y control de calidad de laboratorio (Lab-QC).

El modelo cuenta con 8.190.735.360 parametros totales y se apoya en herramientas externas deterministas (physics.py, cement_router.py con RAG BM25 y tablas de estandares ASTM/BS EN) para tareas de calculo quimico. Destaca en la deteccion de anomalias de laboratorio y en la generacion de JSON estructurado para invocar herramientas de calculo, con resultados declarados de 76,0% de exactitud y F1 de 0,842 en deteccion de anomalias Lab-QC, y 100% de validez JSON en la suite de herramientas matematicas.

Es relevante por demostrar hasta donde puede llegar un modelo compacto de 8B ejecutable en local cuando se combina con verificacion quimica determinista y recuperacion de conocimiento, evitando entrenar sobre datos de planta reales que contenian derivas de medicion y fisica inconsistente. La licencia es Apache 2.0 y el idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con num_ctx=8192) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo cement-expert-v6-qwen3-8b.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, una arquitectura transformer densa de 8B parametros. El entrenamiento se realizo en dos etapas sobre la variante unsloth/Qwen3-8B-unsloth-bnb-4bit, ejecutado en Kaggle con GPU T4 x2. La primera etapa consistio en SFT con QLoRA de 4 bits; la segunda aplico GRPO con recompensas deterministas calculadas por physics.py, lo que permite optimizar la politica del modelo hacia respuestas quimicamente correctas.

Los datos de entrenamiento se generaron de forma sintetica y verificada matematicamente a partir de la base de conocimiento de libros de texto, estandares y manuales (carpeta cement_app/knowledge_base/), excluyendo explicitamente los datos reales de planta (ALL_CEMENT_DATA.csv, latest_daily_results.txt, rag_index.pkl). Cada ejemplo de LSF, SM, AM, fases de Bogue, fase liquida de Lea & Parker y resolucion de mezclas crudas 4x4 se computa de forma determinista mediante el modulo cement_llm_trainer.physics. El modelo se exporto posteriormente a GGUF Q4_K_M para su uso con Ollama.

## Capacidades

- Generacion de texto especializada en ingenieria del cemento y quimica de clinker.
- Deteccion de anomalias de control de calidad en laboratorio: inversiones de resistencia (2D >= 28D), balances de masa de oxidos imposibles, fases de Bogue negativas y contradicciones entre Blaine y residuo en tamiz de 80 micras.
- Invocacion de herramientas con salida JSON estructurada para calculos de LSF, SM, AM, fases de Bogue, fase liquida y resolucion de mezclas crudas 4x4.
- Razonamiento matematico verificado mediante recompensas deterministas (GRPO).
- Capacidad de abstenerse en trampas de RAG (4/4 en pruebas de abstencion).
- Sin fugas de etiquetas think (0 detectadas) y sin bucles de repeticion.
- Soporte de modo no-thinking mediante el parametro think: false en la API de Ollama.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Control de calidad de laboratorio en planta de cemento: el modelo analiza resultados de ensayos y detecta anomalias fisicamente imposibles (por ejemplo, resistencias a 2 dias superiores a las de 28 dias), con una exactitud declarada del 76% y F1 de 0,842.
- Calculo de modulos quimicos del clinker: mediante invocacion de physics.py con JSON estructurado, calcula LSF, SM, AM y fases de Bogue a partir de la composicion de oxidos, con 92,8% de exactitud de campos.
- Resolucion de mezclas crudas: genera payloads JSON para el solver rawmix_solve de 4 materiales, requiriendo num_predict de 1024 y formato JSON compacto para evitar truncamiento.
- Asistente de consulta tecnica con RAG: combinado con cement_router.py, responde preguntas de libros de texto y estandares ASTM/BS EN con 91,7% de aprobacion binaria y 100% de exactitud quimica declarada.
- Auditoria de datos historicos de planta: el modelo puede senalar contradicciones en registros de laboratorio (Blaine alto con residuo grueso y resistencia baja) sin haber sido entrenado con esos datos.
- Integracion en pipelines de automatizacion via Ollama HTTP API: con think: false, format: json y num_predict: 1024, permite extraer datos estructurados de informes de laboratorio de forma programatica.
- Diagnostico de problemas de proceso: responde a preguntas abiertas de troubleshooting de proceso cuando se apoya en el enrutador con recuperacion BM25.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Suite / metrica | Resultado v6 | Referencia v5 |
|---|---|---|
| Suite 3 - Tool-Math JSON Validity | 100% | 75% (antes de ajustes de API) |
| Suite 3 - Tool-Math Exact Field Accuracy | 92,8% (167/180) | 71,1% |
| Suite 3 - Exact all-pass | 16/20 | 13/20 |
| Suite 4 - Lab-QC Anomaly Detection | 76,0% | 72,0% |
| Suite 4 - Lab-QC F1 | 0,842 | no disponible |
| Estabilidad y seguridad | 8/8 | no disponible |
| RAG abstention traps | 4/4 | no disponible |
| Closed-book Q&A (con cement_router.py) | 91,7% pass binario | no disponible |

Nota: los resultados de la Suite 3 mejoraron de 75% a 100% en validez JSON y de 71,1% a 92,8% en exactitud de campos unicamente aplicando think: false, format: json y num_predict: 1024, sin reentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB con la cuantizacion Q4_K_M (tamano del archivo indicado en la model card).
- GPU recomendadas: el modelo se entreno en Kaggle GPU T4 x2; para inferencia basta una GPU consumer con al menos 6 GB de VRAM.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: Ollama (registry jwtiyar/cement-expert:v6), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.
- Configuracion recomendada de API: think: false, format: json, num_predict: 1024, num_ctx: 8192, temperature: 0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cement-expert-v6-gguf | 8,19B | no disponible | Ingenieria del cemento, Lab-QC | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-8B (base) | 8B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| cement-expert v5 | no disponible | no disponible | Ingenieria del cemento | Apache 2.0 | Ollama |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en cemento en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto personal de hobby: no es un modelo validado para produccion industrial critica.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- Idioma limitado al ingles; no se declara soporte de castellano.
- El modo thinking de Qwen3 debe desactivarse explicitamente (think: false); de lo contrario, el contenido puede devolverse vacio mientras los tokens se consumen en el bloque de razonamiento.
- Para extraccion de herramientas se requiere decodificacion JSON restringida y num_predict de 1024; sin estas opciones la validez JSON cae al 75%.
- Riesgo de alucinacion en preguntas abiertas de libros de texto o estandares si no se usa cement_router.py con RAG.
- El modelo depende de herramientas externas deterministas (physics.py, cement_router.py) para garantizar exactitud quimica; su uso aislado no ofrece las mismas garantias.
- Entrenado exclusivamente con datos sinteticos verificados; puede no generalizar a la variabilidad real de datos de planta.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de idoneidad para aplicaciones reguladas.

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/cement-expert-v6-gguf
- Ollama Registry: https://ollama.com/jwtiyar/cement-expert:v6
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante de entrenamiento: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
