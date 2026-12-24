# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step9

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step9` es un checkpoint derivado de la familia Qwen3 MoE de 30B de parametros totales con unos 3B activos (etiqueta `qwen3_moe` y nombre `30b-a3b`), publicado por el usuario mseo3 y orientado a formato de planificación en modo "thinking". No es un modelo base nuevo, sino un punto intermedio (global step 9) de un ciclo de RL con politica "teacher plan-swap" sobre rollouts propios de matematicas (DAPO-Math), en el que se fuerza al modelo a seguir, omitir o sustituir su plan de resolucion y se puntua la calidad del paso forzado.

El checkpoint se guarda en bf16 como copia exacta de un volcado fp32 de `verl` (step 188 del teacher, tras DPO de contraste de planes). El repositorio ocupa 61,1 GB y contiene 30.532.122.624 parametros en formato `safetensors` con arquitectura `qwen3_moe`, pensado para ejecutarse con vLLM o transformers y evaluar razonamiento de larga duracion: cada punto de RL partio de 8 muestras con un presupuesto de respuesta de 30.463 tokens y solo 2 de 8 llegaron al final.

Su interes es de investigacion: documenta un metodo concreto de RL por contraste de planes (PLEGADO/NARROWER/WIDER, METHOD/GOAL) sobre un MoE de 30B, con KL de 0,001 respecto al ancla y penalizacion por repeticion. Las descargas y likes son 0, el pipeline no esta declarado y la licencia y los idiomas no figuran en los metadatos, por lo que todo uso en produccion exige verificar primero con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_moe`), derivada de Qwen3-30B-A3B |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | ~3B (inferido de la etiqueta `30b-a3b`; no confirmado en el repo) |
| Longitud de contexto | No disponible (presupuesto de respuesta de 30.463 tokens en el RL; longitud de contexto del modelo no declarada) |
| Tipos de cuantizacion | No disponibles en el repo (pesos en bf16; compatible con GGUF/AWQ/AutoGPTQ segun soporte de `qwen3_moe`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (bf16, copia exacta de un volcado fp32 de `verl`) |

Tamaño del repositorio: 61,1 GB. `MANIFEST.md5` enumera todos los ficheros del checkpoint.

## Arquitectura y entrenamiento

Arquitectura mixtura de expertos (`qwen3_moe`) con ~30,5B parametros totales y ~3B activos por token segun la nomenclatura del autor. El checkpoint es una copia bf16 exacta (`.to(bf16)`) de un save fp32 de `verl`, sin cambios de arquitectura respecto al base.

El entrenamiento es RL por "plan-swap" con modelo teacher: parte del checkpoint `t30b_pcdpo_h256_s222_v2anc/step_188`, un save de DPO de contraste de planes que ademas sirve de ancla KL; los optimizadores se inicializan de cero. Las filas del dataset son rollouts de entrenamiento del propio teacher de DAPO-Math con un plan forzado: el propio (`own`), omitido (`SKIP`) o alternativo (`ALT`: otro plan valido del mismo problema con variantes METHOD/GOAL/NARROWER/WIDER); no hay filas `FOREIGN`. Cada punto muestrea 8 respuestas con un presupuesto de 30.463 tokens, de las que 2 de 8 llegaron al fin. La recompensa combina el score del paso forzado (`follow x step-end label` con juez G1, DONE=1, UNDER=0,5, OVER=0,5, OFF=0) y el resultado final (respuesta terminada y boxed igual al ground truth de DAPO) sobre los tokens de continuacion, mas penalizacion por repeticion y KL de 0,001 contra el ancla; lr 5e-6, 32 puntos por paso. El checkpoint corresponde al paso global 9.

## Capacidades

- Generacion de texto y razonamiento de tipo "thinking", con las etiquetas think del formato Qwen3.
- Razonamiento matematico y resolucion de problemas competitivos; entrenado especificamente sobre rollouts de DAPO-Math.
- Planificacion explicita de la resolucion: el modelo genera y ejecuta un plan de pasos (metodo, objetivo, acotacion) segun el esquema del entrenamiento.
- Seguimiento de instrucciones de proceso: fine-tuning para seguir un plan dado, saltarselo o adaptarlo a otro alternativo; comportamiento clave de la politica RL.
- Generacion de codigo: capacidad heredada del base Qwen3, no evaluada en este checkpoint.
- Multi-turno y contexto largo dentro de trazas de razonamiento de hasta ~30k tokens de respuesta (49k caracteres aproximadamente); el limite exacto de contexto no esta declarado.
- Tool calling / function calling y uso de agentes: disponibles en el modelo base Qwen3, no verificados ni documentados para esta variante.
- Multilingue: no confirmado (el base cubre decenas de idiomas; nada se declara aqui).
- Vision y audio: no disponibles; el tag de arquitectura no incluye modalidades.

## Casos de uso

- Investigacion en RL para modelos de razonamiento: analisis de como el "plan-swap" modifica el comportamiento de planificacion comparando step 0 con step 9 y el ancla step 188.
- Evaluacion de seguimiento de instrucciones estructurales: medir si un MoE de 30B respeta un plan impuesto frente a uno omitido o alternativo en problemas de matematicas, usando el mismo juez G1.
- Generacion de trazas de razonamiento etiquetadas para destilar modelos menores: el checkpoint produce cadenas de pensamiento con un formato de plan fijo y 30k tokens de margen.
- Benchmarking interno de inflado de contexto en MoE: su presupuesto de 30.463 tokens permite estudiar coste y estabilidad del razonamiento prolongado en un modelo con solo ~3B activos.
- Reserva de matemáticas para prototipos: resolver problemas de nivel competicion con justificacion explicita por pasos, sin prometer precisión de producción hasta validar.
- Investigacion sobre recompensas de proceso (process reward): usar el score DONE/UNDER/OVER/OFF simulado como señal para entrenar discriminadores de calidad de paso.
- Comparativa de checkpoints intermedios de RL: el paso 9 es un punto de control para ver si conviene seguir el entrenamiento o si se degrada frente al teacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta estadisticas de entrenamiento (2 de 8 muestras por punto completadas dentro de los 30.463 tokens, 32 puntos por paso, paso global 9, lr 5e-6, KL 0,001) y no reporta MMLU, GSM8K, HumanEval, MATH ni comparaciones numéricas con el teacher.

## Requisitos de hardware

- VRAM estimada en bf16: ~61 GB de pesos con el tamano real del repo (30,5B x 2 bytes); se recomienda 70-80 GB de VRAM para inferencia cómoda, o 2x40-48 GB via tensor-parallel.
- Cuantizacion: a 8 bits ~30-35 GB (cabe en 1x A100-40/48 GB o 2x RTX 3090/4090), a 4 bits ~16-20 GB (cabe en 1x RTX 4090 24 GB o 1x A6000), siempre que la herramienta soporte `qwen3_moe`; el repo solo publica bf16.
- GPU recomendadas: H100 80 GB (una), A100 80 GB (una), A100 40 GB o L40S en tensor-parallel 2, H200 en evaluaciones mas rapidas.
- Consumer: si, con cuantizacion 4 bits en RTX 4090/3090 24 GB; en bf16 no entra en 24 GB.
- Despliegue: vLLM (recomendado por soporte MoE), transformers, TGI; llama.cpp/Ollama solo si la version soporta `qwen3_moe` y existe conversion GGUF.
- Latencia y throughput: no disponibles; no hay mediciones publicadas. Como referencia estructural, un MoE con ~3B activos escala mas cerca de un modelo de 3B que de uno denso de 30B en tokens/s, pero no hay datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (`mseo3/...-step9`) | 30,5B totales / ~3B activos (tag `qwen3_moe`) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3-30B-A3B base | 30,5B totales / ~3B activos | 32k nativo (hasta 131k con YaRN en versiones publicadas) | Apache 2.0 (segun la ficha oficial del base; no confirmado aqui) | Publico en Hugging Face |
| Ancla del RL (`t30b_pcdpo_h256_s222_v2anc/step_188`) | Misma base, 30,5B | Misma base | No disponible | Interno del autor, no publicado en el Hub |
| Qwen3-30B-A3B-Thinking (variante oficial) | 30,5B totales / ~3B activos | 32k-131k segun configuracion | Apache 2.0 en la ficha oficial | Publico |

No hay resultados de benchmarks que permitan ordenar estos modelos por rendimiento; la comparativa se limita a parametros, disponibilidad y licencia.

## Limitaciones y advertencias

- Licencia no disponible: sin terminos declarados, no se puede asumir uso comercial ni redistribucion; contactar con el autor antes de cualquier despliegue.
- Checkpoint intermedio de RL (step 9 sobre 32 puntos por paso): no es un modelo final y puede degradar respecto al teacher; no hay evaluacion publicada.
- Solo se entrenó con datos de matematicas (DAPO-Math): riesgo de especializacion excesiva y de regresion en otras tareas del base (codigo, conversacion, agentes).
- Comprension multilingue y soporte de tool calling heredados del base pero no verificados en esta variante.
- Riesgo de alucinacion en cadenas de razonamiento largas: el propio autor indica que solo 2 de 8 muestras completaron la respuesta dentro de 30.463 tokens, lo que evidencia problemas de longitud y repeticion parcialmente mitigados por la penalizacion correspondiente.
- Formato de pesos unico en bf16 (61,1 GB): sin cuantizaciones publicadas, el despliegue exige cuantizar por cuenta propia y validar que la herramienta soporte `qwen3_moe`.
- Contexto maximo no documentado: no se puede garantizar el comportamiento por encima de las trazas observadas en entrenamiento (~30k tokens de respuesta).
- Metadatos incompletos (pipeline, idiomas, licencia vacios) y un unico commit con 0 descargas: no hay garantia de mantenimiento ni de que el repo sea estable.
- Al ser una copia bf16 de un save fp32, las diferencias numericas son minimas pero no se documenta ningun proceso de validacion posterior al cast.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step9
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507 (ficha oficial de Qwen3-30B-A3B)
- Repositorio `verl` (framework de RL usado para el save): https://github.com/volcengine/verl
- DAPO (dataset/metodo de matematicas citado por el autor): https://github.com/BytedTsinghua-SIA/DAPO
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
