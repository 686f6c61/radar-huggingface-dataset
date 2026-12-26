# iclropen/evidence-audit-qwen7b-sft-s2-dynamics

## Resumen

`iclropen/evidence-audit-qwen7b-sft-s2-dynamics` es un adaptador LoRA publicado por el autor `iclropen` sobre el modelo base `Qwen/Qwen2.5-VL-7B-Instruct`, desarrollado en el contexto del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). Su proposito es servir como referencia reproducible de las dinamicas de entrenamiento (pasos 50 a 300) de un ajuste supervisado orientado a la localizacion temporal de evidencia en video, tarea conocida como video temporal grounding.

El adaptador se entrena con 2.400 pares del split de entrenamiento de Charades-STA, con un LoRA de rango 16 aplicado a las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. La relevancia actual radica en que el articulo introduce una metrica, Gamma, que mide la dependencia real de la respuesta respecto a la evidencia visual (en nats por token), cuestionando que la precision (R@0.5) por si sola indique que el modelo este usando la evidencia correcta.

El repositorio incluye checkpoints intermedios cada 50 pasos (50, 100, 150, 200, 250) y el adaptador final en la raiz (paso 300), pensados para estudiar trayectorias de aprendizaje. El adaptador final reporta una mejora de +9,0 puntos en R@0.5 frente al modelo base (59,6% frente a 50,7%) en las 3.720 preguntas del test de Charades-STA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 7B; tamano del repo: 1.1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica al modelo de lenguaje de Qwen2.5-VL-7B-Instruct mediante LoRA de rango 16, alpha 32 y dropout 0.05 sobre las proyecciones de atencion (q/k/v/o) y de las capas MLP (gate/up/down). Segun la model card, los adaptadores se entrenaron bajo transformers 4.51 con gradient checkpointing, lo que dejo a cero los pesos LoRA de la torre de vision; por tanto, este adaptador modifica unicamente el modelo de lenguaje y no la codificacion visual.

El entrenamiento es un SFT supervisado sobre 2.400 pares del split de entrenamiento de Charades-STA, durante 300 pasos de optimizador con acumulacion de gradientes de 8, tasa de aprendizaje 5e-6 y semilla 2. La funcion de perdida optimiza unicamente la verosimilitud de la respuesta, con los terminos de margen desactivados. Las entradas de video se muestrean a 2 fps con un maximo de 768 fotogramas y se utiliza la plantilla de prompt `timer1_default`. El entrenador es `code/27_papo_train_qcdro_v3seln.py`.

## Capacidades

- Localizacion temporal de evidencia en video (video temporal grounding) sobre el dataset Charades-STA.
- Salida de intervalos temporales parseables: el 100,0% de las respuestas del adaptador final contienen un intervalo analizable.
- Herencia de las capacidades del modelo base Qwen2.5-VL-7B-Instruct en comprension de video y lenguaje, aunque el adaptador solo modifica el modelo de lenguaje.
- Soporte de tool calling, razonamiento multi-paso o agentes: no verificable en este adaptador; se hereda del modelo base, no documentado en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales del adaptador: checkpoints intermedios para analisis de dinamicas de entrenamiento y auditoria de dependencia de evidencia mediante la metrica Gamma.

## Casos de uso

- Investigacion sobre fidelidad visual en modelos de video: usar los checkpoints intermedios (pasos 50–300) para trazar como evoluciona la metrica Gamma a lo largo del entrenamiento y comparar precision frente a dependencia real de evidencia.
- Evaluacion reproducible de video temporal grounding: el adaptador sirve de linea base controlada sobre Charades-STA con un pipeline documentado (`--model  --adapter <repo>`), permitiendo replicar los resultados del articulo.
- Auditoria de modelos entrenados con SFT: comparar la dependencia de evidencia (Gamma por token en nats) de un modelo SFT frente a variantes con terminos de margen activados.
- Construccion de sistemas de busqueda de momentos concretos en video: el adaptador mejora R@0.5 en +9,0 puntos sobre el base en Charades-STA, lo que lo hace adecuado como modulo de localizacion temporal sobre videos cortos a 2 fps.
- Analisis de sesgo de respuesta: el experimento de swap/mask documentado en la model card permite estudiar si el modelo sigue respondiendo igual cuando se altera o enmascara la evidencia visual.
- Validacion de carga de adaptadores PEFT: el script `tools/check_lora_keys.py` y la advertencia sobre incompatibilidad de nombres de modulos entre transformers 4.51 y 5 sirven como caso practico para depurar integraciones LoRA en produccion.

## Benchmarks y rendimiento

Resultados reportados en la model card para el adaptador reentrenado (este repositorio) frente a la ejecucion original del articulo. Gamma se mide en nats por token sobre las preguntas que ambos modelos localizan correctamente (n), con intervalos de confianza bootstrap del 95% agrupados por video. R@0.5 se mide sobre las 3.720 preguntas del test de Charades-STA a 2 fps con decodificacion greedy.

| Metrica | Reentrenado (este repo) | Ejecucion original |
|---|---|---|
| Gamma, mask | -0.092 [-0.153, -0.033], n=111 | -0.093, n=112 |
| Gamma, swap | -0.058 [-0.098, -0.018], n=111 | -0.037, n=112 |
| Cambio de R@0.5 frente al base | +9.0 puntos [7.6, 10.3] (59.6% vs 50.7%) | No disponible |
| Respuestas con intervalo parseable | 100.0% | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el base Qwen2.5-VL-7B-Instruct en bfloat16 con `device_map="auto"` se requiere aproximadamente el espacio de un modelo de 7B mas el adaptador LoRA (repo de 1.1 GB).
- GPU recomendadas: no especificadas en la model card; el codigo de ejemplo usa `torch_dtype=torch.bfloat16` y `device_map="auto"`, compatible con GPU con suficiente VRAM para un modelo de 7B en bfloat16 (por ejemplo, A100/H100 para mayor margen, o RTX 4090 si la VRAM disponible lo permite).
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20 y `qwen-vl-utils`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La entrada de video se limita a 2 fps y un maximo de 768 fotogramas, lo que acota el coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Charades-STA R@0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-sft-s2-dynamics (este adaptador) | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | 59.6% (mejora +9.0 sobre base) | apache-2.0 | Hugging Face (20 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible | 50.7% | No disponible en la informacion proporcionada | Hugging Face |
| Ejecucion original del articulo (no publicada) | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | No disponible (Gamma mask -0.093, swap -0.037) | No disponible | No disponible |

## Limitaciones y advertencias

- Compatibilidad de versiones: los adaptadores guardados bajo transformers 4.51 y 5 usan nombres de modulo distintos. Cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar; se recomienda transformers 4.51.3 y peft 0.20.0 y verificar la carga con `tools/check_lora_keys.py`.
- Solo modifica el modelo de lenguaje: los pesos LoRA de la torre de vision quedaron a cero por el uso de gradient checkpointing, por lo que el adaptador no altera la codificacion visual.
- El adaptador original detras de las cifras del articulo no se conservo; este repositorio es un reentrenamiento con el mismo codigo, datos, ajustes, semilla y orden de ejemplos, aunque las cifras del articulo provienen de la ejecucion original.
- Dominio restringido: entrenado exclusivamente con 2.400 pares de Charades-STA a 2 fps y hasta 768 fotogramas; su comportamiento fuera de ese dominio o resolucion temporal no esta documentado.
- Metricas de fidelidad: los valores de Gamma son negativos y con intervalos amplios (por ejemplo, swapp [-0.098, -0.018]), lo que indica incertidumbre considerable; no debe interpretarse como dependencia fuerte de evidencia.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no documentados en la informacion disponible.
- Licencia apache-2.0 para el adaptador; las condiciones de uso comercial heredadas del modelo base deben verificarse por separado.
- Repositorio con 20 descargas y 0 likes, creado el 2026-11-12 y actualizado el 2026-12-21: es un artefacto de revision cientifica, no un modelo de produccion endurecido.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/iclropen/evidence-audit-qwen7b-sft-s2-dynamics
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Codigo, identificadores de datos y scripts de evaluacion: https://huggingface.co/iclropen/evidence-audit-code
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
