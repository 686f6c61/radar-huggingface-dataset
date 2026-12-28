# clintbailo94/FlorenceNM-4B-1.1

## Resumen
FlorenceNM-4B-1.1 es un adaptador LoRA de dominio, de 4 mil millones de parámetros efectivos, desarrollado por NurseMate (nursemate.co.uk) para el sector de enfermería y cuidados sociales del Reino Unido. Se construye sobre el modelo base google/medgemma-2-E4B-it mediante SFT (supervised fine-tuning), y su propósito es ofrecer asistencia educativa y de redacción de planes de cuidados conforme a normativa británica (Mental Capacity Act 2005, DoLS, safeguarding) y escalas clínicas locales (NEWS2, MUST, PainChek, IDDSI, Waterlow).
El modelo destaca por su enfoque de privacidad: está diseñado para ejecutarse localmente en una única GPU de consumo o estación de trabajo (RTX 3060/4060 o superior, 8-12 GB), evitando enviar datos de pacientes a APIs en la nube. Su tamaño compacto (repositorio de 0,2 GB para el adaptador) y su licencia vinculada a los términos HAI-DEF de Google lo sitúan como una opción especializada para formación y borradores supervisados, no como dispositivo médico.
Publicado en diciembre de 2026 por un autor individual (clintbailo94), cuenta con 34 descargas y 1 like, lo que refleja un proyecto emergente y de nicho. Su relevancia radica en la adaptación de un modelo multimodal grande de Google a un caso de uso muy concreto con datos de procedencia pública (OGL v3.0) y material educativo propietario.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo multimodal google/medgemma-2-E4B-it (etiqueta gemma4); LoRA r=16, alpha=32, dropout=0.05, bf16 |
| Parametros totales | 4B (según nombre del modelo; base medgemma-2-E4B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en bf16; cuantización del modelo base no especificada) |
| Idiomas soportados | en (inglés) |
| Licencia | other: health-ai-developer-foundations (Google HAI-DEF) |
| Formato de pesos | safetensors (adaptador PEFT; repo de 0,2 GB) |

## Arquitectura y entrenamiento
FlorenceNM-4B-1.1 no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16 (alpha=32, dropout=0.05, precisión bf16) fusionado sobre google/medgemma-2-E4B-it, un modelo multimodal de Google basado en la familia Gemma con un decodificador causal de lenguaje. La librería utilizada es PEFT (versión 0.22.0) con transformers >= 5.5.0.
El ajuste se realizó mediante SFT sobre una combinación de estándares de enfermería del Reino Unido, guías estatutarias y clínicas bajo Open Government Licence v3.0, y material educativo propietario de NurseMate. Se excluyeron textos de guías con derechos de autor que no fueran OGL. No se indica el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El informe técnico (PDF enlazado) describe la metodología completa, los criterios de rúbrica C1-C10 y un análisis de ablación.

## Capacidades
- Generación de texto y razonamiento aplicado a contextos clínicos y educativos de enfermería.
- Dominio específico de enfermería británica: principios de la Mental Capacity Act 2005, DoLS, safeguarding, terminología centrada en la persona.
- Manejo de escalas y herramientas clínicas del Reino Unido: NEWS2, MUST, PainChek, IDDSI, Waterlow.
- Redacción estructurada de planes de cuidados con terminología neutra ("the digital care record") y sin dependencia de proveedor.
- Resolución de escenarios clínicos y preguntas tipo examen CBT de enfermería.
- Capacidad numérica limitada: en el benchmark CBT Numeracy obtiene 81,8% con desarrollo ("worked") y 45,5% en respuesta directa, frente al 90,9% del base MedGemma 2 E4B.
- Soporte de plantilla de chat y modo "thinking" desactivadle (etiquetas think controladas mediante enable_thinking=False en la plantilla).
- Multilingüe: no; declarado únicamente en inglés.
- Tool calling / function calling: no disponible en la información.
- Capacidades de agente multi-paso: no documentadas específicamente, aunque el uso de chat template permite conversaciones multi-turno.
- Visión/audio: el modelo base es multimodal (wrapper AutoModelForMultimodalLM), pero el adaptador está orientado a texto y no se documentan capacidades multimodales del adaptador.

## Casos de uso
- Formación para exámenes CBT de enfermería del Reino Unido: el adaptador está entrenado con miles de escenarios y preguntas tipo test, con 97,2% en 500 ítems reservados, lo que lo hace adecuado para simulacros de examen y feedback explicativo.
- Apoyo a la formación reglada sobre la Mental Capacity Act 2005 y DoLS: permite generar explicaciones en lenguaje claro de principios estatutarios y casos prácticos, siempre con supervisión docente.
- Borradores estructurados de planes de cuidados en residencias: en una evaluación con 40 casos, obtuvo 4,68/5 y 39/40 casos con reglas cumplidas, útil como plantilla inicial que el profesional revisa.
- Documentación en residencias y cuidados sociales con requisito de residencia de datos: al ejecutarse en una GPU local (RTX 3060/4060, 8-12 GB) permite redactar borradores sin enviar datos identificativos a servicios en la nube, facilitando el cumplimiento del RGPD.
- Formación de personal auxiliar en escalas clínicas (NEWS2, MUST, IDDSI, Waterlow): el modelo puede explicar criterios, rangos y actuaciones asociadas como material de estudio complementario.
- Simulación de conversaciones clínicas en entornos educativos: mediante su plantilla de chat y SFT orientado a terminología centrada en la persona, sirve para role-play formativo con estudiantes de enfermería.
- Evaluación temprana de proveedores de software sanitario: su salida "vendor-agnostic" permite generar borradores de plan de cuidados independientes del proveedor y adaptarlos después al sistema de cada centro.
- Investigación en adaptación de dominio sobre modelos médicos abiertos: su configuración LoRA pública (r=16, alpha=32) sirve como referencia reproducible para ajustes sobre medgemma-2-E4B-it.

## Benchmarks y rendimiento
Resultados reportados por el autor (ítems del Reino Unido estrictamente reservados, sin solapamiento con entrenamiento):

| Eje de benchmark | Dirección | FlorenceNM-4B-1.1 | MedGemma 1.5 4B (Base) | MedGemma 2 E4B |
|---|---|---|---|---|
| CBT UK global (500 ítems) | Mayor es mejor | 97,2% (486/500; 98,0% con "worked numeracy") | 90,4% (452/500) | 89,4% (447/500) |
| CBT UK escenarios clínicos (489 ítems) | Mayor es mejor | 98,4% (481/489) | 91,6% (448/489) | 89,4% (437/489) |
| CBT UK numeracy (11 ítems) | Mayor es mejor | 81,8% worked (45,5% directa) | 36,4% (4/11) | 90,9% (10/11) |
| Salidas no parseadas / timeout | Menor es mejor | 0/500 | 0/500 | 38/500 |
| Planes de cuidados en residencia (40 casos, evaluados con Qwen3-14B) | Mayor es mejor | 4,68/5 (32 PASS, 39/40 con reglas limpias) | 3,31/5 (0 PASS) | 4,35/5 (28 PASS, 2,79 en auditoría humana) |

No se han publicado resultados de benchmarks adicionales en la información disponible. Los datos provienen del propio autor y están documentados en el informe técnico.

## Requisitos de hardware
- VRAM estimada para inferencia (bf16) del modelo base de 4B: aproximadamente 8-10 GB en bf16, sin contar cuantización. El adaptador LoRA es de 0,2 GB en disco.
- GPU recomendadas: RTX 3060/4060 o superiores (8-12 GB), estación de trabajo con GPU profesional (según indicaciones del autor); no se especifican A100/H100 por ser un modelo orientado a despliegue local.
- Cabe en GPU de consumidor: sí, sobre RTX 3060/4060 (8-12 GB) según la model card. No se dan cifras para cuantizaciones de 4 bits o 8 bits, pero serían razonablemente posibles.
- Opciones de despliegue: no se documentan explícitamente vLLM, llama.cpp, Ollama o TGI. El quickstart usa transformers >= 5.5.0 con AutoModelForMultimodalLM, peft >= 0.15.0 (versión entrenada 0.22.0), dtype torch.bfloat16, device_map="auto", attn_implementation="eager" en la carga multimodal y "sdpa" en el decodificador lingüístico tras el merge_and_unload.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Se recomienda max_new_tokens=512, do_sample=False y repetition_penalty=1.1 en el ejemplo del autor.
- Nota: la base google/medgemma-2-E4B-it está restringida (gated) bajo términos HAI-DEF; es necesario aceptar los términos en el repositorio base y autenticarse con huggingface-cli login.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Rendimiento CBT UK (autor) | Disponibilidad |
|---|---|---|---|---|---|
| FlorenceNM-4B-1.1 | ~4B efectivos (base + LoRA) | no disponible | HAI-DEF (other) | 97,2% (500 ítems) | HF: clintbailo94/FlorenceNM-4B-1.1 (34 descargas) |
| google/medgemma-2-E4B-it | ~4B | no disponible | HAI-DEF | 89,4% (mismo benchmark, referencia) | HF gated |
| MedGemma 1.5 4B | 4B | no disponible | HAI-DEF | 90,4% | HF gated |
| Gemma 2 4B / Gemma 3 4B | 4B | no disponible | Gemma Terms | no evaluado en este benchmark | HF público |

Nota: la comparativa se limita a los datos aportados por el autor; no se dispone de cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks públicos para estos modelos en la información proporcionada.

## Limitaciones y advertencias
- No es un dispositivo médico: el autor lo describe como herramienta educativa y de redacción; nunca debe usarse de forma autónoma para diagnóstico, prescripción, cálculo de dosis en clínica real ni para sustituir el juicio de un enfermero o prescriptor.
- Sesgos y cobertura geográfica: el dominio está circunscrito a enfermería y cuidados sociales del Reino Unido; en otros países su comportamiento será previsiblemente peor. El único idioma declarado es inglés.
- Riesgo de alucinación: como todo LLM, puede inventar observaciones clínicas, datos normativos o referencias; el propio system prompt de ejemplo insiste en no inventar observaciones del paciente. Los profesionales deben revisar todo el contenido.
- Rendimiento numérico limitado: 45,5% en respuesta directa en CBT Numeracy (11 ítems), por debajo del base MedGemma 2 E4B (90,9%), lo que desaconseja su uso para cálculos de dosis o numéricos sin validación.
- Métricas autoinformadas: los benchmarks provienen del autor; no se han replicado de forma independiente en la información disponible.
- Licencia: hereda los términos Health AI Developer Foundations de Google; el uso comercial y sanitario está sujeto a dichos términos y a la aceptación del modelo base gated. El uso clínico autónomo queda fuera de los términos razonables de explotación.
- Procedencia de datos: el autor declara haber excluido textos con derechos de autor no OGL, lo que puede sesgar la cobertura hacia guías públicas y reducir la exposición a literatura clínica específica.
- Tamaño de muestra de benchmarks limitado: 500 ítems CBT y 40 casos de plan de cuidados, con un único evaluador automático (Qwen3-14B) en estos últimos.
- Requisitos de versión estrictos: transformers >= 5.5.0 y peft >= 0.15.0 (entrenado con 0.22.0); versiones anteriores pueden fallar en la carga del wrapper multimodal.
- Repositorio pequeño y reciente (34 descargas, 1 like, actualizado en diciembre de 2026), sin validación comunitaria amplia.
- Restricciones de acceso: el modelo base google/medgemma-2-E4B-it es gated, por lo que hay que aceptar los términos antes de descargar.

## Enlaces
- Hugging Face: https://huggingface.co/clintbailo94/FlorenceNM-4B-1.1
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Informe técnico (PDF): https://nursemate.co.uk/papers/florence-nm-4b-technical-report.pdf
- Sitio del autor: https://nursemate.co.uk
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
