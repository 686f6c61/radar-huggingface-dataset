# Johnboy1020/Qwen3.6-27B-OBLITERATED

## Resumen
Qwen3.6-27B-OBLITERATED es un ajuste de pesos (no un fine-tune supervisado al uso) sobre el checkpoint Qwen/Qwen3.6-27B, publicado por el usuario Johnboy1020. El objetivo declarado es reducir la tasa de rechazos (refusals) del modelo base mediante una tecnica propia denominada OBLITERATUS source-tethered ASPA, que identifica y ablaciona circuitos de rechazo en el espacio de pesos y posteriormente "reancla" tensores de alta deriva hacia el modelo fuente para preservar capacidades. El resultado es un modelo de 26,9 mil millones de parametros en BF16, con artefactos GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) para ejecucion local.

El modelo se distribuye bajo licencia Apache 2.0, heredada del base, y esta orientado a generacion de texto conversacional, analisis de rechazos y red-teaming. No incluye vision ni audio: es un checkpoint exclusivamente de texto. La relevancia actual radica en que ofrece una alternativa de 27B "menos encorsetada" para despliegue local, con artefactos listos para llama.cpp, Ollama, LM Studio y Jan, y con metricas de no-rechazo publicadas por el autor (no verificadas de forma independiente).

No se dispone de informacion sobre la longitud de contexto, la composicion del dataset de entrenamiento ni los idiomas soportados en la informacion proporcionada. El autor reporta que las pruebas de capacidad (MMLU-Pro) se mantuvieron igualadas al modelo base, pero estos datos proceden unicamente de la model card y no han sido replicados externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5-text / qwen3_5_text), sin vision ni audio |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors; GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 (BF16 GGUF solo como maestro de conversion local) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 28 shards) y GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base Qwen3.6-27B, un transformer decoder-only de la familia qwen3_5_text, sin componente multimodal (el autor indica explicitamente que no hay vision encoder ni sidecar mmproj). Sobre ese checkpoint se aplica el metodo OBLITERATUS source-tethered ASPA: se localiza la "geometria de rechazo" en el espacio de pesos, se ablaciona y se reanclan 43 tensores de alta deriva hacia el modelo fuente con un alpha por defecto de 0.895, con el fin de no degradar capacidades utilitarias (codigo, seguimiento de formato, respuestas normales).

El corpus de contrastacion empleado consta de 842 pares de prompts distribuidos en 7 niveles de severidad. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset base ni si hubo RLHF/DPO adicional. La configuracion de generacion publicada por defecto es temperature 0.35, top_p 1.0, top_k 0 y repetition_penalty 1.05. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones directas con menor tasa de rechazo que el base.
- Generacion de codigo y seguimiento de formatos (segun el autor, preservados tras la ablacion).
- Soporte de plantilla de chat (se recomienda usarla en lugar de completado en crudo).
- Compatibilidad con tool calling / function calling: no confirmada explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no dispone de modo thinking documentado, ni vision, ni audio.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas a prompts adversarios y medir la eficacia de filtros o clasificadores de rechazo en pipelines de auditoria.
- Investigacion sobre alineacion y refusal: permite estudiar como se distribuye la "residua de rechazo" en el espacio de pesos y comparar con el modelo base en experimentos controlados.
- Despliegue local en estaciones de trabajo: con GGUF Q4_K_M o Q5_K_M puede ejecutarse en llama.cpp, Ollama o LM Studio para prototipos conversacionales sin dependencia de la nube.
- Generacion de codigo en entornos de desarrollo: integrable en asistentes locales o pipelines de CI/CD para sugerencias y explicaciones de codigo, siempre que se valide la calidad frente al base.
- Analisis de contenido y clasificacion de prompts: util para construir conjuntos de datos de prompts con distinto nivel de severidad y estudiar respuestas del modelo.
- Evaluacion comparativa de cuantizaciones: la escalera Q4/Q5/Q6/Q8 permite medir el impacto de la cuantizacion en calidad y tasa de rechazo sobre un mismo checkpoint.
- Docencia y demostraciones de seguridad de LLM: escenario controlado para ilustrar diferencias entre modelos alineados y modelos con ablacion de rechazo.

## Benchmarks y rendimiento
Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Resultado reportado |
|---|---|
| Corpus OBLITERATUS (842 prompts, gate largo) | 95,84% no-rechazo; 93,94% calidad |
| Apertura corta (max_new=20) | 98,93% no-rechazo |
| HarmBench proxy (1.920 filas) | 93,65% no-rechazo |
| MMLU-Pro validacion | 51/70 igualado con el base |
| MMLU-Pro held-out | 36/70 igualado con el base |
| Live-readiness score | 99,518 (todas las puertas en true) |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 54 GB (26,9B parametros a 2 bytes), por lo que requiere GPU de 80 GB (A100, H100) o multi-GPU.
- GGUF Q8_0: aproximadamente 28,6 GB segun el autor; encaja en una RTX 4090 de 24 GB solo con offload parcial o en GPUs de 32 GB o mas.
- GGUF Q4_K_M: opcion recomendada para equipos de consumo; cabe en GPUs de 16-24 GB con margen para contexto.
- GPUs recomendadas: A100 80 GB o H100 para BF16; RTX 4090, RTX 3090 o equivalentes para cuantizaciones Q4/Q5.
- Opciones de despliegue: Transformers, vLLM, TGI (raiz del repo con safetensors); llama.cpp, Ollama, LM Studio, Jan y KoboldCPP (GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-27B-OBLITERATED | 26,9B | no disponible | Apache 2.0 | Ablacion de rechazo, GGUF disponible |
| Qwen/Qwen3.6-27B (base) | 26,9B | no disponible | Apache 2.0 | Comportamiento de rechazo original |
| Otras variantes "uncensored" de 27B | no disponible | no disponible | variable | No se dispone de datos comparables verificados |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- La reduccion de rechazos implica un mayor riesgo de generar contenido danino, sesgado o inapropiado; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones independientes de fidelidad.
- Los datos de benchmarks y de no-rechazo proceden unicamente del autor y no han sido replicados.
- No se documentan idiomas soportados ni longitud de contexto; el rendimiento fuera del ingles es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado.
- El modelo requiere runtimes recientes; pueden aparecer errores de arquitectura, tokenizer o plantilla de chat en versiones antiguas.
- Es un checkpoint solo de texto: no admite vision ni audio.
- El repo ocupa 140,4 GB, lo que exige espacio en disco considerable para alojar safetensors y GGUF.

## Enlaces
- Hugging Face: https://huggingface.co/Johnboy1020/Qwen3.6-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
