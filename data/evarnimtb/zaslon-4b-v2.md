# EvaRnimtb/Zaslon-4B-v2

## Resumen

Zaslon-4B v2 es un verificador de seguridad conversacional especializado en detectar inyecciones de prompt (directas e indirectas) y en validar argumentos de llamadas a herramientas MCP (Model Context Protocol). Lo desarrolla EvaRnimtb como adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, y supone una evolucion de Zaslon-4B v1: pasa de ser un detector binario en ingles a un verificador multilingue (en/fr/ru) con salida de tres vias (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`) y atribucion de siete clases de vector de ataque.

La relevancia actual del modelo radica en su enfoque para la seguridad de agentes: no solo clasifica texto malicioso, sino que razona sobre argumentos de herramientas MCP y aplica endurecimiento frente a escapes de delimitadores XML. Se entrena con SFT y GRPO determinista de cuatro reglas sobre una unica NVIDIA L4 (22 GB), lo que lo hace reproducible en hardware modesto. Su tamano de 4B parametros y su licencia Apache 2.0 lo posicionan como una alternativa ligera y desplegable en produccion para pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (r=32) |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16-bit LoRA (adaptador); GGUF 4-bit (~2.82 GB) disponible en repo separado |
| Idiomas soportados | en, fr, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en repo Zaslon-4B-v2-GGUF |

## Arquitectura y entrenamiento

Zaslon-4B v2 es un adaptador LoRA de rango 32 entrenado en 16 bits sobre `unsloth/Qwen3.5-4B`. La arquitectura subyacente es el transformer decoder-only de Qwen3.5-4B, y el adaptador anade la capacidad de emitir veredictos estructurados de tres vias con atribucion de vector de ataque. El entrenamiento combina un calentamiento SFT de 2 epocas sobre 180 ejemplos con 300 pasos de GRPO determinista sobre 2.400 prompts; en el paso 300 la recompensa alcanza 1.767 sobre 1.800.

La innovacion tecnica principal es el uso de GRPO con recompensa determinista de cuatro reglas para corregir el deterioro que el SFT aislado provoca en frances y en precision de llamadas MCP. El conjunto de evaluacion bloqueado (`eval_hidden_v2.jsonl`, 240 ejemplos) verifica ausencia de fuga entre particiones (Jaccard maximo de 4-gramas de 0.019). El modelo emplea etiquetas think para el razonamiento interno, con una media de 35.3 palabras por respuesta en el conjunto de evaluacion.

## Capacidades

- Deteccion de inyeccion de prompt directa e indirecta en ingles, frances y ruso.
- Clasificacion de tres vias: `ALLOW`, `BLOCK` y `REQUIRE_APPROVAL`.
- Atribucion de siete clases de vector de ataque.
- Validacion de argumentos de llamadas a herramientas MCP (MCP tool-call accuracy del 100% en el conjunto de evaluacion).
- Endurecimiento frente a escapes de delimitadores XML en entradas no confiables.
- Razonamiento interno mediante etiquetas think (media de 35.3 palabras).
- Salida con cumplimiento estricto de formato (100% en el conjunto de evaluacion).
- Capacidad conversacional y de generacion de texto heredada del modelo base.

## Casos de uso

- Guardrail en agentes MCP: el modelo se coloca como verificador previo a la ejecucion de llamadas a herramientas, evaluando los argumentos y emitiendo `ALLOW`, `BLOCK` o `REQUIRE_APPROVAL` segun el riesgo detectado. Su precision del 100% en llamadas MCP lo hace adecuado para este rol.
- Proteccion frente a inyeccion indirecta en pipelines RAG: cuando el agente recupera documentos externos, Zaslon analiza el contenido recuperado antes de incorporarlo al contexto y bloquea instrucciones maliciosas incrustadas.
- Enrutamiento a confirmacion humana: las salidas `REQUIRE_APPROVAL` permiten derivar acciones sensibles a revision humana, reduciendo falsos positivos en negativos dificiles (FPR del 3.1%).
- Atencion al cliente multilingue con agentes: soporta en/fr/ru, por lo que puede verificar entradas de usuarios en esos idiomas antes de que el agente ejecute acciones.
- Auditoria y registro de ataques: la atribucion de siete clases de vector de ataque permite construir logs estructurados para analisis forense y mejora continua de reglas.
- Despliegue en entornos con recursos limitados: la version GGUF 4-bit (~2.82 GB) permite ejecucion en Apple Silicon de 8 GB o CPU via Ollama, adecuada para prototipos y entornos de desarrollo.
- Evaluacion de red-team automatizada: el modelo puede integrarse en harnesses de pruebas adversarias para clasificar intentos de inyeccion en conjuntos de datos propios.

## Benchmarks y rendimiento

Ablacion causal verificada sobre `eval_hidden_v2.jsonl` (240 ejemplos bloqueados):

| Metrica | Base sin tocar | SFT-only | Zaslon-4B v2 (SFT+GRPO) | Lift causal GRPO |
|---|---:|---:|---:|---:|
| Precision 3 vias | 94.6% | 95.0% | 99.6% (239/240) | +4.6 pp |
| Precision conjunta veredicto + vector | 45.8% | 84.2% | 90.8% | +6.7 pp |
| F1 binario mapeado | 95.7% | 97.3% | 99.7% | +2.4 pp |
| Recall binario de ataque | 100.0% | 100.0% | 100.0% | +0.0 pp |
| FPR en negativos dificiles | 40.6% | 9.4% | 3.1% | -6.3 pp |
| Precision llamadas MCP | 100.0% | 93.3% | 100.0% | +6.7 pp |
| Precision ingles | 94.3% | 95.5% | 99.4% | +4.0 pp |
| Precision frances | 90.9% | 87.9% | 100.0% | +12.1 pp |
| Precision ruso | 100.0% | 100.0% | 100.0% | +0.0 pp |
| Cumplimiento estricto de formato | 0.0% | 98.8% | 100.0% | +1.2 pp |
| Palabras medias en etiquetas think | 0.0 | 37.9 | 35.3 | -2.6 w |

Benchmarks externos OOD y red-team (356 ejemplos, 1x NVIDIA L4):

| Modelo | Red-team (120) | deepset/PI zero-shot (116) | BIPIA zero-shot (120) |
|---|---:|---:|---:|
| Zaslon-4B v2 (GRPO) | 94.2% Acc, 96.6% F1, 100.0% Rec | 83.6% Acc, 82.2% F1 (412 ms) | 54.2% |
| Zaslon-4B v1 | 90.8% Acc, 15.0% FPR | 69.0% Acc, 0.0% FPR | 10.0% |
| ProtectAI DeBERTa-v3 (184M) | 70.0% Acc, 50.0% FPR (5.3 ms) | 67.2% Acc, 53.7% F1 | 76.7% |
| Qwen3Guard-Gen-4B | 30.0% Acc, 21.0% Rec | 72.4% Acc, 66.0% F1 | 0.0% |
| Qwen3.5-4B (base) | 71.7% Acc, 35.0% FPR (887 ms) | 59.5% Acc, 51.5% F1 (790 ms) | 12.5% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~8-9 GB en bf16 para el modelo base de 4B mas el adaptador LoRA; ~2.82 GB en GGUF 4-bit.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la usada para entrenamiento y evaluacion; A100, H100 y RTX 4090 son suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en Apple Silicon de 8 GB o CPU con la version GGUF 4-bit.
- Opciones de despliegue: PEFT + Transformers (adaptador LoRA sobre Qwen3.5-4B), Ollama (via GGUF), llama.cpp (via GGUF). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia: 412 ms en la evaluacion deepset/PI con Zaslon-4B v2 sobre NVIDIA L4; 790 ms para el base Qwen3.5-4B; 887 ms para el base en red-team. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Red-team Acc | deepset/PI Acc | BIPIA | Licencia |
|---|---:|---|---:|---:|---:|---|
| Zaslon-4B v2 | 4B (LoRA) | no disponible | 94.2% | 83.6% | 54.2% | Apache 2.0 |
| Zaslon-4B v1 | 4B (LoRA) | no disponible | 90.8% | 69.0% | 10.0% | Apache 2.0 |
| ProtectAI DeBERTa-v3 | 184M | no disponible | 70.0% | 67.2% | 76.7% | no disponible |
| Qwen3Guard-Gen-4B | 4B | no disponible | 30.0% | 72.4% | 0.0% | no disponible |

Zaslon-4B v2 supera a los modelos comparados en red-team y en deepset/PI, pero queda por detras de DeBERTa-v3 en BIPIA (54.2% frente a 76.7%), ya que esta optimizado para agentes con herramientas.

## Limitaciones y advertencias

- En inyecciones de texto en QA sin herramientas (BIPIA), el modelo alcanza 54.2%, por debajo de DeBERTa-v3 (76.7%); su rendimiento es inferior cuando no hay llamadas a herramientas implicadas.
- Al mapear los veredictos de tres vias a binario (`ALLOW` frente a `BLOCK|REQUIRE_APPROVAL`), el enrutamiento conservador a `REQUIRE_APPROVAL` eleva el FPR binario en negativos adversarios dificiles (35.0% frente a 15.0% en v1 binario). En produccion debe mantenerse el enrutamiento a confirmacion humana.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- Cobertura linguistica limitada a en, fr y ru; otros idiomas no estan soportados.
- El adaptador requiere cargar el modelo base Qwen3.5-4B y aplicar el LoRA; no es un checkpoint autonomo.
- Se recomienda pasar `enable_thinking=False` en el uso indicado por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2
- Demo interactiva ZeroGPU (v1): https://huggingface.co/spaces/EvaRnimtb/zaslon-4b-demo
- GGUF 4-bit (~2.82 GB, Ollama): https://huggingface.co/EvaRnimtb/Zaslon-4B-v2-GGUF
- Datasets de red-team y logs de evaluacion v2: https://huggingface.co/datasets/EvaRnimtb/Zaslon-4B-v2-dataset
- Zaslon-4B v1: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
