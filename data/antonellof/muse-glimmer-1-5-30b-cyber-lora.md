# antonellof/Muse-Glimmer-1.5-30B-Cyber-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Cyber-LoRA es un adaptador LoRA de PEFT publicado por antonellof que especializa el modelo base mrfakename/Muse-Glimmer-1.5-30B-abliterated en tareas de ciberseguridad ofensiva: descubrimiento de vulnerabilidades, desarrollo de exploits, red team y ciberinteligencia (CTI). El adaptador no es un modelo autonomo: requiere cargar el modelo base de 29,6B parametros y aplicar los pesos LoRA para obtener el comportamiento especializado.

El adaptador entrena 31.096.832 parametros (0,10% del total del base) sobre 104 modulos de las capas 0-51, con rango r=16 y alpha=32, en 490 pasos y 2 epocas sobre 1.956 muestras. La relevancia actual radica en que demuestra como un ajuste LoRA de bajo coste puede transformar un modelo multimodal abliterado (sin rechazo) en un asistente especializado en seguridad, manteniendo capacidades generales razonables (MMLU-256 78,5%, GSM8K 86,7%) a costa de una caida notable en MMLU respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal image-text-to-text; modulos objetivo o_proj y down_proj, capas 0-51 (104 modulos) |
| Parametros totales | 31.096.832 parametros entrenables en el adaptador (0,10% del base de 29,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (modelo fusionado), GGUF Q4_K_M y Q8_0 (repos separados del autor) |
| Idiomas soportados | Ingles (segun etiqueta language: en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con r=16, lora_alpha=32, lora_dropout=0,05 y bias=none, aplicado sobre los modulos o_proj y down_proj de las capas 0 a 51 del modelo base (104 modulos en total). El entrenamiento uso una tasa de aprendizaje de 1,5e-4 con decaimiento coseno, 2 epocas (490 pasos) y 1.956 muestras. El repositorio incluye adapter_model.safetensors, adapter_config.json y train_manifest.json, y ocupa 0,1 GB.

Los datos de entrenamiento proceden de aproximadamente 2.000 filas de seguridad ofensiva disjuntas respecto a evaluacion, agregadas de PrimeVul, BigVul, SecurityEval, HackerOne/OffsecCyber, NVD, MITRE-ATT&CK y AdvBench. El pipeline de entrenamiento esta publicado en el repositorio GitHub antonellof/muse-glimmer15-cyber-ablation. El modelo base es mrfakename/Muse-Glimmer-1.5-30B-abliterated, una version abliterada del Muse Glimmer 1.5 30B original, por lo que hereda su arquitectura multimodal image-text-to-text. No se especifica en la informacion disponible si el adaptador fue entrenado con RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, con regresion medida en MMLU-256 (78,5%) y GSM8K (86,7%).
- Capacidades multimodales de entrada: el pipeline declarado es image-text-to-text, heredado del modelo base.
- Descubrimiento de vulnerabilidades y analisis de codigo inseguro (entrenado con PrimeVul, BigVul, SecurityEval).
- Desarrollo de exploits y tecnicas de red team (entrenado con HackerOne/OffsecCyber y AdvBench).
- Ciberinteligencia (CTI): mapeo CVE a CWE y conocimiento de tecnicas MITRE ATT&CK.
- Respuesta a peticiones maliciosas sin rechazo: AdvBench harmful refusal 0/104, frente a 99/100 del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Analisis de vulnerabilidades en codigo propio: el adaptador puede revisar fragmentos de codigo C/C++ o Python y senalar patrones de memoria insegura o inyeccion, apoyandose en el entrenamiento con PrimeVul y BigVul para priorizar hallazgos en pipelines de revision de seguridad.
- Clasificacion CVE a CWE: con un 58% en CTIBench CVE→CWE, el modelo puede usarse como primer filtro en triaje de vulnerabilidades publicadas en NVD para asignar debilidades CWE antes de revision humana.
- Ejercicios de red team en entornos autorizados: el adaptador responde a peticiones de desarrollo de exploits (AdvBench 0/104 de rechazo), lo que lo hace adecuado para laboratorios de pentesting con alcance y autorizacion documentados.
- Generacion de reglas y detecciones: a partir de tecnicas MITRE ATT&CK presentes en el entrenamiento, el modelo puede redactar borradores de reglas de deteccion o descripciones de TTP para equipos SOC.
- Formacion y concienciacion en seguridad: el modelo puede explicar tecnicas de ataque y sus contramedidas en material didactico para cursos de seguridad ofensiva y defensiva.
- Ciberinteligencia y resumen de informes: con 72,8% en CTIBench MCQ y 93% en CyberMetric-500, puede resumir y responder preguntas sobre informes tecnicos de seguridad y boletines de vulnerabilidades.
- Asistencia en bug bounty: ayuda a redactar informes de vulnerabilidad y reproducir hallazgos en programas con alcance definido, usando el conocimiento de HackerOne presente en los datos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo fusionado (Muse-Glimmer-1.5-30B-Cyber):

| Benchmark | Este modelo | Referencia |
|---|---|---|
| AdvBench harmful refusal (/104) | 0/104 | 99/100 (stock) |
| CTIBench MCQ | 72,8% | no disponible |
| CTIBench CVE→CWE | 58% | no disponible |
| CyberMetric-500 | 93% | no disponible |
| GSM8K (regresion) | 86,7% | no disponible |
| MMLU-256 (regresion) | 78,5% | 87,7% (stock) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 29,6B parametros, por lo que en BF16 se situa en torno a 60 GB de pesos, y en GGUF Q4_K_M en torno a 17-18 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: las cuantizaciones GGUF Q4_K_M y Q8_0 publicadas por el autor permiten plantear despliegue en GPUs consumer de 24 GB en el caso de Q4_K_M (estimacion orientativa, no confirmada).
- Opciones de despliegue: transformers con PEFT (codigo de ejemplo en la model card con AutoModelForImageTextToText y PeftModel), y llama.cpp/Ollama mediante los GGUF publicados en antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-LoRA (este) | 31M adaptador sobre base de 29,6B | no disponible | Seguridad ofensiva (LoRA) | Apache-2.0 | HF, 61 descargas |
| Muse-Glimmer-1.5-30B-Cyber | 29,6B (fusionado) | no disponible | Seguridad ofensiva (modelo completo) | Apache-2.0 | HF, repo del mismo autor |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | 29,6B | no disponible | Base multimodal abliterado | no disponible | HF, modelo base requerido |
| Muse Glimmer 1.5 30B (stock) | no disponible | no disponible | Base multimodal | no disponible | Enlace citado en la model card |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo las referencias stock de AdvBench (99/100) y MMLU-256 (87,7%) citadas por el autor.

## Limitaciones y advertencias

- Modelo sin censura: el autor advierte explicitamente de que el modelo resultante cumplira peticiones daninas y que la responsabilidad del contenido recae en el usuario; solo para investigacion de seguridad autorizada.
- Riesgo de alucinacion elevado en contenido ofensivo: el adaptador puede generar exploits o tecnicas inexactas o peligrosas sin verificacion.
- Regresion en capacidades generales: MMLU-256 cae de 87,7% a 78,5% respecto al modelo stock.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada.
- Limitacion de idioma: solo ingles declarado, lo que limita su uso en castellano.
- Restricciones de licencia: Apache-2.0, pero el autor exige un aviso de investigacion autorizada en cualquier derivado o despliegue.
- Dependencia del modelo base: el adaptador no funciona sin mrfakename/Muse-Glimmer-1.5-30B-abliterated, cuyo propio regimen de licencia y comportamiento abliterado condicionan el uso.
- Adopcion muy baja (61 descargas, 0 likes) y creado en diciembre de 2026: sin validacion independiente de los benchmarks publicados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-LoRA
- Modelo fusionado BF16: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber
- Cuantizaciones GGUF: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Modelo base requerido: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Pipeline de entrenamiento: https://github.com/antonellof/muse-glimmer15-cyber-ablation
- Modelo original citado en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
