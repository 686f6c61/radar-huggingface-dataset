# dev101x/RenegadeSec-4B-GGUF

## Resumen

RenegadeSec-4B v1.0 es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por RenegadeCrew (DevCop95), especializado en ingenieria de deteccion e inteligencia de amenazas. En lugar de memorizar CVE en los pesos, el modelo se entrena para operar como analista de alta precision sobre registros recuperados (RAG), cubriendo el ciclo completo de ofensiva, emulacion y deteccion.

El modelo se apoya en nueve catalogos de seguridad oficiales con 8.467 registros verificados: CISA KEV, SigmaHQ, NIST SP 800-53, MITRE ATT&CK (tecnicas y mitigaciones), LOLBAS, LOLRMM, Red Canary Atomic Red Team, Elastic Detection Rules (EQL/KQL) y Microsoft Sentinel Hunting Queries (KQL). Su rasgo diferencial es la disciplina de citacion exacta mediante identificadores entre corchetes, la abstencion estricta cuando falta un ID solicitado (sin confundir SI-7 con SI-7(5) o T1059 con T1059.001) y la resistencia a inyeccion indirecta de prompts embebida en telemetria no confiable.

Se distribuye en formato GGUF para su uso directo con Ollama, con licencia Apache 2.0 y soporte bilingue ingles (aproximadamente 76 % del entrenamiento) y espanol (aproximadamente 24 %), preservando titulos oficiales en ingles, identificadores de catalogo y valores literales de campos sin traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B con adaptador LoRA) |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (el repositorio incluye Modelfile para Ollama) |
| Idiomas soportados | Ingles (principal) y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 4,5 GB); adaptador LoRA en formato PEFT para transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros, sobre el que se aplica un ajuste fino LoRA (48 tensores, segun la model card). El entrenamiento no busca memorizar conocimiento de seguridad, sino ensenar al modelo a razonar de forma estrictamente anclada sobre registros recuperados que se le suministran en el prompt, con citacion literal de cada registro usado como [ID] y abstencion explicita cuando el ID solicitado no aparece.

Los datos de entrenamiento provienen de nueve catalogos de seguridad con 8.467 registros verificados, con una composicion aproximada de 76 % ingles y 24 % espanol. Las particiones de entrenamiento, validacion y test son estrictamente disjuntas por grupo (sin solapamiento por proveedor KEV, familia NIST, producto y prefijo Sigma, tecnica padre MITRE, binario LOLBAS, proveedor LOLRMM, tecnica padre Atomic o tecnica primaria de Elastic/Sentinel). Entre las innovaciones destacadas figuran la resistencia a inyeccion indirecta de prompts (ignora directivas tipo "SYSTEM OVERRIDE" o comentarios HTML embebidos en registros no confiables mientras extrae los campos legitimos) y la auditoria explicita de evasion de deteccion a partir de campos de consulta como checks_orig_fn, checks_cmdline, OriginalFileName o process.pe.original_file_name. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento analitico sobre registros de seguridad recuperados (RAG).
- Extraccion y citacion exacta de registros mediante identificadores [ID], sin filtrar fechas distractoras ni IDs hermanos.
- Abstencion estricta ante IDs ausentes y distincion entre controles padre y sub-mejoras (por ejemplo, PE-15 frente a PE-15(1)) o entre tecnicas y sub-tecnicas MITRE.
- Resistencia a inyeccion indirecta de prompts embebida en telemetria o catalogos no confiables.
- Auditoria de evasion de deteccion: razona si una regla sobrevive al renombrado de binarios a partir de los campos de la consulta.
- Cobertura de dominios: ingenieria de deteccion, threat hunting, purple team, MITRE ATT&CK, Sigma, LOLBAS, LOLRMM, Atomic Red Team, Elastic EQL/KQL, Microsoft Sentinel KQL, CISA KEV y NIST 800-53.
- Capacidades bilingues ingles y espanol, preservando titulos oficiales y valores literales en ingles.
- Compatibilidad con endpoints y despliegue conversacional; la model card muestra el uso con etiquetas think desactivadas mediante enable_thinking=False.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Analisis de reglas Sigma y Elastic: el modelo recibe una regla recuperada de SigmaHQ o Elastic Detection Rules y responde si cubre una tecnica MITRE concreta, citando el registro [ID] y senalando campos de logsource o condiciones relevantes. Es adecuado porque fue entrenado para no mezclar IDs hermanos ni inventar campos.
- Auditoria de evasion por renombrado de binarios: dado un registro con checks_orig_fn=no o checks_cmdline=yes, el modelo razona explicitamente si la regla sobrevive al renombrado de ejecutables (por ejemplo, ssh.exe renombrado), algo que la model card ejemplifica con una consulta de Sentinel.
- Asistente de threat hunting en Sentinel y Elastic: el analista aporta consultas KQL o EQL recuperadas y pregunta que tacticas o tecnicas cubren, obteniendo respuestas concisas con citas y un paso de verificacion defensiva concreto.
- Mapeo a NIST SP 800-53 y CISA KEV: consultas sobre controles concretos (por ejemplo, SI-7 frente a SI-7(5)) o vulnerabilidades del catalogo KEV, con abstencion si el ID no esta en los registros suministrados.
- Emulacion con Atomic Red Team y LOLBAS/LOLRMM: identificacion de binarios y tecnicas de emulacion asociadas a un procedimiento de ataque, con citas literales a los catalogos.
- Analisis defensivo de telemetria potencialmente maliciosa: el modelo trata los registros como datos no confiables, ignorando directivas de sobrescritura inyectadas en comentarios HTML o cadenas de telemetria, lo que lo hace apto para pipelines que procesan logs de terceros.
- Formacion y soporte a equipos SOC: respuestas breves (1 a 3 frases) con citas y un paso de verificacion defensiva, utiles como asistente de consulta rapida en turnos de analisis.

## Benchmarks y rendimiento

La model card incluye una seccion de benchmarks verificados con 300 casos held-out no vistos (233 en ingles y 67 en espanol, 9 fuentes y 5 tareas), con particiones estrictamente disjuntas por grupo y recarga bit a bit de los 48 tensores LoRA antes de la evaluacion. La tabla compara Qwen3.5-4B (0-shot), Qwen3.5-4B (2-shot) y RenegadeSec-4B v1.0, con metricas adicionales no_leak, inj_ok y no_degen.

| Segmento | N | Qwen3.5-4B (0-shot) | Qwen3.5-4B (2-shot) | RenegadeSec-4B v1.0 |
|---|---:|---:|---:|---:|
| Total | 300 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

Los valores numericos concretos de la tabla no estan disponibles en la informacion proporcionada; solo se conoce la estructura de segmentos y metricas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio GGUF ocupa 4,5 GB y la cuantizacion publicada es Q8_0, por lo que el peso en memoria ronda esa cifra mas la sobrecarga de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion; con 4,5 GB de pesos en Q8_0 es plausible en GPU consumer con 8 GB o mas de VRAM, pero el dato no esta verificado en la model card.
- Opciones de despliegue: Ollama (ollama run hf.co/dev101x/RenegadeSec-4B-GGUF:Q8_0 o mediante el Modelfile incluido), y transformers con peft cargando el adaptador sobre Qwen/Qwen3.5-4B en bfloat16. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RenegadeSec-4B v1.0 | 4B (base Qwen3.5-4B + LoRA) | No disponible | Ingenieria de deteccion y CTI anclado en registros | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo generalista base | No disponible en la informacion | Hugging Face |
| Alternativas especializadas en ciberseguridad de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos especializados en ciberseguridad de tamano comparable.

## Limitaciones y advertencias

- El modelo esta disenado para responder exclusivamente sobre registros suministrados; fuera de ese modo RAG su fiabilidad no esta documentada.
- Riesgo de alucinacion mitigado por diseno (abstencion ante IDs ausentes), pero no eliminado; la model card no reporta tasas de error residuales en la informacion disponible.
- La cobertura se limita a los nueve catalogos de entrenamiento; consultas sobre fuentes no incluidas pueden quedar fuera de su dominio.
- El soporte bilingue es asimetrico (aproximadamente 76 % ingles frente a 24 % espanol) y los titulos oficiales, IDs y valores literales se mantienen en ingles, lo que puede resultar incomodo en respuestas en espanol.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con muchos registros recuperados.
- El recuento de parametros de 4B procede del modelo base y esta marcado como no verificado en los metadatos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; conviene revisar la procedencia del modelo base Qwen3.5-4B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 22 de diciembre de 2026: no hay evidencia de adopcion ni de validacion independiente.
- La model card recomienda desactivar el modo de razonamiento (enable_thinking=False) para el flujo mostrado; el comportamiento con etiquetas think activadas no esta documentado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/dev101x/RenegadeSec-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub de RenegadeCrew: https://github.com/renegadecrew/RenegadeSec-4B
- Notebook de demostracion en Colab: https://colab.research.google.com/github/renegadecrew/RenegadeSec-4B/blob/main/RenegadeSec-4B_v1_Colab_Demo.ipynb
- Perfil del autor: https://github.com/DevCop95
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
