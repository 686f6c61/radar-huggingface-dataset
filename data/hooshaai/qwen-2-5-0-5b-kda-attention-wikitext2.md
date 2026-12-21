# Hooshaai/qwen-2.5-0.5b-kda-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-kda-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (Mohammad Taha Majlesi) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 capas de atención por un módulo de atención lineal recurrente denominado Kernelized Decay Attention (KDA), implementado en la librería NeuralOps. El objetivo no es superar al modelo base, sino validar que un bloque de atención subcuadrática puede injertarse en un transformer preentrenado y recuperar capacidad predictiva mediante destilación de conocimiento en dos etapas.

El interés técnico reside en la receta de recuperación: tras el injerto, la perplejidad en WikiText-2 se dispara a 22158,08 y baja hasta 235,23 tras 382 pasos de destilación (unos 180 segundos de entrenamiento). Es, por tanto, una pieza de investigación sobre atención lineal y transferencia de arquitecturas, no un modelo listo para producción. El checkpoint ocupa 1,1 GB, tiene 495.138.958 parámetros y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con atención híbrida: 18/24 capas con KDA (atención lineal recurrente) y 6/24 capas con atención cuadrática completa en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 495.138.958 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card; el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,45 MB y `attention_weights.safetensors` 86,24 MB) |

## Arquitectura y entrenamiento

La arquitectura base es Qwen2.5-0.5B: 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (`head_dim=64`), con GQA nativo. Sobre ella se aplica un patrón de sustitución `hybrid_3_1`: 18 capas reciben el módulo `KDAAttention` a través de `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de proyección de salida única (`o_proj`). Las 6 capas restantes conservan la atención cuadrática original como anclas. KDA es una atención lineal recurrente con estado: `S_t = γ · S_{t-1} + φ(k_t)ᵀ · v_t`, `Z_t = γ · Z_{t-1} + φ(k_t)ᵀ`, `y_t = (φ(q_t) · S_t) / (φ(q_t) · Z_t + ε)`, donde `γ = sigmoid(β)` es un decaimiento aprendible por cabeza y `φ(x) = ELU(x) + 1`. El módulo declara soporte para causalidad, bidireccionalidad, atención cruzada y GQA, pero no para RoPE.

El entrenamiento es una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecuta 116 pasos en 54,1 s con `lm_head` desactivado, usando MSE y coseno por capa con peso 0,25. La etapa 2 (destilación multi-capa de representaciones) ejecuta 266 pasos en 125,9 s con peso coseno de 0,50. En total, 382 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 17.309 MB en autocast FP16 y parámetros maestros en FP32.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-0.5B, aunque degradados por el proceso de injerto y destilación.
- Atención lineal recurrente con estado, lo que en teoría permite inferencia con coste constante por token en las capas KDA.
- Soporte de GQA nativo en el adaptador de atención.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; la model card solo declara inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para medir cuánta perplejidad se pierde al sustituir atención cuadrática por KDA en un transformer preentrenado y cuánto se recupera con destilación por capas.
- Validación de la librería NeuralOps: permite probar el flujo `apply_qwen_attention_surgery` y `load_surgeried_model` de extremo a extremo sobre un modelo pequeño, con un coste de entrenamiento de unos tres minutos en una sola GPU.
- Experimentos de transferencia de arquitectura: útil para estudiar patrones híbridos (3:1, 2:1, etc.) y decidir cuántas capas de ancla cuadrática hacen falta antes de escalar a modelos mayores.
- Prototipado de inferencia con estado recurrente: sirve para medir latencia y consumo de memoria de un decoder híbrido en secuencias largas, aunque con la advertencia de que la calidad del modelo es baja.
- Docencia y divulgación: ejemplo compacto y de código abierto (MIT) para explicar atención lineal, decaimiento aprendible y destilación de representaciones intermedias.
- Base para ablaciones de destilación: permite comparar etapas (alineación con backbone congelado frente a destilación multi-capa) con métricas ya registradas (22158,08 → 235,23 de perplejidad).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplejidad | 235,23 |

Telemetría interna del proceso de destilación:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 22158,08 |
| Perplejidad causal post-KD | 235,23 |
| Delta de perplejidad | -21922,85 |
| Etapa 1 (alineación con backbone congelado) | 116 pasos, 54,1 s |
| Etapa 2 (destilación multi-capa) | 266 pasos, 125,9 s |
| Pasos y tiempo totales | 382 pasos, 180,4 s |
| VRAM pico | 17309 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los 495 millones de parámetros ocupan aproximadamente 1 GB de pesos, más overhead de activaciones y caché; el repo completo pesa 1,1 GB. En cuantización de 8 bits o 4 bits (no publicada, habría que generarla) bajaría a unos 0,5 GB y 0,3 GB respectivamente.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para FP16; el entrenamiento documentado requirió 17.309 MB, compatible con una RTX 4090 (24 GB) o una A100/H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1660, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` más `apply_qwen_attention_surgery`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y las capas KDA personalizadas probablemente requieran código específico de NeuralOps.
- Latencia y throughput: no disponibles. El único dato temporal es el entrenamiento (180,4 s para 382 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-kda-attention-wikitext2 | 495.138.958 | No disponible | 235,23 (declarada, no verificada) | MIT | Hugging Face, librería neuralops |
| Qwen/Qwen2.5-0.5B (modelo base) | ~494 millones | 32.768 tokens (según documentación de Qwen2.5) | No disponible en la información proporcionada | Apache 2.0 (según documentación de Qwen2.5) | Hugging Face, transformers |
| Alternativas de 0,5B con atención lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base no es posible con los datos disponibles: la model card no incluye la perplejidad de Qwen2.5-0.5B sin injerto, por lo que no se puede cuantificar la degradación neta respecto al original.

## Limitaciones y advertencias

- Calidad predictiva baja: una perplejidad de 235,23 en WikiText-2 es muy superior a la de un modelo de 0,5B bien entrenado, lo que indica que la destilación solo recupera parcialmente la capacidad perdida tras el injerto.
- Entrenamiento muy corto: 382 pasos sobre un único dataset (WikiText-2) implican un riesgo alto de sobreajuste al dominio y de degradación en tareas fuera de distribución.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Sin datos de seguridad ni de sesgos: no se documentan evaluaciones de sesgo, toxicidad ni alucinación.
- Dependencia de código externo: la inferencia requiere la librería NeuralOps y el adaptador `QwenAttentionAdapter`; no hay pesos en GGUF ni soporte documentado en motores de inferencia estándar.
- Longitud de contexto no especificada: aunque el modelo base soporta contextos largos, el entrenamiento se hizo con `seq_len=512` y no se declara la ventana efectiva del checkpoint.
- Licencia MIT en los pesos, pero conviene revisar la licencia del modelo base (Qwen2.5-0.5B) antes de uso comercial, ya que el checkpoint deriva de él.
- Estado de verificación: el resultado de perplejidad está marcado como `verified: false` en el `model-index`.
- Uso previsto: es un artefacto de investigación; no se recomienda su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-kda-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmarks (referenciado en la model card): https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
