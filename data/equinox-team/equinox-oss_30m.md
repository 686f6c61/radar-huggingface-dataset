# Equinox-Team/Equinox-OSS_30M

## Resumen

Equinox-OSS_30M es un modelo de lenguaje decoder-only de aproximadamente 30,23 millones de parametros, entrenado desde cero para turco por Equinox Team (empresa EquinoxAI), con Bilal Bera como propietario y fundador. El modelo se distribuye a traves de Hugging Face bajo el ID `Equinox-Team/Equinox-OSS_30M` y esta pensado para generacion de texto en turco con una ventana de contexto de 512 tokens.

Su interes radica en que es un modelo muy pequeno (30M) entrenado integramente con datos turcos (Tatoeba, Wikipedia turca y varios datasets de chat SFT en turco) y con un pipeline de entrenamiento documentado de forma exhaustiva: preentrenamiento base, mezcla SFT, rondas de reparacion y un proceso de renombrado de identidad (`BilalAI` a `Equinox`). Incluye ademas un servidor API compatible con OpenAI (`/v1/chat/completions`) y scripts de evaluacion propios.

Es relevante ahora porque muestra un caso de entrenamiento de un LLM turco de bajo coste computacional, reproducible y con tooling completo (preparacion de datos, entrenamiento, evaluacion, API), aunque su tamano de 30M limita severamente sus capacidades frente a modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-LayerNorm tipo GPT, con position embeddings aprendidos, embeddings de entrada/salida compartidos (tie_embeddings), MLP con GELU y self-attention causal |
| Parametros totales | ~30,23M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio en `transformers`; tamano del repo 11,4 GB) |

Detalles de configuracion (`config30m.json`):

| Campo | Valor |
|---|---|
| vocab_size | 32.004 (BERTurk WordPiece + tokens especiales) |
| d_model | 384 |
| n_layers | 10 |
| n_heads | 8 |
| ffn_mult | 4 |
| dropout | 0,1 |
| tie_embeddings | true |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only pre-LayerNorm, con position embeddings aprendidos, embeddings de entrada y salida compartidos, capas MLP con activacion GELU y self-attention causal. El vocabulario de 32.004 tokens se construye con BERTurk WordPiece mas tokens especiales. Con 10 capas, d_model de 384 y 8 cabezas de atencion, el total ronda los 30,23M de parametros.

El preentrenamiento usa dos fuentes principales en turco: `data/tr_mix10m.txt` (Tatoeba con licencia CC BY 2.0 FR mas Wikipedia limpia, 671.624 lineas heredadas del proyecto de 10M) y `data/tr_wiki30m.txt` (dump `wikimedia/wikipedia` 20231101.tr, 36.709 articulos, ~79M caracteres, CC BY-SA 4.0). Los datos se tokenizan en bloques de 2.000 lineas con `<eos>` al final de cada bloque, sin pasar a minusculas, y se deduplican. El token cache se genera con `prepare_30m_data.py`.

La fase SFT hereda datos del proyecto de 10M (corrigiendo las menciones de parametros de 10M a 30M) y se refuerza con datasets turcos de Hugging Face: `cisimcik/turkish-chat-max-25k`, `TFLai/Turkish-Alpaca`, `serhatkagans/turkish-chat-sft-v4` y `Quardo/wikipedia-turkish-qa-chattemplate`, combinados con paquetes de matematicas, gramatica, ciencias, identidad, codigo y sociales mediante `build_premium30m.py`. El proceso incluye rondas de reparacion (`repair`, `repair2`, `hist`), fusion de checkpoints con model soup (`soup30m.py`, alpha 0,8) y rondas especificas de cambio de nombre (`rename`, `rename2`, `rename5`). No se menciona el uso de RLHF ni DPO; el entrenamiento SFT se hace con `train_chat30m.py` con learning rates entre 1,2e-4 y 1,5e-6 segun la ronda.

## Capacidades

- Generacion de texto en turco con modelo causal decoder-only.
- Razonamiento basico y resolucion de problemas matematicos (incluye datos de porcentajes, ecuaciones y velocidad en las rondas de reparacion).
- Conocimiento general y respuestas a preguntas tipo Alpaca y Wikipedia QA en turco.
- Chat multi-turno (`build_dailyfix30m.py` genera 4 turnos diarios cubriendo identidad, matematicas, web/codigo y mezcla).
- Generacion de codigo basica (paquete de codigo incluido en `build_premium30m.py`).
- Identidad del modelo: se identifica como Equinox (antes BilalAI), con Bilal Bera como fundador y Equinox Team como desarrollador.
- API compatible con OpenAI: endpoints `GET /v1/models` y `POST /v1/chat/completions`, con autenticacion por API key (`Authorization: Bearer eqx-oss30m-...`) y hash SHA-256 de las claves en disco.
- No dispone de base de conocimiento, respuestas precalculadas ni retrieval: todo se genera desde los pesos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Chat en turco de baja latencia en entornos con recursos muy limitados: el modelo de 30M parametros puede correr en CPU y responder via API compatible con OpenAI, adecuado para prototipos y demos locales.
- Investigacion sobre entrenamiento de LLMs desde cero: el repositorio documenta todo el pipeline (preparacion de datos, preentrenamiento, SFT, reparacion, model soup, evaluacion), util como referencia didactica para reproducir un LLM turco de bajo coste.
- Evaluacion de tecnicas SFT y reparacion: los scripts `eval_chat30m.py`, `eval_math30m.py`, `eval_skills30m.py` y `eval_stress30m.py` permiten comparar checkpoints entre rondas.
- Asistentes embebidos y prototipos de chat turco en aplicaciones locales donde no cabe un modelo mas grande (512 tokens de contexto y 30M de parametros).
- Generacion de texto para tareas cortas en turco: completions y respuestas breves en pipelines de preprocesamiento o generacion de borradores.
- Pruebas de integracion de endpoints OpenAI-compatibles: util para validar clientes que esperan la API de OpenAI sin coste de inferencia en la nube.
- Base para experimentos de model soup y comparacion de checkpoints en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~30,23M parametros en fp32 son ~121 MB de pesos; en fp16/bf16 ~60 MB; en int8 ~30 MB (no se distribuyen cuantizaciones oficiales, pero la conversion es trivial). El repositorio ocupa 11,4 GB, presumiblemente por checkpoints de entrenamiento y caches.
- GPU recomendadas: cualquier GPU consumer sirve (RTX 3060, 4090, etc.); tambien es viable en CPU sin GPU.
- Cabe holgadamente en cualquier consumer GPU y en la mayoria de CPUs.
- Opciones de despliegue: `transformers` (formato nativo del repo), servidor propio de la model card (`api_server.py` en `127.0.0.1:8000`), API compatible con OpenAI, `chat.py` para sesion interactiva. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El contexto maximo de 512 tokens limita la profundidad de las conversaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Equinox-OSS_30M | ~30,23M | 512 | Turco | no disponible | Hugging Face (`Equinox-Team/Equinox-OSS_30M`) |
| Modelos comparables de 30M en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos; el entrenamiento depende de Wikipedia turca y datasets de chat que pueden introducir sesgos de contenido.
- Riesgo de alucinacion: alto, propio de un modelo de 30M sin retrieval ni base de conocimiento; el propio repositorio aclara que "no hay base de conocimiento, respuestas preparadas ni retrieval; las respuestas provienen totalmente del modelo".
- Limitacion de contexto: 512 tokens restringen conversaciones multi-turno y tareas con documentos largos.
- Limitacion de idioma: solo turco; no se documenta rendimiento fuera de turco.
- Restricciones de licencia: la licencia no esta indicada en el repo ni en la model card, por lo que el uso comercial queda sin marco claro y requiere contactar con EquinoxAI/Bilal Bera.
- Caveat de produccion: el modelo se ha entrenado con rondas repetidas de "reparacion" y "cambio de nombre" de identidad, lo que puede hacer que respuestas sobre identidad o fundador esten fuertemente sobreajustadas.
- Cuantizaciones no oficiales: el uso de GGUF, int8 o int4 requeriria conversion no documentada.
- No dispone de soporte documentado de tool calling, agentes ni multi-step reasoning, lo que limita su uso en flujos automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Equinox-Team/Equinox-OSS_30M
- Tatoeba (licencia CC BY 2.0 FR): https://tatoeba.org
- Wikimedia Wikipedia dump turco (`wikimedia/wikipedia`, 20231101.tr, CC BY-SA 4.0): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset `cisimcik/turkish-chat-max-25k`: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset `TFLai/Turkish-Alpaca`: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Dataset `serhatkagans/turkish-chat-sft-v4`: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset `Quardo/wikipedia-turkish-qa-chattemplate`: https://huggingface.co/datasets/Quardo/wikipedia-turkish-qa-chattemplate
- Scripts y repositorio: no disponibles como enlace externo; referenciados en la model card (`prepare_30m_data.py`, `train30m.py`, `train_chat30m.py`, `api_server.py`, `chat.py`, `config30m.json`, `model.py`).
