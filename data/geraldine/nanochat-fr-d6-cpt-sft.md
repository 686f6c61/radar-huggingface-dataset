# Geraldine/nanochat-fr-d6-cpt-sft

## Resumen

nanochat-fr-d6-cpt-sft es un modelo de lenguaje en frances de 73,5 millones de parametros, entrenado desde cero con el framework nanochat de Andrej Karpathy. Lo publica el usuario Geraldine como asistente conversacional especializado en tramites administrativos franceses, mediante fine-tuning supervisado (SFT) sobre el corpus de preguntas y respuestas de AgentPublic. Es un modelo de caracter pedagogico: su proposito es acompanar el notebook que documenta paso a paso el proceso de entrenamiento, no servir en produccion.

La arquitectura es un GPT de nanochat (6 capas, 6 cabezas de consulta, 6 cabezas clave/valor, dimension 384) con innovaciones recientes como value embeddings, mezcla con el token anterior (smear), ventanas de atencion de tamano variable por capa y softcap en logits. Antes del SFT recibio preentrenamiento continuo sobre Service-Public.fr. Su publicacion es relevante como ejemplo reproducible y auditable de un pipeline completo de SFT en frances con datos publicos de la administracion, y porque el autor publica el codigo del modelo junto a los pesos verificando que los logits coinciden con los de nanochat original (diferencia maxima 0.0e+00).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT de nanochat: 6 capas, 6 cabezas Q, 6 cabezas KV, dimension 384, value embeddings, smear, ventanas de atencion variables, softcap |
| Parametros totales | 73.531.646 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (patron de ventanas de atencion L) |
| Tipos de cuantizacion | no disponible (se recomienda bf16 en GPU) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache-2.0 (nanochat bajo MIT) |
| Formato de pesos | safetensors (PyTorch), tokenizer en formato tiktoken |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT de nanochat, que no corresponde a ninguna clase de transformers. Incorpora value embeddings (un segundo embedding inyectado en la atencion), smear (mezcla con el token anterior), ventanas de atencion de distintos tamanos segun la capa y logits con softcap. El vocabulario es BPE de 32.768 tokens aprendido por nanochat sobre frances.

El entrenamiento parte de un preentrenamiento continuo sobre el conjunto Service-Public.fr (Licence Ouverte Etalab 2.0) y luego un fine-tuning supervisado (SFT) sobre AgentPublic/sp_questions_corpus (MIT). El checkpoint publicado corresponde al step 339, con una perdida de 0.406 bits por byte en validacion. No se informa el numero de tokens totales de entrenamiento ni el uso de RLHF o DPO (no disponible). El codigo del modelo se publica en run_nanochat.py, reescrito a partir de nanochat (commit 92d63d4) solo para generacion, y se verifico que los logits coinciden con los de nanochat original.

## Capacidades

- Generacion de texto en frances para preguntas y respuestas conversacionales sobre tramites administrativos.
- Formato conversacional (SFT) con tokens especiales de chat; el tokenizer incluye chat_prompt y tokens de parada como `<|assistant_end|>`.
- Soporte de contexto RAG opcional mediante el modo `--passage`, que permite insertar extractos repetibles como contexto.
- Capacidad de continuacion de texto ademas del modo chat (modos `--prompt` y `--chat`).
- Sin capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso (no disponible).
- Multilingue: solo frances.

## Casos de uso

- Demostracion pedagogica de un pipeline de SFT: el modelo acompana el notebook decoder-finetuning/02-nanochat-sft-service-public.ipynb para que estudiantes de machine learning sigan cada etapa del entrenamiento.
- Prototipo de asistente administrativo en frances: puede gestionar preguntas frecuentes y mostrar el formato conversacional deseado por un ayuntamiento o portal publico, aunque siempre con verificacion humana de las respuestas.
- Evaluacion de datos de dominio publico: permite comprobar rapidamente la calidad del corpus AgentPublic/sp_questions_corpus midiendo bits por byte en validacion y observando las respuestas generadas.
- Entorno de pruebas para arquitectura nanochat: al exponerse el codigo completo de generacion y los pesos, sirve para reproducir y auditar la coincidencia de logits frente al nanochat original.
- Sistema RAG experimental: el modo `--passage` permite pasar extractos de service-public.fr como contexto y observar como un modelo de 73,5 M los usa en respuestas cortas.
- Ejemplo de publicacion soberana y reproducible: con licencia Apache-2.0 y pesos safetensors, puede usarse como plantilla de publicacion de modelos pequenos en frances para equipos institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida en validacion de 0.406 bits por byte en el step 339, y la verificacion de coincidencia de logits (diferencia maxima 0.0e+00) frente a nanochat original.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,3 GB en bf16 para pesos y activaciones bajas; en practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060 o superior), CPU o GPU integrada; no se requiere A100 ni H100.
- Cabe en GPU consumer y en CPU; el modelo se ejecuta con bf16 en cuda o en CPU.
- Opciones de despliegue: script `uv run run_nanochat.py` (instala PyTorch, safetensors y tiktoken), llamada directa desde Python con `load_model` y `generate`. No se indica soporte de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponible; con 73,5 M de parametros y contexto de 1024 tokens cabe esperar generacion muy rapida en GPU consumer, pero no se publican medidas.

## Comparativa con modelos similares

No hay comparativas oficiales ni resultados de benchmarks publicados. A modo de contexto de tamano y contexto, se comparan las caracteristicas declaradas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| nanochat-fr-d6-cpt-sft | 73,5 M | 1024 tokens | Apache-2.0 | Hugging Face (Geraldine) | no disponible |
| nanochat base (Karpathy, MIT) | no disponible | no disponible | MIT | GitHub | no disponible |
| Otros modelos pequenos en frances | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas con SMOL, Pythia u otros modelos pequenos en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo es pequeno, ha aprendido poco, se equivoca, inventa hechos y se repite.
- No es apto para uso real: las respuestas sobre Service-Public pueden contener importes, plazos o condiciones falsos; siempre hay que verificar en service-public.fr.
- Longitud de contexto muy limitada (1024 tokens), lo que restringe conversaciones multi-turno y el uso de RAG con pasajes largos.
- Monolingue en frances; no tiene capacidades en castellano ni otros idiomas.
- No soporta tool calling, agentes, vision ni audio.
- Riesgo alto de alucinacion por su tamano y por el dominio administrativo, sensible a datos exactos.
- Licencia Apache-2.0 permitida para uso comercial, pero los datos de Service-Public.fr estan bajo Licence Ouverte Etalab 2.0 y el corpus de preguntas bajo MIT; revisar obligaciones de atribucion al redistribuir.
- No compatible con transformers; requiere el codigo propio del repositorio (run_nanochat.py), lo que limita la integracion en ecosistemas estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Geraldine/nanochat-fr-d6-cpt-sft
- nanochat (Andrej Karpathy): https://github.com/karpathy/nanochat
- Notebook de entrenamiento: https://github.com/gegedenice/AI-models-training/blob/main/decoder-finetuning/02-nanochat-sft-service-public.ipynb
- Repositorio AI-models-training: https://github.com/gegedenice/AI-models-training
- Script de publicacion: https://github.com/gegedenice/AI-models-training/blob/main/hub/publish_pytorch.py
- Dataset sp_questions_corpus: https://huggingface.co/datasets/AgentPublic/sp_questions_corpus
- Dataset Service-Public.fr: https://huggingface.co/datasets/AgentPublic/service-public
- Portal Service-Public.fr: https://www.service-public.fr
- Documentacion de uv: https://docs.astral.sh/uv/
