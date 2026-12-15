# Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención" (*attention surgery*): 18 de las 24 capas del decodificador han sido sustituidas por el operador `CompressedAttentionLayer` de la librería NeuralOps, basado en descomposición en valores singulares truncada (SVD), mientras que las 6 capas restantes conservan la atención GQA original de Qwen2 como anclas de recuperación contextual. Tras el trasplante, el modelo se destila mediante conocimiento (*knowledge distillation*) en dos etapas sobre WikiText-2.

El modelo lo publica el usuario Hooshaai dentro del proyecto NeuralOps (repositorio `tahamajs/NeuralOps`), con licencia MIT. Su interés es fundamentalmente de investigación: sirve como banco de pruebas reproducible para evaluar si un operador de atención subcuadrático puede sustituir a la atención softmax estándar en un transformer causal de 0,5B parámetros sin destruir la calidad del lenguaje, y cuantificar cuánto se recupera mediante destilación.

Los datos publicados muestran una caída drástica de calidad tras el trasplante (perplejidad de 340.984,77 en WikiText-2) que la destilación reduce hasta 95,76, todavía muy lejos de la línea base del profesor (15,38). Es, por tanto, un artefacto de experimentación, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con 18/24 capas de atención sustituidas por `CompressedAttentionLayer` (SVD truncado) y 6 capas GQA nativas; topología híbrida 3:1 |
| Parámetros totales | 501.827.200 (metadatos del Hub); la model card cita 494M para el base |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se hizo a longitud de secuencia 512) |
| Tipos de cuantización | No disponible (pesos publicados en FP16 completo, 957,20 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 capas, dimensión oculta D=896, 14 cabezas de consulta y 2 cabezas KV (GQA), dimensión por cabeza de 64, RoPE con theta = 1.000.000. Sobre esa base se aplica una ratio determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `compressed_attention` envuelto en `QwenAttentionAdapter`, y las capas [3, 7, 11, 15, 19, 23] mantienen la atención softmax GQA original para preservar el enrutamiento global y las cabezas de inducción. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida para evitar colapsos por proyecciones sin inicializar. El operador soporta máscara causal, GQA y RoPE, y despacha kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor). La etapa 1 (30 % del presupuesto, 76 pasos) congela embeddings, MLP y `lm_head`, y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros en FP32 con AMP FP16 y objetivo MSE por capa más 0,25 veces (1 − coseno) entre representaciones del estudiante y del profesor. La etapa 2 es una destilación de representaciones extremo a extremo con el 70 % restante del presupuesto; los detalles completos de esa etapa no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Conversación multi-turno (el pipeline declarado es `text-generation`, con etiquetas `conversational`).
- Razonamiento y codificación de código y matemáticas heredados del base Qwen2.5-0.5B, aunque degradados por el trasplante y la destilación.
- Compatibilidad con GQA y RoPE, lo que permite reutilizar el stack de inferencia de Qwen2.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Investigación en atención subcuadrática: el modelo permite medir, en un entorno controlado de 0,5B parámetros, cómo afecta sustituir la atención softmax por una aproximación SVD truncada a la perplejidad y a las curvas de entrenamiento, con un protocolo reproducible.
- Banco de pruebas de destilación: sirve para validar pipelines de *knowledge distillation* de representaciones en dos etapas, comparando la recuperación de perplejidad (de 340.984,77 a 95,76) frente a la línea base del profesor (15,38).
- Experimentos de ablación de topología híbrida: al mantener 6 capas GQA nativas en posiciones fijas, permite estudiar qué capas son críticas para el enrutamiento contextual y cuáles toleran atención comprimida.
- Prototipado de operadores en NeuralOps: los desarrolladores de la librería pueden usar el checkpoint para comprobar la compatibilidad de `CompressedAttentionLayer` con el stack de Hugging Face y con kernels CUDA/Triton.
- Evaluación de eficiencia en hardware de consumo: con 501,8M parámetros en FP16 (957,20 MB), cabe en GPUs de consumo como la RTX 3090 usada en el entrenamiento, lo que facilita reproducir experimentos sin clúster.
- Docencia y demostraciones sobre atención aproximada: el modelo ilustra de forma tangible el compromiso entre complejidad subcuadrática y calidad lingüística en un tamaño manejable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Métrica | Valor | Notas |
|---|---:|---|
| Profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Perplejidad causal GQA softmax de referencia |
| Estudiante zero-shot tras el trasplante | 340.984,77 | Inmediatamente después de sustituir 18/24 capas |
| Estudiante destilado (post-KD) | 95,76 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | −340.889,02 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 99,97 % | Recuperación desde el pico post-cirugía |

Todos los valores se midieron en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch size 8 y acumulación de gradiente 4, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (957,20 MB de pesos más adaptador y overhead de activaciones); en cuantizaciones de 8 o 4 bits bajaría a unos 0,5 GB o 0,25 GB, aunque no se publican ficheros cuantizados.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el autor usó una RTX 3090 de 24 GB para la destilación.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el pipeline declarado es `text-generation` con la librería `neuralops`, por lo que requiere esa librería para cargar el operador `CompressedAttentionLayer`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B compressed attention) | 501,8M | No disponible (base: 32.768) | 95,76 (post-KD) | MIT | Hugging Face, requiere NeuralOps |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| `Qwen/Qwen2.5-1.5B` | 1.500M aprox. | 32.768 | No disponible | Apache 2.0 (según el modelo base) | Hugging Face, transformers |

La comparativa relevante es con su propio profesor: el estudiante comprimido multiplica por más de 6 la perplejidad del base (95,76 frente a 15,38), lo que indica que la atención SVD truncada, incluso tras destilación, no iguala a la atención softmax GQA en este tamaño. No se dispone de datos de otros modelos con atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad lingüística muy degradada: la perplejidad post-KD (95,76) es más de seis veces la del profesor (15,38); no es adecuado para producción.
- Solo inglés: la model card declara únicamente `en`, sin capacidades multilingües documentadas.
- Riesgo alto de alucinación y de incoherencias gramaticales por el trasplante de atención y la destilación incompleta.
- Dependencia de la librería NeuralOps: los pesos no se cargan con `transformers` estándar sin el adaptador y el operador `CompressedAttentionLayer`.
- Evaluación limitada: solo se reporta perplejidad en WikiText-2 a longitud 512; no hay benchmarks de razonamiento, código ni matemáticas.
- Licencia MIT permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al redistribuir.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- No se documentan cuantizaciones ni soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `CompressedAttentionLayer`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
