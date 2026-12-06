# HarshBhanushali7705/Bhanu-98M-Base

## Resumen

Bhanu-98M-Base es un modelo de lenguaje de tipo base (preentrenado, sin ajuste por instrucciones) desarrollado por Harsh Bhanushali. Con 98.411.904 parámetros, se trata de un transformer decoder-only de estilo Llama entrenado completamente desde cero sobre 4.590 millones de tokens, empleando exclusivamente GPUs gratuitas de Kaggle (2× NVIDIA T4, aproximadamente 37 horas de cómputo). El modelo se distribuye con la licencia Apache 2.0 y está pensado como ejercicio de investigación y aprendizaje reproducible sobre el entrenamiento de LLM a pequeña escala.

La arquitectura sigue el esquema Llama (pre-RMSNorm, GQA, RoPE, QK-Norm, SwiGLU, embeddings atados y sin sesgos) pero se almacena en el layout de `Qwen3ForCausalLM`, de modo que funciona con `transformers` estándar sin necesidad de `trust_remote_code`. Cuenta con 18 capas, anchura 640, 10 cabezas de consulta y 2 de clave-valor, y un tokenizador BPE byte-level de 32.768 entradas entrenado también desde cero.

Es relevante ahora por su carácter didáctico y por su relación calidad/datos: con solo 4.590 millones de tokens supera a GPT-2 (124M) y a Pythia-160M en HellaSwag, ARC-Easy y ARC-Challenge, aunque queda claramente por detrás de SmolLM2-135M, que usa del orden de 435 veces más datos. Es un modelo de continuación de texto, no un modelo conversacional; para chat el autor publica una variante aparte (Bhanu-98M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (pre-RMSNorm, GQA, RoPE, QK-Norm, SwiGLU, embeddings atados, sin sesgos); layout `Qwen3ForCausalLM` |
| Parametros totales | 98.411.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica cuantizaciones; pesos en safetensors fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Detalles adicionales de arquitectura: 18 capas, dimensión de modelo 640, 10 cabezas de consulta y 2 cabezas de clave-valor, dimensión intermedia SwiGLU de 1.728, vocabulario BPE byte-level de 32.768 tokens, precisión fp16 en entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 18 capas con atención de consultas agrupadas (GQA, 10 cabezas de consulta y 2 de clave-valor), normalización RMSNorm previa a la atención y al MLP, RoPE para posiciones, QK-Norm, activación SwiGLU con dimensión intermedia 1.728 y embeddings de entrada/salida atados. No emplea sesgos en las capas lineales. El tokenizador es un BPE byte-level de 32.768 tokens entrenado desde cero, y el contexto máximo es de 1.024 tokens.

El entrenamiento se realizó sobre 4.590 millones de tokens con la mezcla 70 % FineWeb-Edu, 22 % Cosmopedia v2 y 8 % FineMath (con proporciones 50/35/15 durante la fase final de decaimiento del learning rate). El conjunto se decontaminó contra SQuAD v2, TriviaQA, NQ-Open, HellaSwag y ARC mediante coincidencia de 13-gramas. Se usó el optimizador Muon combinado con AdamW, 262.144 tokens por paso, 17.500 pasos, un schedule de warm-up–stable–decay, precisión mixta fp16 y 2× NVIDIA T4. La pérdida de validación final fue de 0,958 bits por byte sobre FineWeb-Edu reservado. No se indica ajuste por instrucciones, RLHF ni DPO.

## Capacidades

- Generación y continuación de texto en inglés: completa frases y párrafos coherentes a partir de un prefijo.
- Razonamiento de sentido común básico y respuesta a preguntas de ciencia elemental en formato de elección múltiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Modelado de lenguaje general: útil para experimentos de perplejidad y evaluación de técnicas de entrenamiento.
- No soporta tool calling ni function calling: es un modelo base sin ajuste para ello.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación y docencia sobre entrenamiento de LLM: sirve como referencia reproducible de un pipeline completo (tokenizador, dataset, Muon+AdamW, schedule) ejecutado con hardware gratuito.
- Experimentos de continuación de texto controlados: permite estudiar el efecto de prompts, temperatura y decodificación en un modelo pequeño con comportamiento bien caracterizado.
- Evaluación de técnicas de cuantización y compresión: al ser un modelo de 98M en safetensors fp16, es un banco de pruebas barato para medir degradación de perplejidad tras cuantizar.
- Generación de texto de bajo coste en entornos con recursos mínimos: su tamaño permite ejecutarlo en CPU o en GPUs de gama baja para tareas de autocompletado no críticas.
- Pruebas de infraestructura de despliegue: validar pipelines con `transformers`, TGI o endpoints compatibles antes de migrar a modelos mayores.
- Fine-tuning específico de dominio: al ser un modelo base con licencia Apache 2.0, es un punto de partida económico para ajustar sobre corpus pequeños en inglés (clasificación, extracción, estilo).
- Reproducción de benchmarks y comparativas: útil para replicar evaluaciones zero-shot con código propio y contrastar con GPT-2 o Pythia-160M.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, `acc_norm`, conjuntos completos de evaluación; no verificados de forma independiente):

| Modelo | Parámetros | Tokens de entrenamiento | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Media (sin PIQA) |
|---|---|---|---|---|---|---|---|
| Bhanu-98M-Base | 98M | 4,6B | 33,3 | 46,0 | 27,1 | 63,0 | 35,5 |
| GPT-2 | 124M | no publicado | 31,4 | 40,4 | 22,4 | 62,5 | 31,4 |
| Pythia-160M | 162M | 300B | 30,5 | 40,7 | 24,5 | 61,5 | 31,9 |
| SmolLM2-135M | 135M | 2.000B | 43,7 | 58,3 | 29,0 | 68,7 | 43,7 |

El autor indica que se usó el mismo código y prompts para todos los modelos, y advierte que PIQA no se decontaminó del conjunto de entrenamiento, por lo que esa cifra debe interpretarse con cautela. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp16 (98M parámetros × 2 bytes); en torno a 0,1 GB en int8 y 0,05 GB en int4 si se cuantiza.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; el modelo se entrenó en 2× NVIDIA T4, por lo que una T4, una RTX 3060 o superiores son más que suficientes. A100/H100 no aportan ventaja práctica por el reducido tamaño.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4060, etc.) y también en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (pipeline estándar), text-generation-inference (TGI, tag `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque el autor no publica cuantizaciones.
- Latencia y throughput: no disponible en la información proporcionada. Por el tamaño, se espera inferencia en milisegundos por token en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Media benchmarks (sin PIQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bhanu-98M-Base | 98M | 1.024 | 4,6B | 35,5 | Apache 2.0 | Hugging Face |
| GPT-2 | 124M | 1.024 | no publicado | 31,4 | MIT (pesos publicados por OpenAI) | Hugging Face |
| Pythia-160M | 162M | 2.048 | 300B | 31,9 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8.192 | 2.000B | 43,7 | Apache 2.0 | Hugging Face |

Bhanu-98M-Base supera a GPT-2 y Pythia-160M con menos parámetros y muchos menos datos, pero SmolLM2-135M, con un contexto mucho mayor y dos órdenes de magnitud más tokens, obtiene resultados claramente superiores. La ventaja de Bhanu es su coste de entrenamiento prácticamente nulo y su valor didáctico, no el rendimiento absoluto.

## Limitaciones y advertencias

- Solo inglés: no hay soporte declarado para otros idiomas, incluido el castellano.
- Contexto muy corto (1.024 tokens): inadecuado para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Modelo base sin ajuste por instrucciones ni por seguridad: no sigue instrucciones de forma fiable y puede generar contenido incorrecto o inapropiado.
- Almacena pocos hechos: el autor advierte de una capacidad factual limitada y de riesgo elevado de alucinación.
- No es un modelo conversacional; para chat debe usarse la variante Bhanu-98M.
- PIQA no se decontaminó del entrenamiento, por lo que su resultado de 63,0 puede estar inflado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero al no estar alineado ni filtrado, el despliegue en producción requiere controles adicionales de contenido.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni datos de latencia/throughput, lo que dificulta planificar despliegues optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshBhanushali7705/Bhanu-98M-Base
- Variante conversacional (Bhanu-98M): https://huggingface.co/HarshBhanushali7705/Bhanu-98M
- Blog del autor sobre el proyecto: https://harshbhanushali.in/blog/bhanu-98m-llm-from-scratch
- Sitio del autor: https://harshbhanushali.in
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
