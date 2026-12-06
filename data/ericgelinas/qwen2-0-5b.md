# EricGelinas/Qwen2-0.5B

## Resumen

Qwen2-0.5B es el modelo de lenguaje base mas pequeno de la familia Qwen2, desarrollada por el equipo Qwen de Alibaba Cloud. Se trata de un transformer decoder-only de 494 millones de parametros totales (aproximadamente 350 millones no-embedding) entrenado desde cero para modelado de lenguaje autoregresivo. Este repositorio concreto (`EricGelinas/Qwen2-0.5B`) es una republicacion de los pesos oficiales bajo licencia Apache 2.0, sin modificaciones aparentes.

El modelo resuelve el problema de disponer de una base ligera y permisiva para experimentacion, fine-tuning y despliegue en entornos con recursos muy limitados. Al ser un modelo *pretrained* (no instruido), su funcion principal es servir como punto de partida para SFT, RLHF o preentrenamiento continuado, tal y como advierte la propia model card.

Su relevancia actual radica en que la familia Qwen2 introdujo mejoras sustanciales frente a Qwen1.5 en comprension del lenguaje, generacion, codigo, matematicas y capacidades multilingues, manteniendo una huella de memoria muy reducida (repo de 1,0 GB en safetensors). La model card indica una version mas reciente disponible: Qwen2.5-0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, atencion QKV con bias y group query attention (GQA) |
| Parametros totales | 494.032.768 (0,35B no-embedding segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la familia Qwen2 documenta 32.768 tokens en modelos superiores; no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizacion estandar via transformers/llama.cpp al ser safetensors) |
| Idiomas soportados | Ingles declarado en la model card; tokenizer adaptado a multiples lenguajes naturales y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Transformer decoder-only descrita para la familia Qwen2: activacion SwiGLU en las capas feed-forward, bias en las proyecciones QKV de la atencion y group query attention (GQA) para reducir el coste de memoria del KV cache durante la inferencia. Incorpora un tokenizer mejorado, adaptado a multiples lenguajes naturales y a codigo fuente, lo que explica su comportamiento razonable en tareas de programacion pese a su tamano.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en esta variante base. Se trata de un modelo *pretrained* puro: el autor recomienda explicitamente no usarlo directamente para generacion de texto y aplicar post-entrenamiento (SFT, RLHF, preentrenamiento continuado) antes de cualquier uso conversacional. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en este checkpoint.

## Capacidades

- Generacion de texto autoregresiva en ingles como idioma principal declarado.
- Razonamiento basico y respuesta a preguntas de conocimiento general (MMLU 45,4 en 5-shot).
- Generacion de codigo en Python y otros lenguajes (HumanEval 22,0; MBPP 22,0), con soporte del tokenizer para lenguajes de programacion.
- Razonamiento matematico elemental (GSM8K 36,5; MATH 10,7).
- Capacidades multilingues limitadas pero presentes, con resultados notables en chino (C-Eval 58,2; CMMLU 55,1) pese a declarar solo ingles.
- No incluye soporte nativo de tool calling ni function calling (es un modelo base, no instruido).
- No incluye modo thinking, vision ni audio.
- Capacidad de servir como base para fine-tuning supervisado y alineamiento.

## Casos de uso

- Fine-tuning para clasificacion de texto o analisis de sentimiento: al ser un modelo base de 0,5B, se puede ajustar con SFT sobre datasets pequenos en una sola GPU consumer, obteniendo clasificadores especializados con coste minimo.
- Generacion de texto en dispositivos edge: con cuantizacion a 4 bits ocupa del orden de 300-400 MB, lo que permite ejecutarlo en Raspberry Pi, moviles o navegadores via WebGPU/ONNX.
- Prototipado rapido de pipelines de NLP: sirve como sustituto barato de modelos mayores durante el desarrollo de sistemas de retrieval, resumen o extraccion antes de escalar a modelos mas grandes.
- Investigacion en mecanismos de interpretabilidad: su tamano reducido permite analizar activaciones, atencion y circuitos internos con recursos academicos limitados.
- Preentrenamiento continuado en dominios especializados (legal, medico, industrial): punto de partida economico para adaptar el modelo a jerga y estilo de un corpus concreto.
- Generacion de codigo en entornos educativos o de autocompletado ligero: pese a sus limitaciones, puede ofrecer sugerencias basicas en editores con presupuesto de memoria muy ajustado.
- Base para destilacion: utilizar sus salidas o las de un modelo mayor para entrenar variantes aun mas pequenas o especializadas.

## Benchmarks y rendimiento

Resultados publicados en la model card para Qwen2-0.5B frente a modelos comparables:

| Dataset | Phi-2 | Gemma-2B | MiniCPM | Qwen1.5-1.8B | Qwen2-0.5B | Qwen2-1.5B |
|---|---|---|---|---|---|---|
| MMLU (5-shot) | 52,7 | 42,3 | 53,5 | 46,8 | 45,4 | 56,5 |
| MMLU-Pro (5-shot) | - | 15,9 | - | - | 14,7 | 21,8 |
| Theorem QA (5-shot) | - | - | - | - | 8,9 | 15,0 |
| HumanEval (0-shot) | 47,6 | 22,0 | 50,0 | 20,1 | 22,0 | 31,1 |
| MBPP (0-shot) | 55,0 | 29,2 | 47,3 | 18,0 | 22,0 | 37,4 |
| GSM8K (4-shot) | 57,2 | 17,7 | 53,8 | 38,4 | 36,5 | 58,5 |
| MATH (4-shot) | 3,5 | 11,8 | 10,2 | 10,1 | 10,7 | 21,7 |
| BBH (3-shot) | 43,4 | 35,2 | 36,9 | 24,2 | 28,4 | 37,2 |
| HellaSwag (10-shot) | 73,1 | 71,4 | 68,3 | 61,4 | 49,3 | 66,6 |
| Winogrande (5-shot) | 74,4 | 66,8 | - | 60,3 | 56,8 | 66,2 |
| ARC-C (25-shot) | 61,1 | 48,5 | - | 37,9 | 31,5 | 43,9 |
| TruthfulQA (0-shot) | 44,5 | 33,1 | - | 39,4 | 39,7 | 45,9 |
| C-Eval (5-shot) | 23,4 | 28,0 | 51,1 | 59,7 | 58,2 | 70,6 |
| CMMLU (5-shot) | 24,2 | - | 51,1 | 57,8 | 55,1 | 70,3 |

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes) mas overhead del runtime.
- VRAM estimada en INT8: aproximadamente 500 MB.
- VRAM estimada en INT4: aproximadamente 250-300 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs integradas y Apple Silicon.
- Cabe sin problemas en GPUs consumer e incluso en dispositivos moviles con cuantizacion agresiva.
- Opciones de despliegue: transformers (>=4.37.0), vLLM, llama.cpp, Ollama, TGI, ONNX Runtime.
- Latencia y throughput: no se han publicado mediciones especificas para este checkpoint; por tamano, se espera un throughput de cientos a miles de tokens por segundo en GPU consumer con batching, y decenas de tokens por segundo en CPU.
- Requiere `transformers>=4.37.0` para evitar el error `KeyError: 'qwen2'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2-0.5B | 494M | No disponible | 45,4 | 22,0 | Apache 2.0 | Hugging Face |
| Qwen2-1.5B | ~1,5B | No disponible | 56,5 | 31,1 | Apache 2.0 | Hugging Face |
| Gemma-2B | 2,0B | No disponible | 42,3 | 22,0 | Gemma Terms | Hugging Face (gated) |
| Phi-2 | 2,5B | No disponible | 52,7 | 47,6 | MIT | Hugging Face |
| MiniCPM | 2,4B | No disponible | 53,5 | 50,0 | Apache 2.0 (con condiciones) | Hugging Face |

Qwen2-0.5B ofrece el menor coste computacional de la comparativa a cambio de un rendimiento claramente inferior en MMLU y tareas de codigo, aunque competitivo en tareas en chino (C-Eval 58,2, superior a Phi-2 y Gemma-2B).

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta alineado para conversacion ni sigue instrucciones de forma fiable. La model card desaconseja explicitamente su uso directo para generacion.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, especialmente en tareas de conocimiento.
- Rendimiento bajo en tareas de razonamiento complejo (BBH 28,4) y matematicas (MATH 10,7).
- Capacidad multilingue limitada fuera de ingles y chino; el resto de idiomas no estan evaluados.
- Sesgos potenciales heredados del corpus de preentrenamiento, no documentados en la model card.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones de la version oficial de Qwen y citar el trabajo original.
- Existe una version mas reciente (Qwen2.5-0.5B) que probablemente ofrece mejor rendimiento; este checkpoint puede quedar obsoleto.
- No se documentan la longitud de contexto efectiva, los datos de entrenamiento ni el proceso de alineamiento, lo que dificulta evaluar riesgos en produccion.
- El repositorio tiene 0 descargas y 0 likes: es una republicacion no oficial, sin garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EricGelinas/Qwen2-0.5B
- Modelo oficial Qwen2-0.5B: https://huggingface.co/Qwen/Qwen2-0.5B
- Version mas reciente recomendada: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Blog de Qwen2: https://qwenlm.github.io/blog/qwen2/
- Repositorio GitHub: https://github.com/QwenLM/Qwen2
- Documentacion: https://qwen.readthedocs.io/en/latest/
