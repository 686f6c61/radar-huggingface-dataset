# Nanthasit/sakthai-context-3b-tools-sft-v3

## Resumen

SakThai Context 3B Tools SFT v3 es un adaptador LoRA (QLoRA, 4-bit NF4, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct por el autor Nanthasit, dentro de la serie de experimentos "SakThai" orientados a mejorar la capacidad de tool calling en modelos de 3.000 millones de parametros. El modelo resuelve el problema de la precision en la generacion de argumentos y la seleccion de herramientas en escenarios de function calling, un punto debil habitual en modelos pequenos cuando se despliegan en pipelines de agentes.

La relevancia de esta version (v3) radica en que explora si un mayor numero de epocas de entrenamiento (3 frente a las 2 de la v2) mejora la precision de argumentos en un modelo de 3B, manteniendo un entrenamiento "zero-leak" sobre el dataset sakthai-cycle-suite-v1 v1.4.0 en ingles. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en entornos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA/QLoRA (4-bit NF4, rango 16) |
| Parametros totales | ~3.000 millones en el modelo base; el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el conteo exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (secuencia de entrenamiento); el contexto nativo del modelo base Qwen2.5-3B-Instruct no se especifica en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador resultante puede combinarse con cuantizaciones del modelo base (GGUF, AWQ, GPTQ) no especificadas en la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 16 entrenado mediante QLoRA (cuantizacion 4-bit NF4) sobre Qwen/Qwen2.5-3B-Instruct. El entrenamiento se realizo en una GPU Kaggle T4 durante 3 epocas (frente a las 2 epocas de la version v2), con un tamano de batch de 1x16 (batch efectivo 16), longitud de secuencia de 1024 tokens y tasa de aprendizaje de 2e-4. Se utilizo la libreria TRL para el SFT (supervised fine-tuning) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en ingles y con un diseno "zero-leak" que evita la filtracion de datos de evaluacion en el conjunto de entrenamiento.

La innovacion tecnica principal es metodologica: el experimento mide el efecto del numero de epocas sobre la precision de argumentos (argument accuracy) en un modelo de 3B, un regimen donde el sobreajuste y la degradacion de la capacidad de seleccion de herramientas son riesgos frecuentes. El adaptador se distribuye como pesos PEFT separados del modelo base, lo que permite aplicarlo sobre distintas cuantizaciones de Qwen2.5-3B-Instruct sin necesidad de reentrenar.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: seleccion de herramientas y generacion de argumentos en formato estructurado.
- Razonamiento multi-paso orientado a agentes (soporte de cadenas de llamadas a herramientas).
- Capacidad de generalizacion a herramientas no vistas durante el entrenamiento (held-out tools).
- Integracion con el ecosistema PEFT/TRL para carga y fusion del adaptador.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede seleccionar la herramienta adecuada y construir los argumentos en JSON para orquestadores tipo LangChain o LlamaIndex, aprovechando su rendimiento en seleccion de herramientas (94,44 en BFCL v3 Non-Live Selection).
- Asistentes de atencion al cliente con integracion de APIs: el modelo gestiona conversaciones multi-turno y decide cuando invocar funciones externas (consultas de pedidos, cambios de reserva) en entornos con recursos limitados.
- Pipelines de CI/CD para validacion de codigo: el modelo puede actuar como componente de un agente que invoca herramientas de linting, tests o despliegue mediante function calling, con un coste de inferencia bajo al ejecutarse sobre un modelo de 3B.
- Prototipado rapido de agentes en GPU de consumo: al ser un adaptador sobre un modelo de 3B, puede desplegarse en una RTX 4090 o incluso en GPUs con 8-12 GB de VRAM usando cuantizacion, lo que lo hace adecuado para entornos de desarrollo.
- Evaluacion de estrategias de fine-tuning: sirve como referencia para investigadores que comparan el efecto del numero de epocas y del rango LoRA en tareas de tool calling con modelos pequenos.
- Enrutamiento de consultas a herramientas internas: en un sistema de microservicios, el modelo puede clasificar la intencion del usuario y emitir la llamada a la API correspondiente con los parametros extraidos del texto.
- Generacion de llamadas a funciones en asistentes de voz o chat: su tamano reducido permite baja latencia en despliegues con vLLM o llama.cpp, aunque la model card no reporta metricas de latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,6 |
| SakThai Bench v2 | Overall Strict | 34,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 94,44 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 74,31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 73,39 |

La brecha entre Overall Selection (88,6) y Overall Strict (34,7) en SakThai Bench v2 indica que el modelo selecciona correctamente la herramienta con frecuencia, pero la exactitud estricta de los argumentos es considerablemente menor, lo que sugiere margen de mejora en la generacion precisa de parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4-bit (Q4_K_M) para el modelo base de 3B, mas el pequeno overhead del adaptador LoRA; en FP16 el modelo base requiere alrededor de 6-7 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para cuantizacion 4-bit (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para despliegues de mayor throughput o inferencia en FP16/BF16.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas usando cuantizacion; en FP16 requiere al menos 8 GB (RTX 3070/4060 Ti o superiores).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con PEFT. El adaptador debe fusionarse con el modelo base o cargarse dinamicamente con la libreria peft.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v3 | ~3B (adaptador LoRA) | 1024 en entrenamiento | Tool calling en ingles | Apache 2.0 | Hugging Face (Nanthasit) |
| Qwen2.5-3B-Instruct (base) | 3B | Contexto nativo de Qwen2.5 (no especificado en la ficha) | Instrucciones generales | Apache 2.0 | Hugging Face (Qwen) |
| SakThai Context 3B Tools SFT v2 | ~3B (adaptador LoRA) | 1024 en entrenamiento | Tool calling, 2 epocas | Apache 2.0 | Hugging Face (Nanthasit) |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se han publicado datos de benchmarks para la v2 ni para el modelo base en esta ficha, por lo que no es posible establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas, incluido el castellano, no esta evaluado y probablemente sea inferior.
- La exactitud estricta de argumentos (Overall Strict = 34,7) es baja, lo que implica riesgo de errores en los parametros de las llamadas a herramientas en produccion; se recomienda validacion adicional de argumentos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El contexto de entrenamiento es de 1024 tokens; secuencias mas largas pueden degradar el rendimiento aunque el modelo base soporte ventanas mayores.
- Al ser un adaptador LoRA, requiere el modelo base Qwen2.5-3B-Instruct y la libreria peft para su uso; no es un modelo autonomo.
- Riesgo de alucinacion en la seleccion de herramientas cuando la consulta del usuario es ambigua o cuando las herramientas disponibles no cubren la intencion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe respetarse.
- No se han publicado metricas de latencia, throughput ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
