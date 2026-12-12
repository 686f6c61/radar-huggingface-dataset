# heyfelix/qwen4-35b-a3b-chem-career-advisor

## Resumen

Qwen4-35B-A3B Chemical Industry Career Advisor es un adaptador LoRA de tipo PEFT especializado en orientación profesional, negociación salarial y búsqueda de empleo dentro del sector químico y de materiales, con especial énfasis en el mercado laboral chino. Lo desarrolla el usuario heyfelix sobre el modelo base Qwen4-35B-A3B de Alibaba Qwen, un transformer MoE con 35B parámetros totales y 3B activos por token, que combina atención completa y atención lineal (Gated Delta Net). El adaptador se ha entrenado mediante SFT sobre la variante GGUF cuantizada UD-Q4_K_XL empaquetada por Unsloth.

El problema que aborda es la baja especificidad de los LLM de propósito general al asesorar sobre carreras en la industria química: los consejos genéricos ignoran mecánicas reales del sector como los turnos rotativos (四班两倒), la diferencia entre beneficios ocultos en empresas estatales y bonificaciones cíclicas en el sector privado, o la cuantificación de logros en currículums bajo acuerdos de confidencialidad. El adaptador adopta la voz de un cazatalentos sénior con más de 15 años de experiencia en el sector.

Es relevante por su enfoque vertical muy concreto y por publicar artefactos completos (adaptador PEFT, adaptador LoRA en GGUF para llama.cpp y registros de evaluación antes/después), lo que facilita su reproducción y auditoría. El repositorio es pequeño (0,1 GB) y el adaptador tiene 20.152.320 parámetros entrenables según los safetensors publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B con atención híbrida (completa + lineal / Gated Delta Net) |
| Parametros totales | 20.152.320 (adaptador LoRA); modelo base: 35B totales |
| Parametros activos | 3B por token en el modelo base (MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (max_seq_length); contexto del modelo base: no disponible |
| Tipos de cuantizacion | Base en GGUF UD-Q4_K_XL; adaptador LoRA en f16 GGUF (40,3 MB) y safetensors PEFT |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (gguf/Qwen4-35B-A3B-GGUF-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=16, lora_alpha=16, lora_dropout=0 y bias="none", aplicado sobre los módulos q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z y out_proj, cubriendo tanto las capas de atención completa como las de atención lineal del modelo base. El entrenamiento se realizó sobre el checkpoint GGUF empaquetado de Unsloth (UD-Q4_K_XL, gguf_packed=True, offload_layers="auto"), con enmascaramiento de pérdida restringido a las respuestas del asistente mediante train_on_responses_only y las etiquetas de chat im_start.

El conjunto de entrenamiento contiene 214 conversaciones: 81 diálogos propios de alta densidad sobre orientación profesional química (subidos 2× para anclar la persona y la estructura), más 52 muestras chinas de carrera, entorno laboral y evaluación de currículums filtradas de los datasets abiertos zhangjun640/Chinese_interview_large y pandalla/datatager_llm_resume_scoring. La validación usa 12 conversaciones reservadas (9 del dominio químico y 3 generales) y existe un benchmark independiente de 10 prompts (eval_01 a eval_10) excluidos estrictamente del entrenamiento. Los hiperparámetros incluyen 2 épocas, learning rate 1,5e-4 con schedule coseno y warmup del 10 %, optimizador adamw_8bit, weight_decay 0,01, batch efectivo de 4 y seed 3407.

## Capacidades

- Planificación de trayectoria por subsector: petroquímica y química del carbón (Sinopec, PetroChina, Wanhua Chemical, Hengli, Rongsheng, Satellite Chemical), química fina y de especialidades, materiales para nuevas energías (electrolitos de litio, precursores, cátodos, baterías de estado sólido, hidrógeno verde), materiales semiconductores (fotorresinas, químicos húmedos electrónicos, gases especiales, CMP), CDMO/farmacoquímica, EPC e institutos de diseño (SEI, Chengda, East China, Tianchen) y multinacionales (BASF, Dow, DuPont, Covestro, Evonik, Air Liquide, SABIC).
- Modelado de compensación total y negociación salarial: desglose de retribución en empresas estatales (base + rendimiento + seis seguros y dos fondos + subsidios de vivienda y turnos), en empresas privadas líderes (bonificaciones ligadas a beneficios, ESOP bajo ciclicidad) y en multinacionales (base + paga 13 + STI + ESPP + banda salarial global).
- Guiones de negociación reutilizables para contrarrestar ofertas a la baja, gestionar solicitudes de extractos bancarios o registros fiscales previos a la oferta, aprovechar ofertas competidoras, negociar paquetes de incorporación, reubicación o expatriación, y auditar cláusulas de no competencia y trampas en cartas de oferta.
- Dominio de roles y certificaciones: hoja de ruta de competencias para ingeniería de proceso (PFD/P&ID, Aspen Plus/HYSYS, commissioning), I+D (formulación, DOE, scale-up), EHS (PSM, HAZOP, LOPA, SIL), TS&D, venta técnica, equipos/DCS y cadena de suministro; comparativas del Registered Chemical Engineer (注化), Registered Safety Engineer (注安) y PMP; salida del trabajo por turnos y resiliencia a partir de los 35 años.
- Cuantificación de currículums compatible con NDA: principios de redacción y reescritura en formato STAR para proyectos confidenciales de síntesis, formulación y modificación de procesos, sustituyendo ratios, catalizadores y nombres de clientes por metodologías defendibles (FTIR, DSC, GC-MS, DOE) e impacto cuantificado (mejora de rendimiento, ahorro energético, reducción de coste por tonelada, tasa de aprobación por lote).
- Conversación multi-turno en chino e inglés con terminología global de multinacionales.
- No se documenta soporte de tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Orientación profesional individual para ingenieros químicos junior: el adaptador puede comparar trayectorias entre una empresa estatal petroquímica y una multinacional, explicando el impacto de los turnos rotativos y los beneficios ocultos, gracias a su conocimiento específico de los esquemas retributivos del sector.
- Preparación de negociaciones salariales: el modelo genera guiones listos para usar que cubren la contraoferta ante una propuesta a la baja y la gestión de solicitudes de extractos bancarios previas a la oferta, adecuados para procesos de selección en empresas privadas y multinacionales chinas.
- Reescritura de currículums bajo NDA: un ingeniero de I+D puede transformar descripciones confidenciales de proyectos de síntesis en logros cuantificados en formato STAR, sustituyendo compuestos y clientes por metodologías analíticas y métricas de impacto.
- Asesoramiento sobre certificaciones profesionales: el modelo compara el retorno de inversión de la certificación de ingeniero químico registrado frente a la de ingeniero de seguridad registrado, ayudando a decidir qué credencial perseguir según el subsector y el nivel de estudios.
- Planificación de transiciones de carrera a partir de los 35 años: consultas sobre cómo salir del trabajo por turnos, pivotar de ingeniería de proceso a EHS o venta técnica, o cambiar de química del carbón a materiales para nuevas energías.
- Soporte a consultoras de recolocación y headhunting: el adaptador puede integrarse en un asistente conversacional que responda preguntas frecuentes de candidatos del sector químico con terminología y marcos retributivos reales, desplegado mediante llama.cpp con el adaptador LoRA en GGUF.
- Formación interna de RR. HH. en empresas químicas: simulación de conversaciones de negociación con candidatos para entrenar a reclutadores en la estructura de compensación total del sector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye registros de evaluación antes/después (eval/eval_before.json, eval/eval_after.json) y métricas de entrenamiento (eval/train_metrics.json) sobre 10 prompts reservados, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 40,3 MB en GGUF f16 y el repositorio completo 0,1 GB; el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B, no el adaptador.
- Con cuantización UD-Q4_K_XL (la usada en el entrenamiento), un modelo MoE de 35B totales requiere aproximadamente 20-22 GB de VRAM o memoria unificada para los pesos, más overhead de contexto; no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo base cuantizado a 4 bits podría caber en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) o en Apple Silicon con memoria unificada suficiente, aunque esto es una estimación y no un dato publicado.
- Opciones de despliegue: llama.cpp con el adaptador LoRA GGUF incluido (etiqueta llama-cpp), y PEFT/Unsloth para cargar el adaptador safetensors sobre el modelo base; otras opciones como vLLM, TGI u Ollama no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Chem Career Advisor (este) | 35B totales / 3B activos (base); adaptador LoRA de 20,2M | 2048 en entrenamiento | Carrera y salario en industria química, zh/en | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Propósito general | No disponible en la información | Hugging Face |
| Adaptadores LoRA de carrera genéricos en chino | Variable | Variable | Carrera general, sin dominio químico | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (81 diálogos propios más 52 muestras externas), lo que limita la cobertura y aumenta el riesgo de sobreajuste a la persona y estructura de los ejemplos; el propio autor indica que los diálogos se subieron 2× para anclar el estilo.
- El conocimiento está centrado en el mercado laboral chino; aunque incorpora terminología de multinacionales, puede ofrecer orientación menos precisa para otros mercados.
- Riesgo de alucinación en cifras salariales concretas, bandas retributivas y datos de empresas: el modelo puede generar números plausibles pero no verificados, por lo que cualquier cifra debe contrastarse con fuentes reales.
- El contexto de entrenamiento es de solo 2048 tokens, insuficiente para conversaciones muy largas o documentos extensos.
- Solo soporta chino e inglés; no se documentan capacidades multilingües adicionales.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines automatizados.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Qwen4-35B-A3B, cuyas condiciones deben verificarse por separado.
- El modelo no sustituye asesoramiento profesional verificado: las recomendaciones sobre no competencia, cláusulas contractuales o salud laboral deben validarse con un asesor legal o de RR. HH.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyfelix/qwen4-35b-a3b-chem-career-advisor
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset zhangjun640/Chinese_interview_large: https://huggingface.co/datasets/zhangjun640/Chinese_interview_large
- Dataset pandalla/datatager_llm_resume_scoring: https://huggingface.co/datasets/pandalla/datatager_llm_resume_scoring
