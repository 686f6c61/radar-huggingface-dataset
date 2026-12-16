# h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Instruct

## Resumen

Sarashina2.2-1B-Tsugiki-4Dind-Instruct es un modelo de lenguaje de 1.008 millones de parametros (aproximadamente 1B) desarrollado por el usuario h-jun, resultado de un proceso de "architecture grafting" sobre el modelo base Sarashina2.2-1B-Tsugiki-4Dind-Base. Se trata de un transformer hibrido que combina DeltaNet, Multi-head Latent Attention (MLA), capas MoE y un mecanismo denominado "engram", con un bucle de razonamiento latente configurado a `latent_loops=2`.

El modelo esta especializado en japones e ingles (tags `ja` y `en`) y se distribuye bajo licencia MIT. Su relevancia radica en que, con solo 1B de parametros, incorpora tecnicas poco frecuentes en modelos de este tamano: decodificacion con bucle latente, destilacion de trazas de razonamiento verificadas de un modelo mayor (Qwen4-35B-A3B), un selector Best-of-N basado en LightGBM y un mecanismo de calculo Python offloaded (`<calc>...</calc>`).

El modelo se publica como un instruct con soporte para `trust_remote_code=True`, incluyendo definiciones de arquitectura personalizadas (`configuration_tsugiki.py`, `modeling_tsugiki.py`) y scripts auxiliares de inferencia. El repositorio ocupa 2.0 GB y contiene pesos en formato safetensors en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet, MLA, MoE y "engram" (architecture grafting) |
| Parametros totales | 1.007.991.005 (~1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con NIAH hasta 8K) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, 632 tensores, 2.02 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido que combina capas DeltaNet (atencion lineal con estado recurrentе), Multi-head Latent Attention (MLA), capas de mezcla de expertos (MoE) y un componente llamado "engram". El modelo se construye mediante "architecture grafting" sobre el modelo base Sarashina2.2-1B-Tsugiki-4Dind-Base, lo que implica reemplazar o injertar subestructuras de una arquitectura en otra en lugar de entrenar desde cero. La configuracion de inferencia activa `latent_loops=2`, es decir, dos iteraciones del bucle de razonamiento latente antes de emitir la respuesta.

El entrenamiento del modelo Instruct se realizo en dos etapas documentadas. La Stage 2b consistio en SFT con un profesor fuerte mas el split oficial `train` (no solapado con validation/test) y un 20% de replay bilingue y de textos largos. La Stage 2c activo `latent_loops=2` y anadio destilacion de 583 trazas verificadas de Qwen4-35B-A3B recogidas de nueve benchmarks de razonamiento, matematicas, codigo y agentes, junto con replay del profesor fuerte y de NIAH de 2K. Como innovacion adicional, el modelo incluye un selector Best-of-N entrenado con LightGBM (`bon_lgb_selector.pkl`, aproximadamente 1.56 ms por consulta en CPU) y un mecanismo de offload de calculo Python mediante etiquetas `<calc>...</calc>`.

## Capacidades

- Generacion de texto en japones e ingles con foco en instrucciones y razonamiento.
- Razonamiento multi-paso mediante bucle latente (`latent_loops=2`).
- Destilacion de trazas de razonamiento, matematicas, codigo y agentes procedentes de Qwen4-35B-A3B.
- Inyeccion de conocimiento "0-Step" (5/5 en la evaluacion reportada, aproximadamente 1.2 ms).
- Best-of-N con selector LightGBM en CPU para reranking de candidatos.
- Offload de calculo Python mediante etiquetas `<calc>...</calc>` (`inference.py --use-calc`).
- Recuperacion de informacion en contexto largo (NIAH-JA hasta 8K con 12/12).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en japones: el modelo esta entrenado y evaluado en japones (JSQuAD, JCommonsenseQA, Wiki-ja PPL), por lo que es adecuado para atencion al cliente o asistentes en ese idioma con respuestas de baja latencia dado su tamano de 1B.
- Razonamiento con calculo verificable: el offload `<calc>...</calc>` permite delegar operaciones aritmeticas a Python, reduciendo errores en tareas de matematicas basicas dentro de pipelines de generacion.
- Reranking Best-of-N en produccion: el selector LightGBM incluido (aproximadamente 1.56 ms por consulta en CPU) permite generar N candidatos y seleccionar el mejor sin coste apreciable de latencia.
- Recuperacion en contexto largo: con NIAH-JA 12/12 hasta 8K, es util para tareas de question answering sobre documentos japoneses de hasta 8K tokens.
- Prototipado en entornos con recursos limitados: al ser un modelo de 1B en bf16 (2.02 GB de pesos), cabe en GPUs consumer y permite iteracion rapida en investigacion de arquitecturas hibridas.
- Investigacion en architecture grafting: el repositorio incluye definiciones personalizadas (`configuration_tsugiki.py`, `modeling_tsugiki.py`, `tsugiki_*.py`) que sirven como referencia reproducible para experimentos con DeltaNet, MLA, MoE y engram.
- Evaluacion reproducible: el directorio `eval_results/` contiene logs JSON que permiten reproducir las metricas reportadas en la model card.

## Benchmarks y rendimiento

| Metrica | Profesor original (Sarashina2.2-1B) | Stage 2b (loops=1) | Stage 2c (loops=2, actual) |
|---|---:|---:|---:|
| NIAH-JA (1K-8K) | 12/12 (100%) | 11/12 (8K=67%) | 12/12 (100%, 8K=100%) |
| Wiki-ja PPL | 11.40 | 9.61 | 9.50 |
| FineWeb-en PPL | 27.67 | 19.07 | 19.23 |
| JSQuAD (150, JP) | F1 0.752 | F1 0.640 | F1 0.642 / EM 46.0% |
| JCommonsenseQA (300, JP) | 74.7% | 79.0% | 76.7% |
| 0-Step inyeccion de conocimiento | N/A | 5/5 (100%) | 5/5 (100%, ~1.2 ms) |

Valores de referencia de `lm-eval` en Stage 2b: ARC-Easy 47.5% (profesor 35.0%), HellaSwag 40.0% (profesor 39.0%), ARC-Challenge 29.0%, MMLU 28.75%.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2.0-2.5 GB para los pesos mas overhead de activaciones y KV cache; en cuantizacion de 4 bits se reduciria a alrededor de 0.7-1.0 GB (no se publican pesos cuantizados en el repositorio).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada, dado el codigo de arquitectura personalizado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza hibrida con DeltaNet y modulos personalizados hace improbable su uso directo en esos motores sin portar la arquitectura.
- Latencia y throughput: no disponibles. Se reporta que el selector Best-of-N LightGBM tarda aproximadamente 1.56 ms por consulta en CPU y que la inyeccion de conocimiento 0-Step tarda aproximadamente 1.2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Sarashina2.2-1B-Tsugiki-4Dind-Instruct | ~1B | no disponible (NIAH hasta 8K) | MIT | Hugging Face (40 descargas) | Hibrido DeltaNet+MLA+MoE+engram, bucle latente |
| Sarashina2.2-1B (profesor) | ~1B | no disponible | no disponible | Referenciado en la model card | Profesor original; PPL Wiki-ja 11.40 |
| Sarashina2.2-1B-Tsugiki-4Dind-Base | ~1B | no disponible | MIT (heredada) | Hugging Face (base_model) | Modelo base pre-instruct |

No se dispone de datos de benchmarks publicados para modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en japones e ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Los resultados de MMLU (28.75%), ARC-Challenge (29.0%) y HellaSwag (40.0%) son propios de un modelo de 1B y limitados en conocimiento general y razonamiento complejo.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python arbitrario del repositorio; debe auditarse antes de usar en produccion.
- La longitud de contexto efectiva no esta documentada mas alla de las pruebas NIAH hasta 8K; no debe asumirse una ventana mayor.
- El mecanismo de offload `<calc>...</calc>` ejecuta codigo Python; debe aislarse en un sandbox si se habilita en entornos no confiables.
- El modelo se publica con 40 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrecen garantias sobre el comportamiento del modelo.
- La arquitectura hibrida personalizada puede dificultar el despliegue en motores de inferencia estandar (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Instruct
- Modelo base: https://huggingface.co/h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
