# Nanthasit/sakthai-context-0.5b-tools-sft-v7

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v7 es un adaptador LoRA (fine-tune con QLoRA) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Nanthasit (House of Sak) para la tarea especifica de tool calling y function calling en ingles. El modelo esta pensado para entornos de agentes ligeros donde el presupuesto de parametros es minimo (0,5B) y se necesita que el modelo seleccione y estructure invocaciones de herramientas de forma fiable.

El adaptador se entreno sobre el dataset propietario Nanthasit/sakthai-cycle-suite-v1 v1.4.0 con la metodologia "zero-leak", bajo licencia Apache 2.0 y con pesos en formato safetensors gestionados via PEFT. Su relevancia actual radica en que el propio autor lo marca como obsoleto: la version v8 del adaptador (sakthai-context-0.5b-tools-sft-v8) y su variante fusionada (sakthai-context-0.5b-merged-v8) lo sustituyen con mejores metricas (47,6% en BFCL v3 AST frente a los resultados declarados en v7).

Es, por tanto, un artefacto de investigacion experimental (estado EXP v7) util para reproducir resultados de la familia SakThai y para evaluar enfoques de adaptacion de bajo coste en modelos de 0,5B, pero no la opcion recomendada dentro de su propia familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), adaptador LoRA con rslora sobre modelo base Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5B (modelo base) + adaptador LoRA (r=16); numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; el entrenamiento uso seq 1536) |
| Tipos de cuantizacion | No disponible (el adaptador se entreno y evaluo en fp16; no se declaran cuantizaciones GGUF propias) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA; incluye pesos del adaptador + config, tokenizer, chat template) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con rslora (rank-stabilized LoRA) aplicado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El fine-tune se realizo con QLoRA y TRL (SFT) en Google Colab sobre una Tesla T4 en fp16, con batch 2x8, longitud de secuencia 1536, 3 epocas, learning rate 0,0002 y un oversample de llamadas paralelas de x3. El dataset empleado fue Nanthasit/sakthai-cycle-suite-v1 v1.4.0 con metodologia "zero-leak" (sin filtracion de datos de evaluacion), en ingles unicamente.

Se usaron 8.744 pares de entrenamiento y 494 pares de evaluacion, con un tiempo total de entrenamiento de 4.478,4 segundos y 0 eventos NaN. La mejor precision de token en evaluacion fue del 87,34% (checkpoint-702). El benchmark declarado se ejecuto sobre el modelo fusionado (merged) en fp16 con 500 casos (sakthai-bench-v2). No se documenta el uso de RLHF ni DPO; el entrenamiento es SFT puro con LoRA.

## Capacidades

- Generacion de texto conversacional en ingles (heredada del modelo base Instruct).
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos, evaluado sobre sakthai-bench-v2.
- Soporte de llamadas en paralelo (el entrenamiento aplica oversample x3 a llamadas paralelas).
- Uso como componente de agentes en flujos de multi-step reasoning, siempre que el cableado del bucle de agente lo proporcione el sistema externo.
- Capacidad multilingue: solo ingles, segun la model card.
- No se declaran capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Enrutamiento de tools en asistentes de bajo coste: el adaptador selecciona la herramienta correcta con un 84,2% de "Overall Selection" en sakthai-bench-v2, lo que lo hace apto para routers de function calling en produccion con presupuesto de VRAM minimo.
- Prototipado de agentes en local: al ser un adaptador sobre un modelo de 0,5B, puede cargarse junto al base en una unica GPU consumer para ciclos rapidos de iteracion en diseno de esquemas de herramientas.
- Evaluacion de pipelines de tool calling: util como baseline reproducible (bench v2, 500 casos, 0 casos degenerados) frente a otros adaptadores de la misma familia.
- Extraccion de argumentos parciales: con un 41,2% de "Partial Arguments", puede servir en sistemas tolerantes a argumentos incompletos donde el backend completa valores por defecto.
- Experimentacion academica en tecnicas LoRA/rslora: el repo incluye train_log.json y v7_t4_fp16_eval.json, lo que facilita reproducir el entrenamiento en T4.
- Investigacion sobre modelos "held-out tools": el 82,9% en herramientas no vistas (n=41) lo hace interesante para estudiar generalizacion a esquemas nuevos, aunque con cautela por las limitaciones del strict score.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre Nanthasit/sakthai-bench-v2 (multiset-selection-v2):

| Metrica | Valor |
|---|---|
| Overall Selection | 84,2 |
| Overall Strict / Args | 30,7 |
| Partial Arguments | 41,2 |
| Held-Out Tools (n=41) | 82,9 |

Comparativa con otros modelos de la familia (datos de la model card; BFCL v3 AST externo, 1.240 filas, no disponible para esta v7):

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v7 (este) | 0,5B | LoRA adapter | no disponible | 84,2% | 30,7% |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | LoRA adapter | 47,6% | 84,4% | 32,0% |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | 32,0% |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | 65,6% | 90,6% | no disponible |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | 30,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos, por lo que el conjunto cabria en torno a 1-2 GB de VRAM incluyendo KV cache y overhead (estimacion basada en el tamano; la model card indica que la variante merged 0.5b corre en "about 1 GB").
- GPU recomendadas: no se especifican; el propio entrenamiento se realizo en una Tesla T4, y por tamano cabria en cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) e incluso en CPU con llama.cpp tras fusionar el adaptador.
- Cabe en GPU consumer: si, cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: el repositorio es un adaptador PEFT, por lo que requiere cargar el base Qwen2.5-0.5B-Instruct con la libreria PEFT/Transformers; no se distribuyen pesos GGUF de esta version (el autor los ofrece en la variante merged). Opciones tipicas: Transformers + PEFT, vLLM (tras fusionar), llama.cpp/Ollama (tras fusionar y convertir a GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | sakthai-context-0.5b-tools-sft-v7 | sakthai-context-0.5b-tools-sft-v8 | Qwen2.5-0.5B-Instruct (base) |
|---|---|---|---|
| Parametros | 0,5B + LoRA | 0,5B + LoRA | 0,5B |
| Contexto | no disponible | no disponible | 32K (segun Qwen2.5) |
| Bench v2 selection | 84,2% | 84,4% | no disponible |
| Bench v2 strict | 30,7% | 32,0% | no disponible |
| BFCL v3 AST | no disponible | 47,6% | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Estado | Obsoleto (superseded) | Recomendado 0,5B | Base |

## Limitaciones y advertencias

- El propio autor marca este modelo como "Deprecated / Superseded": recomienda usar sakthai-context-0.5b-tools-sft-v8 o la variante fusionada v8.
- Puntuacion "Overall Strict / Args" baja (30,7%): los argumentos generados son frecuentemente incompletos o no estrictamente validos frente al esquema, lo que puede provocar fallos en herramientas con validacion estricta.
- Solo ingles: no se declara soporte multilingue, lo que limita su uso en castellano u otros idiomas.
- Al ser un adaptador LoRA, requiere cargar el modelo base correspondiente; no es un artefacto autocontenido.
- Riesgo de alucinacion de herramientas o argumentos inherente a un modelo de 0,5B; el benchmark no reporta metricas de no-llamada ("no-call questions") para esta version.
- Resultados de benchmark declarados por el autor y no verificados (verified: false en el model-index).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen2.5-0.5B-Instruct (tambien Apache 2.0) y del dataset de entrenamiento.
- El repo ocupa 0,0 GB en la metadata, lo que sugiere que los archivos son de muy bajo peso (solo adaptador); no incluye pesos fusionados ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor recomendado (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Sucesor recomendado (fusionado): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version experimental posterior: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo estrella de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
