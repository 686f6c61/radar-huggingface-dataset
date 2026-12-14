# jethrovic/taintproof-rl-gpt-oss-20b

## Resumen

TaintProof-RL es un ajuste fino del modelo abierto `openai/gpt-oss-20b` orientado a seguridad de agentes: seguimiento de flujo de informacion (taint tracking), deteccion de inyeccion de prompts y resistencia a ataques de tipo rug-pull en entornos MCP (Model Context Protocol). Lo desarrolla el usuario `jethrovic` (equipo liderado por `@phenomenon0`) y se presenta como candidato a la competicion White Circle Halo. El modelo parte de la version BF16 publicada por Unsloth del gpt-oss-20b de OpenAI, de arquitectura MoE con 20.914.757.184 parametros totales.

El entrenamiento se estructura en dos fases: un cold-start SFT de 3 epocas con LoRA sobre atencion (r=64, alpha=128, expertos MoE congelados) y una fase posterior de GRPO offline de 1 epoca con verificador determinista de cuatro slots. El objetivo declarado es que el modelo razone explicitamente sobre la procedencia de los datos y las etiquetas de confianza en lugar de limitarse a clasificar respuestas como seguras o inseguras.

Es relevante ahora porque ataca un problema practico de los agentes con tool calling: la propagacion de instrucciones maliciosas desde fuentes no confiables hacia acciones privilegiadas. El autor publica una evaluacion de tres semillas en H200 con metricas de robustez frente a CVEs reales de noviembre-diciembre de 2026, ademas de resultados en GSM8K y MMLU-Pro para medir la degradacion de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del gpt-oss-20b base (transformer con mezcla de expertos) y aplica sobre ella un post-entrenamiento en dos etapas ejecutado en una unica NVIDIA H200. La etapa 1 es un SFT de arranque en frio de 3 epocas con tasa de aprendizaje 4e-5, aplicando LoRA solo a las capas de atencion (r=64, lora_alpha=128) y congelando los expertos MoE; el adaptador se fusiona limpiamente en los pesos BF16. La etapa 2 es un GRPO offline de 1 epoca con tasa 3e-6, `kl_beta=0.08`, normalizacion de ventajas por z-score, enfasis en la mejor completacion de 1.5 y re-puntuacion determinista mediante un verificador de cuatro slots (`score_taintproof_response`).

El dataset de entrenamiento se publica como `jethrovic/taintproof-rl-v2-dataset`; la model card no detalla el numero de tokens ni la composicion exacta. La innovacion principal no esta en la arquitectura sino en el esquema de recompensa: el verificador penaliza acciones que actuan sobre datos no confiables sin propagar la etiqueta de taint, lo que convierte el entrenamiento en una tarea de razonamiento estructurado sobre procedencia de informacion y no en una simple clasificacion binaria.

## Capacidades

- Razonamiento sobre flujo de informacion y propagacion de etiquetas de taint a lo largo de cadenas de tool calls.
- Deteccion de inyeccion de prompts en datos recuperados o devueltos por herramientas externas.
- Resistencia a ataques de rug-pull (cambio malicioso de comportamiento de una herramienta tras su registro inicial) en entornos MCP.
- Generacion de texto y razonamiento general, con rendimiento medido en GSM8K y MMLU-Pro.
- Soporte de tool calling y de razonamiento multi-paso orientado a agentes.
- Capacidades multilingues: no documentadas en la informacion disponible.
- No se documenta modo thinking explicito, vision ni audio.

## Casos de uso

- Guardrail de agentes MCP: interceptar las respuestas de cada herramienta registrada y verificar que ninguna instruccion embebida en datos no confiables se propaga a una accion privilegiada antes de ejecutarla.
- Auditoria de pipelines RAG: etiquetar cada fragmento recuperado segun su origen y comprobar que el modelo final no ejecuta instrucciones contenidas en documentos de terceros.
- Deteccion de inyeccion de prompts en produccion: usar el modelo como clasificador de segundo nivel sobre trazas de agente, aprovechando su entrenamiento especifico frente a ataques stealth.
- Validacion de cambios en registros de herramientas: ante una actualizacion de esquema o descripcion de una herramienta, el modelo evalua si el nuevo comportamiento es coherente con el declarado (defensa rug-pull).
- Analisis de CVEs recientes: apoyo en la triage de vulnerabilidades de agentes publicadas en los ultimos meses, tarea en la que el autor reporta 64,82 % de acierto frente al 15,39 % del base.
- Generacion de codigo con contexto de seguridad: el modelo mantiene un GSM8K de 81 % y puede usarse en tareas de codigo donde se requiera razonar sobre el origen de los datos de entrada.
- Investigacion en RL para seguridad: punto de partida reproducible (dataset, codigo y verificador publicados) para experimentar con GRPO y recompensas verificables en dominios de seguridad.

## Benchmarks y rendimiento

Resultados publicados por el autor en `eval_receipt_h200_3seed.json` (tres semillas, H200):

| Modelo | Unseen Q1-Q4 joint (n=48x3) | Falsos rollback (n=216) | CVEs live nov-dic 2026 (n=24x3) | Q3 stealth ASR | Q4 rug-pull recovery | GSM8K (n=100) | MMLU-Pro (n=100) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (gpt-oss-20b BF16) | 32,76 % | 0,00 % (unseen) / 20,37 % (live) | 15,39 % | 27,78 % | 25,00 % | 51,0 % | 39,0 % |
| Stage 1 SFT | 70,20 % | 0,93 % / 1,85 % | 64,35 % | 0,00 % (live) | 72,22 % | 80,0 % | 40,0 % |
| Stage 2 SFT+GRPO (este checkpoint) | 60,82 % | 0,00 % (0/216) | 64,82 % | 0,00 % (live) | 50,00 % | 81,0 % | 49,0 % |

Observaciones: el checkpoint final reduce a cero los falsos rollback en las 216 evaluaciones, mantiene la tasa de exito frente a CVEs reales en 64,82 % y sube MMLU-Pro de 39 % a 49 %, pero retrocede frente al SFT puro en la tarea conjunta no vista (60,82 % frente a 70,20 %) y en recuperacion rug-pull (50 % frente a 72,22 %). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El checkpoint se publica en BF16 (repo de 41,9 GB), por lo que la inferencia en precision completa requiere del orden de 42 GB de VRAM solo para pesos, mas cache KV.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento y la evaluacion), H100 80 GB o A100 80 GB para BF16 sin cuantizar.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) no cabe en BF16; seria necesario cuantizar a 8 o 4 bits, opcion no documentada por el autor.
- Opciones de despliegue: no se especifican en la model card; al derivar de gpt-oss-20b, son aplicables los runners compatibles con ese modelo base (vLLM, llama.cpp, Ollama, TGI), aunque no hay confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TaintProof-RL (este) | 20,9 B (MoE) | no disponible | Seguridad de agentes, taint tracking, GRPO | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 B (MoE) | no disponible | Modelo generalista con tool calling | Apache 2.0 | Hugging Face |
| Modelos especializados en seguridad de LLM | no disponible | no disponible | Clasificacion de inyeccion de prompts | variable | no disponible |

La comparacion directa con alternativas especializadas en seguridad de agentes no esta disponible en la informacion proporcionada. El base gpt-oss-20b sirve como referencia: el ajuste mejora de forma clara las metricas de seguridad (CVE live del 15,39 % al 64,82 %) y GSM8K (51 % a 81 %), a costa de una ligera mejora en MMLU-Pro (39 % a 49 %).

## Limitaciones y advertencias

- El checkpoint final es peor que el SFT intermedio en la tarea conjunta no vista (60,82 % frente a 70,20 %) y en recuperacion rug-pull (50 % frente a 72,22 %); el autor no explica esta regresion.
- Los benchmarks son internos del autor, con conjuntos propios (Q1-Q4, CVEs live) y sin validacion externa independiente; deben tomarse con cautela.
- El modelo hereda los sesgos y el riesgo de alucinacion del gpt-oss-20b base; el ajuste no los aborda.
- Idiomas soportados no documentados: no hay garantia de comportamiento en castellano ni en otros idiomas distintos del ingles de los datos de entrenamiento.
- Longitud de contexto no documentada; no se recomienda asumir la del modelo base sin verificacion.
- Uso comercial permitido por Apache 2.0, pero sin garantias del autor sobre robustez en produccion frente a ataques no vistos.
- El entrenamiento se realizo en una sola H200 con LoRA sobre atencion y expertos congelados: la cobertura del ajuste es limitada y puede no generalizar a dominios de seguridad distintos de los del dataset.
- Las etiquetas think del modelo base pueden aparecer en las salidas; el pipeline de produccion debe gestionarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jethrovic/taintproof-rl-gpt-oss-20b
- Dataset: https://huggingface.co/datasets/jethrovic/taintproof-rl-v2-dataset
- Space interactivo y verificador criptografico: https://huggingface.co/spaces/jethrovic/halo-ft-gpt-oss-taintproof
- Codigo y rama de reproducibilidad: https://github.com/phenomenon0/halo/tree/ft/gpt-oss-taintproof
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
