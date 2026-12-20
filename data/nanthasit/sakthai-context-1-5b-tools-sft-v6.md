# Nanthasit/sakthai-context-1.5b-tools-sft-v6

## Resumen

SakThai Context 1.5B Tools SFT v6 es un adaptador LoRA (QLoRA, 4-bit NF4, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct por el usuario Nanthasit (House of Sak). Su objetivo es especializar un modelo pequeño de 1,5B parámetros en tool calling fiable, con énfasis en reducir llamadas a funciones alucinadas cuando el usuario hace una petición que no requiere herramienta (irrelevancia). El adaptador se distribuye en formato PEFT/safetensors y requiere cargar el modelo base para su uso.

La versión v6 se entrena con el dataset `sakthai-cycle-suite-v1` v1.6.0 e incorpora una novedad respecto a v5: 600 filas de `irrelevance_near_miss` (dominio tentador con función disponible pero donde el asistente debe responder en texto) duplicadas, además de una pista no-tool a ×2. El entrenamiento se realizó en una única GPU T4 de Kaggle, en fp16, batch 1×16, secuencia 1024, 2 épocas y LR 2e-4, con 3 h 09 min de cómputo, train_loss 0.727 y precisión de tokens en evaluación de 0.909.

Es relevante porque demuestra que un ajuste LoRA de bajo coste sobre un modelo de 1,5B puede alcanzar cifras competitivas en selección de herramientas del BFCL v3 (88,81 % en Non-Live Selection) y mejorar de forma notable la tasa de irrelevancia (70,42 % frente a 59,6 % en v5), un punto crítico en agentes y asistentes con herramientas expuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit NF4, r=16) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct); adaptador LoRA adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (pesos PEFT) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA en precisión 4-bit NF4 sobre Qwen/Qwen2.5-1.5B-Instruct. El entrenamiento se llevó a cabo con TRL (SFT) en una sola GPU T4 de Kaggle, en fp16, con batch 1×16, longitud de secuencia 1024, 2 épocas, learning rate 2e-4 y ejecución en paralelo ×2. El dataset utilizado es `Nanthasit/sakthai-cycle-suite-v1` en su versión v1.6.0 (tag `v1.6.0`), etiquetado como "zero-leak".

Respecto a la versión anterior (v5), v6 añade 600 filas de `irrelevance_near_miss` duplicadas (×2): casos en los que existe una función del dominio que resulta tentadora, pero la respuesta correcta es texto sin llamada a herramienta. También incluye la pista no-tool a ×2. El entrenamiento terminó con train_loss 0.727, precisión de tokens en evaluación de 0.909, 0 valores NaN y 0 fugas de datos declaradas.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de función y generación de argumentos en formato estructurado.
- Manejo de irrelevancia: responder en texto cuando no procede llamar a una herramienta, incluso si hay funciones del dominio disponibles (near-miss).
- Razonamiento multi-paso orientado a agentes con herramientas expuestas.
- Capacidad de generalización a herramientas no vistas durante el entrenamiento (held-out tools).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes de atención al cliente con catálogo de funciones: el modelo decide si debe invocar una función (consulta de pedido, cambio de dirección) o responder en texto, con una tasa de irrelevancia del 70,42 % en BFCL v3 que reduce llamadas espurias.
- Agentes de automatización de tareas internas: integrado en pipelines donde el modelo selecciona entre decenas de herramientas (APIs internas, consultas a bases de datos) con una precisión de selección del 88,81 % en BFCL v3 Non-Live Selection.
- Enrutado de intenciones en backends de chat: usar el modelo como clasificador/selector previo que decide si la petición requiere herramienta o respuesta directa, aprovechando su bajo coste de inferencia (1,5B).
- Prototipado rápido de agentes en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 1,5B, puede desplegarse en GPUs de consumo o incluso CPU con cuantización, útil para validar flujos de tool calling antes de escalar a modelos mayores.
- Evaluación de robustez ante herramientas tentadoras: el ajuste con datos near-miss lo hace adecuado para entornos donde el catálogo de funciones es amplio y el riesgo de llamadas alucinadas es alto (por ejemplo, asistentes financieros o de reservas).
- Generación de llamadas a funciones en asistentes de desarrollo: puede integrarse como componente de selección de herramientas en copilotos o bots de soporte técnico que exponen funciones de consulta de documentación o ejecución de comandos.
- Filtrado de peticiones fuera de dominio en sistemas multiagente: usar la métrica de irrelevancia como criterio de derivación a un humano o a otro agente cuando el modelo detecta que ninguna herramienta aplica.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,8 |
| SakThai Bench v2 | Overall Strict | 31,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 82,9 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 88,81 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 57,81 |
| BFCL v3 (n=1240) | Overall AST (micro) | 62,02 |
| BFCL v3 (n=1240) | Irrelevance (selection) | 70,42 |

Comparación con versiones previas declarada en la model card: BFCL irrelevance pasa de 59,6 % (v5) y 55,8 % (v3) a 70,42 % (v6); BFCL overall micro 86,9 sel / 62,0 AST (v3: 85,3 / 61,7); bench sel 88,8 % (v3: 90,2), strict 31,0 %, held 82,9 %, BFCL non-live macro 88,81/57,81 (v3: 90,9/61,4).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de ~0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB de VRAM. Con cuantización 4-bit el conjunto puede caber en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para fp16; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes. El entrenamiento se realizó en una T4 de Kaggle.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM; también es viable en CPU con cuantización GGUF si se fusiona el adaptador con el base.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador LoRA con el modelo base y, opcionalmente, convertir a GGUF. El adaptador PEFT puede cargarse directamente con la librería `peft` de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B Tools SFT v6 | 1,5B (adaptador LoRA sobre Qwen2.5-1.5B-Instruct) | No disponible (heredado del base) | Tool calling en inglés, énfasis en irrelevancia | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | Instrucciones generales, tool calling básico | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v5 | 1,5B (adaptador LoRA) | No disponible | Tool calling, sin datos near-miss | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v3 | 1,5B (adaptador LoRA) | No disponible | Tool calling, versión anterior | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo las cifras de versiones previas del propio SakThai citadas en la model card.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`); conviene reproducirlas antes de usarlas en decisiones de producción.
- Overall Strict de 31,0 en SakThai Bench v2: la precisión estricta (formato exacto de llamada) es baja comparada con la selección (88,8), lo que sugiere fragilidad en la generación exacta de argumentos.
- Tasa de irrelevancia del 70,42 % implica que aproximadamente un 30 % de los casos near-miss aún pueden producir llamadas incorrectas; en producción conviene añadir validación adicional.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autocontenido.
- El modelo base Qwen2.5-1.5B-Instruct tiene un tamaño reducido, por lo que su capacidad de razonamiento complejo y de seguir instrucciones largas es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación en argumentos de funciones y en respuestas de texto libre, inherente a modelos de 1,5B.
- No se declaran evaluaciones de sesgo, seguridad ni robustez frente a prompt injection.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base (Apache 2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
