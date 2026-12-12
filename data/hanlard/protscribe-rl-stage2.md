# Hanlard/ProtScribe-RL-Stage2

## Resumen

ProtScribe-RL-Stage2 es el checkpoint final de la trayectoria de entrenamiento de ProtScribe, un modelo de 9B parámetros desarrollado por Hanlard que transforma una descripción en lenguaje natural de una función proteica deseada en una secuencia de aminoácidos. Se construye sobre el backbone Qwen/Qwen3.5-9B y se entrena en cuatro etapas: preentrenamiento continuado sobre un corpus anotado automáticamente de unos 60B de tokens, ajuste supervisado con diseños filtrados por verificador, RL condicionado por recuperación y, finalmente, RL composicional que genera nuevos prompts a partir de los puntos de conocimiento en los que el checkpoint anterior todavía falla.

Este checkpoint de etapa 2 se inicializa desde ProtScribe-RL-Stage1 y aplica aprendizaje por refuerzo composicional durante 161k pasos adicionales. Es el modelo con mejor recompensa funcional de la familia: en el grupo de prompts difíciles la recompensa de validación ProTrek sube de 18,0 a 22,8 y el pLDDT medio se recupera de 72,4 a 75,8, con una validez de secuencia estable cerca del 99%.

Su relevancia radica en que acerca el rendimiento del diseño proteico generativo al de datos de laboratorio (recompensa ProTrek de 29,18 frente a 28,44 de referencia experimental) y supera a Claude Opus 5 en esa misma métrica. Se publica bajo licencia Apache 2.0 junto con el artículo en bioRxiv y el resto de checkpoints de la trayectoria, lo que permite inspeccionar el efecto del currículo etapa por etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5), ajustado para image-text-to-text y generación de texto |
| Parametros totales | 9.475.349.744 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parámetros en bf16, y se especializa mediante un currículo de cuatro etapas. La primera es un preentrenamiento continuado sobre un corpus anotado por máquina de aproximadamente 60B de tokens. La segunda es un ajuste supervisado sobre diseños filtrados por verificador. La tercera es RL condicionado por recuperación y la cuarta, la que corresponde a este checkpoint, es RL composicional: el agente recopila los puntos de conocimiento en los que el modelo de la etapa 1 todavía falla, los agrupa y recombina los requisitos en nuevos prompts compuestos para seguir entrenando.

La tarea es de un solo turno de chat: descripción de función en lenguaje natural como entrada y secuencia de aminoácidos como salida. El checkpoint se denomina internamente `Stage2+161kRL-step3300` y ocupa 18,9 GB en bf16. La decodificación de referencia para las métricas de diseño emplea temperatura 0,6 y top-p 0,95 con `max_tokens=2048`; las filas de estructura se decodifican a temperatura 0,2. No se detalla en la información disponible si se aplicaron técnicas como RLHF, DPO o decodificación especulativa más allá del esquema de RL descrito.

## Capacidades

- Generación de secuencias de proteínas a partir de descripciones funcionales en lenguaje natural (diseño proteico de un solo turno).
- Razonamiento científico aplicado al diseño de proteínas, con soporte para requisitos funcionales compuestos.
- Generación de texto conversacional heredada del backbone Qwen3.5.
- Capacidad image-text-to-text declarada en los tags del modelo.
- Soporte multilingüe limitado: la model card declara únicamente inglés (`en`).
- Aprendizaje por refuerzo orientado a recompensa funcional (ProTrek) y a métricas de estructura (pLDDT) y recuperación de dominios (InterPro).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Diseño de enzimas de novo: el modelo recibe una descripción de la reacción o función catalítica deseada y devuelve candidatos de secuencia que luego se filtran por pLDDT con ESMFold y por recuperación de dominios con InterProScan, tal como se hace en la evaluación ProteinArena.
- Ingeniería de proteínas existentes: a partir de una descripción de la mejora buscada (estabilidad, especificidad de sustrato), generar variantes de secuencia para cribado experimental posterior.
- Generación de candidatos en pipelines de descubrimiento: producir diez candidatos por prompt a temperatura 0,6 y top-p 0,95, con validez cercana al 99 %, para alimentar un embudo de filtrado computacional antes de la validación en laboratorio.
- Investigación en diseño generativo: servir como línea base reproducible al publicarse los cuatro checkpoints de la trayectoria, permitiendo comparar el efecto de cada etapa del currículo sobre las mismas métricas.
- Anotación y exploración científica asistida: usar el modelo para traducir requisitos funcionales redactados por biólogos a secuencias candidatas, reduciendo la barrera de entrada al diseño computacional.
- Evaluación comparativa de modelos: emplearlo como referencia de 9B parámetros en benchmarks de diseño proteico (ProteinArena, ProTrek) frente a modelos mayores como Claude Opus 5.
- Docencia y prototipado: al ser Apache 2.0 y caber en una GPU de 24 GB en bf16, permite montar demos locales de diseño proteico sin coste de licencia.

## Benchmarks y rendimiento

Recompensa de validación ProTrek (escala x100) y métricas de diseño ProteinArena (870 prompts, diez candidatos por prompt):

| Configuracion | ProTrek | SR / Valid | pLDDT | IPR | Novelty-Hard (Seq) |
|---|---:|---:|---:|---:|---:|
| CPT | +3,23 a +7,01 sobre base | 93,07 | 78,35 | 69,66 | 27,67 |
| SFT | 14,92 | 100,00 | 77,69 | 78,11 | 29,29 |
| RL stage 1 | 23,74 | 99,89 | 71,19 | 68,09 | 34,01 |
| RL stage 2 (este checkpoint) | 29,18 | 95,30 | 75,04 | 72,55 | 26,58 |
| Referencia: datos de laboratorio | 28,44 | -- | -- | -- | -- |
| Referencia: Claude Opus 5 (0813) | 25,24 | 79,89 | 76,23 | 75,90 | 34,05 |

En el grupo de prompts difíciles, la recompensa ProTrek pasa de 18,0 a 22,8 entre la etapa 1 y la etapa 2, y el pLDDT medio se recupera de 72,4 a 75,8 con validez cercana al 99 %. En la tabla por configuraciones, la fila `SFT + RL stage 2 (161k)` reporta 95,30 de validez, 75,04 de pLDDT, 72,55 de IPR y 26,58 de novedad de secuencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 19 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; para GPUs con menos memoria sería necesaria cuantización, no documentada en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con margen ajustado; en GPUs de 16 GB o menos requeriría cuantización no publicada.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; vLLM, llama.cpp, Ollama o TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ProTrek (x100) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ProtScribe-RL-Stage2 | 9B | no disponible | 29,18 | Apache 2.0 | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | 25,24 | propietaria | API |
| Datos de laboratorio (referencia) | -- | -- | 28,44 | -- | -- |
| ProtScribe-SFT (misma familia) | 9B | no disponible | 14,92 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de diseño proteico comparables (por ejemplo DPLM2) más allá de su uso como fuente de datos en una de las configuraciones de la tabla de resultados.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; las descripciones funcionales en otros idiomas pueden degradar la calidad de las secuencias generadas.
- Riesgo de alucinación científica: las secuencias generadas son candidatos computacionales y requieren validación experimental; las métricas reportadas (pLDDT, IPR) son proxies estructurales y de anotación, no garantías de función.
- La novedad de secuencia es la métrica más débil de este checkpoint (26,58), inferior a la de la etapa 1 (34,01) y a Claude Opus 5 (34,05); puede producir diseños más próximos a proteínas conocidas.
- La validez reportada sin filtro de reglas es del 95,30 %, no del 100 %; en producción conviene aplicar un filtro de validez sobre el alfabeto de 20 aminoácidos estándar y longitud 1 a 1024.
- El rendimiento depende del prompt y del grupo de dificultad: en prompts difíciles la recompensa cae notablemente respecto a la media global.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-9B y conviene revisar las condiciones del modelo base.
- No se documentan sesgos específicos, longitud de contexto ni comportamiento en conversaciones multiturno; la tarea está diseñada como single-turn.

## Enlaces

- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Colección ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint anterior (RL stage 1): https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Checkpoint SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- Checkpoint CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- Artículo bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Repositorio GitHub: https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs
