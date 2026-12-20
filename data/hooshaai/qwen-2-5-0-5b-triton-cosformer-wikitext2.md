# Hooshaai/qwen-2.5-0.5b-triton-cosformer-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-triton-cosformer-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atención del decodificador por una implementación de atención lineal acelerada con Triton denominada `triton_cosformer`, perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. Se trata, por tanto, de un experimento de investigación sobre atención subcuadrática aplicada a un transformer causal ya preentrenado, no de un modelo base nuevo.

La operación se aplica con el patrón `hybrid_3_1`: 18 de las 24 capas se transplantan a `triton_cosformer` mediante el `QwenAttentionAdapter` (expansión GQA 14:2, contrato de `o_proj` único) y 6 capas conservan la atención cuadrática original como anclas, en los índices 3, 7, 11, 15, 19 y 23. Tras la cirugía, la perplejidad en WikiText-2 se degrada hasta 2349,58 y se recupera mediante destilación de conocimiento en dos etapas hasta 49,52.

Su relevancia es metodológica: documenta de forma reproducible el coste de reemplazar atención cuadrática por atención lineal en un modelo de 0,5B y el protocolo de destilación necesario para recuperar calidad. El repositorio solo contiene los pesos de atención (84,16 MB en `attention_weights.safetensors`), no un checkpoint completo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 con atención híbrida: 18/24 capas con `triton_cosformer` (atención lineal Cosformer en Triton) y 6/24 capas con atención cuadrática estándar (patrón `hybrid_3_1`) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 84,16 MB) más `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (370 B) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y reemplaza la atención de 18 de sus 24 capas por `TritonCosformerAttention`, una atención lineal Cosformer implementada en Triton con autograd completo, soporte de máscara causal, bidireccional y cross-attention, pero sin soporte nativo de GQA ni de RoPE (marcado como `N/A`). El adaptador `QwenAttentionAdapter` gestiona la proyección desde la configuración original de Qwen2 (14 cabezas de consulta y 2 cabezas KV) mediante una expansión 7x de las cabezas KV cuando es necesario y respeta el contrato de `o_proj` único. Las capas 3, 7, 11, 15, 19 y 23 mantienen atención cuadrática como anclas.

El ajuste se realizó con destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado, `lm_head` omitido, MSE y coseno por capa con peso 0,25) duró 144 pasos en 54,3 s; la etapa 2 (KD de representaciones multicapa, peso 0,50) duró 330 pasos en 125,6 s. En total, 474 pasos en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 11.689 MB en autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 2349,58 (línea base cero-shot tras la cirugía) a 49,52 tras el ajuste.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención lineal subcuadrática en 18 de las 24 capas, con coste teórico lineal en la longitud de secuencia para esas capas.
- Soporte de atención causal, bidireccional y cross-attention en el módulo `TritonCosformerAttention`.
- Compatibilidad con el flujo de carga quirúrgica de NeuralOps (`apply_qwen_attention_surgery` y `load_surgeried_model`).
- No se documenta soporte de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente en la información disponible.
- Capacidades multilingües: no documentadas; la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre atención lineal: sirve como banco de pruebas reproducible para medir la pérdida de calidad al sustituir atención cuadrática por Cosformer en un modelo de 0,5B, con telemetría de perplejidad antes y después de la destilación.
- Estudio de patrones híbridos: el patrón `hybrid_3_1` con 6 capas ancla permite comparar configuraciones de intercalado y evaluar cuántas capas cuadráticas son necesarias para mantener la perplejidad.
- Validación de módulos de atención en Triton: el repositorio permite verificar la corrección numérica y el rendimiento de `TritonCosformerAttention` con autograd completo y máscara causal sobre pesos preentrenados reales.
- Destilación de conocimiento como técnica de recuperación: el protocolo de dos etapas (alineación con backbone congelado y KD multicapa) es reutilizable para reparar modelos tras modificaciones arquitectónicas agresivas.
- Experimentos de eficiencia en secuencias largas: al reducir el coste de atención en 18 capas, el checkpoint es adecuado para medir el compromiso entre throughput y calidad en contextos extensos, siempre que se valide la longitud de contexto efectiva.
- Docencia y divulgación técnica: ejemplo práctico y de bajo coste (0,5B parámetros, 84 MB de pesos de atención) para explicar atención lineal, GQA y adaptadores de proyección en un transformer causal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 49,52 |
| WikiText-2, línea base cero-shot tras cirugía (Stage 0) | Perplejidad | 2349,58 |
| Delta de perplejidad tras KD | Δ | -2300,06 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento alcanzó un pico de 11.689 MB en FP16 con parámetros maestros en FP32. Para inferencia en FP16 de un modelo de 0,5B se espera un consumo muy inferior, pero el dato no está documentado.
- GPU recomendadas: no disponible. El entrenamiento se ejecutó en una GPU con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,5B, aunque no se documenta ninguna GPU concreta.
- Opciones de despliegue: el flujo documentado es la carga con `transformers` más la cirugía de atención de NeuralOps (`apply_qwen_attention_surgery`) o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia del coste de ajuste, 474 pasos en 180,1 s con `seq_len=512`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-triton-cosformer-wikitext2` | 0,5B | No disponible | PPL 49,52 en WikiText-2 (declarado por el autor) | MIT | Pesos de atención en Hugging Face (84,16 MB) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | No disponible en esta ficha | No disponible en la información proporcionada | No disponible en esta ficha | Checkpoint completo en Hugging Face |
| Alternativas de atención lineal de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene únicamente los pesos de atención (`attention_weights.safetensors`); es imprescindible cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía de atención para obtener un modelo funcional.
- La perplejidad de 49,52 en WikiText-2 es un resultado declarado por el autor y marcado como no verificado (`verified: false`).
- El ajuste se realizó exclusivamente sobre WikiText-2 en inglés; no hay evidencia de generalización a otras tareas, dominios o idiomas.
- `TritonCosformerAttention` no soporta GQA nativo ni RoPE (`N/A`), lo que puede afectar a la calidad en contextos largos respecto al modelo base.
- La longitud de contexto efectiva del checkpoint no está documentada; el entrenamiento usó `seq_len=512`.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al derivar de un modelo de 0,5B, la capacidad de razonamiento y la fiabilidad factual son limitadas.
- Licencia MIT, que permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de un despliegue en producción.
- El repositorio aparece asociado a dos identificadores distintos (`Hooshaai/...` en la información de Hugging Face y `tahamajs/...` en los ejemplos de la model card), lo que debe tenerse en cuenta al descargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-triton-cosformer-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
