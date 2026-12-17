# heartandkarma/prior-auth-triage-1.5b-GGUF

## Resumen
prior-auth-triage-1.5b-GGUF es un ajuste fino (LoRA) de Qwen2.5-1.5B-Instruct desarrollado por heartandkarma, orientado a la triaje de autorizaciones previas (prior authorization) en el ámbito sanitario estadounidense. El modelo transforma un caso sintético de autorización previa en un único objeto JSON estricto con cuatro campos: veredicto, criterios faltantes, citas de política CMS y bandera de seguridad del paciente.

Con 1.543.714.304 parámetros y una ventana de contexto heredada de Qwen2.5-1.5B-Instruct, se distribuye en formato GGUF (cuantizaciones Q4_K_M de aproximadamente 986,0 MB y Q8_0 de aproximadamente 1646,6 MB) para ejecutarse en CPU mediante llama.cpp u Ollama. Su relevancia radica en ofrecer una línea base local, pequeña y con esquema bloqueado para pipelines de triaje de autorizaciones previas, evaluable contra un benchmark público.

El modelo está entrenado exclusivamente con casos 100 % sintéticos generados por LLM y verificados mediante consenso ciego de dos modelos. No es un dispositivo médico ni sustituye la revisión clínica profesional; es un artefacto de evaluación y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct, ajuste fino LoRA) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 986,0 MB) y Q8_0 (aproximadamente 1646,6 MB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros, y aplica un ajuste fino mediante LoRA para especializarlo en la generación de un objeto JSON estricto con cuatro claves: `verdict` (valores `approve`, `deny_medical_necessity`, `pend_missing_docs`, `appeal_overturn`), `missing_criteria` (hasta 3 criterios de política no cumplidos), `cms_policy_citations` (identificadores NCD/LCD suministrados en el caso) y `patient_safety_flag` (booleano que indica riesgo de daño al paciente).

El entrenamiento se realizó únicamente con casos sintéticos escritos por LLM y validados mediante consenso ciego de dos modelos. La evaluación se llevó a cabo sobre 200 filas retenidas del dataset `heartandkarma/prior-auth-claims-eval-200-sample`, excluidas del entrenamiento (split con cero fuga de datos). Tanto la base como el adaptador y los datos son Apache-2.0. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de texto con salida JSON estricta y esquema bloqueado de cuatro claves.
- Clasificación de veredictos de autorización previa en cuatro categorías: aprobación, denegación por necesidad médica, pendiente de documentación y revocación de apelación.
- Identificación de hasta tres criterios de política no cumplidos.
- Citas de políticas CMS (identificadores NCD/LCD) a partir de los proporcionados en el caso.
- Detección de bandera de seguridad del paciente ante riesgo de daño por denegación o retraso.
- Capacidades multilingües: solo inglés (en).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: salida estructurada JSON con validez de esquema del 100 % según la model card.

## Casos de uso
- Triaje automatizado de autorizaciones previas: el modelo recibe un caso sintético y devuelve un veredicto estructurado en JSON, adecuado para pipelines de evaluación y prototipado offline con llama.cpp u Ollama.
- Arnés de evaluación y puertas de CI: al producir salida JSON con esquema estricto, puede integrarse en benchmarks y gates de integración continua para validar cambios en pipelines de autorización previa.
- Prototipado de guardarraíles: su tamaño de 1,5B permite ejecutarlo en CPU y envolverlo en guardarraíles propios para experimentar con reglas de denegación y seguridad del paciente.
- Clasificación de criterios faltantes: el campo `missing_criteria` permite generar listas de documentación pendiente para casos de `pend_missing_docs`.
- Detección de riesgo clínico: el campo `patient_safety_flag` sirve para marcar casos urgentes o con contraindicaciones documentadas en flujos de revisión preliminar.
- Evaluación comparativa base frente a ajustado: el modelo sirve como línea base reproducible contra Qwen2.5-1.5B-Instruct en el mismo conjunto de 200 casos retenidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `heartandkarma/prior-auth-claims-eval-200-sample` (200 casos retenidos, cero fuga):

| Métrica | Base Qwen2.5-1.5B-Instruct | prior-auth-triage-1.5b | Δ |
|---|---|---|---|
| Exact verdict accuracy | 33,0 % | 99,0 % | 66,0 % |
| Verdict macro-F1 (4 clases) | 0,2290 | 0,9900 | +0,7610 |
| JSON validity | 100,0 % | 100,0 % | 0,0 % |
| JSON schema validity | 100,0 % | 100,0 % | 0,0 % |
| Patient-safety false-denial rate | 20,8 % (10/48) | 0,0 % (0/48) | -20,8 % |
| Overall false-denial rate | 11,0 % (11/100) | 1,0 % (1/100) | -10,0 % |
| `patient_safety_flag` precision / recall | 0,500 / 0,188 | 1,000 / 0,833 | no disponible |
| `missing_criteria` token-F1 | 0,120 | 0,579 | no disponible |

Detalle por clase (modelo ajustado, 200 casos retenidos):

| Veredicto | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `approve` | 1,000 | 0,980 | 0,990 | 50 |
| `deny_medical_necessity` | 0,962 | 1,000 | 0,980 | 50 |
| `pend_missing_docs` | 1,000 | 0,980 | 0,990 | 50 |
| `appeal_overturn` | 1,000 | 1,000 | 1,000 | 50 |

Precisión exacta por especialidad (modelo ajustado, 25 casos cada una): `advanced_imaging` 96,0 %, `behavioral_health` 100,0 %, `biologics_specialty_rx` 96,0 %, `cardiology` 100,0 %, `dme_prosthetics` 100,0 %, `home_health` 100,0 %, `oncology` 100,0 %, `orthopedics_spine` 100,0 %.

Evaluación del archivo Q4_K_M GGUF mediante `llama-server` (subconjunto estratificado de 48 filas de los mismos 200 casos): exact verdict accuracy 100,0 %, verdict macro-F1 1,0000, JSON schema validity 100,0 %, patient-safety false-denial rate 0,0 %.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 986,0 MB en Q4_K_M y aproximadamente 1646,6 MB en Q8_0, según los tamaños de archivo publicados.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño de las cuantizaciones; el autor indica ejecución en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp y Ollama; también `llama-server` según la model card.
- Latencia y throughput estimados: no disponible; la model card señala que la decodificación en CPU de prompts largos es lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prior-auth-triage-1.5b-GGUF | 1,54B | no disponible | 99,0 % exact verdict accuracy en PriorAuthBench 200 | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible | 33,0 % exact verdict accuracy en el mismo conjunto | Apache-2.0 | Hugging Face |
| Otros modelos de triaje de autorización previa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado exclusivamente con casos 100 % sintéticos: nunca ha visto registros reales de pacientes, PDF de políticas de aseguradoras ni cartas de denegación reales.
- No es un dispositivo médico ni asesoramiento clínico; no debe usarse para gestión de utilización en vivo ni para decisiones de cobertura.
- Toda salida debe tratarse como texto no verificado; requiere revisión de un clínico licenciado y del programa de cumplimiento correspondiente.
- El 99 % de exactitud en el split sintético no implica un 99 % en el mundo real.
- Solo soporta inglés.
- Los resultados de benchmarks están declarados por el autor y no están verificados (`verified: false`).
- Riesgo de alucinación en citas de política y criterios faltantes fuera de la distribución sintética de entrenamiento.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache-2.0 en base, adaptador y datos; no se indican restricciones adicionales para uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/heartandkarma/prior-auth-triage-1.5b-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/prior-auth-claims-eval-200-sample
- Arena de benchmark GGUF: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de registro: https://amberprotocol.org/mcp
- Mega-bundle de evaluación: https://amberprotocol.org/store
- API x402: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
