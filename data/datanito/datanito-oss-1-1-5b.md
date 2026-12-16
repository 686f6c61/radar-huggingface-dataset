# datanito/Datanito-OSS-1-1.5B

## Resumen
Datanito-OSS-1-1.5B es un modelo multimodal de pesos abiertos desarrollado por Datanito (Milad Saraf) y publicado en Hugging Face bajo licencia Apache-2.0. Se presenta como un modelo compacto "local-first" orientado a cargas de trabajo privadas de ingenieria y asistencia: conversacion, ayuda a la programacion, inspeccion nativa de imagenes y tool calling determinista, ejecutandose integramente en hardware propio. La model card lo describe como el modelo insignia de la organizacion.

Segun la informacion del Hub, el checkpoint base es Qwen/Qwen3.5-2B y el modelo se distribuye en formato GGUF cuantizado a IQ4_XS con calibracion mediante importance matrix (imatrix). El repositorio ocupa 1.9 GB y los metadatos del Hub indican 1.942.653.248 parametros de pesos completos. La model card aclara que la denominacion "1-1.5B" se refiere a la clase de parametros efectivos tras destilacion y cuantizacion, mientras que el checkpoint base subyacente ronda los 2B.

Su relevancia actual reside en la combinacion de tres factores: tamano reducido (el fichero principal pesa 1,23 GB y el proyector de vision 668 MB), soporte multimodal texto-imagen y tool calling nativo con esquema JSON, todo ello ejecutable en llama.cpp sobre Apple Silicon, GPU NVIDIA (CUDA), AMD, Intel y CPU. El pipeline declarado en el Hub es image-text-to-text y los idiomas indicados en la model card son ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B) con proyector de vision; detalles de capas no disponibles |
| Parametros totales | 1.942.653.248 (metadatos del Hub); la model card indica ~2B en el checkpoint base |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 8.192+ tokens |
| Tipos de cuantizacion | IQ4_XS con imatrix; KV cache recomendada en q8_0 |
| Idiomas soportados | Ingles y aleman |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero principal) + mmproj para vision |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna mas alla de indicar que el modelo deriva del checkpoint Qwen/Qwen3.5-2B y que incorpora un proyector multimodal (mmproj) para entradas de imagen. El pipeline del Hub es image-text-to-text, lo que confirma un diseno multimodal texto-imagen. No se especifican numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni mecanismos de decodificacion especulativa.

En cuanto al entrenamiento, la model card referencia tres conjuntos de datos como procedencia: nvidia/Nemotron-SFT-SWE-v3, NousResearch/hermes-function-calling-v1 y txchmechanicus/qwen3.5-toolcalling-v2. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo fue destilado y cuantizado para despliegue en el borde, pero no se aportan detalles del procedimiento de destilacion. El proceso de cuantizacion IQ4_XS con imatrix si esta documentado como tecnica de calibracion para preservar calidad en modelos pequenos.

## Capacidades
- Generacion de texto conversacional en ingles y aleman.
- Inspeccion de imagenes: el proyector mmproj habilita entradas texto-imagen, orientadas a capturas de interfaz y diagramas.
- Tool calling nativo con esquema JSON.
- Salida estructurada en JSON.
- Asistencia de programacion, reforzada por el dataset Nemotron-SFT-SWE-v3.
- Razonamiento acotado con formato de razonamiento tipo deepseek en llama.cpp (etiquetas think), con tokens de razonamiento omitidos en turnos simples y limitados en los dificiles segun el runtime.
- Integracion con clientes compatibles con la API de OpenAI a traves del runtime LLM Edge Runtime.
- Capacidades de agente y cadenas de herramientas acotadas, con disciplina de tool calling reforzada por el runtime.

## Casos de uso
- Asistencia de programacion en local: el modelo se apoya en un dataset de SFT de ingenieria de software (Nemotron-SFT-SWE-v3) y puede resolver dudas de codigo, explicar fragmentos y proponer parches sin enviar codigo a servicios externos, lo que encaja en entornos con requisitos de confidencialidad.
- Automatizacion de tool calling en pipelines internos: el soporte nativo de esquemas JSON permite invocar APIs internas, consultar bases de datos o lanzar tareas de CI/CD desde un agente local con cadenas de herramientas acotadas.
- Inspeccion de capturas de interfaz y diagramas: el proyector de vision permite analizar screenshots de aplicaciones, diagramas de arquitectura o documentacion visual con precision funcional, adecuada para tareas de soporte y revision de UI.
- Chat privado de atencion al usuario en escritorio: con 8.192+ tokens de contexto y ejecucion en CPU o GPU modesta, puede gestionar conversaciones multi-turno en local sin salida de datos, cumpliendo requisitos de privacidad y DSGVO/GDPR.
- Generacion de salida estructurada para extraccion de datos: el modelo produce JSON valido invocable desde scripts de automatizacion para normalizar formularios, clasificar tickets o extraer campos de documentos cortos.
- Despliegue en el borde y portatiles: con 1,23 GB de pesos y 40 tok/s medianos en un equipo Apple Silicon de 16 GB, es viable en portatiles sin GPU dedicada para asistentes personales o herramientas de desarrollo offline.
- Prototipado de agentes con LLM Edge Runtime: el runtime aporta gobernanza de RAM, cache de prompt, memoria acotada y sandbox de herramientas, lo que facilita construir agentes locales con guardrails sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de velocidad de inferencia medidas en un equipo Apple Silicon de 16 GB con llama.cpp: alrededor de 1 s de latencia en turnos simples y 40 tok/s medianos (rango medido 37-44 tok/s). No se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware
- VRAM estimada: el fichero principal IQ4_XS ocupa 1,23 GB y el proyector de vision 668 MB, por lo que la inferencia completa con vision requiere del orden de 2-3 GB de memoria considerando pesos, KV cache en q8_0 y buffers de contexto a 8.192 tokens.
- GPU recomendadas: funciona con offload completo (-ngl 999) en GPU NVIDIA con CUDA, AMD e Intel; en Apple Silicon se ejecuta via Metal.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, GTX 1660 con 6 GB) y en portatiles Apple Silicon desde 8-16 GB de memoria unificada. La model card verifica el funcionamiento en un equipo Apple Silicon de 16 GB.
- Tambien funciona en CPU-only, con velocidad dependiente del hardware.
- Opciones de despliegue: llama.cpp (llama-server con --mmproj, --jinja, --reasoning-format deepseek, -c 8192, -fa on, KV cache q8_0) y LLM Edge Runtime v1.0.0, que expone endpoint compatible con OpenAI en http://127.0.0.1:8787/v1.
- Latencia y throughput: ~1 s en turnos simples y 40 tok/s medianos (37-44 tok/s) en el equipo de referencia; la escritura larga y las entradas de imagen son mas lentas.
- Ajustes recomendados: temperatura de muestreo 0.15, contexto 8.192, flash attention activada y KV cache en q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|---|
| Datanito-OSS-1-1.5B | ~1,94B (base ~2B) | 8.192+ | Si (mmproj) | Si (JSON schema) | Apache-2.0 | GGUF |
| Qwen2.5-VL-3B | 3B | no disponible en esta ficha | Si | Si | Apache-2.0 | safetensors, GGUF |
| SmolVLM-2B | ~2B | no disponible en esta ficha | Si | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF |
| Gemma 3 1B | 1B | no disponible en esta ficha | Si (variante multimodal) | no disponible en esta ficha | Gemma Terms | safetensors, GGUF |

La comparativa se limita a modelos de tamano y categoria similares; los datos de contexto y tool calling de las alternativas no se han verificado en la informacion disponible y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias
- Al ser un modelo IQ4_XS compacto, el razonamiento multi-paso muy largo y los documentos densos degradan la calidad; la model card recomienda prompts concisos y cadenas de herramientas acotadas.
- La precision de vision es funcional para capturas de interfaz y diagramas, pero gruesa para texto muy pequeno.
- La disciplina de tool calling esta reforzada por el runtime (LLM Edge Runtime), no garantizada por el modelo por si solo.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de fiabilidad.
- Cobertura linguistica limitada a ingles y aleman; no se declara soporte de castellano.
- La nomenclatura "1-1.5B" puede inducir a confusion: los metadatos del Hub indican 1.942.653.248 parametros y la model card aclara que el checkpoint base ronda los 2B.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento referenciados (Nemotron-SFT-SWE-v3, hermes-function-calling-v1, qwen3.5-toolcalling-v2) antes de un despliegue en produccion.
- No se han publicado resultados de benchmarks estandar, por lo que la evaluacion de calidad debe hacerse con pruebas propias.
- El modelo depende de un proyector mmproj separado para vision; sin el, solo funciona como modelo de texto.

## Enlaces
- Hugging Face: https://huggingface.co/datanito/Datanito-OSS-1-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime LLM Edge Runtime: https://github.com/miladsaraf/llm-edge-runtime
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Nemotron-SFT-SWE-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v3
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset qwen3.5-toolcalling-v2: https://huggingface.co/datasets/txchmechanicus/qwen3.5-toolcalling-v2
