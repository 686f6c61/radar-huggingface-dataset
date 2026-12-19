# cooler8/yejin-korean-8b-v4-base

## Resumen

Yejin-Korean-8B-v4-Base es un modelo de lenguaje fundacional bilingue coreano-ingles de 7,24 mil millones de parametros desarrollado por Yejin (주식회사 예진) y entrenado al 100 % desde cero, sin inicializacion de pesos externa. Emplea una arquitectura decoder compatible con `Qwen3ForCausalLM` de 32 capas, 4096 de dimension oculta y atencion GQA (32 cabezas Q / 8 KV), con vocabulario propio de 64 000 tokens optimizado para coreano.

El entrenamiento se realizo sobre 212,17 mil millones de tokens (100 000 pasos) en un cluster de 8 GPU NVIDIA H200 de 141 GB durante 40,9 dias, con un esquema de annealing WSD de dos etapas y prediccion multi-token (MTP) de profundidad 1. El autor declara un 0,000 % de contaminacion de benchmarks mediante filtrado por hashes de 13-gramas contra 12 benchmarks coreanos e internacionales.

Su relevancia radica en ser una alternativa de "soberania de IA" para coreano con licencia Apache-2.0, entrenada exclusivamente sobre 27 corpus verificados en licencia. Este repositorio contiene el modelo base pretrained, pensado para preentrenamiento continuado, adaptacion de dominio o SFT/RL personalizado; para uso conversacional directo existe una variante instruct y una version GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer compatible con `Qwen3ForCausalLM` (32 capas, 4096 hidden, 14336 SwiGLU FFN) |
| Parametros totales | 7.242.813.440 (7,24B, embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (`rope_theta = 500.000,0`) |
| Tipos de cuantizacion | No disponible en el modelo base; la variante instruct ofrece GGUF `Q4_K_M` y `Q8_0` |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

Arquitectura decoder transformer densa de 32 capas, tamano oculto 4096 y FFN SwiGLU de 14 336 de intermedio. La atencion es Grouped-Query Attention con 32 cabezas de consulta y 8 de clave/valor (`head_dim=128`), con QK-RMSNorm por cabeza aplicada antes de RoPE. El vocabulario es de 64 000 tokens mediante un tokenizador BPE a nivel de byte con division de digitos optimizado para coreano (`yejin-korean-tokenizer-64k`) y embeddings atados. La inicializacion es aleatoria con semilla `20261030`, sin pesos preentrenados de terceros.

El preentrenamiento cubre 100 000 pasos y 212,17B tokens sobre 27 corpus con licencia verificada (coreano publico, academico, legal, medico, libros y web; ingles STEM, codigo y referencia), con filtrado de calidad web en 4 niveles y aprendizaje activo en 2 rondas. Se entreno conjuntamente con Multi-Token Prediction (MTP) de profundidad 1 y z-loss, mas un schedule de annealing WSD (`1-sqrt`) en dos etapas. El autor declara 0,000 % de contaminacion de benchmarks mediante indexacion de hashes de 13-gramas (1 341 724 13-gramas de 12 benchmarks). La perdida de validacion held-out (`hl256`) es 1,6694 (PPL 5,31).

## Capacidades

- Generacion de texto en coreano e ingles como modelo base pretrained.
- Modelado de lenguaje autoregresivo para completar prompts; no es un modelo instruct ni de chat.
- Base para preentrenamiento continuado, adaptacion de dominio y SFT/RL posteriores.
- Tokenizacion optimizada para coreano con vocabulario propio de 64 000 tokens.
- Compatibilidad directa con `transformers` (`AutoModelForCausalLM`) y con el ecosistema Qwen3.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en este repositorio base.

## Casos de uso

- Preentrenamiento continuado en dominios coreanos especializados (legal, medico, financiero): el modelo base con 212,17B tokens y contexto de 4096 permite continuar el entrenamiento con corpus propios sin partir de cero.
- Desarrollo de modelos instruct propios: sirve como punto de partida para SFT y RLHF/DPO en coreano, como demuestra la variante instruct del mismo autor.
- Investigacion en tokenizacion coreana: el tokenizador de 64 000 tokens con division de digitos permite estudiar eficiencia de tokenizacion y su impacto en tareas coreanas.
- Generacion de texto en aplicaciones editoriales coreanas: completado de articulos o resumenes con ajuste fino ligero en un dominio concreto.
- Evaluacion de contaminacion y metodologia: el pipeline de filtrado por 13-gramas y la declaracion de 0,000 % de contaminacion sirven como referencia metodologica para otros equipos.
- Despliegue local en coreano mediante la variante GGUF del modelo instruct (Q4_K_M / Q8_0) para entornos sin GPU de datacenter.
- Base para modelos bilingues coreano-ingles en investigacion academica con licencia permisiva Apache-2.0.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| CLIcK (5-shot, `cloze_norm`) | Accuracy | 47,75 % |
| CLIcK (5-shot, `letter`) | Accuracy | 46,04 % |
| KMMLU (5-shot, `letter`) | Accuracy | 28,62 % |
| Validacion held-out (`hl256`) | Loss / PPL | 1,6694 / 5,31 |
| Contaminacion de benchmarks (13-gramas) | Overlap | 0,000 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 14,5 GB solo para pesos, mas KV cache y activaciones (del orden de 16-18 GB en total para contexto de 4096).
- GPU de datacenter recomendadas: NVIDIA H200 (141 GB, usada en el entrenamiento), H100, A100 80 GB.
- Cabe en GPU de consumo de gama alta: una RTX 4090 (24 GB) puede ejecutar el modelo en bfloat16 con margen ajustado; en cuantizacion GGUF Q4_K_M de la variante instruct cabe en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers`, vLLM y TGI (tags `text-generation-inference` y `endpoints_compatible`); llama.cpp y Ollama mediante la variante GGUF del modelo instruct.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Yejin-Korean-8B-v4-Base | 7,24B | 4096 | Apache-2.0 | Entrenado desde cero, 212,17B tokens, coreano-ingles |
| Qwen3 (familia, referencia de arquitectura) | No disponible | No disponible | No disponible | Arquitectura compatible; el modelo de Yejin reutiliza su formato de decoder |
| Yejin-Korean-8B-v4-Instruct | 7,24B (mismo base) | 4096 | Apache-2.0 | Variante instruct del mismo autor, con GGUF Q4_K_M / Q8_0 |

No se dispone de datos comparativos de rendimiento frente a otros modelos coreanos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base pretrained: no esta alineado para chat ni instrucciones; requiere SFT/RL para uso conversacional.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos sin tecnicas de extension de contexto.
- Soporte linguistico restringido a coreano e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion y de continuaciones no deseadas propio de un modelo base sin post-entrenamiento.
- Sesgos potenciales derivados de los 27 corpus de entrenamiento; no se documenta una evaluacion de sesgos.
- Los resultados de CLIcK y KMMLU son declarados por el autor y marcados como no verificados (`verified: false`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario inexistentes.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/yejin-korean-8b-v4-base
- Variante instruct: https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct
- Variante GGUF: https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct-GGUF
