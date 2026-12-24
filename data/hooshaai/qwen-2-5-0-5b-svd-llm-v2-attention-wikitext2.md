# Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que los bloques de atencion del decodificador han sido sustituidos quirurgicamente por una capa de atencion factorizada por SVD denominada `svd_llm_v2_attention`, perteneciente al registro de arquitecturas del proyecto NeuralOps (Attention Surgery Zoo). Lo publica la colectiva de investigacion abierta Hoosha AI.

El modelo no pretende ser un asistente de proposito general, sino una pieza de un banco de pruebas controlado para comparar arquitecturas de atencion (subcuadraticas, hibridas y de atencion completa) sobre una misma base y un mismo corpus. La sustitucion se aplica con un patron hibrido 3:1: 18 de las 24 capas usan la atencion SVD y 6 conservan atencion cuadratica completa como anclas. Tras un proceso de destilacion de conocimiento en dos etapas, el modelo alcanza una perplejidad de 185,32 en el split de validacion de WikiText-2, un dato que conviene interpretar como referencia interna del experimento y no como rendimiento conversacional.

Su relevancia actual es metodologica: demuestra que es posible injertar operadores de atencion alternativos en un transformer preentrenado pequeno (0,5B parametros) y recuperar la funcionalidad linguistica con 393 pasos de destilacion (180,4 segundos de entrenamiento), publicando pesos, metricas y topologia de forma reproducible bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5, con atencion hibrida `hybrid_3_1`: 18/24 capas con `svd_llm_v2_attention` y 6/24 capas de atencion cuadratica completa (indices 3, 7, 11, 15, 19 y 23) |
| Parametros totales | 0,5B (base Qwen2.5-0.5B; `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, 24 capas). El artefacto de pesos de atencion publicado ocupa 89,03 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la destilacion se realizo con `seq_len=512`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, solo pesos de atencion); requiere cargar la base Qwen2.5-0.5B y aplicar la cirugia antes de cargar el estado |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B, un transformer causal con GQA (14 cabezas de consulta y 2 de clave-valor, `head_dim=64`, `hidden_size=896`) y 24 capas. Sobre esa base se aplica el adaptador `QwenAttentionAdapter`, que sustituye las proyecciones de atencion por el modulo `SVDLLMV2Attention`: una atencion factorizada mediante SVD con buffers explicitos `U`, `Sigma` y `V^H` y adaptadores LoRA entrenables para la recuperacion. El modulo declara soporte para atencion causal, bidireccional, cross-attention y GQA nativo, y es un operador de atencion personalizado (`is_custom_attention = Yes`).

El patron de injerto es `hybrid_3_1`: se intervienen 18 de las 24 capas y se preservan 6 capas cuadraticas completas en los indices 3, 7, 11, 15, 19 y 23, lo que reduce el riesgo de colapso de representacion. El adaptador expande las cabezas KV 7 veces cuando es necesario y respeta el contrato de un unico `o_proj`.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). El punto de partida tras la cirugia sin entrenar es catastrofico: perplejidad causal de 242.621,87 en Stage 0. La etapa 1 (alineamiento con backbone congelado, 120 pasos, 54,5 s) omite `lm_head` y aplica MSE y coseno por capas con peso 0,25. La etapa 2 (destilacion de representacion multicapa, 273 pasos, 125,5 s) usa MSE y coseno por capas con peso 0,50. En total, 393 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando 18.045 MB de VRAM pico en FP16 autocast con parametros maestros en FP32. El resultado final es una perplejidad de validacion de 185,32.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada del modelo base tras la destilacion.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo (`supports_bidirectional`, `supports_cross_attention`), aunque el checkpoint se publica con `pipeline_tag: text-generation` y uso causal.
- Compatibilidad nativa con GQA y expansion automatica de cabezas KV.
- Capacidad de continuacion de texto y modelado de lenguaje sobre el dominio de WikiText-2 (articulos enciclopedicos en ingles).
- Integracion con el cargador universal de NeuralOps (`neuralops.hub.load_surgeried_model`).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Investigacion comparativa de arquitecturas de atencion: sirve como variante experimental dentro de un barrido controlado (leaderboard de Attention Zoo) para medir el impacto de `svd_llm_v2_attention` frente a atencion cuadratica, atencion lineal y otras variantes sobre la misma base y el mismo corpus. Su valor esta en la comparabilidad, no en la calidad absoluta.
- Reproduccion de experimentos de cirugia de atencion: el repo publica topologia (`hybrid_3_1`), hiperparametros de destilacion y metricas intermedias, lo que permite a un equipo reproducir el injerto con `apply_qwen_attention_surgery` y validar la recuperacion de perplejidad tras el cambio de operador.
- Estudio del colapso y recuperacion de representaciones: la caida de perplejidad de 242.621,87 a 185,32 en 393 pasos proporciona un caso de laboratorio para analizar cuantas capas pueden sustituirse y con que regimen de destilacion antes de degradar el modelo.
- Prototipado de operadores de atencion subcuadratica en modelos muy pequenos: con 0,5B parametros y pesos de atencion de 89,03 MB, un investigador puede iterar rapidamente (entrenamiento de minutos, no de dias) sobre nuevas variantes SVD antes de escalar a modelos mayores.
- Base para evaluaciones de perplejidad en dominios enciclopedicos en ingles: util como linea base de WikiText-2 en estudios de compresion o factorizacion de matrices de atencion.
- Docencia y formacion tecnica: el par (modelo base Qwen2.5-0.5B + cirugia + destilacion en dos etapas) es un ejemplo compacto y reproducible de modificacion arquitectonica con recuperacion por KD, adecuado para cursos de sistemas de ML.
- Validacion de flujos de despliegue de checkpoints parciales: comprueba que un pipeline que cargue pesos no completos (`strict=False`) con adaptador de atencion funciona correctamente en un entorno propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplejidad (causal LM) | 185,32 | No |

Telemetria interna del proceso de destilacion:

| Etapa / metrica | Valor | Notas |
|---|---|---|
| Perplejidad causal pre-KD (Stage 0) | 242.621,87 | Linea base cero-shot tras la cirugia |
| Perplejidad causal post-KD | 185,32 | Validacion final |
| Delta de perplejidad | -242.436,55 | Delta negativo indica recuperacion |
| Stage 1 (alineamiento con backbone congelado) | 120 pasos, 54,5 s | `lm_head` omitido; MSE + coseno por capas, peso 0,25 |
| Stage 2 (KD de representacion multicapa) | 273 pasos, 125,5 s | MSE + coseno por capas, peso 0,50 |
| Pasos y tiempo totales | 393 pasos, 180,4 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en entrenamiento | 18.045 MB | FP16 autocast con parametros maestros en FP32 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un derivado de Qwen2.5-0.5B con 24 capas y `hidden_size=896`, el modelo completo en FP16 ocupa aproximadamente 1 GB de pesos; la carga de la base y el estado de atencion es holgada en cualquier GPU consumer. No hay medicion oficial de VRAM de inferencia en la informacion disponible (solo los 18.045 MB pico del proceso de entrenamiento, que incluye estados de optimizador y destilacion).
- GPU recomendadas: para inferencia, cualquier GPU con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para reproducir el entrenamiento de destilacion se necesitan entorno a 18 GB, es decir, una A100 40GB, H100 o una consumer de 24 GB (RTX 3090/4090) con margen.
- Cabe en GPU consumer: si, tanto en inferencia como, con holgura, el entrenamiento medido a 18.045 MB en una GPU de 24 GB.
- Opciones de despliegue: la ruta documentada es cargar Qwen2.5-0.5B con `transformers`, aplicar `apply_qwen_attention_surgery` y cargar `attention_weights.safetensors` con `strict=False`; tambien existe la API `neuralops.hub.load_surgeried_model`. No se documenta exportacion a GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, dado que el operador de atencion es personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Notas |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2 | 0,5B | No disponible | 185,32 (validacion, autor) | MIT | Atencion hibrida SVD, checkpoint experimental |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (modelo base, dato externo a la ficha) | No disponible en la informacion proporcionada | Apache-2.0 | Modelo de referencia sobre el que se aplica la cirugia |
| Otras variantes del Attention Zoo (NeuralOps) | 0,5B | No disponible | No disponible | MIT (según el repo del proyecto) | Consultar el leaderboard del proyecto para el barrido completo |

No se dispone en la informacion proporcionada de cifras de benchmarks de tareas ni de perplejidad de los modelos comparables, por lo que la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion: su objetivo es comparar arquitecturas de atencion, no servir como asistente. La perplejidad de 185,32 en WikiText-2 es muy alta para un modelo de 0,5B bien ajustado, lo que indica una degradacion sustancial frente al modelo base.
- Solo soporta ingles. No hay datos de rendimiento multilingue.
- Lenguaje: el checkpoint se ha destilado exclusivamente sobre WikiText-2, un corpus enciclopedico en ingles; el comportamiento fuera de ese dominio y en tareas conversacionales o de codigo no esta evaluado y es probablemente deficiente.
- Riesgo alto de alucinacion y de generacion incoherente, coherente con la perplejidad reportada. No debe usarse en produccion orientada a usuarios sin una evaluacion propia exhaustiva.
- El artefacto publicado contiene solo los pesos de atencion (89,03 MB), no el modelo completo: es obligatorio descargar Qwen2.5-0.5B y aplicar la transformacion de cirugia antes de cargar el estado. Cargar el repo como un modelo de transformers convencional no funciona.
- Dependencia de codigo externo: la carga requiere el paquete NeuralOps y el script `scripts/benchmarks/qwen_zoo_train_mix.py` del repositorio del proyecto; conviene revisar la compatibilidad de versiones y la procedencia del codigo.
- Las metricas del `model-index` no estan verificadas (`verified: false`); son cifras declaradas por el autor.
- El operador de atencion personalizado impide, en principio, el uso directo de motores de inferencia que solo admiten atencion estandar (vLLM, TGI, llama.cpp) sin trabajo de integracion adicional.
- Incoherencia documental a revisar: los ejemplos de la model card utilizan el identificador `tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2`, mientras que el repo publicado es `Hooshaai/...`; habra que ajustar el `repo_id` al cargar.
- Sesgos: los propios de WikiText-2 (sesgo enciclopedico y de genero/entidades en textos de Wikipedia en ingles) y los heredados de Qwen2.5-0.5B. No hay analisis de sesgos publicado en la informacion disponible.
- Licencia MIT: permite uso comercial y modificaciones, pero no hay garantia alguna sobre la calidad o idoneidad del modelo. La model card incluye ademas una declaracion de uso de IA (`AIP-2`) para la documentacion del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA del autor: https://tahamajlesi.me/ai-policy/
