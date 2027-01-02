# basically-experimental/Dusty-10M-v1.0.1

## Resumen

Dusty-10M-v1.0.1 es un modelo de lenguaje base de muy pequeno tamano (9,84 millones de parametros) desarrollado por basically-experimental y publicado en Hugging Face. Su relevancia principal no radica en el rendimiento, sino en su arquitectura hibrida experimental: combina bloques GRU (recurrentes) con un bloque NSA (Native Sparse Attention) a lo largo de 13 capas, lo que lo convierte en un banco de pruebas para investigaciones sobre atencion dispersa y modelos recurrentes ligeros.

Al tratarse de un modelo base con un vocabulario de 4.096 tokens y entrenado sin plantilla de conversacion, no esta orientado a uso conversacional. Sus puntuaciones en benchmarks estandar (ARC, PIQA, HellaSwag) son bajas y consistentes con un modelo de este tamano, lo que lo hace util principalmente como objeto de estudio, no como componente de produccion.

Su contexto de entrenamiento es de 4.096 tokens (con un maximo configurado de 16.384), y la implementacion exige recalcular la secuencia completa en cada paso de generacion, sin cache KV ni estado recurrente incremental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 7 bloques GRU + 1 bloque NSA + 5 bloques GRU (13 capas) con atencion dispersa nativa |
| Parametros totales | 9.843.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; maximo configurado de 16.384 (sin garantia de calidad en contexto largo) |
| Tipos de cuantizacion | No disponible (la model card solo menciona FP32 en CPU) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors, con codigo personalizado (`custom_code`, tipo `pebble_1_5`) |

Detalles adicionales de arquitectura: hidden size 288, vocabulario de 4.096 tokens, anchuras FFN de 224 (GRU) y 192 (NSA), 16 cabezas de consulta con 1 cabeza KV, dimension de cabeza 16, bloques de compresion de 64 tokens, hasta 16 bloques seleccionados y ventana deslizante de 256 tokens. Embeddings ligados (tied embeddings) y RoPE.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida poco convencional: su columna vertebral son bloques GRU (recurrentes) intercalados con un unico bloque de atencion dispersa NSA. La atencion usa 16 cabezas de consulta y una sola cabeza KV (GQA), dimension de cabeza 16, un compresor aprendido con visibilidad causal de bloques comprimidos de 64 tokens, seleccion de hasta 16 bloques forzados y una ventana deslizante de 256 tokens. Ademas se aplican puertas sigmoideas independientes por rama de atencion. La implementacion es puramente PyTorch y soporta CPU en FP32 sin necesidad de FLA, Triton ni GPU; NSA evalua las consultas por trozos para acotar la memoria temporal, aunque el calculo bruto sigue siendo cuadratico en la longitud de secuencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el autor indica que es un modelo base sin ajuste conversacional. Una limitacion tecnica destacable: `use_cache=False` es obligatorio (la generacion recalcula toda la secuencia, sin cache KV ni estado recurrente incremental), y no se soportan las salidas completas de matriz de atencion ni la decodificacion con cache. El forward devuelve `CausalLMOutputWithPast` y espera etiquetas sin desplazar.

## Capacidades

- Generacion de texto autoregresiva basica en modelo base (sin chat template).
- Razonamiento aritmetico elemental (ArithMark 2.0 y 3.0 en torno al 28-30%).
- Completado de codigo a nivel muy basico (30% en code_completion de BananaMind Instruct Bench; 0/300 en la evaluacion instruct).
- Capacidad multilingue limitada al vocabulario de 4.096 tokens; idiomas concretos no disponibles.
- Sin soporte de tool calling, function calling ni agentes (no documentado y ajena al tipo de modelo).
- Sin capacidades de vision ni audio.
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion en arquitecturas hibridas GRU + atencion dispersa: el modelo sirve como base reproducible (9,84M parametros, codigo PyTorch puro) para experimentar con NSA, compresores aprendidos y puertas por rama en un entorno sin GPU.
- Validacion de implementaciones: incluye `test_model.py` y `validation.json` para comprobar carga, generacion, serializacion, padding y calculo de perdida con pesos sinteticos, lo cual es util como referencia de integracion con Transformers 4.57.6 y 5.22.2.
- Docencia y formacion: su tamano (menos de 10M de parametros) permite ejecutar forward completos en CPU y estudiar el flujo de un LLM completo, incluido causal masking y perdida no desplazada.
- Prototipado de decodificacion sin cache: el requisito `use_cache=False` y el recalculado completo de la secuencia lo convierten en un caso de estudio sobre el coste de no mantener estado KV.
- Pruebas de cuantizacion e integracion de toolchains (aunque no se documentan cuantizaciones oficiales, el peso en FP32 es manejable para test de pipelines de conversion).
- Generacion de texto de juguete y completados cortos en corpus de dominio muy acotado, siempre dentro de los 4.096 tokens de entrenamiento y con expectativas de calidad bajas.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Metrica | Score |
|---|---|---|
| ARC-Easy | acc_norm | 30,47% |
| ARC-Challenge | acc_norm | 22,35% |
| PIQA | acc_norm | 53,16% |
| HellaSwag | acc_norm | 26,88% |
| ArithMark 2.0 | - | 28,20% |
| ArithMark 3.0 | - | 29,80% |
| Intelligence Index | - | 4,07 |

BananaMind Base Bench 1.1 (Elo global 913; accuracy 134/350 = 38,29%; accuracy ponderada 37,06%):

| Categoria | Elo | Correctos | Accuracy | Ponderada |
|---|---:|---:|---:|---:|
| language_completion | 989 | 31/50 | 62,00% | 61,78% |
| commonsense | 758 | 14/50 | 28,00% | 24,92% |
| world_knowledge | 942 | 25/50 | 50,00% | 48,28% |
| context_tracking | 821 | 15/50 | 30,00% | 27,07% |
| quantitative | 892 | 15/50 | 30,00% | 29,34% |
| logical_reasoning | 1007 | 19/50 | 38,00% | 37,62% |
| code_completion | 985 | 15/50 | 30,00% | 35,35% |

BananaMind Instruct Bench 1.1: Elo global 40, tasa de acierto bruta 0/300 (0,00%), puntuacion ponderada 0,00%. El propio autor senala que es coherente con que se trate de un modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 40 MB solo para pesos (9,84M de parametros x 4 bytes), mas activaciones y estados recurrentes; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; la model card indica que funciona en CPU FP32 sin FLA ni Triton. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: si, en todas las actuales (RTX 3060, RTX 4090, etc.), con uso de VRAM despreciable.
- Opciones de despliegue: carga directa con Transformers (AutoModel / AutoModelForCausalLM) usando `trust_remote_code=True`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Advertencia: al exigir `use_cache=False`, cada token generado implica un forward completo de la secuencia, lo que hace la generacion costosa incluso para un modelo de este tamano; el calculo NSA sigue siendo cuadratico.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada; no hay referencias a modelos alternativos de arquitectura comparable (hibrida GRU + atencion dispersa de ~10M de parametros) en la model card ni en los metadatos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dusty-10M-v1.0.1 | 9,84M | 4.096 (config. 16.384) | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base sin chat template ni alineacion instruct; el BananaMind Instruct Bench da 0/300, por lo que no debe usarse en tareas conversacionales sin ajuste.
- Rendimiento bajo en benchmarks de sentido comun y razonamiento (HellaSwag 26,88%, PIQA 53,16%), lo que implica alta probabilidad de respuestas incoherentes o erroneas; riesgo de alucinacion elevado.
- Contexto de entrenamiento de 4.096 tokens; el maximo configurado de 16.384 no garantiza calidad en secuencias largas, segun el propio autor.
- `use_cache=False` obligatorio: no hay decodificacion incremental ni cache KV, lo que penaliza fuertemente latencia y coste en generacion.
- No se soportan salidas de matriz de atencion completa ni decodificacion con cache; solo position IDs secuenciales activos.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; el repo figura con tamano de 0.0 GB y solo 4 descargas.
- Idiomas no documentados y vocabulario muy reducido (4.096 tokens), lo que limita la cobertura linguistica, especialmente en castellano.
- Validacion preliminar: el autor indica que las pruebas se hicieron con pesos sinteticos y que los pesos privados originales no se usaron en las comprobaciones, y no se reivindica calidad de checkpoint.
- Implementacion con codigo personalizado (`custom_code`), lo que exige `trust_remote_code=True` y aumenta los riesgos de seguridad al cargarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/basically-experimental/Dusty-10M-v1.0.1
- Model card completa (referencia): https://huggingface.co/basically-experimental/Dusty-10M-v1.0.1/raw/main/README.md
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
