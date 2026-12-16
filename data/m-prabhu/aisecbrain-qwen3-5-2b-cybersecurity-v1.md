# m-prabhu/aisecbrain-qwen3.5-2b-cybersecurity-v1

## Resumen

AI Sec Brain v1 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-2B para responder preguntas de ciberseguridad defensiva con respuestas fundamentadas en fuentes. Lo publica el usuario m-prabhu en Hugging Face y ha sido entrenado con la herramienta AutoScientist de Adaption sobre un conjunto de datos propio de 41.880 filas de pregunta y respuesta (AI Sec Brain Cybersecurity Dataset v1). El adaptador no modifica el modelo base, sino que se carga encima de él mediante la librería peft.

El modelo está especializado en explicar marcos y conceptos de ciberseguridad: MITRE ATT&CK, MITRE ATLAS, D3FEND, SPARTA, CAPEC, CWE, registros CVE seleccionados y diversos proyectos del Center for Threat-Informed Defense. Su uso previsto es el de asistente de preguntas y respuestas para formación de analistas y exploración de flujos de trabajo, no como agente de programación ni de uso de herramientas.

Es relevante porque demuestra un patrón de especialización de bajo coste: adaptar un modelo de 2.000 millones de parámetros mediante LoRA (rango 32) para un dominio técnico concreto, con licencia Apache 2.0 y pesos distribuidos como adaptador separado del base. El contexto máximo no está indicado en la información disponible y depende del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForConditionalGeneration), adaptador LoRA sobre el modelo base |
| Parametros totales | 2B en el modelo base; el adaptador LoRA no declara su recuento de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en precisión de entrenamiento; el base admite las cuantizaciones de Qwen3.5-2B) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (peft_type=LORA, task_type=CAUSAL_LM) sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=32, alpha=64 y dropout de 0,05, aplicado sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen/Qwen3.5-2B. El entrenamiento es de ajuste supervisado por instrucciones (SFT) con pares prompt/completion, sin columna de traza de razonamiento. Los hiperparámetros finales son 3 épocas, tasa de aprendizaje 2e-4, scheduler coseno, warmup_ratio 0,05, weight_decay 0,01 y train_on_inputs=False. La ejecución de AutoScientist (ID 6129ddd3-3aaa-40e3-832b-398f55cd54c0) terminó con estado succeeded, con una mejor tasa de victoria interna de 0,9063 tras 2 de 5 iteraciones y un objetivo de 0,80.

El conjunto de entrenamiento son 41.880 filas únicas de pregunta y respuesta fundamentadas, que cubren MITRE ATLAS (snapshot 2026.11), ATT&CK (20.1), D3FEND (1.6.0), CAPEC (3.9), CWE (5.0), una instantánea de CVE del 16 de diciembre de 2026, Engage, SPARTA, CAR y proyectos CTID como TIE, Attack Flow, Top ATT&CK, Mappings Explorer, Sightings, DIWA, SMAP, Cloud Analytics, Summiting the Pyramid, Defending OT, Insider Threat KB y Fight Fraud Framework. No se menciona RLHF ni DPO; el ajuste es exclusivamente SFT.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas de ciberseguridad defensiva.
- Explicacion de marcos y taxonomias: tecnicas y subtécnicas de MITRE ATT&CK, tacticas y técnicas de ATLAS, mitigaciones de D3FEND, patrones de ataque de CAPEC, debilidades de CWE y registros CVE seleccionados.
- Respuestas fundamentadas en fuentes, con identificadores y conceptos extraidos del conjunto de entrenamiento.
- Soporte de conversacion mediante plantilla de chat del modelo base (apply_chat_template).
- No es un agente de uso de herramientas (tool calling) ni de programación: la model card lo define explicitamente como especialista de Q&A.
- Capacidad multilingue limitada al inglés.
- No se declaran capacidades de vision, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Formacion de analistas SOC: el modelo responde consultas sobre técnicas ATT&CK y sus subtécnicas, lo que permite construir un asistente interno que explique nomenclatura y relaciones entre técnicas sin depender de documentación externa.
- Consulta de mitigaciones y detecciones: dado un identificador de técnica o debilidad, el modelo puede devolver las mitigaciones D3FEND asociadas y controles de detección, útil en fases de diseño de reglas y controles.
- Enriquecimiento de informes de incidentes: con identificadores CWE, CAPEC o CVE del conjunto de entrenamiento, el adaptador puede redactar explicaciones técnicas de contexto para informes internos, siempre con verificación posterior contra fuentes vivas.
- Soporte a equipos de threat intelligence: explicación de técnicas ATLAS y proyectos CTID (Attack Flow, TIE, Sightings) para alinear terminología entre equipos de seguridad y de IA.
- Base para un asistente de documentación interna: integrado en un chat corporativo con RAG adicional, el adaptador aporta el vocabulario y el estilo de respuesta del dominio mientras el sistema recupera documentos actualizados.
- Prototipado academico o de investigacion: por su tamano (base 2B más adaptador LoRA) y licencia Apache 2.0, sirve como punto de partida para experimentos de ajuste de dominio en ciberseguridad con recursos limitados.
- Evaluacion comparativa de adaptadores LoRA: el repositorio documenta hiperparámetros y métricas internas de AutoScientist, lo que lo hace util como referencia reproducible en estudios sobre especialización de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una métrica interna de AutoScientist (best_win_rate=0,9063) que el propio autor advierte que no es una evaluación independiente sobre datos reservados. Se menciona una prueba de humo en CPU para el adaptador de 2B, sin números de rendimiento publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 2.000 millones de parámetros. En bfloat16 o float16 se estiman en torno a 4-5 GB de VRAM; en cuantizaciones de 8 bits, aproximadamente 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB. El adaptador LoRA anade una cantidad pequena de memoria adicional.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16 (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4). Para cuantizaciones de 4 bits puede ejecutarse en GPU consumer de 4-6 GB.
- Cabe en GPU consumer: sí, en la mayoria de GPU modernas con 6 GB o más en bfloat16, y en GPU de 4 GB con cuantizacion.
- Opciones de despliegue: la model card solo documenta carga con transformers y peft (AutoModelForImageTextToText + PeftModel). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un base multimodal, la compatibilidad con esos motores no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que la generación en CPU funciona para pruebas locales pero es más lenta.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de ciberseguridad ni con adaptadores LoRA equivalentes. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B (Apache 2.0, 2B parámetros, inglés) es el punto de comparación natural, pero no se han aportado métricas comparativas.

## Limitaciones y advertencias

- El conocimiento está congelado en las instantáneas del conjunto de datos (ATLAS 2026.11, ATT&CK 20.1, D3FEND 1.6.0, CAPEC 3.9, CWE 5.0, CVE del 16 de diciembre de 2026 y snapshots CTID); versiones posteriores no están cubiertas.
- Aunque se entrenó con SFT sobre QA fundamentado, puede producir identificadores, recuentos o hechos incorrectos o alucinados fuera de la distribución de entrenamiento; se recomienda verificar identificadores críticos contra fuentes autoritativas en vivo.
- Solo inglés.
- La tasa de victoria de AutoScientist es una métrica interna del proceso de entrenamiento, no una evaluación independiente sobre datos reservados; no hay benchmark independiente publicado.
- No debe usarse para explotación ofensiva, acciones ofensivas autónomas ni asesoramiento legal o profesional.
- No es un agente de programación ni de uso de herramientas; no se debe esperar tool calling.
- La carga con AutoModelForCausalLM omite silenciosamente las claves del adaptador LoRA; es necesario usar AutoModelForImageTextToText, según advierte la model card.
- Los datos de entrenamiento tienen términos de licencia mixtos de fuentes upstream; el uso comercial debe revisar ATTRIBUTIONS.md. Ninguna organización upstream (MITRE, Aerospace Corporation, CTID, CNA) respalda este modelo.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia pública de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-prabhu/aisecbrain-qwen3.5-2b-cybersecurity-v1
- Modelo en Kaggle: https://www.kaggle.com/models/mprabhu/aisecbrain-qwen3-5-2b-cybersecurity-v1/pyTorch/lora-adapte
- Dataset en Hugging Face: https://huggingface.co/datasets/m-prabhu/aisecbrain-cybersecurity-v1
- Dataset en Kaggle: https://www.kaggle.com/datasets/mprabhu/aisecbrain-cybersecurity-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
