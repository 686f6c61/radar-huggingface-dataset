# Ash-Eriga/fieldatlas-minicpm5-2b-gguf

## Resumen

Field Atlas Reader es un ajuste fino orientado a RAG con fundamento (grounded RAG) del modelo openbmb/MiniCPM5-2B, publicado por Ash-Eriga y distribuido exclusivamente en formato GGUF cuantizado IQ4_XS. Su proposito concreto es responder preguntas citando exclusivamente los pasajes numerados [S1]-[S8] que se le entregan en el contexto, con citas en linea y absteniendose de responder cuando la informacion no esta presente en dichos pasajes. Esta disenado para uso offline en dispositivos moviles mediante llama.cpp, con un peso de aproximadamente 1,36 GB por fichero.

El modelo parte de la arquitectura MiniCPM5-2B, con 2.516.756.480 parametros totales, y anade un pipeline de entrenamiento en tres fases: LoRA SFT, DPO y GRPO-BALTO con recompensa verificable iterativa. Se publican tres variantes de pesos (v1, v2 y soup), siendo soup una mezcla en espacio de pesos de tres checkpoints GRPO-BALTO sobre la misma base SFT+DPO.

Es relevante por su enfoque en la reduccion de alucinacion mediante abtencion explicita y citacion obligatoria, un patron poco frecuente en modelos de 2B parametros. La licencia Apache-2.0 sobre pesos y scripts facilita su integracion comercial, aunque el modelo esta declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base MiniCPM5-2B); no se detalla mas en la informacion disponible |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | IQ4_XS con imatrix (unico formato publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM5-2B base, sin que la model card proporcione detalles adicionales sobre atencion, capas o innovaciones estructurales. El pipeline de ajuste consta de cuatro etapas: LoRA SFT mediante `scripts/sft_fast.py`, seguido de DPO, despues GRPO-BALTO con recompensa verificable iterativa (`scripts/grpo_balto.py`), y finalmente merge a F16 con cuantizacion IQ4_XS usando imatrix a traves de `scripts/export_gguf.py` sobre llama.cpp en el commit `582eab718`. La variante soup combina en espacio de pesos tres checkpoints GRPO-BALTO sobre la misma base SFT+DPO.

Los datos de entrenamiento son pares de pregunta-respuesta con fundamento construidos a partir de packs de conocimiento abiertos de Field Atlas (enciclopedia, Wikivoyage, guias de biologia y salud) y generaciones sinteticas de DeepSeek filtradas con `reader_bench.score_item` mas verificacion independiente. Los articulos son disjuntos respecto a `dev.jsonl` y `heldout.jsonl`; el dev publico nunca se uso en entrenamiento y el conjunto sellado de 68 preguntas no se abrio. La plantilla de chat Sharp-MiniCPM va embebida en los metadatos del GGUF con `enable_thinking=false`.

## Capacidades

- Generacion de texto extractiva y abstractiva limitada a los pasajes proporcionados.
- Citacion en linea de fuentes [S1]-[S8] dentro de la respuesta.
- Abtencion explicita cuando los pasajes no contienen la respuesta.
- RAG con fundamento estricto (grounded RAG) sobre contexto de hasta 32.768 tokens.
- Conversacion multi-turno (etiqueta conversational en los tags).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags).
- Ejecucion offline en movil mediante llama.cpp.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking activo (la plantilla fija `enable_thinking=false`).

## Casos de uso

- Asistente de consulta documental offline en movil: con 1,36 GB de pesos y 32k de contexto, el modelo puede llevarse en un telefono y responder sobre un corpus precargado de pasajes, citando cada fuente y absteniendose si no hay evidencia.
- Atencion al cliente con base de conocimiento cerrada: integrado en un pipeline RAG que recupera fragmentos de manuales o FAQ y los inyecta como [S1]-[S8], el modelo responde solo con lo recuperado, lo que reduce respuestas inventadas en dominios regulados.
- Verificacion de respuestas en entornos de compliance: la citacion obligatoria permite auditar cada afirmacion contra el pasaje origen, util en sectores financiero o sanitario donde se exige trazabilidad.
- Busqueda aumentada en guias de viaje o enciclopedias: dado que el entrenamiento incluye Wikivoyage y contenido enciclopedico, es adecuado para asistentes de consulta turistica o divulgativa con abtencion ante preguntas fuera de corpus.
- Despliegue en edge con llama-server: el comando documentado (`llama-server -m ... --jinja -np 4 -kvu -c 32768`) permite servir hasta 4 peticiones concurrentes con cache KV, apto para prototipos en hardware modesto.
- Evaluacion de pipelines RAG: las tres variantes publicadas con puntuaciones dev60 (86,7%, 86,7%, 85,0%) permiten comparar estrategias de recuperacion y de prompting sobre un mismo modelo fijo.
- Filtrado de respuestas en asistentes de salud o biologia: al entrenarse con guias de biologia y salud, puede responder citando pasajes de referencia y abstenerse ante consultas no cubiertas, como capa de primera linea antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

La model card solo reporta la metrica interna `dev60` sobre el conjunto de desarrollo de 60 preguntas, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | dev60 |
|---|---:|---:|
| fieldatlas-minicpm5-2b-v1-IQ4_XS.gguf | 1,36 GB | 86,7% |
| fieldatlas-minicpm5-2b-v2-IQ4_XS.gguf | 1,36 GB | 86,7% |
| fieldatlas-minicpm5-2b-soup-IQ4_XS.gguf | 1,36 GB | 85,0% |

Se menciona tambien una evaluacion sobre 327 items held-out cuyos resultados completos estan en `eval/scores.json`, pero las cifras no se reproducen en la informacion disponible. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con IQ4_XS y contexto moderado; el uso de 32.768 tokens de contexto incrementa la memoria de cache KV de forma proporcional.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 para servir muchas peticiones concurrentes, aunque el modelo esta pensado para edge.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). El tag `endpoints_compatible` sugiere compatibilidad con API estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El comando de ejemplo configura `-np 4` (cuatro slots concurrentes) y `-kvu` (cache KV unificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---:|---|---|---|---|
| Field Atlas Reader (este) | 2,52B | 32.768 | GGUF IQ4_XS | Apache-2.0 | RAG con fundamento y abtencion, solo ingles |
| openbmb/MiniCPM5-2B (base) | ~2,5B | no disponible | safetensors | no disponible en la informacion | Modelo generalista base |
| Modelos RAG de 2-3B en GGUF (p. ej. variantes Qwen o Llama cuantizadas) | 2-3B | variable | GGUF | variable | RAG generico sin abtencion garantizada |

La comparacion cuantitativa con alternativas no esta disponible: no se aportan resultados de benchmarks estandar ni de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara ni evalua capacidad multilingue.
- Entrenado especificamente para responder a partir de pasajes [S1]-[S8]; fuera de ese formato su comportamiento no esta caracterizado.
- Riesgo de alucinacion residual: aunque el diseno busca la abtencion, la metrica dev60 es del 86,7%, lo que implica un 13,3% de fallo en ese conjunto.
- El conjunto de evaluacion es interno y pequeno (60 preguntas dev, 327 held-out); no hay validacion en benchmarks publicos.
- Solo se publica cuantizacion IQ4_XS; no hay versiones F16, Q8_0 ni otros tamanos, lo que limita comparaciones de precision.
- La variante soup rinde peor en dev60 (85,0%) que v1 y v2 (86,7%).
- Los pasajes fuente conservan sus licencias originales; el uso comercial del modelo es Apache-2.0, pero la redistribucion del corpus de entrenamiento puede estar sujeta a otras condiciones.
- No hay datos publicados sobre sesgos, robustez ante prompts adversarios ni comportamiento en produccion a gran escala.
- La fecha de creacion del repositorio (2026-11-30) y la ausencia de likes/descargas elevadas sugieren poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ash-Eriga/fieldatlas-minicpm5-2b-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Pesos v1: https://huggingface.co/Ash-Eriga/fieldatlas-minicpm5-2b-gguf/resolve/main/fieldatlas-minicpm5-2b-v1-IQ4_XS.gguf
- Pesos v2: https://huggingface.co/Ash-Eriga/fieldatlas-minicpm5-2b-gguf/resolve/main/fieldatlas-minicpm5-2b-v2-IQ4_XS.gguf
- Pesos soup: https://huggingface.co/Ash-Eriga/fieldatlas-minicpm5-2b-gguf/resolve/main/fieldatlas-minicpm5-2b-soup-IQ4_XS.gguf
- Resultados de evaluacion: https://huggingface.co/Ash-Eriga/fieldatlas-minicpm5-2b-gguf/tree/main/eval
- llama.cpp: https://github.com/ggml-org/llama.cpp
