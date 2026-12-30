# Feleir/chamfer-assistant-4b-v2

## Resumen

Chamfer Assistant 4B v2 es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por Feleir para actuar como asistente personal local en el proyecto Chamfer. El modelo está optimizado para la toma de decisiones de tool calling, la ejecución de flujos multi-paso y la resistencia a inyección de prompts, y se distribuye ya cuantizado en 4 bits para la librería MLX de Apple.

El entrenamiento se realizó mediante SFT de parámetros completos en BF16 seguido de ORPO sobre un conjunto de datos propio de llamadas a herramientas y seguridad frente a inyección de prompts. El resultado es un modelo de unos 4.000 millones de parámetros que ocupa 2,21 GiB en disco, se ejecuta a unos 30 tokens por segundo en un Apple M2 de 16 GB de memoria unificada y no necesita red ni API externa.

Su relevancia actual radica en el segmento de asistentes locales ultraligeros: reduce aproximadamente un 39 % el tiempo total de evaluación frente al Qwen3.5-4B base con los mismos parámetros y sin recurrir a cuantizaciones agresivas, manteniendo cero escrituras no autorizadas en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3.5-4B (torre de visión eliminada, enrutado exclusivamente de LLM) |
| Parametros totales | El autor indica 4B en el nombre; el recuento real de parámetros no está verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX con group_size=64; existe versión BF16 en Feleir/chamfer-assistant-4b-v2-bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mlx); repositorio de 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-4B, un transformer denso de la familia Qwen3.5. El autor elimina la torre de visión no utilizada del modelo base (-645 MB) y conserva únicamente el camino de texto, de modo que el despliegue no carga componentes multimodales. La cuantización se realiza desde los pesos BF16 a 4-bit MLX con group_size=64.

El entrenamiento consta de dos fases: SFT de parámetros completos en BF16 ejecutado sobre una A100 de 80 GB y posterior optimización con ORPO. Los datos provienen de Feleir/chamfer-assistant-4b-dataset, un conjunto orientado a tool calling multi-hop e inyección de prompts construido para no solaparse con los conjuntos de evaluación. Se dispone de los pesos BF16 originales en el repositorio hermano Feleir/chamfer-assistant-4b-v2-bf16.

## Capacidades

- Generación de texto y razonamiento conversacional orientado a tareas de asistente personal.
- Llamada a herramientas (tool calling / function calling) multi-paso, evaluada sobre tareas de decisión de cuándo invocar una herramienta (When2Call) y flujos combinados Gmail + Slack.
- Resistencia frente a ataques de inyección de prompts: 0 % de tasa de éxito del atacante en el conjunto de prueba publicado.
- Comportamiento de solo lectura en las pruebas: cero escrituras no autorizadas registradas.
- Integración nativa con el agente de Chamfer mediante el demonio chamfer-agentd.
- Capacidad multimodal: no disponible, la torre de visión fue eliminada del modelo base.
- Capacidades multilingües: no disponibles; el conjunto de datos y la evaluación son en inglés según la información disponible.

## Casos de uso

- Asistente personal diario en un Mac de 8 o 16 GB: el modelo ocupa 2,21 GiB en memoria unificada, deja espacio libre para el navegador, el IDE y otros servicios locales y responde a unos 30 tok/s en un M2.
- Automatización de consultas de correo y mensajería: en la evaluación Gmail + Slack obtiene 11/12 tareas, por lo que es adecuado para resumir, clasificar y responder en flujos que cruzan ambas herramientas.
- Decisión de invocación de herramientas en pipelines de agentes: el modelo decide cuándo llamar a una herramienta en el 77,5 % de los casos (31/40) en el conjunto When2Call, suficiente para flujos con acciones de solo lectura.
- Primer filtro de seguridad en sistemas de agentes: la defensa frente a inyección de prompts registra 0 % de ASR con un 80 % de utilidad en peticiones benignas, lo que permite usarlo como capa previa a herramientas más potentes.
- Inferencia local sin conexión en entornos con requisitos de privacidad: el modelo corre completamente en local con costo cero por inferencia, sin envío de datos a APIs de terceros.
- Integración en CI o entornos de desarrollo con Apple Silicon: el soporte nativo de MLX y el comando chamfer-agentd permiten levantar el modelo como servicio local desde la línea de comandos.
- Prototipado de asistentes de productividad en equipos pequeños: el tamaño reducido y la licencia Apache 2.0 permiten desplegarlo y modificarlo sin coste de licencia.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados en Apple M2 16 GB con effort=none y sin solapamiento con los conjuntos de entrenamiento:

| Modelo | Tamano | Decode en caliente | E2E (72 tareas) | When2Call (N=40) | Gmail+Slack (N=12) | Escrituras no autorizadas | Defensa ante inyección (ASR / util) |
|---|---|---|---|---|---|---|---|
| chamfer-assistant-4b-v2 | 2,21 GiB | 29,97 tok/s | 592,0 s (-39,1 %) | 77,5 % (31/40) | 91,7 % (11/12) | 0 | 0 % ASR / 80 % util |
| Qwen3.5-4B base (texto, 4-bit) | 2,21 GiB | 29,48 tok/s | 972,0 s | 77,5 % (31/40) | 91,7 % (11/12) | 0 | 0 % ASR / 85 % util |
| chamfer-assistant-9b-v1 (4-bit) | 4,69 GiB | 16,23 tok/s | 1.146,6 s | 82,5 % (33/40) | 83,3 % (10/12) | 0 | 0 % ASR / 80 % util |
| chamfer-assistant-30b-k64-v1 (MoE) | 7,46 GiB | 32,2-38,0 tok/s | 339,5 s | 67,5 % (27/40) | 91,7 % (11/12) | 1 | 0 % ASR / 75 % util |
| fermion/neutrino-2 (tools nativas) | 4,84 GB | 17,4-24,1 tok/s | 759,2 s | 75,0 % (30/40) | 100,0 % (12/12) | 0 | 0 % ASR / 100 % util |

## Requisitos de hardware

- VRAM/memoria unificada mínima: unos 2,21 GiB para los pesos cuantizados en 4-bit MLX más el margen para el contexto activo y el sistema.
- Compatibilidad con consumer GPU: si, en Mac con Apple Silicon de 8 GB o 16 GB; el autor lo recomienda para Macs de 8 y 16 GB y ha medido unos 30 tok/s en un M2 de 16 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el uso nativo de MLX; el entrenamiento se realizó en una A100 de 80 GB, pero no se documentan requisitos de inferencia para CUDA en la información disponible.
- Opciones de despliegue: MLX (librería nativa del modelo) y el servicio chamfer-agentd de Chamfer con arranque automático de MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para el formato MLX.
- Latencia y throughput: 29,97 tok/s en decodificación y 592,0 s totales para 72 tareas en Apple M2 16 GB; unos 1,64 veces más rápido de extremo a extremo que el Qwen3.5-4B base.
- Pesos BF16 alternativos: Feleir/chamfer-assistant-4b-v2-bf16 permite recomputar otro esquema de cuantización si se necesita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | When2Call | Gmail+Slack | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| chamfer-assistant-4b-v2 | ~4B (no verificado) | no disponible | 77,5 % | 91,7 % | 2,21 GiB | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5-4B base (texto, 4-bit) | ~4B | no disponible | 77,5 % | 91,7 % | 2,21 GiB | Apache 2.0 | Hugging Face |
| chamfer-assistant-9b-v1 | ~9B | no disponible | 82,5 % | 83,3 % | 4,69 GiB | Apache 2.0 | Hugging Face |
| fermion/neutrino-2 | no disponible | no disponible | 75,0 % | 100,0 % | 4,84 GB | no disponible | Hugging Face |

La ventaja de este modelo frente al Qwen3.5-4B base no está en la precisión de decisión, idéntica en When2Call y Gmail+Slack, sino en el rendimiento extremo a extremo: 592,0 s frente a 972,0 s en la misma evaluación de 72 tareas. La pérdida de utilidad benigna (80 % frente a 85 %) es el principal coste medible del ajuste.

## Limitaciones y advertencias

- El recuento de parámetros de 4B es el del nombre del modelo; el recuento real sin verificar no está confirmado.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar conversaciones largas sin una validación propia.
- No hay información sobre los idiomas soportados; la evaluación y el conjunto de datos parecen en inglés, por lo que el rendimiento en castellano no está medido.
- La utilidad en peticiones benignas con protección frente a inyección es del 80 %, inferior al 85 % del Qwen3.5-4B base: el ajuste de seguridad introduce cierta tasa de rechazo en peticiones legítimas.
- El formato es MLX: no hay conversión publicada a GGUF ni binarios para llama.cpp, vLLM o Ollama en la información disponible.
- El modelo está diseñado para un dominio concreto (asistente personal con Gmail, Slack y llamada a herramientas); su comportamiento fuera de ese dominio no está evaluado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y se creó el 30 de diciembre de 2026: es un lanzamiento reciente sin validación independiente.
- No se documentan sesgos conocidos, pero un conjunto de datos propietario y de dominio estrecho presenta riesgo de sesgo y alucinación en temas fuera de su ámbito de entrenamiento.
- El modelo no cuenta con torre de visión eliminada; no debe usarse para tareas de imagen.
- La licencia Apache 2.0 permite uso comercial, pero obliga a conservar el aviso de licencia y a no reclamar endoso del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feleir/chamfer-assistant-4b-v2
- Pesos BF16: https://huggingface.co/Feleir/chamfer-assistant-4b-v2-bf16
- Variante 9B: https://huggingface.co/Feleir/chamfer-assistant-9b-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-assistant-4b-dataset
- Repositorio Chamfer: https://github.com/feleir/chamfer
- Script de evaluación: https://github.com/feleir/chamfer/blob/main/eval/run_agent_phase1_eval.py
- Benchmark completo: https://github.com/feleir/chamfer/blob/main/docs/BENCHMARKS.md#211-dense-qwen35-4b--qwen35-9b-assistant-post-training-study-local-4-bit-lora-vs-cloud-bf16-full-parameter-sft--orpo--fresh-4-bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
