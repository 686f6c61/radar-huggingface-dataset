# alea-institute/alea-qwen35-1.5b-foundations-v2-125b

## Resumen

ALEA Qwen 3.5 1.5B (`d2048_12L_32E`) — Foundations v2 (125B) es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por alea-institute, entrenado desde cero sobre el dataset alea-foundations v2 con un currículo de tipo smoothstep y un presupuesto de 125 000 millones de tokens. Cuenta con 1 465 484 800 parámetros totales y 616 138 240 parámetros activos (347,7 millones activos no de embedding), con una anchura oculta de 2048, 12 capas y 32 expertos enrutados con top-2 más un experto compartido.

El modelo emplea una arquitectura híbrida denominada qwen3_5_moe que alterna bloques GatedDeltaNet con bloques de atención completa en un patrón `[3x GatedDeltaNet, 1x FullAttn] x 3`, lo que combina atención lineal con atención cuadrática clásica. Su relevancia actual reside en que es un experimento abierto de preentrenamiento limpio desde el paso 0, con receta de entrenamiento documentada (packing aislado por documento, balanceo MoE sin auxiliares, AdamW fusionado y Z-loss), lo que lo hace útil para investigadores que estudian estabilidad y dinámica de entrenamiento de arquitecturas híbridas MoE a escala reducida.

Se publica etiquetado como experimental, sin información de licencia ni de idiomas en la model card, y con soporte nativo de tokens especiales SW64K para chat y documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida qwen3_5_moe: `[3x GatedDeltaNet, 1x FullAttn] x 3`, 12 capas, d=2048 |
| Parametros totales | 1 465 484 800 |
| Parametros activos | 616 138 240 (347,7 M activos no de embedding) |
| Longitud de contexto | 32 768 (`max_position_embeddings=32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga con transformers y `trust_remote_code=False`) |

Detalles adicionales de la arquitectura: 16 cabezas de consulta y 4 cabezas KV (`head_dim=128`), 16/16 cabezas GDN, 32 expertos enrutados con top-2 y `ff=384` más un experto compartido con `ff=768`, embeddings SW64K sin atar de 65 536 entradas y `rope_theta=1e7`.

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con bloques GatedDeltaNet (un mecanismo de atención lineal con estado recurrente y convolución causal `causal_conv1d`) intercalados con bloques de atención completa con GQA, en proporción 3:1. La alimentación se resuelve mediante una capa MoE con 32 expertos enrutados top-2 y un experto compartido, sumada a un vocabulario SW64K sin ataduras de embedding.

El entrenamiento parte del paso 0 / shard 0 de foundations-v2 sobre el dataset alea-institute/alea-foundations con un currículo smoothstep de 125B de tokens. La receta v2.1 incluye packing de secuencias aislado por documento con resets de estado (`cu_seqlens`) para GatedDeltaNet y `causal_conv1d`, máscaras causales en bloque diagonales mediante `FlexAttention(enable_gqa=True)` para la atención completa, y reseteo de `position_ids` por documento. El balanceo MoE usa un esquema proporcional centrado en cero sin términos auxiliares (`gamma=1.5e-4`, `decay=1e-3`, anealing a 0 en el 10 % final). El optimizador es AdamW fusionado en tres grupos con `wd=0.1` para pesos ocultos y expertos, `wd=0.01` para embedding y `lm_head`, y `wd=0.0` para `A_log`, `dt_bias`, `conv1d`, normalizaciones y routers. Se añaden Z-loss fusionado de LM-head (`1e-4`) y de router (`1e-4`). El `peak_lr` es 3.0e-4 con 2000 pasos de warmup y cooldown `1 - sqrt(t)` hasta 0.01x entre el 80 % y el 100 % del entrenamiento, con `beta2=0.98`. Los hashes de la agenda (manifest y tape) están fijados y documentados.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Preentrenamiento base: no se indica ajuste por instrucciones ni RLHF, por lo que el modelo se presenta como checkpoint de preentrenamiento.
- Soporte nativo de plantilla de chat mediante tokens especiales (`<|start|>`, `<|end|>`, `<|pad|>`, `<|eot|>`, `<|system|>`, `<|user|>`, `<|assistant|>`).
- Contexto de hasta 32 768 tokens.
- Arquitectura hibrida con atención lineal (GatedDeltaNet) y atención completa con GQA.
- MoE con 32 expertos enrutados top-2 y experto compartido, con enrutamiento documentado.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre estabilidad de entrenamiento MoE: reproducir la receta v2.1 (balanceo sin auxiliares, Z-loss, AdamW en tres grupos) usando los hashes de manifest y tape fijados para comparar curvas de pérdida y comportamiento del router.
- Estudio de arquitecturas hibridas GatedDeltaNet/FullAttn: el checkpoint permite medir el efecto de la proporción 3:1 entre atención lineal y completa en tareas de memoria de contexto largo dentro de 32 768 tokens.
- Linea base para experimentos de preentrenamiento a escala 1.5B: sirve como referencia de paso 0/shard 0 en barridos de hiperparametros sobre el dataset alea-foundations.
- Evaluacion de tokenizacion SW64K: los tokens especiales de documento y chat permiten probar packing por documento y reseteo de estado en pipelines de entrenamiento propio.
- Despliegue experimental en entornos de investigacion con transformers: carga directa mediante `AutoModelForCausalLM` y `PreTrainedTokenizerFast` sin `trust_remote_code`, con `eos_token_id=[7, 1]` y `pad_token_id=2` preconfigurados en `generation_config.json`.
- Analisis de eficiencia computacional: al activar solo 616M parametros de 1 465M, permite medir el equilibrio entre calidad y coste de activacion en comparacion con modelos densos de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 1 465 484 800 parametros totales, las estimaciones por cuantizacion deberian calcularse en el momento del despliegue; la model card no publica cifras.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: la model card documenta carga con la libreria transformers (`AutoModelForCausalLM.from_pretrained(..., dtype="auto")` y `PreTrainedTokenizerFast`), con `trust_remote_code=False`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alea-institute/alea-qwen35-1.5b-foundations-v2-125b | 1 465 484 800 / 616 138 240 | 32 768 | Sin benchmarks publicados | no disponible | Hugging Face (transformers) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental por el propio autor; no debe tratarse como modelo listo para produccion.
- Es un checkpoint de preentrenamiento (paso 0 / shard 0 de foundations-v2): no hay evidencia de ajuste por instrucciones, RLHF ni DPO en la informacion disponible.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no declarados: no se garantiza cobertura multilingue.
- No se han publicado benchmarks, por lo que no hay evaluacion cuantitativa de calidad, sesgos o alucinacion.
- El contexto maximo documentado es 32 768 tokens; no hay datos sobre comportamiento mas alla de esa longitud.
- Las etiquetas de plantilla de chat usan tokens especiales propios (SW64K); un uso incorrecto del tokenizador o de los `position_ids` por documento puede degradar la generacion.
- No se especifica el formato de pesos ni opciones de cuantizacion, lo que complica el despliegue en entornos sin transformers.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-1.5b-foundations-v2-125b
- Dataset alea-foundations (revision fijada): https://huggingface.co/datasets/alea-institute/alea-foundations/tree/747b78e711e6dab6367ef55469c99da25ed3c1dd
- Resultados web no relevantes (empresas de mobiliario, sitio de matemáticas y enciclopedia sobre el término "aléa"), sin relacion con el modelo.
