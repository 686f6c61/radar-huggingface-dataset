# CadenzaAI/Sonata-5M

## Resumen

Sonata-5M es un modelo de lenguaje decoder-only de 4.951.680 parametros (con embeddings atados) desarrollado por CadenzaAI y publicado en Hugging Face. Se trata de un modelo base preentrenado desde cero sobre aproximadamente 1,4 mil millones de tokens del dataset DCLM-X, utilizando un tokenizador BPE a nivel de byte personalizado de 2.048 tokens. Su arquitectura sigue el diseno de Qwen3 (`Qwen3ForCausalLM`), con 6 capas de decoder, tamano oculto de 256 y atencion GQA.

La relevancia de Sonata-5M es fundamentalmente educativa y de investigacion: demuestra que es posible entrenar un modelo de lenguaje funcional desde cero en hardware de consumo (una unica NVIDIA GeForce RTX 5060 Laptop GPU) y publicarlo con licencia Apache 2.0. Forma parte de una familia junto a Prelude-1M, un modelo de 1M de parametros del mismo autor, lo que permite estudiar el escalado en regimenes de parametros extremadamente bajos.

No es un modelo orientado a produccion: con 5M de parametros y sin ajuste por instrucciones, su utilidad practica se limita a experimentacion academica, docencia sobre entrenamiento de LLM y estudios de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (decoder-only transformer) |
| Parametros totales | 4.951.680 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; al ser un modelo de 5M, la cuantizacion es innecesaria en la practica) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas de decoder | 6 |
| Tamano oculto | 256 |
| Atencion | GQA (8 cabezas de query, 4 cabezas KV) |
| FFN | SwiGLU, tamano intermedio 704 |
| Normalizacion | RMSNorm, incluyendo QK-norm |
| Codificacion posicional | RoPE (theta = 10.000) |
| Vocabulario | 2.048 tokens (BPE a nivel de byte personalizado) |
| Tokens vistos en entrenamiento | 1.394.572.160 (incluyendo EOS) |
| Objetivo de entrenamiento | Prediccion del siguiente token |
| Hardware de entrenamiento | 1 x NVIDIA GeForce RTX 5060 Laptop GPU |

## Arquitectura y entrenamiento

Sonata-5M emplea una arquitectura transformer decoder-only basada en `Qwen3ForCausalLM`, con 6 capas, dimension oculta de 256, atencion con query grouping (8 cabezas de query y 4 de clave-valor), FFN SwiGLU con tamano intermedio de 704, RMSNorm con QK-norm y RoPE con theta de 10.000. El vocabulario es muy reducido (2.048 tokens) mediante un tokenizador BPE a nivel de byte entrenado especificamente para este modelo, lo que reduce el coste de la matriz de embeddings y permite atar los pesos de entrada y salida.

El preentrenamiento se realizo desde cero sobre aproximadamente 1.394.572.160 tokens del dataset DCLM-X, con objetivo de prediccion del siguiente token. No se menciona en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion, ni fases de ajuste por instrucciones; se trata, por tanto, de un modelo estrictamente base. El entrenamiento completo se llevo a cabo en una unica GPU de portatil (RTX 5060), lo que subraya el caracter de bajo coste y reproducibilidad del proyecto.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante prediccion del siguiente token.
- Continuacion de prompts cortos dentro de una ventana de 1.024 tokens.
- Capacidad muy limitada de razonamiento y conocimiento factual, coherente con 5M de parametros.
- No dispone de ajuste por instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no; entrenado principalmente en ingles.
- No dispone de modo de razonamiento extendido, vision, audio ni otras modalidades.

## Casos de uso

- Docencia sobre entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de pipeline de preentrenamiento (tokenizador, dataset, arquitectura, evaluacion) para cursos y talleres, dado que se entreno en una sola GPU de portatil.
- Investigacion en escalado de parametros: junto a Prelude-1M, permite estudiar el efecto del tamano (1M frente a 5M) sobre benchmarks como PIQA o ARC-Easy en regimenes extremadamente bajos.
- Experimentos de tokenizacion: su vocabulario reducido de 2.048 tokens BPE a nivel de byte lo convierte en un banco de pruebas para comparar estrategias de tokenizacion en modelos diminutos.
- Pruebas de infraestructura de inferencia: al ocupar apenas unos megas, se puede usar para validar pipelines de transformers, text-generation-inference o endpoints compatibles sin coste de GPU.
- Generacion de texto sintetico para pruebas unitarias: util para generar cadenas de texto en tests de software donde no importa la calidad semantica sino la existencia de una salida de un modelo de lenguaje.
- Estudio de comportamiento de modelos base: permite analizar fenomenos como repeticion, degeneracion y sesgos de continuacion en modelos sin alineacion, sin los costes asociados a modelos grandes.

## Benchmarks y rendimiento

Resultados de evaluacion zero-shot publicados en la model card, expresados como precision normalizada por longitud (acc_norm):

| Modelo | Parametros | PIQA | HellaSwag | ARC-Easy | ARC-Challenge |
|---|---|---|---|---|---|
| Prelude-1M | 1,00M | 53,10% | 27,99% | 32,03% | 21,67% |
| Sonata-5M | 4,95M | 54,35% | 27,96% | 36,20% | 22,10% |

Los resultados son coherentes con el tamano del modelo: ligeramente por encima de Prelude-1M en PIQA, ARC-Easy y ARC-Challenge, y practicamente identico en HellaSwag. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (fp32), dado que el modelo tiene 4,95M de parametros (unos 20 MB en fp32, 10 MB en fp16/bf16). Cabe holgadamente en cualquier GPU, iGPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el propio autor lo entreno en una NVIDIA GeForce RTX 5060 Laptop GPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de las ultimas dos decadas, y tambien en CPU.
- Opciones de despliegue: transformers (libreria principal declarada), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM, aunque al ser un `Qwen3ForCausalLM` estandar podria convertirse a GGUF con las herramientas habituales.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la inferencia es del orden de milisegundos por token en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (PIQA / ARC-Easy) | Disponibilidad |
|---|---|---|---|---|---|
| Sonata-5M | 4,95M | 1.024 | Apache 2.0 | 54,35% / 36,20% | Hugging Face (CadenzaAI) |
| Prelude-1M | 1,00M | no disponible | no disponible | 53,10% / 32,03% | Hugging Face (mismo autor) |
| Alternativas de 5M en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con Prelude-1M, del mismo autor y familia. No se dispone de datos sobre otros modelos de ~5M de parametros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo esta destinado exclusivamente a investigacion y fines educativos.
- A esta escala de parametros, el contenido generado es inherentemente poco fiable.
- Puede producir texto repetitivo, incoherente o factualmente incorrecto.
- Entrenado principalmente en ingles y sin ajuste por instrucciones; no responde a ordenes ni mantiene conversaciones.
- Ventana de contexto limitada a 1.024 tokens; el prompt y la generacion combinados no deben superarla.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de calidad suficiente para aplicaciones en produccion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre DCLM-X hereda los sesgos del corpus web subyacente.
- Riesgo de alucinacion: muy alto en cualquier afirmacion factual, dado el tamano y la ausencia de alineacion.
- No apto para tareas de codigo, matematicas, razonamiento complejo ni atencion al cliente.

## Enlaces

- Hugging Face: https://huggingface.co/CadenzaAI/Sonata-5M
- Dataset de entrenamiento: https://huggingface.co/datasets/AxiomicLabs/DCLM-X (referenciado en los metadatos; no se proporciona URL directa en la informacion disponible)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
