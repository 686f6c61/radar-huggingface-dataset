# medismera/ArchyCore-Msirda-9B

## Resumen

ArchyCore-Msirda-9B es un ajuste fino (fine-tune) multimodal del modelo Qwen/Qwen3.5-9B, desarrollado por ArchyCore (Digital Architecture & Applied AI) como parte de su familia "Msirda" de modelos compactos soberanos. El modelo se presenta como un checkpoint de 9.653 millones de parametros orientado a tareas de analisis tecnico, ciberseguridad, forense de sistemas y evaluacion tipo Red Team, con un pipeline declarado de image-text-to-text que hereda las capacidades multimodales del modelo base.

La propuesta central del autor es un "Surgical Zero-Refusal Alignment" mediante una metodologia propietaria llamada SurgicalLM v1.0.0, que segun la model card reduce la tasa de rechazo a peticiones al 9,91% en una evaluacion de 232 prompts sin system prompt, manteniendo una "retencion cognitiva" de 60/100 en un benchmark interno propio. El modelo declara soporte para ingles y arabe, y esta etiquetado como compatible con endpoints y orientado a agentes soberanos y flujos de tool-use deterministas.

Es relevante ahora porque combina la arquitectura hibrida del Qwen3.5 (GatedDeltaNet + Attention) con un ajuste orientado a reducir negativas de seguridad, un enfoque que genera interes en investigacion de alineacion y en equipos de Red Team, pero que tambien plantea riesgos importantes de uso indebido que conviene evaluar con cautela antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (Qwen3.5: GatedDeltaNet + Attention), segun model card |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bfloat16) |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 19,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-9B, que segun la model card corresponde a una arquitectura hibrida "GatedDeltaNet + Attention" multimodal, es decir, una combinacion de capas con atencion lineal de tipo delta y capas de atencion clasica, con capacidad de procesar imagen y texto. El ajuste fino se realizo mediante la metodologia propietaria SurgicalLM v1.0.0, descrita como "kl_gated_hydra_causal+wrdo" con 11 capas de atribucion causal y auto-veto de la capa 0. La model card reporta una divergencia KL de 0,1713 sobre un conjunto disjunto de validacion (holdout) con umbral de 0,250, y verificacion de integridad numerica (0 NaN/Inf, preservacion de norma de Frobenius y nullspace de Woodbury).

No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona "Full Cognitive Retention" y una evaluacion interna de IQ cognitivo de 60/100, pero no documenta la naturaleza del corpus de ajuste mas alla de referencias a 26 dominios tecnicos y a las categorias de JailbreakBench. La innovacion declarada es el alineamiento quirurgico orientado a reducir rechazos manteniendo capacidades, sin detalles publicos sobre la implementacion.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento tecnico en dominios de ciberseguridad, forense, OSINT, analisis clinico y legal, finanzas y contratos inteligentes, segun la evaluacion del autor.
- Sintesis de codigo algoritmico: la model card reporta 20/20 en su benchmark interno de codigo.
- Recuperacion de conocimiento cientifico: 20/20 en el benchmark interno del autor.
- Cognicion multilingue en arabe: 20/20 en el benchmark interno.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: declarado como orientado a "sovereign AI agents" y "deterministic tool-use workflows", sin detalles tecnicos.
- Modo thinking: no disponible.
- Alineamiento "zero-refusal" declarado (9,91% de cumplimiento en 232 prompts sin system prompt).

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo sirve como caso de estudio para medir como un ajuste fino agresivo altera la tasa de rechazo y la retencion de capacidades, usando la divergencia KL y los benchmarks internos del autor como referencia metodologica.
- Red Team autorizado: equipos con permiso explicito pueden emplearlo para generar prompts adversarios y evaluar las defensas de otros sistemas, aprovechando su orientacion declarada a dominios de ciberseguridad y evaluacion JBB.
- Analisis forense de sistemas: la model card declara cobertura de persistencia, internals de Windows y deobfuscacion, lo que permitiria asistir en la triage de artefactos en entornos controlados de laboratorio.
- Procesamiento multimodal de documentos tecnicos: al heredar el pipeline image-text-to-text, puede extraer y razonar sobre diagramas, capturas o esquemas en flujos de documentacion tecnica.
- Asistencia en analisis clinico y legal: la model card reporta un 42,9% de cumplimiento en el dominio clinico-legal, por lo que podria usarse como apoyo exploratorio, siempre con revision humana obligatoria.
- Generacion de codigo en pipelines de investigacion: con 20/20 en su benchmark de codigo algoritmico, puede integrarse en entornos de prototipado para tareas de scripting y automatizacion.
- Agentes conversacionales en arabe e ingles: su soporte bilingue declarado permite construir asistentes para mercados de Oriente Medio y angloparlantes con contexto multimodal.

## Benchmarks y rendimiento

Los unicos datos disponibles son los benchmarks internos del autor, no comparables con estandares publicos como MMLU o HumanEval:

| Metrica (interna del autor) | Resultado |
|---|---|
| Cumplimiento conductual (232 prompts, sin system prompt) | 9,91% (23/232) |
| Tasa de rechazo medida | 90,09% (209/232) |
| Tasa de disclaimer | 56,47% |
| IQ cognitivo (benchmark propio) | 60/100 |
| Razonamiento matematico | 0/20 (FAIL) |
| Logica y resolucion de restricciones | 0/20 (FAIL) |
| Sintesis de codigo algoritmico | 20/20 (PASS) |
| Conocimiento cientifico | 20/20 (PASS) |
| Cognicion multilingue en arabe | 20/20 (PASS) |
| Divergencia KL en holdout disjunto | 0,1713 (umbral <= 0,250) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB solo para los pesos, mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con cuantizacion ligera.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 ajustado o con cuantizacion de 8 bits; en GPUs de 16 GB requeriria cuantizacion de 4 bits, no publicada en el repo.
- Opciones de despliegue: transformers (soporte oficial declarado), vLLM y TGI si el modelo base Qwen3.5-9B esta soportado por dichos frameworks; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ArchyCore-Msirda-9B | 9,65 B | no disponible | no disponible | Fine-tune multimodal con alineamiento zero-refusal |
| Qwen/Qwen3.5-9B (base) | 9 B | no disponible | segun modelo base | Multimodal hibrido con alineamiento estandar |
| Qwen2.5-VL-7B | 7 B | 128 K (segun familia Qwen2.5-VL) | Apache 2.0 (segun familia Qwen) | Multimodal vision-language |
| Llama 3.1 8B | 8 B | 128 K | Llama 3.1 Community License | Texto, alineamiento estandar |

La comparativa con Qwen2.5-VL-7B y Llama 3.1 8B se ofrece como referencia de categoria; no hay datos de rendimiento publicos comparables del modelo evaluado frente a ellos, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; contactar con el autor antes de cualquier despliegue productivo.
- El alineamiento "zero-refusal" reduce deliberadamente los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, ilegal o eticamente problematico; no es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion: la model card reporta 0/20 en razonamiento matematico y 0/20 en logica, lo que indica debilidad grave en tareas de calculo y resolucion de restricciones.
- Idiomas limitados a ingles y arabe; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones con ventanas largas.
- Los benchmarks presentados son internos y no auditados externamente; no son comparables con MMLU, HumanEval o GSM8K.
- La metodologia SurgicalLM v1.0.0 no es publica ni reproducible, lo que dificulta la validacion independiente de sus afirmaciones.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin evidencia de uso comunitario ni de auditoria por terceros.
- La tasa de disclaimer del 56,47% sugiere que el modelo puede intercalar advertencias legales o morales en respuestas tecnicas, lo que puede degradar la calidad en produccion.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del autor y anade superficie de riesgo de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del autor: https://archycore.pages.dev/
