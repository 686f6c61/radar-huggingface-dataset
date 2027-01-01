# cmyocyte/Qwen3-8B-Pearl-PoUW-RLVR

## Resumen
Qwen3-8B-Pearl-PoUW-RLVR es un adaptador LoRA (PEFT) entrenado por el usuario cmyocyte sobre el modelo base Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`). El adaptador proviene de una ejecución corta de aprendizaje por refuerzo con GRPO sobre problemas matemáticos: 60 pasos, 23,9 minutos en una GPU NVIDIA RTX PRO 6000 Blackwell, con 12 problemas por paso (9 de GSM8K y 3 de MATH) y 8 respuestas muestreadas por problema, sobre un total de 720 problemas de entrenamiento sin solapamiento con los conjuntos de test.

El resultado es un artefacto de carácter fundamentalmente documental: el autor declara explícitamente que el adaptador no mejora de forma medible al modelo base (mismo resultado en GSM8K y dos problemas más de 500 en MATH-500, diferencia no distinguible del azar) y lo publica como registro del experimento junto con los logs y las evaluaciones. Por tanto, su utilidad principal no es el rendimiento matemático, sino servir de ejemplo reproducible de un ciclo RLVR/GRPO de bajo coste y de los archivos asociados.

El README incluye además una sección independiente sobre nueve bloques hallados en TestNet2 de la red Pearl durante una fase de minería posterior (125 minutos con los pesos públicos de Qwen3-8B). El propio autor aclara que esa minería no entrenó el adaptador ni utilizó el adaptador, y que la red es de pruebas sin valor económico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-8B) + adaptador LoRA PEFT aplicado sobre las capas de atención y MLP |
| Parametros totales | 8B (modelo base Qwen3-8B); el adaptador ocupa 349 MB en 504 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene solo el adaptador en safetensors; la cuantizacion depende del base Qwen3-8B) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, libreria `peft`; repo de 0,3 GB) |

Configuracion del adaptador: LoRA con `r=32`, `lora_alpha=64`, sin dropout, 504 tensores y capas adaptadas `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

## Arquitectura y entrenamiento
El adaptador se entrena sobre Qwen/Qwen3-8B mediante GRPO (Group Relative Policy Optimization), un método de aprendizaje por refuerzo con verificación de recompensa (RLVR). La ejecución se realizó en 60 pasos sobre una única NVIDIA RTX PRO 6000 Blackwell, con 12 problemas por paso (9 de GSM8K, 3 de MATH) y 8 respuestas muestreadas por problema, usando 720 problemas extraídos de los 14.969 problemas de entrenamiento de GSM8K y MATH. Antes del entrenamiento se verificó ausencia total de solapamiento con los 1.819 problemas de los conjuntos de test. La recompensa media fue 0,81 a lo largo de todos los pasos, sin tendencia clara.

El kernel de minería de Pearl estuvo activado en el código de entrenamiento, pero el log no registra ninguna share aceptada ni rechazada durante los 60 pasos, de modo que ningún elemento de la cadena procede de este entrenamiento. Las fases de entrenamiento y minería se documentan por separado en el repositorio. Archivos relevantes publicados: `grpo_train_log.json`, `phase_a_done.json`, `eval_v0.json` (modelo base) y `eval_final.json` (adaptador).

## Capacidades
- Generación de texto y razonamiento matemático heredados del base Qwen3-8B, con foco específico en problemas de tipo GSM8K y MATH.
- Cumplimiento de formato de respuesta: las métricas del autor indican que el porcentaje de respuestas en el formato solicitado pasa de 99,62 % a 99,77 % en GSM8K y de 79,4 % a 79,6 % en MATH-500.
- Decodificación greedy con modo thinking desactivado (`enable_thinking=False`) en las evaluaciones publicadas.
- Capacidades generales de Qwen3-8B (tool calling, agentes, multilingüismo) no se documentan en esta ficha y quedan sujetas al modelo base; no disponible como detalle específico de este adaptador.
- Capacidades especiales del adaptador: ninguna adicional documentada; el autor descarta expresamente una mejora matemática medible frente al modelo base.

## Casos de uso
- Reproducción de experimentos RLVR: el repositorio incluye logs y evaluaciones (`grpo_train_log.json`, `eval_v0.json`, `eval_final.json`) que permiten replicar un ciclo GRPO de 60 pasos sobre GSM8K y MATH con un coste de cómputo reducido, útil para investigadores en métodos de post-entrenamiento por refuerzo.
- Estudio de la varianza y el ruido en RLVR: la ausencia de mejora estadísticamente significante con recompensa media 0,81 y sin tendencia clara convierte al adaptador en un caso práctico para analizar cuándo una recompensa alta en entrenamiento no se traduce en mejora en test.
- Evaluación de adaptadores LoRA en pipeline de PEFT: sirve como ejemplo funcional de carga de un adaptador de 349 MB con `peft` sobre Qwen3-8B sin reentrenar el base, aplicable a pruebas de despliegue de adaptadores en servidores de inferencia.
- Control de formato en respuestas numéricas: el incremento leve en la tasa de respuestas en el formato solicitado (hasta 99,77 % en GSM8K) lo hace útil como base para experimentar con prompts y recompensas centradas en formato.
- Auditoría de integridad de pesos: el repositorio publica un verificador Python (`verify_onchain_training_block.py`) que recalcula digests de matrices públicas de Qwen3-8B sin GPU ni software de Pearl, útil para comprobar qué matriz concreta se usó en cada bloque y estudiar cómo auditar pesos contra registros externos.
- Análisis de separación entre entrenamiento y minería: documenta un caso real de cómo alguien puede exhibir bloques asociados a un modelo sin que exista relación causal con el entrenamiento, escenario relevante para evaluar afirmaciones sobre "entrenamiento verificable en cadena".
- Investigación sobre el coste de adaptadores LoRA en modelos de 8B: permite medir cuánto ocupa un adaptador LoRA (`r=32`, `lora_alpha=64`, 504 tensores, 349 MB) frente a un fine-tuning completo, como referencia para decisiones de infraestructura.

## Benchmarks y rendimiento
Los datos proceden de la model card con decodificación greedy (`temperature=0`) y modo thinking desactivado (`enable_thinking=False`), sobre conjuntos de test completos.

| Conjunto | Problemas | Base Qwen3-8B | Adaptador | Respuestas en el formato pedido |
|---|---:|---:|---:|---:|
| GSM8K | 1.319 | 1.230 aciertos (93,25 %) | 1.230 aciertos (93,25 %) | 99,62 % → 99,77 % |
| MATH-500 | 500 | 342 aciertos (68,4 %) | 344 aciertos (68,8 %) | 79,4 % → 79,6 % |

El autor indica que la diferencia de dos problemas en MATH-500 es demasiado pequeña para distinguirla del azar. No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no se dispone de cifra oficial; para un base de 8B el adaptador añade un coste de memoria mínimo (349 MB en safetensors), pero la VRAM total depende del formato del base (por ejemplo, bf16 frente a cuantizaciones).
- GPU utilizadas en el autor: una NVIDIA RTX PRO 6000 Blackwell para el entrenamiento GRPO (60 pasos en 23,9 minutos); no se indica el hardware de inferencia de las evaluaciones.
- Encaje en GPU de consumo: no disponible como dato específico de este adaptador; depende de la versión y cuantización de Qwen3-8B que se use conjuntamente.
- Despliegue: la librería declarada es `peft`, por lo que el adaptador se carga sobre el base mediante la API de PEFT. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Verificación de bloques: el script de verificación no requiere GPU; solo Python con `torch`, `numpy`, `blake3`, `safetensors` y `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento probado aquí | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (base) | 8B | no disponible | GSM8K 93,25 %; MATH-500 68,4 % | apache-2.0 (según repo base) | Hugging Face |
| Qwen3-8B-Pearl-PoUW-RLVR (este) | 8B + LoRA r=32 (349 MB) | heredado del base; no disponible | GSM8K 93,25 %; MATH-500 68,8 % | apache-2.0 | Hugging Face (37 descargas, 1 like) |
| Otros adaptadores LoRA sobre Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de terceros ni de comparaciones oficiales en la informacion proporcionada para ampliar la tabla.

## Limitaciones y advertencias
- Mejora no demostrada: el propio autor indica que el adaptador no es un modelo matemático mejor que el base; las diferencias están dentro del ruido estadístico.
- Entrenamiento muy corto: 60 pasos de GRPO con 720 problemas, recompensa media 0,81 sin tendencia clara; no permite extraer conclusiones sobre la calidad del método.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; los heredados de Qwen3-8B no se detallan aquí.
- Riesgo de alucinación: no se publica evaluación; el adaptador no altera la naturaleza probabilística del base.
- Idiomas: no disponibles en la model card; la cobertura multilingüe depende del base.
- Contexto: no documentado para este adaptador; se asume el del base Qwen3-8B, sin dato específico.
- Contenido no relacionado con el entrenamiento: los nueve bloques de TestNet2 de Pearl proceden de una fase de minería posterior, no del entrenamiento; la red es de pruebas y sus monedas no tienen valor. Cualquier lectura de esos bloques como "prueba de entrenamiento" es incorrecta, y el propio README subraya que la verificación solo muestra qué matriz pública se usó, no que haya habido entrenamiento.
- Restricciones de licencia: apache-2.0; no se especifican restricciones adicionales, pero conviene verificar la licencia del modelo base Qwen3-8B antes de producción.
- Uso comercial: el autor describe el artefacto como registro del experimento, no como un modelo optimizado; usarlo en producción para mejorar el rendimiento matemático no está justificado por los datos disponibles.
- Repositorio con actividad muy baja (37 descargas, 1 like): sin comunidad ni soporte.

## Enlaces
- Hugging Face: https://huggingface.co/cmyocyte/Qwen3-8B-Pearl-PoUW-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Script de verificación de bloques: https://pool.vantacube.io/downloads/verify_onchain_training_block.py
- Manifiesto de la minería: https://pool.vantacube.io/api/manifest
- Explorador de Pearl (TestNet2): https://explorer.pearlresearch.ai/block/300b7e03be7780dbd3aae7374c957a3129310e41e75f7b0b433e207d44c48264?network=testnet
- Bloque 179718: https://explorer.pearlresearch.ai/block/77e9a7f6d9a7b09e50f793ea6d381b36acbca8d6cf10d6a58432364576d33660?network=testnet
- Bloque 179712: https://explorer.pearlresearch.ai/block/b5fd479bfda2fd2aa850e7f01fe8c543308807378ed4342d095335347adb7207?network=testnet
- Bloque 179709: https://explorer.pearlresearch.ai/block/61bd6c017b268c162d7656409b169ceab31b0286c869edf519a1fb63a9faff10?network=testnet
- Bloque 179706: https://explorer.pearlresearch.ai/block/8ae086ddf6f965ef08bd948b24a9f8d3248b975d2448e6e3a49a2f54681fc8f1?network=testnet
- Bloque 179704: https://explorer.pearlresearch.ai/block/aedf8788103c4aabd4d955d2d8ef0fdcab30658241995a808d9a8f1334d2675a?network=testnet
- Bloque 179702: https://explorer.pearlresearch.ai/block/a221a426f143903568f81a78ee9d110cd3483440e4f051d34b26fb72e816d7ba?network=testnet
- Bloque 179640: https://explorer.pearlresearch.ai/block/8bfecb6374d48791a1daa8c0a5c425fcc6a51ae582dbd8545ff7a16df963290f?network=testnet
- Bloque 179637: https://explorer.pearlresearch.ai/block/8b995cf7dd6632df10f79c2cb6f2c93d1b2408089dacc46fdaebb825a0d5f950?network=testnet
