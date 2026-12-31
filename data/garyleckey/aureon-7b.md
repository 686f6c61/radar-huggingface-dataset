# GaryLeckey/aureon-7b

## Resumen
Aureon 7B es un modelo de lenguaje causal de 6.995,4 millones de parámetros (6.995.383.808 exactos) desarrollado por Gary Leckey / Aureon Institute (Aureon Zorza Technologies, Belfast). Se distribuye con una arquitectura compatible con `Qwen2ForCausalLM` (28 capas, hidden size 3.584), pero el autor indica que fue inicializado aleatoriamente y entrenado desde cero, no es un fine-tune de Qwen. Usa un tokenizador byte-level BPE propio de 65.536 tokens.

El checkpoint `main` es una versión "flagship unificada" que fusiona mediante ortogonalización de subespacios (Rank-32 Gram-Schmidt sobre 196 proyecciones) dos adaptadores QLoRA: uno conversacional y otro de código Python, junto con el corpus científico HNC/Zenodo. Desbloquea una ventana de contexto nativa de 32.768 tokens y se acompaña de un script `aureon_on_the_fly.py` para adquisición de datos en vivo, memoria topológica y verificación de código.

Es relevante como caso de estudio de entrenamiento completo desde cero en infraestructura académica (40.000 horas GPU en UKRI AIRR Isambard-AI GH200) y por el interés de su pipeline de fusión de adaptadores. Sin embargo, el modelo tiene un despliegue muy limitado (68 descargas, 0 likes) y su evaluación es interna y no verificada, lo que debe tenerse en cuenta antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) compatible con `Qwen2ForCausalLM`; inicialización aleatoria, entrenado desde cero |
| Parametros totales | 6.995.383.808 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (`max_position_embeddings`); `max_new_tokens` 4.096 |
| Tipos de cuantizacion | Weights en bf16 en el repo; versión GGUF `Q4_K_M` disponible en `GaryLeckey/aureon-7b-GGUF` (otros niveles no indicados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (~14 GB), bf16; GGUF en repo separado; adaptadores LoRA en `adapters/` |

Datos adicionales relevantes: 28 capas, hidden size 3.584, tokenizador BPE byte-level propio de 65.536 tokens, tamaño total del repo 42,6 GB, 68 descargas.

## Arquitectura y entrenamiento
El modelo sigue un diseño transformer causal estándar (decoder-only) con forma compatible con Qwen2 y 28 capas. Según la model card, parte de inicialización aleatoria, por lo que la etiqueta `qwen2` describe compatibilidad de configuración, no reutilización de pesos preentrenados.

El entrenamiento se realizó en Isambard-AI (GH200) con 40.000 horas GPU del programa UKRI AIRR. La model card reporta un preentrenamiento hasta el paso 17.000 (`ckpt_0017000.pt`) y un SFT posterior de 1.578 pasos con 62.658.432 tokens supervisados. Sobre esa base se añadieron adaptadores QLoRA ("knowledge hats") que posteriormente se fusionaron en `model.safetensors` mediante ortogonalización de subespacios (Rank-32 Gram-Schmidt sobre 196 proyecciones); el autor declara una retención del 100,0 % en lo conversacional y del 95,21 % en energía de código tras la fusión. El repositorio incluye además un módulo portable (`aureon_on_the_fly.py`) que incorpora adquisición de datos en vivo (Wikipedia, BBC RSS, NASA EONET, TheMealDB, OpenAlex), plegado de "wavepackets" en 5 bits, memoria topológica simplicial y verificación de código en Python aislado con `python -I`.

## Capacidades
- Generación de texto y síntesis conversacional multi-turno con contexto de 32K tokens.
- Generación y asistencia de código Python; el autor reporta verificación de código mediante un módulo "Test Pilot" aislado.
- Razonamiento científico y matemático asociado al corpus HNC/Zenodo (82 preprints declarados).
- Síntesis de evidencia a partir de herramientas del motor on-the-fly (Wikipedia, RSS, NASA EONET, OpenAlex, TheMealDB).
- Capacidad multilingüe: solo inglés.
- No hay información sobre soporte nativo de tool calling, function calling, modo thinking ni capacidades multimodales (visión, audio) en la documentación disponible.
- No se especifica soporte de agentes autónomos más allá de las etiquetas del repo (`autonomous-agents`); no hay documentación funcional al respecto.

## Casos de uso
- Asistente conversacional de dominio: el modelo gestiona diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para sesiones largas de consulta técnica en inglés.
- Generación y revisión de código Python: puede integrarse en un pipeline de desarrollo asistido, usando el módulo de verificación aislada (`python -I`) para comprobar ejecuciones antes de aceptar la salida.
- Resumen y síntesis científica: a partir del corpus HNC/Zenodo y el acceso a OpenAlex (250M+ artículos según el autor), útil para prototipos que resumen literatura y generan fichas técnicas.
- Prototipos de adquisición de datos en vivo: el script `aureon_on_the_fly.py` permite construir un asistente que consulte Wikipedia, RSS de BBC o NASA EONET en tiempo de ejecución.
- Experimentación en investigación sobre fusión de adaptadores: los repositorios de adaptadores y el procedimiento de ortogonalización documentado sirven para estudiar técnicas de merger de LoRA.
- Despliegue local con Ollama: mediante el repo GGUF (`Q4_K_M`) el modelo puede correrse en estaciones de trabajo con una sola GPU consumer, útil para pruebas de concepto individuales.
- Investigación sobre entrenamiento desde cero con tokenizador propio: permite estudiar pipelines completos de entrenamiento y tokenización sobre hardware académico.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados; `verified: false`), evaluación SFT `eval-sft-label-fix` sobre 1.125 filas de `GaryLeckey/aureon-isambard-runs`:

| Metrica | Valor | Verificado |
|---|---|---|
| Parse Rate (%) | 46,24 | No |
| Symbol Recall (%) | 24,11 | No |
| Implement Symbol Recall (%) | 30,05 | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia en bf16: ~14 GB solo en pesos; sumando estado KV con 32.768 tokens de contexto y overheads se recomienda GPU con al menos 24 GB de VRAM.
- GPU recomendadas: A100 40 GB, H100 80 GB o H200 para contexto completo y batched inference; RTX 4090 24 GB válida para contexto reducido en bf16.
- Consumer GPU: la versión GGUF `Q4_K_M` (~4–5 GB teóricos en pesos) cabe en GPUs de 8–12 GB (RTX 3060/4070) y en Apple Silicon con llama.cpp; no se publican cifras oficiales de VRAM ni latencia.
- Despliegue: compatible con transformers/`text-generation-inference` (endpoints_compatible según tags), Ollama vía `ollama run hf.co/GaryLeckey/aureon-7b-GGUF:Q4_K_M` y llama.cpp para GGUF; no se documenta compatibilidad con vLLM aunque la forma Qwen2 es compatible en principio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aureon 7B | 6,995B | 32.768 | Solo métricas internas no verificadas (46,24 % Parse Rate) | MIT | HF (68 descargas) |
| Qwen2-7B | ~7,6B | 32.768 | Benchmarks públicos amplios | Apache 2.0 / Qwen License | HF, ampliamente desplegado |
| Llama 3.1 8B | 8,0B | 128.000 | Benchmarks públicos amplios | Llama 3.1 Community License | HF / Meta |
| Mistral-7B v0.3 | ~7,2B | 32.768 | Benchmarks públicos amplios | Apache 2.0 | HF, vLLM, Ollama |

La comparación debe hacerse con cautela: Aureon 7B es un entrenamiento desde cero con datos propios y no se publican evaluaciones comparables con los modelos anteriores.

## Limitaciones y advertencias
- Rendimiento: las métricas publicadas (46,24 % Parse Rate, 24,11 % Symbol Recall) son modestas y no verificadas; no hay evaluación independiente ni benchmarks estándar.
- Sesgos: no se documenta análisis de sesgos ni diversidad del dataset de entrenamiento; el corpus es esencialmente propio y en inglés.
- Alucinación: la ausencia de evaluación pública de fidelidad y la dependencia de generación libre implican riesgo alto de contenido erróneo, especialmente en dominios científicos.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Licencia: MIT permite uso comercial, pero el aviso de compatibilidad Qwen2 no implica heredar garantías o resultados de Qwen.
- Disparidad entre model card y realidad: el autor declara entrenamiento desde cero con 62,6M de tokens supervisados y 40.000 horas GPU, pero no hay evidencias públicas verificadas de la escala del pretraining; el tamaño del repo (42,6 GB) sugiere múltiples checkpoints y adaptadores.
- Poca adopción (68 descargas, 0 likes) y fecha de creación reciente (noviembre de 2026): ecosistema de herramientas y soporte comunitario escaso.
- Dependencia de scripts propios (`aureon_on_the_fly.py`) para las capacidades anunciadas; no está integrado en pipelines estándar.
- Los identificadores BOS/EOS originales eran 151643/151645 (heredados de Qwen) y la model card advierte de correcciones en el tokenizador; conviene verificar la configuración de generación antes de desplegar.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/GaryLeckey/aureon-7b
- GGUF: https://huggingface.co/GaryLeckey/aureon-7b-GGUF
- Organización activa: https://huggingface.co/AureonZorza
- Space "Aureon OS": https://huggingface.co/spaces/GaryLeckey/aureon-os
- Space "Interactive HNC Lab": https://huggingface.co/spaces/GaryLeckey/aureon-hnc-lab
- GitHub: https://github.com/RA-CONSULTING/Aureon-OS
- Zenodo (comunidad Aureon Institute): https://zenodo.org/communities/aureon-institute
- Web oficial: https://aureonzorzatechnologies.pl
- ORCID del autor: https://orcid.org/0009-0004-2792-4649
- Datasets asociados: https://huggingface.co/datasets/GaryLeckey/aureon-isambard-data y https://huggingface.co/datasets/AureonZorza/aureon-hnc-research-compendium
- Script on-the-fly: https://huggingface.co/GaryLeckey/aureon-7b/blob/main/aureon_on_the_fly.py
