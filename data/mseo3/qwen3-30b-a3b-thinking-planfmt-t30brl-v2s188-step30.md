# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step30

## Resumen

El modelo `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step30` es un checkpoint experimental de la familia Qwen3-MoE publicado por el usuario mseo3 en el Hub de Hugging Face. Se trata de una copia en bf16 de un peso guardado en fp32 tras un paso de entrenamiento por refuerzo (RL) tipo "teacher plan-swap" sobre el modelo base Qwen3-30B-A3B en su variante thinking. Concretamente, corresponde al paso global 30 de un proceso DAPO-Math en el que se fuerzan planes de resolución propios, omitidos o alternativos para calibrar el seguimiento de instrucciones estructurales.

El modelo conserva la arquitectura Qwen3-MoE: mezcla de expertos con 30.532.122.624 parámetros totales y aproximadamente 3,3 mil millones activos por token, según la nomenclatura 30b-a3b del propio identificador. Su interés reside en mostrar el efecto de un ajuste fino por RL centrado en la planificación explícita (formato de plan METHOD/GOAL/NARROWER/WIDER) y la penalización de repetición, orientado a tareas matemáticas. La licencia, los idiomas declarados y el pipeline no están documentados en el Hub.

Al tratarse de un checkpoint intermedio de un pipeline de investigación y no de un modelo oficial, no cuenta con model card comercial ni con garantías de soporte, por lo que debe considerarse material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer con mezcla de expertos) |
| Parametros totales | 30.532.122.624 (≈30,5B) |
| Parametros activos | ≈3,3B (según nomenclatura 30b-a3b; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se publican en bf16 y pueden cuantizarse con herramientas externas (GGUF, AWQ, etc.) sin datos publicados |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (cast exacto de fp32 a bf16), tamaño del repo 61,1 GB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-MoE y conserva su estructura de mezcla de expertos, con 30,5B de parámetros en total y alrededor de 3,3B activos por token. El checkpoint publicado es un cast exacto a bf16 desde un save en fp32 generado bajo el framework `verl`. El punto de partida de este paso de RL fue `/data/smh/tdpo/ckpt/t30b_pcdpo_h256_s222_v2anc/step_188`, un checkpoint anterior de DPO plan-contrast, que también sirvió de referencia para el término KL con coeficiente 0,001.

El entrenamiento corresponde al paso global 30 de un ajuste RL tipo DAPO-Math sobre rollouts del propio teacher. En cada punto se conglomeran ocho muestras con tres variantes de plan forzado (propio, SKIP o ALT: otro plan válido del mismo problema con formato METHOD/GOAL/NARROWER/WIDER), sin filas FOREIGN. Las recompensas combinan el seguimiento del plan forzado mediante un juez G1 con enmienda OVER-line (DONE 1, UNDER 0,5, OVER 0,5, OFF 0), el resultado final (respuesta en caja coincidente con el ground truth del dataset DAPO), una penalización por repetición y la KL frente al ancla. El presupuesto por respuesta fue de 30.463 tokens, con 2 de 8 muestras que alcanzaron el final, y se usaron 32 puntos por paso con un learning rate de 1e-6. El repositorio incluye un `MANIFEST.md5` con los checksums de los ficheros.

## Capacidades

- Generación de texto y razonamiento en cadena (modo thinking de Qwen3).
- Resolución de problemas matemáticos con formato de plan explícito (METHOD, GOAL, NARROWER, WIDER).
- Seguimiento estructurado de instrucciones de planificación, reforzado en el entrenamiento RL.
- Continuación controlada de planes hasta una respuesta final en caja (boxed answer).
- Razonamiento multietapa dentro de ventanas de hasta 30.463 tokens de presupuesto por respuesta.
- Restricción de repeticiones mediante penalización aplicada durante el RL.
- Capacidades generales de Qwen3-MoE (código, tool calling, multilingüismo) heredadas del modelo base, aunque no están validadas ni documentadas para este checkpoint.
- No se documentan capacidades multimodales (visión, audio) ni modo no-thinking explícito.

## Casos de uso

- Generación de soluciones matemáticas paso a paso: el modelo está ajustado con DAPO-Math y enforcado en planes explícitos, por lo que se use como generador de demostraciones estructuradas (método, objetivo, acotaciones) seguidas de la derivación y respuesta final.
- Investigación sobre seguimiento de instrucciones de planificación: útil para experimentos de ablación en los que se comparan planes propios, SKIP y alternativos, tal como se diseñó el entrenamiento.
- Evaluación de técnicas de RL con verificación de proceso (PRM/ORM): el checkpoint sirve como línea base intermedia (step 30) para medir el efecto de pasos sucesivos.
- Generación de datos sintéticos de matemáticas con anotaciones de proceso: la estructura de plan forzado permite etiquetar los tokens de continuación para entrenar modelos evaluadores.
- Reproducción de experimentos del pipeline `verl` + DAPO sobre modelos MoE, comprobando el efecto de la KL baja (0,001) frente a anclas DPO previas.
- Benchmark interno de robustez a instrucciones de plan: comparar el porcentaje de respuestas correctas (DONE) frente a OVER/UNDER/OFF en el mismo conjunto de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en bf16: ≈61,1 GB de pesos, por lo que requiere alrededor de 64-70 GB de memoria total con overhead (KV cache y estado de activaciones).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para inferencia a precisión completa.
- En GPU de consumo (RTX 4090 de 24 GB) solo puede cargarse mediante cuantización agresiva (4 bits), con calidad no verificada y sin datos publicados.
- Opciones de despliegue: vLLM, TGI, SGLang o TensorRT-LLM para bf16 en servidor; llama.cpp u Ollama únicamente si se generan GGUF externamente (no hay GGUF publicado).
- Latencia y throughput: no disponibles; al ser MoE con ~3,3B activos, la inferencia es sensiblemente más rápida que un denso de 30B, pero no hay medidas publicadas.
- Con un presupuesto de respuesta de hasta 30.463 tokens, el KV cache puede ser significativo si se usa en ventanas largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step30 | 30,5B totales / ≈3,3B activos | no disponible | no disponible | HF (0 descargas) | Checkpoint experimental RL step 30 |
| Qwen3-30B-A3B (oficial, base) | 30,5B totales / ≈3,3B activos | hasta 128K en la versión oficial (no verificado aquí) | Apache 2.0 (según release oficial; no verificado para este repo) | HF, canales oficiales | Modelo base del que deriva |
| Qwen3-30B-A3B-Thinking (oficial) | 30,5B / ≈3,3B | hasta 128K (oficial) | Apache 2.0 (oficial, no verificado) | HF | Variante thinking comercializada |
| Otros checkpoints mseo3 en la misma serie | 30,5B / ≈3,3B | no disponible | no disponible | HF | Variantes de pasos y anclas distintos |

La comparación con los modelos oficiales es orientativa: la licencia y las condiciones del repo de este checkpoint no están documentadas, y no se publican métricas que permitan contrastar su rendimiento con la versión oficial.

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 30) de un proceso de RL; no es una versión final ni ha sido validada en producción.
- Solo 2 de 8 muestras por punto alcanzaron el final dentro del presupuesto de 30.463 tokens, lo que sugiere alta tasa de truncamiento.
- La KL baja (0,001) frente al ancla DPO puede favorecer una deriva limitada pero no nula respecto al modelo de referencia.
- Licencia no disponible: no está permitido asumir uso comercial sin revisar el repositorio y el modelo base subyacente.
- Idiomas y pipeline no declarados; las capacidades multilingües del base Qwen3 pueden haberse degradado con el ajuste.
- Sesgos potenciales heredados del modelo base y del dataset DAPO-Math (sobrerrepresentación de matemáticas y razonamiento en inglés).
- Riesgo de alucinación en problemas abiertos y fuera del dominio matemático; el ajuste RL está orientado a verificación de planes y resultados en caja.
- El pipeline `verl` y las rutas de referencia (`/data/smh/tdpo/...`) no se distribuyen; la reproducción completa de los experimentos requiere reconstruirlo.
- Tamaño del repo de 61,1 GB: descarga pesada y requisitos de almacenamiento/VRAM elevados.
- No hay benchmarks ni comparativas publicadas que acrediten el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step30
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
