# fengraoyaoshi/HMH-1.0-Cyber-R

## Resumen

HMH-1.0-Cyber-R-7B es un modelo de lenguaje experimental especializado en ciberseguridad, desarrollado por el usuario fengraoyaoshi a partir de Qwen2.5-Coder-7B. Se ha afinado mediante QLoRA de 4 bits (NF4, r=32, alpha=64, computo en bf16) sobre datos de instrucciones de ciberseguridad destilados y generados con DeepSeek. El corpus de entrenamiento combina vulnerabilidades recientes de NVD, entradas historicas con CVSS 9.0 o superior, GitHub Security Advisories, CISA KEV, Exploit-DB, EPSS y datos de conocimiento de CWE y CVSS v3.1, hasta unos 23.000 registros de inteligencia y aproximadamente 20.000 muestras de SFT (19.400 de entrenamiento y 600 de validacion).

El modelo resuelve tareas acotadas de analisis de vulnerabilidades: resumenes de CVE, priorizacion de remediacion, clasificacion CWE, calculo de vectores CVSS v3.1 y redaccion de reglas de deteccion Sigma. No es un producto de seguridad general ni ha recibido alineamiento de seguridad completo, y el propio autor lo describe como un proyecto de investigacion y entretenimiento con rendimiento mediocre.

Es relevante ahora como ejemplo de especializacion vertical de un modelo de codigo de 7.600 millones de parametros mediante destilacion de un profesor mayor (DeepSeek) y un conjunto de datos de dominio publico. Su licencia Apache-2.0 y la disponibilidad de pesos en safetensors y GGUF lo hacen facil de desplegar localmente, aunque sus resultados deben tratarse como orientativos y verificarse siempre contra avisos oficiales del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 4096`; el modelo base Qwen2.5-Coder-7B soporta hasta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | GGUF Q4_K_M proporcionado; el resto de cuantizaciones no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (referencia en bf16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2 con atencion por causalidad estandar y soporte de plantilla de chat. Sobre esa base se aplico un ajuste fino supervisado con QLoRA de 4 bits en formato NF4, rango 32, alpha 64 y computo en bf16, lo que permite entrenar con un consumo de memoria reducido manteniendo los pesos base congelados. La identidad del modelo (`HMH-1.0-Cyber-R-7B`) se inyecta mediante los ficheros `SYSTEM_PROMPT.txt` (chino) y `SYSTEM_PROMPT_EN.txt` (ingles), que deben incluirse como mensaje de sistema.

Los datos de entrenamiento son unos 20.000 ejemplos de SFT (19.400 de entrenamiento y 600 de validacion) construidos a partir de aproximadamente 23.000 registros de inteligencia de ciberseguridad: vulnerabilidades recientes de NVD, entradas historicas con CVSS 9.0 o superior, GitHub Security Advisories, CISA KEV, Exploit-DB, EPSS y material de conocimiento de CWE y CVSS v3.1. Las respuestas se generaron o destilaron con DeepSeek como modelo profesor. No se documenta una fase de RLHF o DPO, ni innovaciones de decodificacion especulativa o atencion lineal; el autor advierte que el entrenamiento y la inferencia en 4 bits difieren ligeramente de la precision completa.

## Capacidades

- Generacion de texto tecnico en ingles y chino sobre vulnerabilidades, CVE y remediacion.
- Analisis de impacto de CVE y priorizacion de remediacion a partir de datos estructurados introducidos en el prompt.
- Calculo y explicacion de vectores y puntuaciones CVSS v3.1, con clasificacion CWE asociada.
- Redaccion de reglas de deteccion Sigma.
- Sugerencias de validacion en pruebas de penetracion autorizadas y recomendaciones de mitigacion.
- Razonamiento multi-paso limitado sobre el contexto proporcionado; no se documenta soporte nativo de tool calling ni function calling.
- Capacidades multilingues restringidas a ingles y chino.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Triaje de vulnerabilidades en un SOC: introducir en el prompt los datos estructurados de NVD o GHSA de un CVE concreto y pedir un resumen de impacto, vector CVSS y prioridad de remediacion; el modelo es adecuado porque se entreno con ese formato, aunque la salida debe contrastarse con la fuente oficial.
- Generacion de borradores de reglas Sigma: a partir de la descripcion de una tecnica de ataque o de un aviso de seguridad, el modelo propone una regla de deteccion que un analista revisa y valida antes de desplegarla en el SIEM.
- Formacion y concienciacion en seguridad: explicar causas raiz y remediacion de CWE habituales (por ejemplo, CWE-79) en ingles o chino, con temperatura baja (0,2) para respuestas estables.
- Apoyo a equipos de red team autorizados: generar ideas de validacion y recomendaciones de mitigacion en entornos de prueba con permiso explicito, sin uso ofensivo no autorizado.
- Clasificacion CWE en pipelines de revision: preclasificar hallazgos de analisis estatico y proponer la categoria CWE mas probable, con revision humana posterior obligatoria.
- Laboratorio y experimentacion local: al ofrecer un GGUF Q4_K_M de 4,36 GB, permite probar el modelo en una GPU de consumo o incluso en CPU con llama.cpp para investigacion y docencia.
- Asistente interno de documentacion de seguridad: redactar fichas y resumenes de avisos a partir de inteligencia estructurada pegada en el prompt, manteniendo el contexto acotado a los datos aportados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CS-Eval, 4.369 preguntas (plataforma oficial) | 70,75 / 100 |
| CyberMetric-500 | 74,20 % (371/500) |
| Tarjeta interna de cuatro partes (CVSS/CWE/laboratorio/Sigma) | 54,9 / 100 |

El autor califica estos resultados como mediocres y aclara que son evaluaciones de conocimiento y plantilla, no evidencia de capacidad real de penetracion o ingenieria. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16 con safetensors: aproximadamente 15-16 GB de VRAM solo para pesos, mas memoria para el contexto; se recomienda una GPU de 24 GB o superior (RTX 4090, L4, A10G) o varias GPU con `device_map="auto"`.
- Inferencia en GGUF Q4_K_M (4,36 GB): cabe en GPU de consumo de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070) con `-ngl 99`, y es viable en CPU con llama.cpp a costa de mayor latencia.
- Despliegue: transformers con `trust_remote_code=True`, llama.cpp / llama-cli para GGUF, y opciones compatibles con text-generation-inference segun los tags del repositorio. Ollama y vLLM no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Ajustes recomendados de generacion: `max_new_tokens` entre 512 y 800, `temperature=0.2`, `top_p=0.9`, `repetition_penalty=1.05`, `eos_token_id=[151643, 151645]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH-1.0-Cyber-R-7B | 7,6 B | no disponible | Ciberseguridad (fine-tune QLoRA de Qwen2.5-Coder-7B) | Apache-2.0 | HF (safetensors y GGUF) |
| Qwen2.5-Coder-7B (base) | 7,6 B | 32.768 tokens | Codigo y texto general | Apache-2.0 | HF |
| Modelos de seguridad especializados de 7-8 B | no disponible | no disponible | Ciberseguridad | variable | no disponible |

La comparacion cuantitativa con alternativas especializadas en ciberseguridad no esta disponible en la informacion proporcionada. Frente a su base, HMH-1.0-Cyber-R-7B intercambia capacidad general por especializacion en dominio, con el coste de posibles regresiones en tareas fuera de la ciberseguridad.

## Limitaciones y advertencias

- Comportamiento de parada debil: el modelo puede continuar con plantillas o avisos legales tras una respuesta correcta, o repetir tokens como `firepower`; conviene limitar `max_new_tokens` y truncar `firepower`, `（以上` y `FRINGEMENT` en posprocesado.
- Alucinacion en preguntas abiertas sobre CVE: se debe introducir inteligencia estructurada de NVD o GHSA en el prompt y verificar contra el aviso del fabricante.
- Calculo de CVSS y clasificacion CWE propensos a error: no sustituyen a una calculadora ni a la revision humana.
- Sin alineamiento de seguridad completo: uso restringido a investigacion, defensa y educacion autorizadas; prohibido el uso para ataques no autorizados.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Diferencias entre entrenamiento e inferencia en 4 bits y entre salidas bf16 y cuantizadas.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento provienen de fuentes publicas con licencias propias que deben respetarse; las salidas no constituyen garantia de seguridad.
- Proyecto personal sin garantias, proporcionado "tal cual"; el usuario asume todos los riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-1.0-Cyber-R
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- NVD: https://nvd.nist.gov/
- GitHub Security Advisories: https://github.com/advisories
- CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Exploit-DB: https://www.exploit-db.com/
- EPSS: https://www.first.org/epss/
- MITRE CWE: https://cwe.mitre.org/
- FIRST CVSS v3.1: https://www.first.org/cvss/v3-1/
- DeepSeek: https://www.deepseek.com/
