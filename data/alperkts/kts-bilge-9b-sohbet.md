# AlperKTS/KTS-Bilge-9B-Sohbet

## Resumen

KTS-Bilge-9B-Sohbet es un ajuste fino (SFT) de tipo chat e instrucciones, orientado principalmente al turco y con soporte de ingles, construido sobre el modelo base BILGEM-AI/Bilge-9B-base desarrollado por TUBITAK BILGEM. El autor del ajuste es un desarrollador independiente identificado como AlperKTS (KTS), y la propia model card aclara de forma explicita que no se trata de un lanzamiento oficial de TUBITAK ni esta avalado por dicha institucion. El modelo resuelve el problema de disponer de un asistente conversacional multirretorno en turco con seguimiento de instrucciones fiable, algo poco cubierto en el ecosistema abierto.

Arquitectonicamente hereda la estructura Qwen3 del modelo base, con 9.031.693.312 parametros totales (aproximadamente 9B) en pesos BF16 fusionados. Se ha entrenado con QLoRA de una epoca y posterior fusion a BF16, empleando la plantilla ChatML estandar y enmascaramiento de perdida solo en el turno del asistente. El repositorio ocupa 18,1 GB e incluye los pesos en safetensors listos para transformers.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa abierta para turco con calidad conversacional y soporte de salida JSON, codigo y resolucion paso a paso; por otro, incorpora una correccion tecnica concreta del parametro repetition_penalty (de 1.1 a 1.0) que evita que el token de parada ChatML quede suprimido, un problema que afectaba al modelo base. Existen tambien versiones GGUF Q8_0 y Q4_K_M en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona escenarios de 4K y 8K tokens en las mediciones de VRAM, pero no declara el maximo oficial) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q8_0 y Q4_K_M en repositorio separado; QLoRA fue solo metodo de entrenamiento |
| Idiomas soportados | Turco (tr) e ingles (en); proporcion de entrenamiento 75% turco / 25% ingles |
| Licencia | bilge-community-1.0 (licencia "other", enlace a bilge.gov.tr/license) |
| Formato de pesos | safetensors (repo principal, BF16 fusionado); GGUF (repo KTS-Bilge-9B-Sohbet-GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Qwen3 heredada de BILGEM-AI/Bilge-9B-base, con pesos fusionados en BF16. El ajuste se realizo mediante QLoRA SFT de una sola epoca con r=32, lora_alpha=64, lora_dropout=0.05 y aplicacion sobre 7 modulos lineales, seguido de la fusion de los adaptadores en BF16. El entrenamiento uso assistant_only_loss=True, packing=True y max_length=2048, con 599 pasos equivalentes a 1.0 epoca.

El conjunto de datos consta de 20.000 ejemplos (19.500 de entrenamiento y 500 de validacion), con un 75% de turco y un 25% de ingles, e incluye 2.423 dialogos multirretorno en turco. Las metricas reportadas son train_loss de 1.552 a 1.351, eval_loss de 1.409 a 1.371 y eval_mean_token_accuracy de 0.644. La innovacion tecnica mas destacable es la correccion del parametro repetition_penalty: el valor 1.1 heredado del modelo base suprimia el token de parada `<|im_end|>` de ChatML, por lo que se fijo de forma persistente en 1.0 tanto en generation_config.json como en los metadatos GGUF (general.sampling.penalty_repeat=1.00), eliminando el problema de turnos que no terminan.

## Capacidades

- Generacion de texto conversacional multirretorno en turco e ingles con plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Seguimiento de instrucciones (instruction following) tras el ajuste SFT.
- Generacion de salida JSON estructurada.
- Generacion de codigo.
- Resolucion de problemas paso a paso (razonamiento secuencial).
- Resumen de textos (summarization).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multirretorno gracias a su entrenamiento con 2.423 dialogos turcos y a la plantilla ChatML, lo que permite mantener el contexto de la sesion y cerrar turnos de forma limpia al estar corregido el token `<|im_end|>`.
- Generacion de JSON para integracion con APIs: al estar entrenado para producir salida JSON estructurada, puede emplearse como extractor de entidades o generador de payloads en pipelines backend en turco.
- Asistente de codigo para desarrolladores turcoparlantes: la capacidad de generacion de codigo permite integrarlo en editores o CLIs donde el usuario plantea la peticion en turco y espera el codigo en el mismo idioma o en ingles.
- Resumen automatico de documentos: la funcion de summarization permite condensar actas, correos o articulos en turco, con la ventaja de un contexto de varios miles de tokens segun las mediciones de 4K y 8K de la model card.
- Tutoria y resolucion de problemas paso a paso: el entrenamiento en razonamiento secuencial lo hace adecuado para explicar procedimientos tecnicos o matematicos a estudiantes, desglosando los pasos en turco.
- Despliegue local en estaciones de trabajo: con la variante GGUF Q4_K_M (5,2 GB) cabe en GPUs de consumo de 6-8 GB de VRAM (RTX 3060, 4060, 4070), lo que permite prototipos de chat privados sin conexion a la nube.
- Servicio de chat autohospedado: la variante Q8_0 (9,0 GB) con llama-server expone una API compatible con OpenAI, util para montar un endpoint interno de chat en turco con unas pocas GPU de 12 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de entrenamiento y mediciones de velocidad de inferencia en una RTX 3090:

| Version / formato | Tamano de archivo | VRAM requerida | Medicion en RTX 3090 |
|---|---:|---|---|
| GGUF Q4_K_M | ~5,2 GB | 6-8 GB (4K ctx ~6 GB; 8K ctx ~7-8 GB) | 75+ tok/s de generacion |
| GGUF Q8_0 | ~9,0 GB | 12 GB+ (8K ctx ~10,8 GB) | 71,75 tok/s de generacion; 1.113 tok/s de prompt |
| BF16 (transformers) | ~17,0 GB | 20-24 GB (pico medido ~18,7 GB) | 33,5 tok/s de generacion |

| Metrica de entrenamiento | Valor |
|---|---|
| train_loss | 1.552 -> 1.351 |
| eval_loss | 1.409 -> 1.371 |
| eval_mean_token_accuracy | 0.644 |
| Pasos | 599 (1.0 epoca) |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~20-24 GB (pico medido de 18,7 GB); GGUF Q8_0 12 GB o mas (10,8 GB con contexto de 8K); GGUF Q4_K_M 6-8 GB (6 GB con contexto de 4K).
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; RTX 3090, 4080 o 3080 de 12 GB para Q8_0; RTX 3060 de 12 GB como minimo para Q8_0.
- Cabe en GPU de consumo: si. Q4_K_M en RTX 3060, 4060 o 4070 (6-8 GB); Q8_0 en RTX 3060 de 12 GB, 3080 de 12 GB, 3090, 4080 o 4090.
- Opciones de despliegue: transformers>=5 (repo principal), llama.cpp mediante llama-server y llama-cli, LM Studio, Ollama y text-generation-inference (segun los tags del repositorio).
- Latencia y throughput: 33,5 tok/s en BF16 sobre RTX 3090; 71,75 tok/s de generacion y 1.113 tok/s de prompt con Q8_0 en RTX 3090; 75+ tok/s con Q4_K_M en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet | ~9B | no disponible | tr, en | bilge-community-1.0 | Hugging Face (repo propio + GGUF) |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | tr, en | bilge-community-1.0 | Hugging Face (modelo base) |
| Qwen3 (familia base de la que deriva la arquitectura) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste con alternativas de la misma categoria; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es un ajuste comunitario independiente y no esta avalado, certificado ni validado por TUBITAK ni por TUBITAK BILGEM; no debe presentarse como lanzamiento oficial.
- La licencia bilge-community-1.0 es de tipo "other" y remite a bilge.gov.tr/license; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion proporcionada.
- El entrenamiento se limita a 20.000 ejemplos y una sola epoca con QLoRA, por lo que la cobertura de dominios especializados es reducida.
- El sesgo linguistico es marcado hacia el turco (75% del corpus); el rendimiento en ingles puede ser inferior y no hay datos sobre otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 9B ajustado con SFT; no se reportan evaluaciones de fidelidad factual ni de tasas de alucinacion.
- No se ha publicado informacion sobre sesgos sociales, politicos o culturales del ajuste.
- La longitud maxima de contexto no se declara de forma explicita; las mediciones de VRAM usan escenarios de 4K y 8K, que no deben interpretarse como el limite oficial.
- El parametro repetition_penalty debe mantenerse en 1.0; valores superiores pueden volver a suprimir el token de parada `<|im_end|>` y provocar turnos que no terminan.
- No hay evidencia publica de soporte de tool calling ni de comportamiento agentico fiable en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Repositorio GGUF (Q8_0 y Q4_K_M): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia bilge-community-1.0: https://bilge.gov.tr/license
- Sitio de Bilge: https://bilge.gov.tr/license
