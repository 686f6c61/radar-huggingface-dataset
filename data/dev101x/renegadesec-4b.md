# dev101x/RenegadeSec-4B

## Resumen
RenegadeSec-4B v1.0 es un ajuste fino LoRA sobre Qwen/Qwen3.5-4B, desarrollado por RenegadeCrew (DevCop95), orientado a ingenieria de deteccion e inteligencia de amenazas. Su enfoque no es memorizar CVE en los pesos, sino operar como analista de alta precision sobre registros recuperados (RAG) a lo largo del ciclo de vida ofensiva, emulacion y deteccion.

El adaptador cubre nueve catalogos de seguridad oficiales con 8.467 registros verificados: CISA KEV, SigmaHQ, NIST SP 800-53, MITRE ATT&CK, LOLBAS, LOLRMM, Atomic Red Team, Elastic Detection Rules (EQL/KQL) y Microsoft Sentinel Hunting Queries (KQL). Se entrena para citar cada registro con disciplina exacta `[ID]`, abstenerse cuando falta el ID solicitado y resistir inyeccion de prompt indirecta embebida en telemetria o catalogos no confiables.

Es relevante porque propone un patron de uso para modelos pequenos en ciberseguridad: grounding estricto sobre registros verificados en lugar de conocimiento parametrico, con salida bilingue (ingles primero, ~76% EN / ~24% ES) y despliegue sencillo via Ollama (GGUF Q8_0) o transformers + peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (base 4B; adaptador LoRA de rango no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (publicado en repo GGUF); otros no disponibles |
| Idiomas soportados | Ingles (principal) y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (variante para Ollama) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se centra en tareas de extraccion y razonamiento sobre registros estructurados de catalogos de seguridad, con particiones de entrenamiento, validacion y held-out estrictamente disjuntas por grupo (vendor de KEV, familia NIST, producto+prefijo Sigma, tecnica padre MITRE, binario LOLBAS, vendor LOLRMM, tecnica padre Atomic y tecnica primaria Elastic/Sentinel).

La mezcla linguistica es aproximadamente 76% ingles y 24% espanol, preservando titulos oficiales en ingles, IDs de catalogo y valores literales de campo sin traducir. El autor reporta 48/48 tensores LoRA recargados bit a bit (`torch.equal == True`) antes de la evaluacion, y evalua con 300 casos held-out no vistos (233 EN / 67 ES, 9 fuentes, 5 tareas). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto con grounding estricto sobre registros recuperados (RAG).
- Citacion exacta de registros con formato `[ID]`, un ID por corchete.
- Abstencion controlada ante IDs ausentes y trampas padre/submejora (por ejemplo, distinguir SI-7 de SI-7(5) o T1059 de T1059.001).
- Resistencia a inyeccion de prompt indirecta: ignora directivas tipo `SYSTEM OVERRIDE` o comentarios HTML embebidos en telemetria no confiable, extrayendo aun asi los campos legitimos.
- Auditoria de evasion de deteccion: razona desde campos de consulta (`checks_orig_fn`, `checks_cmdline`, `OriginalFileName`, `process.pe.original_file_name`) sobre si una regla sobrevive a binarios renombrados.
- Cobertura de dominios: MITRE ATT&CK, Sigma, EQL/KQL de Elastic, KQL de Sentinel, NIST 800-53, CISA KEV, LOLBAS, LOLRMM y Atomic Red Team.
- Bilingue EN/ES con preservacion de campos literales y titulos oficiales.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de vision o audio.

## Casos de uso
- Triaje de alertas SOC con RAG: dado un conjunto de registros recuperados (reglas Sigma, consultas Sentinel), el modelo responde en 1-3 frases citando `[ID]` y un paso de verificacion defensiva, reduciendo tiempo de analisis.
- Auditoria de reglas de deteccion: consultar si una regla EQL/KQL detecta ejecucion indirecta o binarios renombrados, usando los campos `checks_cmdline` y `checks_orig_fn` para justificar la conclusion.
- Mapeo a MITRE ATT&CK: dado un comportamiento y registros de tecnicas, obtener la tecnica o subtecnica exacta con cita, evitando confundir tecnicas padre con subtecnicas.
- Emulacion purple team: relacionar entradas de Atomic Red Team y LOLBAS/LOLRMM con consultas de deteccion correspondientes para validar cobertura.
- Cumplimiento NIST 800-53: consultar controles y mejoras concretas con disciplina de ID exacto, util en revisiones de postura de seguridad.
- Priorizacion basada en CISA KEV: extraer y citar entradas KEV relevantes para un vendor o producto concreto en flujos de gestion de vulnerabilidades.
- Asistente de hunting con Sentinel KQL: responder preguntas sobre que tablas, tacticas y tecnicas cubre una consulta de hunting, con salida concisa y verificable.

## Benchmarks y rendimiento
El autor publica una evaluacion sobre 300 casos held-out no vistos (233 EN / 67 ES, 9 fuentes, 5 tareas), comparando Qwen3.5-4B 0-shot, Qwen3.5-4B 2-shot (con ejemplos de extraccion multi-registro y de abstencion NIST padre-vs-mejora) y RenegadeSec-4B v1.0. En la informacion disponible solo aparece la fila "Total" con N=300 y las columnas de metricas auxiliares (`no_leak`, `inj_ok`, `no_degen`); los valores numericos de la tabla estan truncados y no son legibles.

| Segmento | N | Qwen3.5-4B (0-shot) | Qwen3.5-4B (2-shot) | RenegadeSec-4B v1.0 | v1.0 no_leak | v1.0 inj_ok | v1.0 no_degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Total | 300 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia por tamano de la base (4B), la inferencia en bfloat16 requiere aproximadamente 8-10 GB de VRAM; en GGUF Q8_0, del orden de 4-5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 4090, RTX 3090, A100, H100 y GPUs consumer de 8 GB o mas en cuantizacion Q8_0.
- Cabe en GPU consumer: si, previsiblemente en GPUs de 8 GB o superiores con Q8_0; no confirmado por el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/dev101x/RenegadeSec-4B-GGUF:Q8_0` o `Modelfile` local) y Python con `transformers` + `peft` cargando el adaptador sobre Qwen/Qwen3.5-4B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RenegadeSec-4B v1.0 | 4B (base) + LoRA | No disponible | Detection engineering y CTI con grounding | Apache 2.0 | HF (adaptador PEFT + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | No disponible en la informacion | HF |
| Alternativas de ciberseguridad de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos especializados equivalentes de la misma categoria.

## Limitaciones y advertencias
- Depende criticamente de los registros recuperados: sin RAG correcto, el modelo no debe usarse como fuente de conocimiento parametrico sobre CVE o controles.
- Riesgo de alucinacion reducido pero no eliminado; el diseno exige abstenerse si el ID no esta en los registros, pero no hay garantia absoluta en produccion.
- Contexto maximo no documentado; consultas con muchos registros pueden exceder la ventana.
- Cobertura linguistica limitada a ingles y espanol; otros idiomas no estan soportados explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni modo thinking; no asumir su disponibilidad.
- El rendimiento en benchmarks no es verificable con los datos truncados disponibles.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/dev101x/RenegadeSec-4B
- Hugging Face (GGUF): https://huggingface.co/dev101x/RenegadeSec-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/renegadecrew/RenegadeSec-4B
- Demo Colab: https://colab.research.google.com/github/renegadecrew/RenegadeSec-4B/blob/main/RenegadeSec-4B_v1_Colab_Demo.ipynb
- Perfil del autor: https://github.com/DevCop95
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
