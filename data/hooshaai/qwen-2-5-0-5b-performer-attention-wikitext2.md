# Hooshaai/qwen-2.5-0.5b-performer-attention-wikitext2

## Resumen

Hooshaai/qwen-2.5-0.5b-performer-attention-wikitext2 es un checkpoint experimental de Qwen/Qwen2.5-0.5B publicado por Hoosha AI (Mohammad Taha Majlesi) en el marco de NeuralOps Attention Zoo. El modelo parte del decoder de Qwen2.5-0.5B y sustituye quirúrgicamente los bloques de atención de 18 de sus 24 capas por una implementación de Performer Attention (FAVOR+, Fast Attention via Positive Orthogonal Random Features), una atención subcuadrática de kernel aproximado. Las 6 capas restantes conservan atención cuadrática completa como anclas, siguiendo un patrón híbrido 3:1.

El objetivo del experimento es doble: validar que una atención subcuadrática puede injertarse en un transformer preentrenado sin reentrenar desde cero, y medir cuánta perplejidad se recupera mediante destilación de conocimiento en dos etapas. Tras la cirugía, la perplejidad zero-shot en WikiText-2 se dispara a 2549,43; tras 336 pasos de destilación (unos 180 segundos en una sola GPU) baja a 102,92. Es, por tanto, un artefacto de investigación sobre eficiencia de atención, no un modelo listo para producción.

Su relevancia radica en que documenta de forma abierta y reproducible una técnica de sustitución modular de atención con pesos safetensors separados (124,03 MB) y telemetría de entrenamiento detallada, algo poco habitual en este tipo de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atención híbrida: Performer Attention (FAVOR+) en 18/24 capas y atención cuadrática completa en las capas [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; no se declara un recuento exacto propio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó seq_len=512; no se declara la ventana máxima de inferencia) |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos en safetensors en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, 124,03 MB) |

## Arquitectura y entrenamiento

El modelo mantiene la topología del decoder de Qwen2.5-0.5B: hidden_size=896, 14 cabezas de consulta, 2 cabezas KV (GQA 7:1), head_dim=64 y 24 capas. La cirugía se aplica con el patrón `hybrid_3_1`: se reemplazan 18 capas por `PerformerAttention` mediante el adaptador `QwenAttentionAdapter`, que expande automáticamente las cabezas KV (7x) cuando es necesario y respeta el contrato de una única proyección de salida (`o_proj`). Las capas en índices 3, 7, 11, 15, 19 y 23 conservan atención cuadrática completa, de modo que el modelo alterna bloques aproximados y bloques exactos.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`), con el backbone congelado en la primera etapa:

- Etapa 0 (post-cirugía, zero-shot): perplejidad 2549,43.
- Etapa 1 (alineación con backbone congelado, `lm_head` puenteado, MSE+coseno por capa, peso 0,25): 102 pasos, 54,4 s.
- Etapa 2 (destilación de representaciones multicapa, MSE+coseno, peso 0,50): 234 pasos, 125,5 s.
- Total: 336 pasos, 180,3 s, seq_len=512, grad_accum=4, topk=64, pico de VRAM 13.892 MB en FP16 autocast con parámetros maestros en FP32.
- Perplejidad final: 102,92 (delta de -2446,51).

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del checkpoint base Qwen2.5-0.5B.
- Atención bidireccional y cross-attention soportadas por el operador Performer implementado (aunque el uso publicado es causal).
- Soporte nativo de GQA (14 cabezas de consulta, 2 KV) con expansión 7x en las capas sustituidas.
- Capacidad conversacional declarada en los tags del repositorio (`conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se declara soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas reproducible para medir la degradación y recuperación de perplejidad al sustituir atención cuadrática por FAVOR+ en un transformer preentrenado, usando la telemetría de dos etapas como referencia.
- Validación de adaptadores modulares: permite probar el contrato `QwenAttentionAdapter` (expansión GQA, proyección única de salida) sobre Qwen2.5-0.5B y verificar que la cirugía no rompe la carga de pesos.
- Experimentos de destilación de conocimiento: la configuración con backbone congelado y luego destilación multicapa (MSE + coseno por capa) es directamente reutilizable para comparar estrategias de recuperación tras cirugía.
- Prototipado de eficiencia de memoria en contexto corto: con seq_len=512 y un modelo de 0,5B, cabe en GPUs de consumo para estudiar el coste de atención aproximada frente a exacta.
- Referencia para ablaciones de patrones híbridos: el patrón 3:1 con anclas en índices fijos permite comparar variantes (por ejemplo, 2:1 o 4:1) manteniendo el resto del pipeline.
- Evaluación de calidad de generación en inglés sobre dominios similares a WikiText-2: útil para medir perplejidad y coherencia local en textos enciclopédicos, no para tareas abiertas de instrucciones.

## Benchmarks y rendimiento

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validación) | WikiText-2 (`wikitext-2-raw-v1`) | 102,92 |
| Perplejidad zero-shot post-cirugía | WikiText-2 (`wikitext-2-raw-v1`) | 2549,43 |
| Delta de perplejidad tras destilación | WikiText-2 (`wikitext-2-raw-v1`) | -2446,51 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los valores de perplejidad son declarados por el autor y no están verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en FP16 para un modelo de 0,5B, más el overhead del runtime; el entrenamiento de destilación reportado alcanzó 13.892 MB de pico en FP16 autocast con parámetros maestros en FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia; para reproducir la destilación completa se necesita al menos ~14 GB de VRAM (RTX 4080/4090, A10, L4).
- Cabe en GPU consumer: sí, con holgura en FP16; también en GPUs de 6-8 GB si se cuantiza (aunque no se publican pesos cuantizados).
- Opciones de despliegue: el modelo requiere la librería `neuralops` y el adaptador `apply_qwen_attention_surgery` para reconstruir la arquitectura; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI. La carga se realiza con `transformers` + `safetensors` + `neuralops.hub.load_surgeried_model`.
- Latencia y throughput: no disponibles. El único dato temporal es el entrenamiento (336 pasos en 180,3 s con seq_len=512), que no es representativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-performer-attention-wikitext2 | 0,5B | No disponible | 102,92 | MIT | Hugging Face (80 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según Qwen2.5) | No disponible en esta ficha | Apache 2.0 (según Qwen2.5) | Hugging Face |
| Modelos con atención subcuadrática comparables (Performer, Linear Transformer) | Variable | Variable | No disponible | Variable | No disponible |

La comparación directa con el base Qwen2.5-0.5B no es posible en perplejidad porque la información proporcionada no incluye el valor de referencia del modelo original en WikiText-2. Cualquier comparación de rendimiento con alternativas de atención eficiente requeriría datos que no están disponibles en esta ficha.

## Limitaciones y advertencias

- Perplejidad de 102,92 en WikiText-2: es un valor alto para un modelo de 0,5B, lo que indica una degradación considerable respecto al checkpoint base; el modelo no está pensado para uso en producción.
- Entrenado únicamente sobre WikiText-2 en inglés: el dominio y el idioma están muy acotados; el rendimiento fuera de texto enciclopédico en inglés es desconocido y probablemente pobre.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación; al ser un experimento de cirugía de atención, los sesgos del checkpoint base Qwen2.5-0.5B se heredan sin mitigación documentada.
- La licencia MIT del repositorio no exime de las obligaciones de la licencia del modelo base Qwen/Qwen2.5-0.5B (Apache 2.0 según la documentación de Qwen2.5); conviene verificar el cumplimiento de ambas al redistribuir.
- Dependencia de la librería `neuralops` y de scripts específicos (`apply_qwen_attention_surgery`): no es un checkpoint estándar cargable solo con `transformers`, lo que complica el despliegue en infraestructuras convencionales.
- Los pesos publicados son únicamente de atención (`attention_weights.safetensors`); es necesario descargar el modelo base Qwen2.5-0.5B para reconstruir el modelo completo.
- El valor de perplejidad está marcado como no verificado por el autor.
- No se documenta la longitud de contexto efectiva tras la cirugía; el entrenamiento usó seq_len=512 y no hay garantías sobre comportamiento en ventanas más largas.
- Los enlaces de la model card apuntan a un repositorio con identificador `tahamajs` mientras el repo de Hugging Face es `Hooshaai`; conviene verificar la correspondencia antes de usar los scripts.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-performer-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
