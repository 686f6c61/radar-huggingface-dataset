# GQY520/PiAlign-Qwen3.5-9B-OPD-LoRA

## Resumen

PiAlign-Qwen3.5-9B-OPD-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario GQY520 sobre el modelo base Qwen/Qwen3.5-9B. Su propósito es convertir al modelo base en un agente capaz de usar herramientas (tool-use) en el entorno simulado AppWorld, mediante un proceso de destilación on-policy (OPD) en el que un modelo profesor de mayor tamaño (Qwen3.8-27B) puntúa los tokens muestreados por el estudiante.

El adaptador contiene 12.582.912 parámetros entrenables distribuidos en 192 tensores FP32 (50.359.544 bytes), con rango 8, alpha 16 y proyecciones gate, up y down de las capas MLP en las 32 capas del lenguaje. Se publica bajo licencia Apache-2.0 y está orientado exclusivamente a inglés.

Su relevancia radica en que demuestra una mejora medible en tareas de agente con estado: según los resultados autopublicados por el autor, el adaptador eleva la tasa de éxito en AppWorld Test Normal del 58,33% al 80,36% y en Test Challenge del 30,46% al 45,56%, reduciendo además las peticiones al modelo un 29,4%. Se trata, no obstante, de resultados de investigación autoevaluados y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-9B (32 capas de lenguaje, proyecciones MLP gate/up/down) |
| Parametros totales | 12.582.912 parámetros entrenables en el adaptador (el modelo base Qwen3.5-9B se distribuye por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de evaluación del agente |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP32; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), 192 tensores FP32, 50.359.544 bytes |
| Rango LoRA / alpha | 8 / 16 |
| Modelo base | Qwen/Qwen3.5-9B (revisión c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Librería | PEFT (probado con Transformers 5.16.1, PEFT 0.20.0, PyTorch 2.13.0) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer de 9.000 millones de parámetros, modificando únicamente las proyecciones MLP (gate, up y down) de las 32 capas de lenguaje mediante LoRA de rango 8 y alpha 16. Los pesos base y el checkpoint posterior de outcome-RL quedan excluidos de esta publicación.

El entrenamiento consistió en destilación on-policy: el estudiante generó 1.120 rollouts sobre 90 tareas de entrenamiento de AppWorld (32 por actualización), y el profesor Qwen3.8-27B puntuó los tokens exactos muestreados. La ventaja se calculó como la log-probabilidad del profesor menos la log-probabilidad antigua recomputada del estudiante, con un peso de importancia old-to-serving limitado a 2. Cada lote aplicó un paso de AdamW con tasa 1,5e-4, weight decay cero y recorte de norma de gradiente a 1. Solo se optimizaron las continuaciones muestreadas y se detuvo el entrenamiento mediante una sonda fija de KL de acción. Esta publicación corresponde al checkpoint b35, tras 35 actualizaciones de OPD.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3.5-9B.
- Uso de herramientas (tool calling) en el entorno simulado AppWorld, con tres herramientas del agente Pi 0.84.4.
- Razonamiento multi-paso con estado: el agente mantiene estado a lo largo de hasta 50 turnos por tarea.
- Modo thinking habilitado durante la evaluación (se puede desactivar con `enable_thinking=False`).
- Gestión de contexto largo: ventana de 32.768 tokens con presupuesto total de generación de 32.768 tokens y 8.192 tokens por petición.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Investigación en destilación on-policy: el adaptador sirve como caso de estudio reproducible de OPD con profesor de mayor tamaño, útil para comparar técnicas de alineación de agentes en entornos simulados.
- Evaluación de agentes con estado en AppWorld: permite reproducir el harness Pi 0.84.4 y medir TGC y SGC sobre las divisiones Normal y Challenge del benchmark.
- Automatización de flujos con APIs simuladas: el adaptador está entrenado para encadenar llamadas a herramientas con estado persistente, adecuado para prototipar agentes que gestionan cuentas, pedidos o reservas en entornos de prueba.
- Reducción de coste de inferencia en agentes: según los datos del autor, el adaptador reduce las peticiones al modelo un 29,4% y los tokens generados un 14,3% frente al base, lo que lo hace útil para pipelines donde el coste por tarea es crítico.
- Punto de partida para ajuste posterior: al ser un LoRA ligero (0,1 GB) sobre un modelo base público, es sencillo de combinar o continuar entrenando con RL de resultado u otras señales.
- Docencia y experimentación con PEFT: el ejemplo de carga con Transformers 5.16.1 y PEFT 0.20.0 sirve como plantilla para adaptadores LoRA sobre modelos Qwen3.5.
- Análisis de regresiones en agentes: el autor documenta 125 tareas resueltas que el base fallaba y 25 regresiones, lo que permite estudiar qué tipos de tarea empeoran tras la destilación.

## Benchmarks y rendimiento

Resultados autopublicados en AppWorld 0.2.0 con el harness Pi 0.84.4 (contexto de 32.768 tokens, 50 turnos, 1.800 s por tarea):

| AppWorld 0.2.0 | Qwen3.5-9B TGC | + PiAlign TGC | Cambio en pp (IC 95%) | Base → adaptador SGC |
|---|---:|---:|---:|---:|
| Test Normal | 98/168 (58,33%) | 135/168 (80,36%) | +22,02 [12,50; 31,55] | 37,50% → 69,64% |
| Test Challenge | 127/417 (30,46%) | 190/417 (45,56%) | +15,11 [10,31; 20,14] | 15,11% → 30,22% |

TGC es la fracción de tareas superadas por el evaluador oficial; SGC cuenta escenarios en los que pasan las tres tareas. Los intervalos usan 20.000 remuestreos bootstrap pareados sobre escenarios completos. En total, sobre 585 tareas, el adaptador resolvió 125 tareas previamente falladas y regresó en 25. Las peticiones al modelo bajaron de 19.413 a 13.701 (−29,4%) y los tokens generados de 9.209.540 a 7.893.034 (−14,3%). No se midió una mejora de latencia en tiempo real bajo condiciones controladas.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo marca el modelo base Qwen3.5-9B en bfloat16, que requiere aproximadamente 18 GB de VRAM solo para pesos, más memoria para el contexto de 32.768 tokens y el estado del agente.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para ejecutar el harness completo con contexto de 32.768 tokens; en consumer, una RTX 4090 (24 GB) puede cargar el base en bfloat16 pero con margen ajustado para contexto largo.
- Para GPUs con menos VRAM, usar cuantización del modelo base (GGUF/4-bit) y cargar el adaptador LoRA encima, aunque el autor no documenta esta combinación.
- Opciones de despliegue: Transformers 5.16.1 + PEFT 0.20.0 + accelerate 1.13.0 + safetensors, tal como indica la model card. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo reporta recuentos de peticiones y tokens, no tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiAlign-Qwen3.5-9B-OPD-LoRA | 12,58 M entrenables sobre base de 9 B | 32.768 tokens (evaluación) | Adaptador LoRA para tool-use en AppWorld | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen3.5-9B (base) | 9 B | No disponible en la información | Modelo generalista | No disponible en la información | Hugging Face |
| Qwen3.8-27B | 27 B | No disponible en la información | Profesor usado en la destilación OPD | No disponible en la información | Hugging Face |

No se dispone de datos comparativos con otros adaptadores de agentes o modelos de tool-use de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Resultados autoevaluados por el autor, sin validación independiente ni posición en leaderboard oficial.
- Exposición previa a Test: el desarrollo temprano incluyó inspección de fallos del base en Test bajo un protocolo anterior, por lo que las divisiones Test no pueden considerarse holdouts intactos.
- El agente todavía falla 227 de 417 tareas Challenge.
- Un seguimiento con RL binario de resultado mejoró Dev pero solo resolvió dos tareas Test más y perdió nueve tareas Normal netas; ninguna división mostró mejora fiable sobre b35 en los intervalos pareados.
- Los resultados dependen de las herramientas, los prompts y el entorno con estado de AppWorld; la transferencia a otros benchmarks de agentes y a chat general no está medida.
- Entrenado solo en inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación en llamadas a herramientas y acciones generadas: no ejecutar acciones generadas contra cuentas reales; usar entornos desechables sin credenciales ni efectos externos.
- Licencia Apache-2.0 cubre solo el material original publicado; el modelo base, el profesor, las dependencias del harness y el benchmark AppWorld mantienen sus propios términos. AppWorld tiene reglas de redistribución específicas.
- El repositorio no incluye tareas del benchmark, soluciones de referencia, documentación de API, casos de prueba, texto de rollouts ni trazas de tokens; mantener los logs locales en privado.
- Requiere versiones concretas de librerías (Transformers 5.16.1, PEFT 0.20.0, PyTorch 2.13.0) y una revisión fijada del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/GQY520/PiAlign-Qwen3.5-9B-OPD-LoRA
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Profesor Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- AppWorld (repositorio): https://github.com/StonyBrookNLP/appworld/tree/1774957a1ac2222ddd17ffc8c21c1e34136b4606
- Reglas de licencia de AppWorld: https://github.com/StonyBrookNLP/appworld#lock_with_ink_pen-license
