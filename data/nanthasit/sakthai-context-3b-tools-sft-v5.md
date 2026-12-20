# Nanthasit/sakthai-context-3b-tools-sft-v5

## Resumen

SakThai Context 3B Tools SFT v5 es un adaptador LoRA (concretamente QLoRA en 4 bits NF4, rango 16) publicado por el usuario Nanthasit sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su proposito es especializar ese modelo de 3.000 millones de parametros en tareas de tool calling y function calling en ingles, con enfasis en la gestion de peticiones que no requieren invocar ninguna herramienta ("irrelevance") y en casos limite ("near-miss") donde el modelo debe abstenerse de llamar a una funcion.

El adaptador se entrena con la libreria PEFT y TRL mediante SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (version 1.7.0), en una unica GPU T4 de Kaggle, con precision fp16, batch 1x16, secuencia de 1024 tokens, 2 epocas y learning rate 2e-4. Segun la model card, el experimento busca mejorar la puntuacion de irrelevancia en BFCL (previamente en 60,0% en la version 3b-v3) y convertir esta variante en la nueva referencia del proyecto SakThai.

Es relevante ahora porque los modelos pequenos de 3B con tool calling fiable son atractivos para despliegues en produccion con costes bajos, y el enfoque "zero-leak" del dataset apunta a evitar que el modelo invoque herramientas cuando no debe, un fallo frecuente en asistentes con acceso a funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (r16, 4-bit NF4) sobre Qwen2.5-3B-Instruct (transformer decoder-only) |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; contexto nativo del base Qwen2.5-3B-Instruct no indicado en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (libreria peft); formato exacto de ficheros no disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 entrenado en precision 4-bit NF4 sobre el modelo base Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento se realizo con TRL y PEFT en una sola GPU T4 de Kaggle, en fp16, con batch de 1x16, longitud de secuencia 1024, learning rate 2e-4 y 2 epocas, igualando la configuracion del baseline 3b-v2.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 en su version 1.7.0, descrito como "EN-only" y "zero-leak". La configuracion incluye repeticiones ponderadas de ciertos tipos de ejemplo: "parallel ×2", "irrelevance_no_tool ×2" e "irrelevance_near_miss ×2". La hipotesis declarada por el autor es que la pista de near-miss eleva la puntuacion de irrelevancia en BFCL a 3B (que estaba en 60,0% en la version 3b-v3) y mejora el BFCL global. No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen2.5-3B-Instruct.
- Tool calling y function calling: el adaptador esta especializado en decidir cuando invocar una herramienta y cuando no.
- Gestion de "irrelevance": abstenerse de llamar a funciones ante peticiones que no las requieren.
- Gestion de "near-miss": casos limite donde la peticion se parece a una que requiere herramienta pero no lo hace.
- Soporte de llamadas en paralelo ("parallel ×2" en el dataset de entrenamiento).
- Razonamiento multilingue: no disponible; el adaptador esta entrenado solo en ingles.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de atencion al cliente con acceso a funciones: el adaptador puede decidir si una consulta del usuario requiere invocar una herramienta (por ejemplo, consultar un pedido) o responder directamente, reduciendo llamadas innecesarias gracias al entrenamiento especifico en irrelevancia.
- Agentes conversacionales con varias herramientas: el soporte de llamadas en paralelo permite resolver peticiones que requieren consultar dos APIs a la vez, algo comun en asistentes de calendario, correo o reservas.
- Enrutadores de intencion en pipelines RAG: antes de lanzar una busqueda o una llamada a API, el modelo puede clasificar si la peticion realmente necesita herramienta o es una pregunta conversacional, evitando costes y latencias innecesarias.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede servirse en GPU de consumo o incluso CPU cuantizado, adecuado para prototipos y entornos de desarrollo con presupuesto reducido.
- Evaluacion de fiabilidad en tool calling: util como modelo de referencia para comparar tecnicas de entrenamiento (near-miss, zero-leak) en el proyecto SakThai y en investigacion sobre alucinacion de llamadas a funciones.
- Chatbots de dominio cerrado en ingles: el modelo base Qwen2.5-3B-Instruct ofrece generacion de texto general, y el adaptador anade control sobre cuando usar herramientas, util en asistentes internos de empresa con un conjunto pequeno de funciones.

## Benchmarks y rendimiento

La model card menciona una puntuacion previa de 60,0% en BFCL irrelevance para la version 3b-v3 y declara como hipotesis que esta version v5 la mejore, pero no publica los resultados finales de v5. No se han publicado resultados de benchmarks en la informacion disponible para esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3B en fp16 se situa en torno a 6-7 GB, y en cuantizacion 4-bit alrededor de 2-3 GB (estimacion general, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en una unica T4 de Kaggle; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en fp16 y con 4-6 GB en cuantizacion 4-bit (estimacion no confirmada).
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen2.5-3B-Instruct y aplicar el adaptador; compatible con frameworks que soportan PEFT, como transformers, vLLM (con soporte LoRA) o TGI. No se indica compatibilidad con llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v5 | 3B (base) + adaptador LoRA | 1024 en entrenamiento | Tool calling en ingles, irrelevancia | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-3B-Instruct (base) | 3B | No indicado en la informacion disponible | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| SakThai 3b-v3 (version previa del proyecto) | 3B (base) | No disponible | Tool calling, BFCL irrelevance 60,0% | No disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en castellano u otros idiomas no esta garantizado.
- Es un adaptador LoRA, no un modelo completo: requiere descargar y cargar Qwen2.5-3B-Instruct y aplicar el adaptador con PEFT; no es un checkpoint autonomo.
- Ventana de contexto de entrenamiento limitada a 1024 tokens: conversaciones o documentos mas largos pueden degradar el comportamiento de tool calling.
- Riesgo de alucinacion de llamadas a funciones: aunque el entrenamiento en irrelevancia y near-miss busca mitigarlo, no hay resultados publicados de v5 que confirmen la mejora.
- Sin benchmarks publicados para esta version: la hipotesis del autor sobre la mejora en BFCL no esta verificada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar tambien la licencia del modelo base Qwen2.5-3B-Instruct.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- El dataset de entrenamiento es propio del autor ("zero-leak") y no se detalla su composicion completa, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
