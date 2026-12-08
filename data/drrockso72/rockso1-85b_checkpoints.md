# drrockso72/rockso1.85b_checkpoints

## Resumen

Rockso 1.85B es un modelo de lenguaje de arquitectura PrefixLM desarrollado por el usuario drrockso72 y publicado en Hugging Face bajo el identificador `drrockso72/rockso1.85b_checkpoints`. El repositorio no contiene un modelo único, sino varios "checkpoint soups": promediados de pesos de distintos pasos de entrenamiento de una iteración denominada Rockso V2 Iteration 2. El checkpoint destacado, U8 131K–138K, combina ocho checkpoints (de los pasos 131.000 a 138.000, cada 1.000 pasos) con un peso del 12,5% cada uno.

El modelo resuelve tareas de generacion de texto, razonamiento, matematicas y codigo mediante un contrato de prompt muy especifico basado en etiquetas especiales (`im_start`, `object_ref_start`, `quad_end`, `box_end`). Su relevancia es mas experimental que comercial: documenta un proceso de "checkpoint souping" sobre un modelo nativo con arquitectura propia (no compatible con Transformers, vLLM ni llama.cpp), con evaluaciones internas detalladas y trazabilidad de hashes de los modelos padre.

Cuenta con 1.846.878.764 parametros unicos, 32 capas, anchura 2.048, vocabulario de 65.536 tokens y una ventana de contexto de solo 2.048 tokens. El repositorio ocupa 55,4 GB e incluye pesos en formato `.pt` (PyTorch), codigo fuente y scripts de validacion en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PrefixLM nativo (transformer decoder con prefijo bidireccional), 32 capas, anchura 2.048, 32 cabezas de consulta / 8 cabezas KV, SwiGLU de anchura 6.832, RoPE parcial, value embeddings, XSA, attention gates y MUDD en capas 16 y 31 |
| Parametros totales | 1.846.878.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en precision original; no hay GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), con pesos empaquetados en dtypes originales y promediado en FP32 |

## Arquitectura y entrenamiento

Rockso es un PrefixLM nativo: el prompt completo (incluida la etiqueta `im_end`, ID 3) se codifica como prefijo bidireccional, se congela ese limite y la generacion comienza inmediatamente despues del ID 3. Las respuestas atienden de forma causal a los tokens previos de la respuesta y a todo el prefijo. Incorpora innovaciones poco habituales: RoPE parcial, value embeddings, XSA, puertas de atencion (attention gates) y MUDD en las capas 16 y 31 (indexadas desde cero).

El entrenamiento se realizo sobre los datasets `sapientinc/hrm-text-rsi-sampled-20260923` y `reasoning-core/procedural-pile`. El checkpoint U8 corresponde al paso 138.000 y acumula 45.219.840.000 tokens de entrada segun el contador del padre mas reciente (no es la suma entre padres). El "soup" promedia parametros en FP32 y los almacena en sus dtypes originales; el export no contiene estado de optimizador ni de RNG, por lo que no sirve para reanudar entrenamiento. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de respuesta directa y modo de razonamiento elaborado (`synth,cot`).
- Matematicas: resolucion de problemas aritmeticos y algebraicos (GSM8K, MATH) con generacion de cadena de pensamiento.
- Generacion de codigo: completado de funciones Python evaluado con HumanEval y MBPP.
- Comprension lectora y question answering extractivo (SQuAD, CoQA, DROP).
- Tool calling / function calling: evaluado con BFCL en una pantalla local de un solo turno.
- Eleccion multiple y clasificacion mediante lectura de logits (generate, rank-best, rank-space).
- Capacidades multilingues: no disponibles (no declaradas).
- No se documenta vision, audio ni modo thinking con etiquetas think.

## Casos de uso

- Experimentacion en investigacion sobre checkpoint souping: el repositorio incluye hashes de padres, recetas y resultados por evaluacion, lo que permite reproducir el promediado de pesos y comparar U4 frente a U8 en tareas controladas.
- Evaluacion de arquitecturas PrefixLM: util para estudiar el efecto del prefijo bidireccional y tecnicas como XSA o MUDD en tareas de razonamiento corto con contexto de 2.048 tokens.
- Generacion de codigo en entornos de laboratorio: con Pass@1 de 56,10% en HumanEval, puede emplearse para prototipado interno de autocompletado Python, siempre que se integre el contrato de prompt nativo.
- Resolucion de problemas matematicos de nivel escolar y preuniversitario: el modo `synth,cot` con tope de 1.280 tokens permite generar soluciones paso a paso para conjuntos tipo GSM8K o MATH en pipelines de evaluacion.
- Question answering extractivo sobre documentos cortos: con EM 88,90% en SQuAD (5-shot) y 78,80% en DROP (3-shot), es adecuado para extraccion de respuestas en fragmentos que quepan en 2.048 tokens.
- Pruebas de tool calling en agentes simples: el resultado de 65/96 en BFCL (pantalla local) permite validar esquemas de llamada a funciones en prototipos de un solo turno.
- Validacion y auditoria de pesos: los scripts `load_checkpoint_cpu.py` y `SHA256SUMS` permiten verificar la integridad del export en CPU antes de cualquier despliegue.

## Benchmarks y rendimiento

Resultados nativos del checkpoint U8 131K–138K publicados por el autor:

| Prueba | Elementos evaluados | Shots | Resultado |
|---|---:|---:|---|
| MMLU (generate) | 14.042 | 0 | 51,57% |
| MMLU (rank-space) | 14.042 | 0 | 52,37% |
| ARC-Challenge (rank-space) | 1.000 | 5 | 72,70% |
| ARC-Easy (generate) | 1.000 | 5 | 84,60% |
| BoolQ (generate) | 1.000 | 0 | 81,40% |
| HellaSwag (generate) | 1.000 | 0 | 44,40% |
| PIQA (rank-space) | 1.000 | 0 | 69,60% |
| SciQ (generate) | 1.000 | 5 | 97,00% |
| SIQA (generate) | 1.000 | 5 | 66,40% |
| WinoGrande (generate) | 1.000 | 5 | 63,50% |
| GSM8K (estricto) | 500 | 0 | 78,40% (392/500) |
| MATH | 5.000 | 0 | 50,9% |
| HumanEval Pass@1 | 164 | 0 | 56,10% (92/164) |
| MBPP Pass@1 | 499 | 0 | 41,48% (207/499) |
| DROP (EM / F1) | 1.000 | 3 | 78,80% / 81,76% |
| SQuAD (EM / F1) | 1.000 | 5 | 88,90% / 92,69% |
| CoQA (EM / F1) | 1.000 | 0 | 59,60% / 66,26% |
| BFCL (pantalla local) | 96 | 0 | 67,71% (65/96) |

Comparado con el soup U4 (pasos 131K–134K), el U8 mejora en GSM8K (392 vs. 383 de 500), HumanEval (92 vs. 87 de 164) y MBPP (207 vs. 184 de 499), pero retrocede ligeramente en MMLU rank-space (52,37% vs. 52,40%). Estas cifras no son comparables directamente con leaderboards oficiales: los subconjuntos, prompts nativos y reglas de puntuacion difieren entre harnesses.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.846.878.764 parametros, en FP16/BF16 se necesitan aproximadamente 3,7 GB solo para pesos, mas activaciones y cache KV; en FP32, unos 7,4 GB. No se publican cuantizaciones, por lo que no hay estimaciones para 8 o 4 bits.
- GPU recomendadas: una GPU consumer con 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070) deberia bastar para FP16; para FP32 se recomienda 16 GB o mas (RTX 4080/4090, A100, H100).
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GB o mas en FP16, aunque no hay pruebas publicadas de despliegue.
- Opciones de despliegue: no hay compatibilidad plug-and-play con Transformers, vLLM, llama.cpp, Ollama ni TGI. El unico camino documentado es el cargador nativo `load_checkpoint_cpu.py`, que valida en CPU y no genera texto; para inferencia hace falta el codigo fuente incluido en `rockso_current_source_2026-11-02.zip`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue estandar | Notas |
|---|---:|---:|---|---|---|
| Rockso 1.85B (U8) | 1.846.878.764 | 2.048 | no disponible | Solo cargador nativo | PrefixLM experimental, sin soporte en ecosistema |
| Modelos tipo Llama 3.2 1B | ~1.200 M | 128.000 | Llama 3.2 Community | Transformers, vLLM, llama.cpp | No disponible comparacion de rendimiento con Rockso |
| Modelos tipo Qwen2.5 1.5B | ~1.500 M | 32.768 | Apache 2.0 | Transformers, vLLM, llama.cpp | No disponible comparacion de rendimiento con Rockso |

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Contexto muy limitado: solo 2.048 tokens, insuficiente para la mayoria de casos de uso modernos con documentos largos o conversaciones multi-turno extensas.
- Sin licencia declarada: no se puede asumir uso comercial; la ausencia de licencia implica reserva de derechos por defecto en muchas jurisdicciones.
- Sin soporte en el ecosistema: no hay compatibilidad con Transformers, vLLM, llama.cpp, Ollama ni TGI; el cargador nativo solo valida en CPU y no genera texto.
- Contrato de prompt fragil: requiere etiquetas especiales exactas (`im_start`, `object_ref_start`, `quad_end`, `box_end`) y detenerse en `box_end` (ID 7), no en el EOS generico (ID 1); un uso incorrecto degrada la salida.
- No es un checkpoint reanudable: no contiene estado de optimizador ni RNG.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgo.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- Resultados de benchmarks internos: BFCL es una pantalla local de desarrollo, no un resultado oficial de leaderboard; las cifras de MMLU, GSM8K y HumanEval usan subconjuntos y prompts propios.
- HellaSwag bajo (44,40%) y CoQA moderado (59,60% EM) sugieren limitaciones en sentido comun y conversacion.
- Repositorio de 55,4 GB: la descarga y verificacion requieren espacio y tiempo considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drrockso72/rockso1.85b_checkpoints
- Model card original del U4: https://huggingface.co/drrockso72/rockso1.85b_checkpoints/blob/00ade916fc8faaec6117592081dab07437f9ef7f/README.md
- Referencia arXiv 2605.20613: https://arxiv.org/abs/2605.20613
- Referencia arXiv 2608.05148: https://arxiv.org/abs/2608.05148
- Dataset sapientinc/hrm-text-rsi-sampled-20260923: https://huggingface.co/datasets/sapientinc/hrm-text-rsi-sampled-20260923
- Dataset reasoning-core/procedural-pile: https://huggingface.co/datasets/reasoning-core/procedural-pile
