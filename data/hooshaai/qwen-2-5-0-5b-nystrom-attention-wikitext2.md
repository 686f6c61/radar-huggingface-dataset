# Hooshaai/qwen-2.5-0.5b-nystrom-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-nystrom-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion del decoder por un operador de atencion subcuadratica `NystromAttention` (Nystromformer con Nystrom causal por bloques), implementado en la libreria NeuralOps. El modelo conserva 6 capas de atencion cuadratica completa como anclas, siguiendo un patron intercalado 3:1 (`hybrid_3_1`). Lo desarrolla Hoosha AI (Mohammad Taha Majlesi) dentro del proyecto NeuralOps Attention Zoo.

El objetivo no es superar al modelo base en calidad, sino demostrar que un bloque de atencion subcuadratica puede injertarse en un transformer preentrenado y recuperar su comportamiento mediante destilacion de conocimiento en dos etapas, reduciendo el coste de atencion a largo plazo. Tras la cirugia, la perplejidad en WikiText-2 se degrada de forma severa (434,12) y la destilacion la recupera hasta 34,02 en 421 pasos y unos 180 segundos de entrenamiento.

Es relevante ahora porque documenta de forma reproducible y con telemetria completa un flujo de "surgery + distillation" para atencion eficiente, un patron cada vez mas habitual para adaptar modelos ya entrenados a operadores lineales o subcuadraticos sin reentrenar desde cero. El checkpoint solo contiene pesos de atencion (`attention_weights.safetensors`, 86,28 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2) con atencion hibrida: 18/24 capas con `NystromAttention` y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5 B (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `seq_len=512`; el contexto nativo de Qwen2.5-0.5B no se declara en la informacion) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 86,28 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica el patron `hybrid_3_1`: se transplantan 18 de las 24 capas con `nystrom_attention` mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de `o_proj` unico. Las capas con atencion cuadratica completa se conservan en los indices 3, 7, 11, 15, 19 y 23. El operador `NystromAttention` soporta atencion causal autorregresiva, bidireccional, cross-attention y GQA nativo; el soporte de RoPE aparece como `N/A` en la tabla de capacidades del modulo.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) ejecuta 128 pasos en 54,5 s con `lm_head` saltado y perdida MSE + coseno por capas con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 293 pasos en 125,3 s con peso 0,50. En total, 421 pasos en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con autocast FP16 y parametros maestros del estudiante en FP32, alcanzando un pico de 14.818 MB de VRAM. La perplejidad causal pasa de 434,12 (linea base cero-shot tras la cirugia) a 34,02, una delta de -400,10.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Atencion causal subcuadratica en 18 de las 24 capas, con anclas cuadraticas para preservar calidad local.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo (utilidad para experimentos, no para el checkpoint tal cual).
- Soporte nativo de GQA en el operador de atencion.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible; al ser un checkpoint de investigacion sobre el modelo base, no hay garantia de que estas funciones se conserven tras la cirugia.

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas reproducible para medir el impacto de sustituir capas de atencion cuadratica por Nystrom en un transformer preentrenado, con telemetria de perplejidad antes y despues de la destilacion.
- Validacion de pipelines de "attention surgery": punto de partida para aplicar el mismo flujo (`apply_qwen_attention_surgery` + destilacion en dos etapas) a otros modelos Qwen o a otros operadores del `ATTENTION_REGISTRY`.
- Experimentos de destilacion de conocimiento: la telemetria detallada (pasos, tiempos, VRAM, pesos de perdida) permite reproducir y comparar estrategias de alineamiento capa a capa con backbone congelado frente a destilacion multicapa.
- Prototipado de modelos ligeros en ingles: con 0,5 B de parametros y pesos de atencion de 86 MB, es viable para pruebas de generacion de texto en entornos con recursos muy limitados, siempre que se acepte la perdida de calidad frente al base.
- Benchmarking de eficiencia de atencion: comparar latencia y memoria de las capas Nystrom frente a las cuadraticas en secuencias de 512 tokens o mas, usando las 6 capas ancla como referencia interna.
- Docencia y divulgacion: ejemplo concreto y verificable de como se degrada y se recupera un modelo tras modificar su mecanismo de atencion, con numeros publicados (434,12 -> 34,02 de perplejidad).
- Base para fine-tuning posterior: al estar bajo licencia MIT y sobre Qwen2.5-0.5B, puede servir como inicializacion para tareas especificas en ingles una vez validada la calidad de generacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 34,02 |

Telemetria de entrenamiento declarada:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0, cero-shot tras cirugia) | 434,12 |
| Perplejidad causal post-KD | 34,02 |
| Delta de perplejidad | -400,10 |
| Etapa 1 (alineamiento con backbone congelado) | 128 pasos (54,5 s) |
| Etapa 2 (destilacion de representaciones multicapa) | 293 pasos (125,3 s) |
| Pasos y tiempo totales | 421 pasos / 180,1 s |
| VRAM pico | 14.818 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5 B en FP16, el peso completo ronda 1 GB; el checkpoint publicado solo contiene 86,28 MB de pesos de atencion, por lo que hay que cargar tambien el modelo base `Qwen/Qwen2.5-0.5B`.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en el entrenamiento se uso una GPU con al menos 14.818 MB de VRAM (clase RTX 4090 o A10/A100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2-4 GB de VRAM libres en FP16, y en CPU con cuantizacion (aunque no se publican pesos cuantizados).
- Opciones de despliegue: la via documentada es `neuralops.hub.load_surgeried_model` o la carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y es poco probable sin conversion previa, ya que el operador de atencion es personalizado.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es el tiempo de entrenamiento (180,1 s para 421 pasos con `seq_len=512` y `grad_accum=4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-nystrom-attention-wikitext2 | 0,5 B | No disponible | 34,02 (declarada) | MIT | Hugging Face (77 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (proyecto NeuralOps) | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El checkpoint solo incluye pesos de atencion: no es un modelo autonomo; requiere cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargar `attention_weights.safetensors` con `strict=False`.
- La perplejidad de 34,02 es el resultado declarado por el autor y figura como no verificada (`verified: false`) en el model-index.
- El modelo se entrena y evalua solo en ingles y sobre WikiText-2; no hay evidencia de generalizacion a otras tareas, dominios o idiomas.
- La perplejidad tras la cirugia sin destilacion (434,12) indica que el injerto degrada gravemente el modelo; cualquier uso en produccion exige validar la calidad de generacion frente al base.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; no asumir que se conservan del modelo base.
- El soporte de RoPE del operador aparece como `N/A`, lo que puede afectar al comportamiento en secuencias largas; la longitud de contexto efectiva no esta documentada.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia, que debe verificarse por separado.
- El codigo de carga de la model card hace referencia a `tahamajs/qwen-2.5-0.5b-nystrom-attention-wikitext2` y a `scripts.benchmarks.qwen_zoo_train_mix`, mientras que el ID publicado es `Hooshaai/qwen-2.5-0.5b-nystrom-attention-wikitext2`; hay que ajustar las rutas y el ID al reproducir el ejemplo.
- El proyecto es de investigacion, con 77 descargas y 0 likes; no hay garantia de mantenimiento ni de soporte de la libreria `neuralops`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-nystrom-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
