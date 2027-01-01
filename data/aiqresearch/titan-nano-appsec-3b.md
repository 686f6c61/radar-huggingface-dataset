# AIQResearch/titan-nano-appsec-3b

## Resumen

Titan Nano AppSec 3B es un modelo de lenguaje de 3.085.938.688 parámetros (3,1B) desarrollado por AIQResearch, especializado en seguridad de aplicaciones, codificación segura y razonamiento con llamadas a herramientas para centros de operaciones de seguridad (SOC). Se construye como un ajuste fino de Qwen/Qwen2.5-Coder-3B-Instruct (Apache 2.0) mediante una etapa de ajuste completo supervisado seguida de una alineación con DPO (Direct Preference Optimization).

El modelo resuelve un problema concreto: los modelos generalistas de la clase 3B fallan al mapear técnicas de MITRE ATT&CK, al corregir vulnerabilidades CWE y, sobre todo, al distinguir cuándo deben invocar una herramienta y cuándo abstenerse. Titan Nano AppSec 3B logra un 93,3% de acierto (14/15) bajo un prompt de sistema neutro sin herramientas y un 80% (24/30) en una suite agéntica con herramientas vinculadas, frente a 26,7% y 23,3% de sus alternativas directas.

Su relevancia radica en que cabe en aproximadamente 2 GB de VRAM en cuantización Q4_K_M, lo que permite ejecutar revisiones de código seguro y triaje SOC directamente en un portátil o en un entorno de borde, sin depender de APIs externas. El contexto nativo es de 32k tokens y la licencia es Apache 2.0, sin restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2ForCausalLM) |
| Parametros totales | 3.085.938.688 (3,1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantizacion | GGUF, incluida Q4_K_M; pesos bf16 en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Qwen/Qwen2.5-Coder-3B-Instruct |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Qwen2.5-Coder-3B-Instruct: un transformer causal denso con 3,09B de parámetros y 32k tokens de ventana de contexto. Sobre esa base se aplicó una etapa única de ajuste completo (full fine-tune) con 3.135 ejemplos curados y deduplicados de seguridad, SOC y AppSec. Para evitar el sobreajuste al prompt de sistema, el entrenamiento empleó 8 regímenes aleatorizados de prompt de sistema y una pérdida de entropía cruzada balanceada por ejemplo (BalancedTrainer), con identificadores separados de padding (151643) y fin de secuencia (151645).

La segunda etapa consistió en una época de DPO con beta=0,1 y rpo_alpha=0,1 sobre 530 pares de preferencia (mezcla de alineación SOC y general de AIQResearch), cuyos pesos se fusionaron de nuevo en bf16. No se indica el número total de tokens de entrenamiento ni la composición completa del corpus, y no se menciona ningún mecanismo adicional como decodificación especulativa o atención lineal. El soporte de llamadas a herramientas se apoya en el formato nativo de etiquetas tool_call heredado de Qwen2.5.

## Capacidades

- Generación de texto con orientación a seguridad, revisión de código y razonamiento técnico.
- Corrección de vulnerabilidades CWE: el autor reporta 5/5 en parcheo de Path Traversal, SQLi, CMDi, SSRF y DOM XSS bajo prompt neutro.
- Detección y redacción de reglas OWASP y Sigma: 5/5 en la evaluación del autor.
- Mapeo de sub-técnicas de MITRE ATT&CK con identificadores exactos: 4/5.
- Llamadas a herramientas con esquemas JSON estrictos en etiquetas tool_call: 5/5 de fidelidad de esquema.
- Abstención controlada: 5/5 sin activaciones falsas de herramienta ante preguntas generales de programación.
- Razonamiento multi-paso para triaje SOC (aunque la disciplina multi-paso propia se queda en 1/5).
- Capacidad de cuantización a GGUF para ejecución en CPU o GPU de consumo.
- No dispone de visión, audio ni modo de razonamiento extendido; tampoco se documenta un formato de salida específico más allá de las plantillas de chat de Qwen2.

## Casos de uso

- Revisión de código seguro en local: análisis de fragmentos dif- o funciones completas para detectar SSRF, SQLi o trayectorias de ruta, con propuesta de parche y línea CWE asociada. Adecuado porque el modelo acierta 5/5 en corrección CWE sin prompt específico.
- Triaje SOC assistido por herramientas: generación de llamadas JSON estrictas a APIs de listado de alertas, enriquecimiento de IOCs y consulta de reglas Sigma, gracias a 5/5 de fidelidad de esquema y una tasa nula de activación falsa.
- Enriquecimiento de alertas con MITRE ATT&CK: asignación de sub-técnicas exactas a eventos de telemetría; útil porque el mapeo 4/5 supera el 0-20% de los modelos generalistas de la misma clase.
- Redacción de reglas Sigma y detecciones OWASP a partir de descripciones en lenguaje natural, apto para pipelines de ingeniería de detección.
- Asistente de remediación integrado en CI/CD: el modelo recibe el diff del pull request y devuelve parche o advertencia CWE, ejecutable en un runner modesto por su VRAM de ~2 GB en Q4_K_M.
- Operación en entornos de borde o air-gapped: despliegue en portátil sin GPU o en equipos con 8 GB de RAM, útil en consultoría de seguridad donde no se pueden enviar datos a APIs externas.
- Formación y simulación: generación de explicaciones docentes sobre CWE y ATT&CK que requieren citar identificadores concretos, aprovechando la tasa de acierto alto bajo prompt neutro.

## Benchmarks y rendimiento

Evaluación del autor sobre NVIDIA A100, temperatura 0,0, decodificación voraz y plantillas de chat nativas.

| Benchmark | Qwen2.5-Coder-3B-Instruct | Llama-3.2-3B-Instruct | Phi-4-mini-instruct | Titan-Nano-AppSec-3B |
|---|---:|---:|---:|---:|
| MMLU computer_security (n=100) | 76,0% | 68,0% | 79,0% | 73,0% |
| Prompt neutro de seguridad sin herramientas (n=15) | 5/15 (33,3%) | 4/15 (26,7%) | 6/15 (40,0%) | 14/15 (93,3%) |
| MITRE ATT&CK (neutro) | 0/5 | 0/5 | 1/5 | 4/5 (80,0%) |
| Parcheo CWE (neutro) | 3/5 | 3/5 | 4/5 | 5/5 (100,0%) |
| Detección OWASP (neutro) | 2/5 | 1/5 | 1/5 | 5/5 (100,0%) |
| Suite agéntica con herramientas (n=30) | 8/30 (26,7%) | 4/30 (13,3%) | 7/30 (23,3%) | 24/30 (80,0%) |
| Fidelidad de esquema tool_call | 0/5 | 0/5 | 4/5 | 5/5 (100,0%) |
| Abstención / no activación falsa | 3/5 | 3/5 | 2/5 | 5/5 (100,0%) |
| OWASP con herramientas | 3/5 | 0/5 | 0/5 | 5/5 (100,0%) |
| MITRE ATT&CK con herramientas | 0/5 | 0/5 | 0/5 | 4/5 (80,0%) |
| Parcheo CWE con herramientas | 2/5 | 0/5 | 0/5 | 4/5 (80,0%) |
| Disciplina SOC multi-paso | 0/5 | 1/5 | 1/5 | 1/5 (20,0%) |

Todos los datos provienen de la evaluación interna del autor; no se han localizado resultados independientes.

## Requisitos de hardware

- VRAM aproximada: ~2 GB en cuantización Q4_K_M (GGUF); ~6,2 GB en bf16 para los pesos completos (más overhead de activaciones y caché KV).
- GPU recomendadas para producción: A100 o H100 para evaluación y despliegue con concurrencia; L40S o A10G como alternativa económica; RTX 4090 o RTX 3090 para inferencia bf16 local.
- Compatibilidad con GPU de consumo: sí, en cuantización Q4_K_M cabe en GPU con 4-6 GB de VRAM (RTX 3060, RTX 4060, GTX 1660 6 GB); también ejecuta en CPU con llama.cpp.
- Opciones de despliegue: transformers (con text-generation-inference y endpoints compatibles), llama.cpp, Ollama (`ollama run hf.co/AIQResearch/titan-nano-appsec-3b-GGUF:Q4_K_M`), LM Studio. No se documenta soporte de vLLM en la información disponible, aunque la arquitectura Qwen2 es compatible con las versiones estándar de vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU computer_security | Suite agéntica (n=30) | Licencia |
|---|---:|---:|---:|---:|---|
| Titan-Nano-AppSec-3B | 3,1B | 32k | 73,0% | 80,0% (24/30) | Apache 2.0 |
| Qwen2.5-Coder-3B-Instruct | 3,1B | 32k | 76,0% | 26,7% (8/30) | Apache 2.0 |
| Llama-3.2-3B-Instruct | 3,2B | 128k | 68,0% | 13,3% (4/30) | Llama 3.2 Community |
| Phi-4-mini-instruct | 3,8B | 128k | 79,0% | 23,3% (7/30) | MIT |

Titan-Nano-AppSec-3B cede 3-6 puntos en MMLU computer_security frente a sus pares, pero multiplica por tres o más la precisión en tareas de seguridad con herramientas. Phi-4-mini-instruct mantiene un mejor rendimiento académico general, si bien su fidelidad de tool_call (4/5) y su abstención (2/5) quedan por debajo. Llama-3.2-3B-Instruct ofrece el contexto más largo (128k) y una licencia más permisiva que la licencia Llama estándar, pero su rendimiento en seguridad específica es el más bajo del grupo.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; cabe esperar el sesgo de idioma inglés del modelo base, que no se ha mitigado.
- Alucinación: en mapeo MITRE ATT&CK el acierto es 4/5, de modo que puede inventar sub-técnicas plausibles pero incorrectas; conviene verificar los identificadores generados contra la base oficial ACT&CK.
- Disciplina multi-paso SOC: con 1/5, el modelo tiende a proponer aislamiento temprano del host en lugar de pivoteo por logs; no debe usarse como único responsable de decisiones de contención.
- Contexto: 32k tokens; documentos mayores requieren fragmentación y planificación externa.
- Idiomas: solo inglés; en castellano el rendimiento no ha sido evaluado.
- Licencia Apache 2.0 heredada del modelo base: sin restricciones comerciales, pero exige mantener avisos de copyright y licencia del fine-tune original.
- Formato de tool call: depende de etiquetas tool_call; cualquier integración debe respetar la plantilla de chat Qwen2.5.
- Datos de benchmark provienen del propio autor; no hay validación independiente.
- Despliegue: no se detalla un mecanismo de seguridad contra prompt injection en contextos agénticos; asuma riesgo de manipulación del prompt si se expone a contenido no confiado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIQResearch/titan-nano-appsec-3b
- Repositorio GGUF: https://huggingface.co/AIQResearch/titan-nano-appsec-3b-GGUF
- Demo en Space (ZeroGPU): https://huggingface.co/spaces/AIQResearch/titan-nano-appsec-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
