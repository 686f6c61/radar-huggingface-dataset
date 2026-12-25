# Nanthasit/sakthai-context-0.5b-tools-sft-v4

## Resumen
SakThai Context 0.5B Tools SFT (v4 LoRA Adapter) es un adaptador LoRA en formato PEFT desarrollado por Nanthasit (House of Sak) sobre el checkpoint base Qwen/Qwen2.5-0.5B-Instruct. El proposito principal del adaptador es especializar el modelo base de 0.5B parametros en la generacion de llamadas a herramientas (tool calling y function calling) en tailandes e ingles, orientado a tareas de agentes y conversaciones estructuradas. La ficha corresponde a la version v4, marcada por el autor como `DEPRECATED` y sustituida por la version v8 (`sakthai-context-0.5b-tools-sft-v8`), que obtiene 47.6% en BFCL v3 AST frente a la recomendacion actual de la familia.

El adaptador se entreno con TRL mediante SFT sobre el dataset `Nanthasit/sakthai-combined-v13`, aplicando `completion_only_loss=True` durante 2 epochs y un renderizado ChatML con `sakthai_render.py` para mantener paridad de formato. El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only con soporte nativo de ChatML y ventana de contexto de 32 768 tokens (segun especificaciones publicas de Qwen2.5), aunque la model card del adaptador no detalla cambios en la longitud de contexto.

Su relevancia radica en que permite experimentar con tool calling en entornos de recursos muy limitados (edge, CPU, GPUs de gama baja) usando pesos de ~0.1 GB. No obstante, la version v4 esta deprecada y el propio autor recomienda migrar a versiones posteriores, lo que la convierte en una referencia historica del proyecto mas que en un candidato para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA rsLoRA sobre Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0.5B (modelo base; el adaptador anade LoRA r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base Qwen2.5 (no confirmado en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card (compatible con cuantizacion del checkpoint base tras fusion) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); existe checkpoint fusionado `sakthai-context-0.5b-merged-v4` en bfloat16 |

## Arquitectura y entrenamiento
El adaptador se construye sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. El ajuste fino utilizza LoRA con la variante rsLoRA, r=16, `lora_alpha=32`, `lora_dropout=0.05`, aplicado sobre todas las proyecciones de atencion y MLP. El entrenamiento se realizo con TRL en modo SFT, con `completion_only_loss=True`, durante 2 epochs, usando el dataset `Nanthasit/sakthai-combined-v13` y el script de renderizado `sakthai_render.py` para garantizar paridad de formato ChatML entre entrenamiento e inferencia.

No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal a nivel de adaptador. La evaluacion asociada utiliza `Nanthasit/sakthai-bench-v2` (variante `multiset-selection-v2`, 500 filas) y, segun el autor, BFCL v3 AST externo (1 240 filas) para los modelos recomendados de la familia.

## Capacidades
- Generacion de texto conversacional con formato ChatML compatible con el modelo base.
- Tool calling y function calling especializados mediante SFT, incluyendo llamadas simples y paralelas.
- Gestion de casos con herramientas irrelevantes y ausencia de llamada cuando no procede (segun la tabla de benchmark del adaptador).
- Razonamiento multi-turno basico soportado por el modelo base Qwen2.5-0.5B.
- Soporte multilingue limitado a tailandes e ingles.
- Integracion como adaptador PEFT (carga con `PeftModel` sobre el base Qwen2.5-0.5B-Instruct).
- Compatibilidad con checkpoints fusionados en bfloat16 para despliegue sin PEFT.

## Casos de uso
- Agentes ligeros de automatizacion en edge: desplegar un agente que seleccione funciones (consulta de datos, envio de acciones) en dispositivos con pocos recursos, aprovechando el tamano reducido de 0.5B parametros y el entrenamiento especifico en tool calling.
- Asistentes conversacionales en tailandes: atender consultas en tailandes con deteccion de intencion y seleccion de herramienta, cubriendo el hueco de modelos pequenos especializados en ese idioma.
- Prototipado rapido de pipelines de function calling: usar el adaptador para validar esquemas de herramientas y prompts antes de pasar a modelos mayores, gracias a su bajo coste de inferencia.
- Experimentos de investigacion sobre LoRA y rsLoRA: servir de base reproducible para estudiar SFT `completion_only_loss` en tareas de tool calling con modelos de 0.5B.
- Filtrado y enrutado de peticiones con herramientas irrelevantes: aprovechar el buen comportamiento reportado en la categoria "Irrel" (92.7% seleccion / 100.0% no tools) para evitar llamadas innecesarias en sistemas de bajo coste.
- Evaluacion comparativa interna: incluir el adaptador en pipelines de evaluacion junto a versiones mas recientes (v8, v10) para trazar la evolucion del proyecto SakThai en su linea 0.5B.
- Despliegue en entornos con CPU: al ser un modelo de 0.5B con adaptador de ~0.1 GB, es viable ejecutar inferencias en CPU para tareas de baja latencia y bajo throughput.

## Benchmarks y rendimiento
La model card indica que no hay resultados publicados de este adaptador en `sakthai-bench-v2` ni en BFCL v3. Sin embargo, publica resultados del checkpoint fusionado `sakthai-context-0.5b-merged-v4` en `multiset-selection-v2` (500 filas), comparado con versiones anteriores de la familia:

| Modelo | Overall Sel | Overall Strict / Args | Simple (Sel / Args) | Parallel (Sel / Args) | Irrel (Tools / No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| `sakthai-context-0.5b-merged-v4` | 93.6% | 45.7% | 93.3% / 30.0% | 92.7% / 61.3% | 92.7% / 100.0% | 90.2% (37/41) | 0 |
| `sakthai-context-0.5b-merged` (baseline) | 91.4% | 45.7% | 93.3% / 38.0% | 84.7% / 53.3% | 93.3% / 100.0% | 90.2% (37/41) | 0 |
| `sakthai-context-0.5b-merged-v3` (superseded) | 60.8% | 14.7% | 39.3% / 14.7% | 40.7% / 14.7% | 89.3% / 100.0% | 51.2% (21/41) | 0 |

Para BFCL v3 AST (evaluacion externa, 1 240 filas), la model card cita los siguientes resultados de la familia, no de esta version:

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection |
|---|---|---:|---:|
| `3b-merged-v8.1` (flagship) | 3B, pesos completos | 86.5% | 86.0% |
| `1.5b-tools-sft-v7` (balanced) | 1.5B, adaptador LoRA | 65.6% | 90.6% |
| `0.5b-merged-v8` (edge) | 0.5B, pesos completos | 47.6% | 84.4% |

No se han publicado resultados de benchmarks en la informacion disponible para el adaptador v4 en BFCL v3 ni en los estandares MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1 GB en bfloat16 para el modelo base de 0.5B mas el adaptador (~0.1 GB de repo); con cuantizacion de 4 bits puede reducirse por debajo de 0.5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es sobrada; tambien es viable en GPU de gama baja como GTX 1650 o en GPUs integradas con memoria unificada.
- Cabe en GPU consumer y en CPU: si, en practicamente cualquier GPU consumer y en CPU con llama.cpp tras fusionar y cuantizar.
- Opciones de despliegue: transformers con PEFT (flujo oficial en la model card), vLLM tras fusionar el adaptador, llama.cpp/Ollama con conversiones GGUF del checkpoint fusionado, y TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que el modelo edge de la familia "runs in about 1 GB", sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sakthai-context-0.5b-tools-sft-v4` (esta ficha) | 0.5B (adaptador LoRA) | 32 768 (base Qwen2.5, no confirmado) | Especializado; sin BFCL v3 publicado; 93.6% Sel en bench-v2 | Apache 2.0 | HF, deprecado |
| `sakthai-context-0.5b-tools-sft-v8` | 0.5B (adaptador LoRA) | 32 768 (base) | 47.6% BFCL v3 AST; 84.4% bench-v2 Sel | Apache 2.0 | HF, recomendado |
| `sakthai-context-0.5b-merged-v8` | 0.5B (pesos completos + GGUF) | 32 768 (base) | 47.6% BFCL v3 AST; 84.4% bench-v2 Sel | Apache 2.0 | HF, recomendado |
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | 0.5B | 32 768 | Generico, sin SFT especifico de tools | Apache 2.0 | HF, publico |

La comparativa principal se realiza dentro de la propia familia SakThai, ya que el autor publica una tabla de recomendaciones por tamano. No se dispone de datos comparativos con otros modelos de 0.5B especializados en tool calling en la informacion proporcionada.

## Limitaciones y advertencias
- Estado `DEPRECATED`: el propio autor marca esta version como obsoleta y recomienda usar `sakthai-context-0.5b-tools-sft-v8`. No deberia desplegarse en produccion nueva.
- Sin resultados publicados de BFCL v3 en esta version; los unicos datos son de `multiset-selection-v2` sobre el checkpoint fusionado, y el "Strict / Args" es bajo (45.7%), lo que indica precision limitada en la generacion exacta de argumentos.
- Riesgo de alucinacion de nombres de herramientas y argumentos, agravado por el tamano reducido (0.5B) y por el hecho de que los modelos pequenos tienen poca capacidad de correccion de errores en pasos encadenados.
- Cobertura idiomatica limitada a tailandes e ingles; no hay garantias para otros idiomas.
- El tokenizador y el context window efectivo dependen del modelo base Qwen2.5-0.5B-Instruct; no se documenta un ajuste especifico de la longitud de contexto en el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tambien debe cumplir su propia licencia (Apache 2.0 en este caso) y los datasets de entrenamiento podrian tener condiciones adicionales no reflejadas en la model card.
- Riesgo de que el adaptador se haya entrenado sobre prompts con un formato ChatML concreto (`sakthai_render.py`); usar el formato exacto es recomendable para reproducir el comportamiento reportado.
- Dependencia de PEFT: requiere cargar el adaptador sobre el base Qwen/Qwen2.5-0.5B-Instruct o usar el checkpoint fusionado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint fusionado v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Adaptador recomendado v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo fusionado recomendado v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Adaptador v10 (rechazado a 0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo balanced 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
