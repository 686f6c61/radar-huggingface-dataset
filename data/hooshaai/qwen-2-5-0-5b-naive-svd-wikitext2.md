# Hooshaai/qwen-2.5-0.5b-naive-svd-wikitext2

## Resumen

`qwen-2.5-0.5b-naive-svd-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hooshaai / Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atencion del decodificador por un modulo de atencion subcuadratica basado en SVD truncada ingenua (`NaiveSVDAttention`, clave de registro `naive_svd`), dentro del proyecto NeuralOps Attention Zoo. El modelo no es un modelo base nuevo, sino un banco de pruebas para evaluar si una atencion aproximada por SVD puede recuperarse mediante destilacion de conocimiento en dos etapas.

La relevancia es metodologica: el checkpoint documenta de forma transparente la caida de perplexity tras la cirugia (205.383,89 en WikiText-2 en zero-shot) y su recuperacion parcial hasta 279,98 tras 446 pasos de destilacion (180,3 s de entrenamiento, 15.111 MB de VRAM pico en FP16). El resultado es un modelo de 0,5 mil millones de parametros con licencia MIT que sirve como referencia reproducible de una linea base de atencion subcuadratica sin adaptadores de recuperacion, no como sustituto de Qwen2.5-0.5B en produccion.

El repositorio solo contiene los pesos de atencion (`attention_weights.safetensors`, 57,16 MB) mas `config.json` y `tokenizer.json`; el modelo base debe descargarse por separado y aplicar la cirugia antes de cargar el estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `NaiveSVDAttention` y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; el repo solo almacena los pesos de atencion, 57,16 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors y el ejemplo de uso carga el modelo base en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors), `config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (`hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, GQA 7:1) y aplica un patron de cirugia `hybrid_3_1`: se sustituyen 18 de las 24 capas por `NaiveSVDAttention` mediante `QwenAttentionAdapter` (contrato de `o_proj` unico y expansion automatica de cabezas KV) y se conservan 6 capas cuadraticas completas como anclas en los indices `[3, 7, 11, 15, 19, 23]`. El modulo `NaiveSVDAttention` soporta atencion causal, bidireccional, cross-attention y GQA nativo, con operador de atencion personalizado (`is_custom_attention=True`).

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`): etapa 1 de alineacion con backbone congelado (135 pasos, 54,1 s, `lm_head` omitido, MSE y coseno de estados ocultos con peso 0,25) y etapa 2 de destilacion de representaciones multicapa (311 pasos, 126,0 s, MSE y coseno con peso 0,50). En total, 446 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 con parametros maestros en FP32 y un pico de 15.111 MB de VRAM. La perplexity causal pasa de 205.383,89 antes de la destilacion a 279,98 despues, una delta de -205.103,91.

## Capacidades

- Generacion de texto autoregresiva causal, con soporte para modo conversacional segun los tags del repositorio.
- Razonamiento y conocimiento general limitados por el modelo base de 0,5B y por el deterioro introducido por la cirugia de atencion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la perplexity de 279,98 en WikiText-2 sugiere una calidad de lenguaje muy degradada respecto al base.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: atencion subcuadratica experimental (`naive_svd`) con atencion causal, bidireccional y cross-attention, util como banco de pruebas de arquitecturas de atencion.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite reproducir el efecto de sustituir capas de atencion por SVD truncada y medir la recuperacion con destilacion en dos etapas, usando la perplexity de WikiText-2 como metrica de control.
- Linea base de ablaciones: sirve como referencia "sin adaptadores de recuperacion" para comparar contra variantes calibradas del mismo registry (`MinimalSVDAttention` y similares) dentro de NeuralOps Attention Zoo.
- Validacion de infraestructura de cirugia: el ejemplo de `apply_qwen_attention_surgery` con patron `hybrid_3_1` permite probar el pipeline de adaptadores `QwenAttentionAdapter` y el contrato de `o_proj` unico en un modelo pequeno.
- Pruebas de carga modulares: el repositorio de 0,1 GB y el cargador `load_surgeried_model` de NeuralOps permiten verificar flujos de descarga y carga de pesos de atencion sin mover checkpoints completos.
- Experimentos de destilacion con recursos limitados: el entrenamiento completo cabe en 15 GB de VRAM y 180 s, lo que lo hace adecuado para ensayos academicos o docencia sobre KD de representaciones.
- Evaluacion de degradacion de perplexity: util para calibrar cuanto empeora un modelo de 0,5B al reemplazar 18 de 24 capas de atencion, antes de decidir si merece la pena escalar la tecnica.

## Benchmarks y rendimiento

| Modelo | Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-naive-svd-wikitext2 | Salesforce/wikitext, `wikitext-2-raw-v1`, validation | Perplexity | 279,98 | No (`verified: false`) |

Telemetria de entrenamiento declarada por el autor:

| Etapa | Valor | Notas |
|---|---|---|
| PPL causal pre-KD (etapa 0) | 205.383,89 | Baseline zero-shot tras la cirugia |
| PPL causal post-KD | 279,98 | Perplexity final de validacion |
| Delta de perplexity | -205.103,91 | Delta negativa indica recuperacion |
| Etapa 1 (alineacion con backbone congelado) | 135 pasos, 54,1 s | `lm_head` omitido; MSE y coseno de estados ocultos (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 311 pasos, 126,0 s | MSE y coseno de estados ocultos (0,50) |
| Pasos y tiempo totales | 446 pasos, 180,3 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 15.111 MB | Autocast FP16 con parametros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos; el pico de 15.111 MB corresponde al entrenamiento, no a la inferencia. Con cuantizacion de 4 bits el modelo base cabria en menos de 1 GB, aunque no se publican pesos cuantizados de este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en FP16; para reproducir el entrenamiento de destilacion hacen falta unos 16 GB (el autor reporta 15.111 MB pico), por lo que encajan A100, H100, RTX 4090 o RTX A6000.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores para inferencia; para entrenamiento, RTX 4090 o similar.
- Opciones de despliegue: el flujo documentado usa `transformers` con `AutoModelForCausalLM` y `apply_qwen_attention_surgery`, mas el cargador `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el modulo de atencion personalizado probablemente impida usarlos sin adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-naive-svd-wikitext2 | 0,5B | No disponible (entrenado a 512) | PPL WikiText-2: 279,98 | MIT | Hugging Face (repo de pesos de atencion, 0,1 GB) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Qwen (no MIT) | Hugging Face |
| Otras variantes NeuralOps Attention Zoo | 0,5B (derivadas de Qwen2.5-0.5B) | No disponible | No disponible | MIT (segun el repo del proyecto) | Hugging Face / GitHub |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible cuantificar la brecha frente al base.

## Limitaciones y advertencias

- La perplexity de 279,98 en WikiText-2 es muy alta para un modelo de 0,5B, lo que indica una calidad de generacion degradada respecto al modelo base; no es apto para produccion sin una evaluacion adicional.
- El modulo `naive_svd` se describe como baseline sin adaptadores de recuperacion y con inicializacion SVD truncada sin calibrar, por lo que la degradacion es esperable.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion elevado por la combinacion de modelo pequeno y atencion aproximada; no hay evaluaciones de factualidad.
- La metrica de perplexity declarada tiene `verified: false`, es decir, no ha sido verificada de forma independiente.
- El repositorio no contiene un modelo completo: solo pesos de atencion; es necesario descargar Qwen2.5-0.5B y aplicar la cirugia, lo que anade dependencias del codigo de NeuralOps (`scripts.benchmarks.qwen_zoo_train_mix`).
- La licencia MIT del checkpoint no altera necesariamente las condiciones de la licencia del modelo base Qwen2.5-0.5B, que deben revisarse antes de un uso comercial.
- El modulo usa un operador de atencion personalizado, lo que limita la compatibilidad con runtimes de inferencia optimizados.
- El identificador de la model card cita `tahamajs/qwen-2.5-0.5b-naive-svd-wikitext2` en los ejemplos, mientras que el repositorio publicado es `Hooshaai/qwen-2.5-0.5b-naive-svd-wikitext2`; conviene ajustar las rutas en los scripts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-naive-svd-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
