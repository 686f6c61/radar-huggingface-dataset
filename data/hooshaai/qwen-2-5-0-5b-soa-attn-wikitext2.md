# Hooshaai/qwen-2.5-0.5b-soa-attn-wikitext2

## Resumen

`qwen-2.5-0.5b-soa-attn-wikitext2` es un checkpoint experimental publicado por Hooshaai (Mohammad Taha Majlesi) que parte de Qwen/Qwen2.5-0.5B y sustituye quirúrgicamente los bloques de atención de su decoder por el módulo `soa_attn` (Shared Orthogonal Attention) del registro `ATTENTION_REGISTRY` de NeuralOps. Se trata de un ejercicio de investigación sobre atención subcuadrática: no es un modelo nuevo entrenado desde cero, sino una cirugía de arquitectura seguida de destilación de conocimiento en dos etapas para recuperar la perplejidad perdida tras el reemplazo.

El modelo conserva los 0,5 mil millones de parámetros del Qwen2.5-0.5B original, con 18 de sus 24 capas migradas a `soa_attn` y 6 capas de atención cuadrática completa mantenidas como anclas (patrón `hybrid_3_1`). El ajuste se realizó sobre WikiText-2 (`Salesforce/wikitext`, split de validación), y el autor reporta una perplejidad final de 108,86 frente a una línea base post-cirugía de 231.381,18.

Su relevancia es metodológica: demuestra que es posible injertar operadores de atención alternativos en un transformer preentrenado y recuperar funcionalidad mediante destilación por capas en menos de 500 pasos de optimización (180,4 segundos en GPU), lo que abre la puerta a experimentar con arquitecturas de atención sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atención híbrida: 18/24 capas `soa_attn` + 6/24 capas de atención cuadrática completa (patrón `hybrid_3_1`) |
| Parametros totales | ~0,5 mil millones (heredados de Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 79,27 MB) |
| Libreria | neuralops |
| Tamano del repo | 0,1 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Descargas / likes | 81 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es el decoder de Qwen2.5-0.5B: 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA 7:1), `head_dim=64`. Sobre esa base se aplica una cirugía de atención con el patrón `hybrid_3_1`: 18 capas se transplantan al módulo `SOAAttention` mediante el `QwenAttentionAdapter` (que gestiona la expansión de cabezas KV y el contrato de `o_proj` único), mientras que las capas en los índices `[3, 7, 11, 15, 19, 23]` conservan atención cuadrática completa como anclas. `SOAAttention` factoriza las proyecciones densas Q, K y V en pares de cuello de botella de bajo rango inicializados mediante SVD truncada a partir de los pesos preentrenados del transformer original.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2: la etapa 1 (alineamiento con backbone congelado, 137 pasos, 54,4 s) omite `lm_head` y usa MSE y coseno entre capas ocultas con peso 0,25; la etapa 2 (destilación de representaciones multicapa, 314 pasos, 125,7 s) repite el esquema con peso 0,50. En total, 451 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15.788 MB en autocast FP16 y parámetros maestros en FP32. La perplejidad de validación pasó de 231.381,18 (etapa 0, post-cirugía sin ajuste) a 108,86 tras la destilación.

## Capacidades

- Generación de texto causal autoregresiva en inglés (pipeline `text-generation`).
- Conversación multi-turno (etiquetas `conversational` en el repo).
- El módulo `SOAAttention` declara soporte para atención causal, bidireccional, cross-attention y GQA nativo.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.
- Al ser un checkpoint de investigación centrado en la atención, no se documentan capacidades de código o matemáticas específicas más allá de las heredadas del base Qwen2.5-0.5B.

## Casos de uso

- Investigación en atención subcuadrática: el modelo sirve como banco de pruebas reproducible para comparar `soa_attn` frente a atención cuadrática completa en un transformer preentrenado, usando la perplejidad en WikiText-2 como métrica de control.
- Validación de técnicas de cirugía de arquitectura: útil para equipos que quieran evaluar el coste de reemplazar bloques de atención en modelos existentes y cuantificar cuánto se recupera con destilación por capas.
- Experimentos de destilación de conocimiento: el pipeline de dos etapas (alineamiento con backbone congelado y destilación multicapa) es replicable sobre otros modelos pequeños y otros datasets.
- Prototipado de inferencia en entornos con recursos muy limitados: con 0,5B de parámetros y pesos de atención de 79,27 MB, cabe en GPU de consumo y permite iterar rápido en local.
- Educación y divulgación técnica: ejemplo didáctico de cómo se modifica un transformer a nivel de módulo de atención y cómo se mide el impacto con perplejidad.
- Evaluación comparativa de operadores en el registro `ATTENTION_REGISTRY` de NeuralOps: el checkpoint actúa como referencia para otros experimentos del mismo zoo de atención.
- Generación de texto en inglés de baja latencia en aplicaciones donde la calidad no sea crítica (autocompletado, borradores, pruebas de concepto).

## Benchmarks y rendimiento

| Modelo | Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-soa-attn-wikitext2 | Salesforce/wikitext (wikitext-2-raw-v1), validation | Perplejidad | 108,86 | No |
| qwen-2.5-0.5b-soa-attn-wikitext2 (etapa 0, post-cirugía) | Salesforce/wikitext (wikitext-2-raw-v1) | Perplejidad | 231.381,18 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden del `model-index` y de la telemetría de destilación declarados por el autor; ninguno está verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los 0,5B de parámetros, más overhead de activaciones; el repo ocupa 0,1 GB y el archivo de pesos de atención 79,27 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento reportado alcanzó un pico de 15.788 MB, por lo que se usó una GPU de gama profesional o de consumo alta (no se especifica el modelo exacto).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo requiere la librería `neuralops` y el adaptador `apply_qwen_attention_surgery` para cargar los pesos de atención sobre el base Qwen2.5-0.5B; también existe `load_surgeried_model` del hub de NeuralOps. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors parcial (solo pesos de atención) no es directamente cargable por esos motores sin la cirugía previa.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento de 451 pasos con `seq_len=512` y `grad_accum=4` tardó 180,4 s, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-soa-attn-wikitext2 | ~0,5B | No disponible | 108,86 (no verificado) | MIT | Hugging Face, requiere neuralops |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según ficha oficial de Qwen) | No disponible en esta información | Apache 2.0 (según ficha oficial de Qwen) | Hugging Face, transformers |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según ficha oficial de Qwen) | No disponible en esta información | Apache 2.0 (según ficha oficial de Qwen) | Hugging Face, transformers |

La comparación directa con el base Qwen2.5-0.5B no es posible con los datos disponibles, ya que no se reporta la perplejidad del modelo original en WikiText-2. El checkpoint destilado es un derivado experimental con licencia MIT y dependencia de una librería específica (`neuralops`), lo que limita su portabilidad frente al base.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción; la perplejidad de 108,86 en WikiText-2 es alta en términos absolutos y sugiere una calidad de generación limitada.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Contexto de entrenamiento corto (`seq_len=512`); no se documenta la longitud de contexto efectiva en inferencia.
- Los pesos publicados son solo de atención (`attention_weights.safetensors`); es obligatorio aplicar la cirugía sobre Qwen/Qwen2.5-0.5B con `neuralops` para poder cargarlos, lo que añade una dependencia de código externo.
- El benchmark declarado no está verificado (`verified: false`) y procede del propio autor.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al heredar el base Qwen2.5-0.5B y ajustarse solo en WikiText-2, es previsible que el ajuste haya degradado capacidades conversacionales e instruccionales del base.
- Licencia MIT para el checkpoint, pero el uso del modelo base Qwen2.5-0.5B puede estar sujeto a los términos de su licencia original (Apache 2.0 según la ficha oficial de Qwen); conviene revisar ambos antes de uso comercial.
- No se documenta compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue.
- El repositorio tiene 81 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-soa-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hooshaai: https://github.com/Hooshaai
- Repositorio NeuralOps (referenciado en la model card): https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
