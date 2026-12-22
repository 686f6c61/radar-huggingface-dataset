# Nanthasit/sakthai-context-0.5b-tools-sft-v6

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v6 es un adaptador LoRA (r16, rslora) entrenado mediante QLoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Lo desarrolla Nanthasit (House of Sak) y su objetivo es especializar un modelo de 0,5 mil millones de parametros en tool calling y function calling en ingles, tarea en la que los modelos pequenos suelen fallar por seleccion incorrecta de herramientas o generacion defectuosa de argumentos.

El adaptador se entrena con SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (8.351 pares de entrenamiento y 494 de evaluacion, con oversampling x2 de llamadas paralelas y simples) y se evalua con sakthai-bench-v2 y el Berkeley Function Calling Leaderboard v3. La propuesta es relevante porque demuestra que un modelo de 0,5B puede alcanzar un 83,6 % de seleccion de herramienta en el bench propio y un 43,4 % de AST en BFCL v3 no-live, lo que lo situa como opcion de borde para agentes ligeros con menos de 1 GB de huella en inferencia.

El modelo es un adaptador PEFT, no pesos completos: requiere cargar Qwen2.5-0.5B-Instruct y aplicar el adaptador. La model card lo marca como version experimental (EXP v6) y recomienda, para 0,5B, la version merged-v8 posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r16, rslora) sobre el modelo base |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct; el adaptador anade un conjunto reducido de pesos LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso secuencia 1536) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json, formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con rslora sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo con QLoRA en Google Colab sobre una Tesla T4 en fp16, con batch 2x8, longitud de secuencia 1536, 2 epocas y tasa de aprendizaje 2e-4. Se usaron 8.351 pares de entrenamiento (con oversampling x2 de llamadas paralelas y simples) y 494 pares de evaluacion, con una duracion total de 54 minutos y 0 eventos NaN.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en ingles y con filtrado "zero-leak" (se eliminaron huellas del bench y de los conjuntos held-out). La mejor precision de token en evaluacion fue del 87,47 % en el checkpoint-452. La model card indica que v6 sacrifica ligeramente la seleccion frente a v5.3 (86,0 / 35,7 / 47,0 / 85,4 en Kaggle T4) a cambio de mejor generalizacion en herramientas held-out.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramienta y generacion de argumentos en formato estructurado.
- Llamadas paralelas y simples (oversampling x2 durante el entrenamiento).
- Razonamiento multi-paso orientado a agentes, segun la model card (tag "agent").
- Manejo de herramientas no vistas durante el entrenamiento (held-out tools, 87,8 % en bench v2).
- Capacidad multilingue: no disponible; el modelo declara solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Agentes de borde en dispositivos con poca memoria: el adaptador sobre Qwen2.5-0.5B-Instruct cabe en menos de 1 GB en inferencia cuantizada, lo que permite ejecutar un planificador de herramientas en movil, Raspberry Pi o portatil sin GPU dedicada.
- Enrutado de herramientas en pipelines RAG: el modelo selecciona que herramienta invocar (busqueda, calculadora, API) con un 83,6 % de acierto en bench v2, suficiente para un primer salto de enrutado antes de un modelo mayor.
- Prototipado rapido de asistentes con function calling: al ser un adaptador PEFT, se carga sobre el base con `peft` y permite validar disenos de esquemas de herramientas sin coste de entrenamiento.
- Clasificacion de intenciones y extraccion de argumentos: el 46,1 % de argumentos parciales en bench v2 lo hace util para extraer campos parciales en formularios o tickets, con validacion posterior.
- Evaluacion comparativa de tecnicas de SFT: el repositorio incluye train_log.json y v6_t4_fp16_eval.json, lo que sirve como referencia reproducible para experimentos de QLoRA en T4.
- Filtrado de irrelevancia en llamadas a herramientas: BFCL v3 incluye irrelevancia en el conjunto no-live, y el modelo obtiene un 76,05 % de seleccion global, util para decidir cuando no llamar a ninguna herramienta.
- Generacion de llamadas en entornos de bajo presupuesto: con 0,5B y licencia Apache 2.0, es adecuado para pruebas academicas y despliegues internos sin coste de licencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict / Args | 34,7 |
| SakThai Bench v2 | Partial Arguments | 46,1 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 79,56 |
| BFCL v3 Non-Live | Non-Live AST (macro) | 43,38 |
| BFCL v3 Overall | Overall Selection (micro) | 76,05 |
| BFCL v3 Overall | Overall AST (micro) | 46,85 |

Comparacion interna declarada en la model card: v5.3 obtuvo 86,0 / 35,7 / 47,0 / 85,4 en bench v2, y v6 obtiene 83,6 / 34,7 / 46,1 / 87,8, es decir, mejor held-out a costa de algo de seleccion.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en inferencia cuantizada para el modelo base de 0,5B mas el adaptador; en fp16 el base ocupa aproximadamente 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4090); tambien CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (con soporte LoRA), llama.cpp u Ollama tras fusionar el adaptador con el base (no hay GGUF publicado para este adaptador).
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento se realizo en Tesla T4, lo que da una referencia de que el modelo es ligero, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v6 (este) | 0,5B | Adaptador LoRA | 43,38 % | 83,6 % | apache-2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | apache-2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | apache-2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3 % | 89,4 % | apache-2.0 |

Dentro de la misma familia, la version merged-v8 supera a este adaptador en BFCL v3 AST (47,6 % frente a 43,38 %) y en seleccion (84,4 % frente a 83,6 %), por lo que la model card la recomienda como opcion de borde. No se dispone de comparativas con modelos externos de 0,5B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autonoma, requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar los pesos PEFT.
- Modelo experimental (EXP v6); la propia model card remite a versiones posteriores (v8 merged, v10 adapter) como recomendadas.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion y de argumentos incorrectos: el 34,7 % de strict en bench v2 y el 43,38 % de AST en BFCL v3 indican que la generacion exacta de argumentos es debil; conviene validar esquemas en produccion.
- Los benchmarks son declarados por el autor y no estan verificados (campo verified: false en el model-index).
- El contexto maximo no se documenta en la informacion proporcionada; el entrenamiento uso secuencias de 1536, por lo que contextos mayores no estan garantizados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe respetarse.
- El repositorio ocupa 0,0 GB segun la metadata, coherente con un adaptador pequeno; no incluye pesos fusionados ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version merged recomendada (0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version adaptador mas reciente (0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Version merged mas reciente (0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
