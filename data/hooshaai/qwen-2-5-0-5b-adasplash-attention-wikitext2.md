# Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` (494 M de parametros, 24 capas de decoder, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor) en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion por el operador `adasplash_attention` de la libreria NeuralOps, con un patron hibrido 3:1. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA softmax original de Qwen2 como anclas de recuperacion global. Tras la cirugia se aplico una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`).

El modelo es un experimento de investigacion sobre atencion subcuadratica en modelos causales pequenos, no un modelo de proposito general. La perplexity en validacion de WikiText-2 tras la destilacion es de 251,72, frente a 15,38 del profesor original y 470.312,09 inmediatamente despues de la cirugia sin destilar. Es relevante para quien evalue tecnicas de sustitucion de atencion y destilacion de representaciones ocultas, no para despliegue en produccion.

La model card declara licencia MIT, idioma ingles, formato de pesos FP16 completo (1021,37 MB) mas adaptador, y esta etiquetado con `pytorch`, `qwen2`, `attention-surgery`, `subquadratic-attention`, `knowledge-distillation` y `fast_kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con 18/24 capas de atencion sustituidas por `adaplash_attention` (hibrido 3:1) |
| Parametros totales | 494 M (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32 768 tokens; no se especifica en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a LICENSE del repositorio NeuralOps) |
| Formato de pesos | FP16 completo (1021,37 MB) + adaptador; libreria `neuralops` |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 bloques de decoder con dimension oculta D=896, 14 cabezas de consulta, 2 cabezas de clave/valor (GQA), dimension por cabeza de 64 y RoPE con theta = 1 000 000. Sobre esa base se aplica una cirugia de atencion determinista con ratio `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `AdaSplashAttention` (atencion AdaSplash con alpha-entmax y radio local splash) envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin proyecciones duplicadas. El operador soporta causalidad autorregresiva, GQA y RoPE, y tiene despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistio en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 95 pasos) congela embeddings, MLP y `lm_head` y entrena solo modulos de atencion y layer norm con AdamW (lr=2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros FP32 con AMP FP16 y objetivo MSE por capa mas 0,25 por (1 - coseno). La etapa 2 (70 % del presupuesto, 220 pasos) hace destilacion extremo a extremo sobre los 24 flujos residuales con lr=6,0e-5 y objetivo MSE mas 0,50 por (1 - coseno), omitiendo `lm_head`. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto causal autorregresiva en ingles.
- Conversacion de un solo turno y multiturno (etiqueta `conversational`), heredada del modelo base.
- Razonamiento basico, codigo y matematicas de nivel bajo, limitados por el tamano de 0,5 B y por la degradacion de perplexity respecto al profesor.
- Atencion subcuadratica en 18 de las 24 capas, orientada a reducir el coste computacional en secuencias largas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Investigacion en sustitucion de atencion: comparar el efecto de reemplazar capas softmax GQA por un operador subcuadratico en un modelo causal pequeno, usando la perplexity de WikiText-2 (15,38 del profesor frente a 251,72 del estudiante) como metrica de referencia.
- Validacion de pipelines de destilacion de representaciones ocultas: reproducir el protocolo de dos etapas con cacheado offline del profesor en una unica GPU de 24 GB para medir la recuperacion de perplexity (99,95 % de reduccion frente al estado post-cirugia).
- Pruebas de integracion de la libreria NeuralOps: verificar el despacho de kernel CUDA/Triton/PyTorch y el adaptador `QwenAttentionAdapter` con GQA y RoPE en un checkpoint real.
- Experimentos academicos de eficiencia en atencion: medir latencia y consumo de memoria de las 18 capas `adaplash_attention` frente a las 6 capas GQA nativas en secuencias de 512 tokens o superiores.
- Generacion de texto en ingles para tareas de baja exigencia en entornos de laboratorio, siempre que se acepte la degradacion de calidad respecto a Qwen2.5-0.5B.
- Base para futuros ciclos de destilacion o fine-tuning: el checkpoint puede servir como punto de partida para experimentos que intenten cerrar la brecha de perplexity con el profesor.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexity del profesor (`Qwen/Qwen2.5-0.5B`) en WikiText-2 | 15,38 | Referencia GQA softmax causal exacta |
| Perplexity del estudiante sin destilar (post-cirugia) | 470 312,09 | Tras transplantar 18/24 capas |
| Perplexity del estudiante tras destilacion | 251,72 | Tras destilacion en dos etapas |
| Delta absoluto de perplexity | -470 060,37 | Cambio logrado por la destilacion |
| Reduccion relativa de perplexity | 99,95 % | Recuperacion desde el pico post-cirugia |

Evaluacion en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`), longitud de secuencia 512, batch_size 8, grad_accum 4, sobre NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos mas memoria de activaciones y cache KV; el repo ocupa 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs integradas con suficiente memoria compartida para cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la libreria `neuralops` con despacho CUDA/Triton/PyTorch es la via documentada. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el operador `adaplash_attention` no es estandar en esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2` | 494 M | No disponible | 251,72 (post-destilacion) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32 768 tokens | 15,38 | Apache 2.0 (segun el modelo base) | Hugging Face, amplio soporte en vLLM, llama.cpp, Ollama |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494 M | 32 768 tokens | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face, amplio soporte |
| Otros modelos de 0,5 B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Degradacion severa de calidad: la perplexity de 251,72 es aproximadamente 16 veces la del profesor (15,38), lo que indica que el modelo no es apto para produccion sin destilacion adicional.
- El checkpoint es un experimento de investigacion; no hay evaluaciones en tareas downstream (razonamiento, codigo, matematicas) que confirmen su utilidad practica.
- Sesgos conocidos: no disponibles; hereda los sesgos del corpus de Qwen2.5-0.5B y de WikiText-2, pero no se documentan analisis.
- Riesgo de alucinacion: elevado por la degradacion de la distribucion de probabilidad tras la cirugia y la destilacion parcial.
- Limitacion de idioma: solo ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la informacion publica del modelo base); conviene verificar ambas antes de uso comercial.
- Dependencia de la libreria `neuralops`: el operador `adaplash_attention` no es estandar, por lo que la portabilidad a motores de inferencia habituales no esta garantizada.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- La longitud de contexto efectiva del checkpoint no se especifica; no debe asumirse la ventana de 32 768 tokens del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `adasplash_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
