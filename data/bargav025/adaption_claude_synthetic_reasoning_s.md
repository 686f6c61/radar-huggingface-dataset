# bargav025/adaption_claude_synthetic_reasoning_s

## Resumen

`adaption_claude_synthetic_reasoning_s` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Base, publicado por el usuario bargav025 en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de 0,3 GB que debe combinarse con el modelo base Qwen3-4B-Base para funcionar. El entrenamiento se realizó mediante SFT (supervised fine-tuning) con la plataforma Adaption y su componente AutoScientist, sobre una mezcla de datos de razonamiento sintético (claude_synthetic_reasoning_sft) y un dataset de FAQ del banco central de Brasil (FAQ_BACEN).

El modelo resuelve un problema acotado: especializar un modelo base de 4.000 millones de parámetros en dominios concretos (finanzas personales, legal, ciencia y negocio corporativo) con un volumen de datos relativamente pequeño (2.271 filas). Es relevante como ejemplo de flujo de trabajo de adaptación de bajo coste en el ecosistema open source, más que como modelo de propósito general.

La información pública es muy limitada: no hay pipeline declarado, no se publican resultados numéricos de benchmarks y el repositorio tiene cero descargas y cero likes en el momento de redactar esta ficha. Todo lo que sigue se basa exclusivamente en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parametros totales | no disponible (el adaptador ocupa 0,3 GB; el base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, con dropout 0,05, aplicado sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` del transformer Qwen3-4B-Base. El entrenamiento se realizo con SFT en formato de chat, con `train_on_inputs=false`, 4 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup del 5 %, weight decay 0,01 y `max_grad_norm` de 1. AutoScientist ejecuto 5 evaluaciones durante el proceso.

El dataset de entrenamiento consta de 2.271 filas adaptadas, con una distribucion de dominios muy desequilibrada: finanzas personales (28 %), legal (21 %), ciencia (10 %), negocio corporativo (9 %), codigo (6 %), gobernanza (3 %), medicina (3 %), educacion academica (3 %), agricultura (3 %), historia (2 %), matematicas (2 %) y una larga cola de dominios con presencia marginal o nula (roleplay, marketing, viajes, economia, analisis de datos, etc.). La model card no detalla el numero de tokens, la composicion exacta de la mezcla ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio flujo de adaptacion automatizada.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno, heredada del modelo base Qwen3-4B-Base.
- Razonamiento sintetico: el adaptador se entrena sobre un dataset de razonamiento generado sinteticamente (claude_synthetic_reasoning_sft), orientado a producir cadenas de razonamiento.
- Especializacion en finanzas personales y consultas de tipo FAQ bancario, por la inclusion del dataset FAQ_BACEN.
- Cobertura parcial de dominios legal, cientifico y de negocio corporativo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: portugues e ingles declarados; el resto de idiomas no esta garantizado.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en banca y finanzas personales: el adaptador se entrena sobre FAQ_BACEN y un 28 % de datos de finanzas personales, por lo que puede gestionar consultas frecuentes de usuarios sobre productos financieros basicos. Requiere validacion humana por el riesgo de alucinacion en datos numericos.
- Generacion de respuestas de razonamiento en portugues: util para prototipar asistentes que expliquen el razonamiento paso a paso en portugues, aprovechando la mezcla bilingue del entrenamiento.
- Clasificacion y resumen de documentos legales: el 21 % de datos legales permite experimentar con resumenes o extraccion de clausulas, siempre con supervision y sin uso como asesoramiento juridico.
- Asistente interno de conocimiento corporativo: el 9 % de datos de negocio corporativo lo hace apto para prototipos de Q&A sobre politicas internas, con recuperacion aumentada (RAG) para reducir alucinaciones.
- Base para fine-tuning posterior en dominio financiero: al ser un adaptador LoRA ligero (0,3 GB), se puede reentrenar o fusionar rapidamente para experimentar con nuevas mezclas de datos sin reentrenar el modelo base.
- Investigacion sobre adaptacion de bajo coste: sirve como referencia reproducible de un pipeline AutoScientist con hiperparametros documentados, util para comparar metodologias de SFT con LoRA en modelos de 4B.
- Educacion y divulgacion cientifica: el 10 % de datos cientificos y el 3 % de educacion academica permiten prototipos de explicaciones divulgativas, con revision editorial obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones sobre un conjunto de test held-out en distribucion y otro especifico de dominio, presentadas como graficos de win rates y metricas de entrenamiento, pero no se incluyen cifras en texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,3 GB; el modelo base Qwen3-4B-Base en precision completa requiere aproximadamente 8-9 GB en FP16 y unos 2,5-3 GB en cuantizacion de 4 bits. Al fusionar el LoRA con el base, el consumo es el del base.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con precision completa; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en 12-16 GB en FP16.
- Opciones de despliegue: transformers + peft (merge_and_unload), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adaption_claude_synthetic_reasoning_s | 4B (base) + LoRA | no disponible | other | safetensors (PEFT) | Adaptador especializado, sin benchmarks publicados |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | safetensors | Modelo base sin adaptar, proposito general |
| Qwen/Qwen3-4B (instruct) | 4B | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | safetensors | Variante instruida oficial, con soporte de chat |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | 4B (base) + LoRA | depende del base | variable | safetensors (PEFT) | Ecosistema amplio, calidad muy variable |

La comparacion con variantes oficiales de Qwen3-4B es la mas informativa: el adaptador anade especializacion en dominios concretos a costa de perder generalidad y de no contar con evaluacion publica frente al modelo oficial.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar Qwen/Qwen3-4B-Base y fusionar el adaptador con PEFT.
- Ausencia total de benchmarks publicos: no hay cifras de MMLU, HumanEval, GSM8K ni win rates numericos, lo que impide evaluar su calidad frente al base.
- Dataset de entrenamiento muy pequeno (2.271 filas) y desequilibrado: dominios como finanzas personales y legal dominan, mientras que mas de treinta dominios aparecen con porcentajes cercanos a cero.
- Riesgo elevado de alucinacion en datos numericos y financieros, especialmente en un contexto de FAQ bancario.
- Idiomas limitados a portugues e ingles; el castellano no esta declarado y su rendimiento no esta garantizado.
- Licencia "other" sin terminos detallados en la model card: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Repositorio sin traccion (0 descargas, 0 likes) y sin pipeline declarado: no hay evidencia de uso en produccion ni de validacion por terceros.
- El modelo base Qwen3-4B-Base es una variante base, no instruida; el adaptador anade formato de chat, pero el comportamiento conversacional puede ser menos robusto que en variantes instruct oficiales.
- No se documentan sesgos especificos ni procesos de mitigacion; se asumen los sesgos del dataset sintetico y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/bargav025/adaption_claude_synthetic_reasoning_s
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Qwen3: no disponible en la informacion proporcionada
- Paper o blog del adaptador: no disponible en la informacion proporcionada
