# Hooshaai/qwen-2.5-0.5b-moba-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-moba-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atencion del decoder por una implementacion de **MoBA (Mixture of Block Attention)**, una atencion subcuadratica orientada a contexto largo. El modelo forma parte del proyecto NeuralOps "Attention Zoo" y se ha recuperado mediante destilacion de conocimiento en dos etapas sobre WikiText-2.

El interes practico no es la calidad final del modelo (0,5B parametros, perplexity de 32,15 en WikiText-2), sino que sirve como **prueba de concepto reproducible** de que se puede reemplazar la atencion cuadratica de un transformer por un operador subcuadratico en un patron hibrido 3:1 y recuperar buena parte del rendimiento perdido con solo 240 pasos de destilacion (unos 181 segundos de entrenamiento). Es relevante para investigadores que exploran alternativas a la atencion densa y para desarrolladores que quieran inspeccionar el contrato de adaptacion de atencion en la libreria NeuralOps.

Arquitectura transformer decoder-only con atencion hibrida (18 de 24 capas con MoBA, 6 capas con atencion cuadratica completa), 0,5B parametros, contexto nativo de Qwen2.5-0.5B, licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con atencion hibrida MoBA 3:1 |
| Parametros totales | ~0,5B (heredados de Qwen2.5-0.5B; `hidden_size=896`, 24 capas, 14 cabezas Q, 2 cabezas KV, `head_dim=64`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea `torch.float16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,45 MB; `attention_weights.safetensors` 86,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion con el patron `hybrid_3_1`: 18 de las 24 capas se transplantan a `moba_attention` mediante `QwenAttentionAdapter`, mientras que 6 capas ancla conservan atencion cuadratica completa en los indices `[3, 7, 11, 15, 19, 23]`. El adaptador mapea las proyecciones de `Qwen2Attention` (14 cabezas de query, 2 de KV, `head_dim=64`, `hidden_size=896`) con expansion automatica de cabezas KV 7x cuando es necesario y respeta el contrato de un unico `o_proj`.

MoBA funciona por bloques: para cada bloque de queries se calculan puntuaciones de centroide a nivel de bloque, se seleccionan los `top-k` bloques de claves mas relevantes (`topk=64` en el entrenamiento) y se ejecuta atencion densa dentro de los bloques seleccionados mas el bloque diagonal visible por causalidad. El modulo declara soporte causal, bidireccional, cross-attention, GQA nativo y operador de atencion personalizado; el soporte de RoPE figura como `N/A`.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`): tras la cirugia, la perplexity causal zero-shot cae a 151,45; la etapa 1 (alineamiento con backbone congelado, `lm_head` omitido, MSE y coseno por capa con peso 0,25) dura 73 pasos (54,3 s) y la etapa 2 (destilacion multi-capa de representaciones, peso 0,50) dura 167 pasos (125,9 s). En total, 240 pasos y 180,6 s con `seq_len=512`, `grad_accum=4`, FP16 autocast con parametros maestros en FP32 y un pico de VRAM de 16.049 MB. La perplexity final es 32,15 (delta de -119,30).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento y generacion de codigo basicos, heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilacion sobre WikiText-2.
- Atencion subcuadratica por bloques (MoBA) con seleccion `top-k` de bloques, pensada para reducir el coste de contexto largo.
- Soporte de atencion causal, bidireccional y cross-attention a nivel de modulo.
- Soporte nativo de GQA (14 cabezas Q / 2 cabezas KV) con expansion 7x en las capas transplantadas.
- Capacidades conversacionales declaradas en los tags, pero sin datos de evaluacion que las respalden.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Investigacion sobre atenciones subcuadraticas:** banco de pruebas para comparar MoBA frente a atencion densa en un modelo pequeno y con un protocolo de destilacion reproducible (240 pasos, 181 s). Adecuado porque el checkpoint incluye las metricas de cada etapa.
- **Prototipado de cirugia de atencion en NeuralOps:** validar el contrato de `QwenAttentionAdapter` y el patron `hybrid_3_1` antes de aplicarlo a modelos mayores, ya que el repo publica los pesos de atencion por separado (`attention_weights.safetensors`, 86,24 MB).
- **Experimentos de contexto largo en hardware modesto:** el modelo de 0,5B con pesos en FP16 (menos de 1 GB) cabe en cualquier GPU consumer, lo que permite medir el ahorro de memoria y latencia de MoBA sin infraestructura dedicada.
- **Generacion de texto en ingles de bajo coste:** completado de texto y generacion corta en tareas de dominio general, con la advertencia de que la calidad esta limitada por el ajuste a WikiText-2.
- **Linea base para destilacion de conocimiento:** servir como referencia de "estudiante" en pipelines de KD por capas (MSE + coseno) frente a un profesor mayor, reutilizando los hiperparametros publicados.
- **Docencia y reproduccion de papers:** ilustrar de forma practica como se reemplaza la atencion cuadratica por un esquema de bloques dispersos y cuanto rendimiento se recupera con destilacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Perplexity (Causal LM) | `Salesforce/wikitext` / `wikitext-2-raw-v1` / validation | 32,15 |

Telemetria interna del proceso de destilacion (declarada por el autor):

| Etapa | Valor |
|---|---|
| Perplexity causal pre-KD (etapa 0) | 151,45 |
| Perplexity causal post-KD | 32,15 |
| Delta de perplexity | -119,30 |
| Etapa 1 (alineamiento, backbone congelado) | 73 pasos, 54,3 s |
| Etapa 2 (KD multi-capa) | 167 pasos, 125,9 s |
| Total | 240 pasos, 180,6 s |
| Pico de VRAM | 16.049 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** inferior a 1 GB en FP16 para los pesos del modelo (944,45 MB en `model.safetensors` mas 86,24 MB de `attention_weights.safetensors`), mas la memoria de activaciones y KV cache segun la longitud de secuencia.
- **GPU recomendadas:** cualquier GPU con al menos 2 GB de VRAM; el entrenamiento de la destilacion se ejecuto con un pico de 16.049 MB, compatible con una RTX 4090 (24 GB) o una A100/H100.
- **GPU consumer:** si, cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia lenta.
- **Opciones de despliegue:** la model card usa `transformers` (`AutoModelForCausalLM`) junto con `apply_qwen_attention_surgery` de NeuralOps, o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el operador MoBA es personalizado y requiere la implementacion de NeuralOps.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-moba-attention-wikitext2` | ~0,5B | no disponible | PPL WikiText-2: 32,15 | MIT | Hugging Face (71 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | ~0,5B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun modelo base, no confirmado aqui) | Hugging Face |
| Alternativas de 0,5B con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos con atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma:** solo ingles declarado; el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- **Calidad limitada:** la destilacion se hizo exclusivamente sobre WikiText-2 con 240 pasos, por lo que el modelo esta especializado en ese dominio y puede degradarse en tareas generales, codigo o matematicas respecto al Qwen2.5-0.5B original.
- **Riesgo de alucinacion:** alto, propio de un modelo de 0,5B y agravado por el ajuste a un corpus enciclopedico de dominio estrecho.
- **Dependencia de codigo externo:** la inferencia requiere la implementacion de `moba_attention` y `QwenAttentionAdapter` del repositorio NeuralOps; no es un checkpoint autonomo con `transformers` estandar.
- **Sesgos:** no se documentan analisis de sesgos; hereda los del modelo base y los de WikiText-2.
- **Licencia:** MIT, lo que permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que conviene verificar antes de produccion.
- **Datos no verificados:** la metrica de perplexity figura con `verified: false` en el model-index.
- **Inconsistencia de identificador:** el ejemplo de la model card usa el identificador `tahamajs/qwen-2.5-0.5b-moba-attention-wikitext2`, distinto del ID del repositorio (`Hooshaai/...`), lo que puede causar errores al cargar el modelo.
- **Soporte de RoPE:** el modulo declara `supports_rope: N/A`, lo que puede afectar a la extrapolacion de contexto mas alla de la longitud de entrenamiento (`seq_len=512`).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-moba-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks (referencia truncada en la model card): https://huggingface.co/Hooshaai/neuralops-resu
