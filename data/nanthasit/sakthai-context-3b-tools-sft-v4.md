# Nanthasit/sakthai-context-3b-tools-sft-v4

## Resumen

SakThai Context 3B Tools SFT v4 es un adaptador QLoRA (4-bit NF4, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto SakThai. Su objetivo es especializar un modelo de 3.000 millones de parámetros en tareas de tool calling (function calling) en inglés, con énfasis en la selección correcta de herramientas, el manejo de casos de irrelevancia (cuando no debe invocarse ninguna herramienta) y la generalización a herramientas no vistas durante el entrenamiento.

El adaptador se entrenó con SFT sobre el dataset sakthai-cycle-suite-v1 (versión 1.6.0), en una única GPU T4 de Kaggle durante 5 horas y 46 minutos, con 2 épocas, secuencia de 1024 tokens y precisión fp16. El autor reporta métricas orientadas a selección de herramientas (90,6% en SakThai Bench v2 y 93,31% en BFCL v3 Non-Live Selection) junto con métricas de ejecución estricta más bajas (34,3% strict y 75,4% AST global), lo que indica que el adaptador es fuerte eligiendo la herramienta adecuada pero más limitado generando argumentos exactos.

Es relevante porque demuestra que un ajuste fino ligero y de bajo coste sobre un modelo de 3B puede alcanzar cifras competitivas en selección de herramientas del Berkeley Function Calling Leaderboard, con una licencia Apache 2.0 permisiva y un tamaño de repositorio de solo 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA/QLoRA (rango 16, 4-bit NF4) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA añade un subconjunto reducido no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; la ventana nativa del modelo base Qwen2.5-3B-Instruct es de 32.768 tokens (no confirmado en la model card) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 (QLoRA); el adaptador se publica en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El ajuste se realizó con QLoRA en precisión 4-bit NF4 con rango 16, usando la librería TRL para SFT. El entrenamiento se llevó a cabo en una sola GPU T4 de Kaggle, en fp16, con batch size 1×16, longitud de secuencia 1024, 2 épocas y tasa de aprendizaje 2e-4.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 (v1.6.0), con configuración "zero-leak" (sin fuga de datos de evaluación) y ponderación ×2 para ejemplos de llamadas paralelas, ×2 para irrelevancia sin herramienta y ×2 para irrelevancia "near-miss". El autor reporta una pérdida de entrenamiento de 0,686, una precisión de tokens en evaluación de 0,918, 0 valores NaN y 0 fugas de datos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de herramientas, llamadas paralelas y manejo de irrelevancia (decidir no invocar ninguna herramienta).
- Generalización a herramientas no vistas durante el entrenamiento (held-out tools).
- Razonamiento multi-paso orientado a la elección y encadenamiento de herramientas.
- Capacidad de seguir instrucciones heredada del modelo base Qwen2.5-3B-Instruct.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistentes de API para agentes: el adaptador puede integrarse como cabecera de decisión en un pipeline de agentes para elegir qué función invocar a partir de una consulta en lenguaje natural, aprovechando su 93,31% en BFCL v3 Non-Live Selection.
- Enrutamiento de consultas en chatbots: usar el modelo para decidir si una consulta requiere llamar a una herramienta o responder directamente, gracias a su métrica de irrelevancia del 73,33% en BFCL v3.
- Automatización de flujos con múltiples herramientas: soporta llamadas paralelas, útil en escenarios donde una misma petición requiere consultar varias APIs a la vez.
- Prototipado en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 3B, puede desplegarse en una GPU consumer o incluso en CPU cuantizado para demos y pruebas internas.
- Evaluación de pipelines de function calling: sirve como referencia ligera para comparar la calidad de selección de herramientas frente a modelos más grandes en pruebas de regresión.
- Integración en sistemas de soporte técnico con catálogo de funciones: el modelo puede mapear peticiones de usuarios a funciones predefinidas (crear ticket, consultar estado, escalar) con un coste de inferencia bajo.
- Generación de llamadas en entornos educativos o de investigación: al ser Apache 2.0 y de pequeño tamaño, es adecuado para experimentos reproducibles sobre ajuste fino de tool calling.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 |
| SakThai Bench v2 | Overall Strict | 34,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 |
| BFCL v3 (n=1240) | Non-Live Selection | 93,31 |
| BFCL v3 (n=1240) | Non-Live AST | 73,81 |
| BFCL v3 (n=1240) | Overall AST | 75,4 |
| BFCL v3 (n=1240) | Irrelevance | 73,33 |

El autor indica mejoras frente a la versión 3b-v3: selección 90,6% (antes 88,6), strict 34,3%, held-out 92,7% (antes 78,0), BFCL overall 90,32 selección / 75,4 AST (antes 88,5 / 73,4) e irrelevancia 73,33% (antes 60,0).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se aplica sobre Qwen2.5-3B-Instruct; en fp16 el modelo base requiere aproximadamente 6-7 GB de VRAM, y en cuantización 4-bit alrededor de 2-3 GB. No se proporcionan cifras oficiales en la model card.
- GPU recomendadas: el entrenamiento se realizó en una T4 de Kaggle (16 GB). Para inferencia son suficientes GPUs consumer como RTX 3060 (12 GB), RTX 4070 o RTX 4090; también A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen2.5, puede servirse con vLLM, TGI o llama.cpp tras fusionar el adaptador y convertir a GGUF; también con Ollama si se publica una versión fusionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v4 | 3B (adaptador sobre Qwen2.5-3B-Instruct) | 1024 en entrenamiento; nativo del base no confirmado | BFCL v3 Selection 93,31 / AST 75,4 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 (según documentación del base) | No especializado; rendimiento BFCL no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos 3B especializados en function calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados de otros adaptadores de tool calling de 3B en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de benchmarks son declaradas por el autor y están marcadas como no verificadas (verified: false).
- La brecha entre selección (90,6-93,31) y strict/AST (34,3-75,4) sugiere que la generación exacta de argumentos puede fallar con frecuencia; conviene validar en producción.
- El modelo está entrenado solo en inglés; no se garantiza un buen rendimiento en otros idiomas.
- La longitud de secuencia de entrenamiento es de 1024 tokens, por lo que el rendimiento en contextos largos no está validado aunque el modelo base soporte más.
- El repositorio contiene un adaptador PEFT, no pesos completos; es necesario cargar el modelo base Qwen2.5-3B-Instruct para usarlo.
- Riesgo de alucinación inherente a modelos de 3B; en tool calling puede invocar herramientas inexistentes o con argumentos incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse también las condiciones del modelo base Qwen2.5-3B-Instruct.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
