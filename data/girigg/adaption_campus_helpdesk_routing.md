# girigg/adaption_campus_helpdesk_routing

## Resumen

`girigg/adaption_campus_helpdesk_routing` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`. Lo desarrolla el usuario girigg utilizando AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (0,2 GB) que debe cargarse junto al modelo base de 46,7B parámetros para funcionar.

El adaptador está especializado en el enrutamiento de consultas de un helpdesk universitario (campus helpdesk routing), con un dataset de 19.845 filas en el que predomina el dominio academic-education (53%). El objetivo es que el modelo clasifique o dirija consultas de usuarios hacia el departamento o flujo adecuado dentro de un servicio de soporte académico.

Es relevante como ejemplo del ecosistema de adaptadores de bajo coste sobre modelos abiertos grandes: permite especializar un Mixtral de 8x7B sin reentrenar el modelo completo, con hiperparámetros documentados (LoRA r=64, alpha=128, 5 épocas) y una evaluación de win rate frente al modelo base del 83% en el dominio académico. La información pública disponible es muy limitada: no hay pipeline declarado, cero descargas y la model card solo aporta métricas parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46,7B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | No disponible para el adaptador; el base Mixtral activa ~12,9B por token (dato del modelo base, no confirmado en la ficha) |
| Longitud de contexto | No disponible (heredada del base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT (supervised fine-tuning) en formato chat sobre el modelo base Mixtral-8x7B-Instruct-v0.1, un transformer con arquitectura mixture-of-experts. Los módulos LoRA se aplican a las proyecciones de atención q_proj, k_proj, v_proj y o_proj, con rango r=64, alpha=128, dropout 0,05 y learning rate 1e-4 con scheduler cosine, warmup ratio 0,05 y weight decay 0,05. Se entrenan 5 épocas con batch size máximo y 5 evaluaciones intermedias.

El dataset de entrenamiento consta de 19.845 filas adaptadas, con una distribución de dominios muy sesgada hacia academic-education (53%), seguida de how-to (7%), transportation (7%), code (5%), governance (5%), personal-finance (5%), medical (3%), science (3%), math (2%), culture (2%), history (2%), corporate-business (2%), writing-editing-communication (2%) y language (1%). No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación principal es el uso de AutoScientist para automatizar la búsqueda de hiperparámetros y el entrenamiento del adaptador.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Mixtral-8x7B-Instruct.
- Clasificación y enrutamiento de consultas de helpdesk académico (dominio principal del adaptador).
- Razonamiento y respuesta en dominios secundarios presentes en el dataset (transporte, finanzas personales, código, gobernanza).
- Soporte de tool calling y function calling: no disponible en la información (depende del modelo base, no documentado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Enrutamiento de tickets en un helpdesk universitario: el adaptador clasifica consultas de estudiantes y las dirige al departamento correcto (matrícula, becas, transporte, biblioteca) aprovechando el entrenamiento específico en academic-education.
- Asistente de primer nivel para servicios de campus: responde preguntas frecuentes sobre trámites académicos y escala las consultas complejas a un agente humano, usando el modelo base para generar respuestas y el adaptador para la clasificación.
- Triaje de correos y formularios de soporte: procesa mensajes entrantes en inglés y asigna etiquetas de dominio (academic-education, personal-finance, transportation) para priorizar y distribuir la carga de trabajo.
- Prototipado rápido de clasificadores de dominio: sirve como punto de partida para equipos que quieran especializar Mixtral en su propio helpdesk sin reentrenar el modelo completo, gracias a que el adaptador pesa solo 0,2 GB.
- Investigación sobre fine-tuning eficiente: ejemplo reproducible de entrenamiento LoRA con AutoScientist, útil para comparar hiperparámetros y curvas de entrenamiento en modelos MoE grandes.
- Generación de respuestas asistidas en dominios auxiliares: para consultas de how-to, código o finanzas personales, el adaptador conserva parte de la distribución del dataset y puede generar respuestas orientativas antes de derivar.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| academic-education | 83% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica reportada es el win rate del 83% en el dominio academic-education sobre un conjunto de test held-out y un test específico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB, pero requiere cargar el modelo base Mixtral-8x7B (46,7B parámetros). En FP16 se necesitan aproximadamente 90-95 GB de VRAM; en cuantización de 4 bits, alrededor de 25-30 GB.
- GPU recomendadas: A100 80GB (una o varias), H100 80GB, o configuraciones multi-GPU con 2x A100 40GB en cuantización.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP16; con cuantización agresiva (4 bits) podría ser ajustado pero no está documentado ni validado para este adaptador.
- Opciones de despliegue: transformers + peft (con merge_and_unload para fusionar el adaptador), vLLM y TGI tras fusionar los pesos; llama.cpp y Ollama solo si se convierte el modelo fusionado a GGUF, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_campus_helpdesk_routing (este) | 46,7B base + LoRA | No disponible | other | Hugging Face, 0 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B (MoE, ~12,9B activos) | 32K (dato del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA genéricos sobre Mixtral | 46,7B base + LoRA | Heredado del base | Variable | Hugging Face, comunidad |

La comparativa directa con alternativas especializadas en helpdesk no está disponible. Frente al modelo base, este adaptador mejora el win rate en academic-education (83%) a costa de un sesgo fuerte hacia ese dominio. La licencia "other" del adaptador es más restrictiva que la Apache 2.0 del base, lo que debe verificarse antes de uso comercial.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 53% del dataset es academic-education, por lo que el adaptador puede degradar el rendimiento en otros dominios respecto al modelo base.
- Riesgo de alucinación: al ser un adaptador SFT sin etapas documentadas de RLHF o DPO, no hay garantías de alineación ni de veracidad en las respuestas.
- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar las condiciones antes de cualquier uso comercial o en producción.
- Documentación insuficiente: no hay pipeline declarado, ni datos de contexto, ni benchmarks estándar, ni información sobre cuantización o latencia.
- Cero descargas y fecha de creación futura (2026-12-10): el artefacto es muy reciente y no ha sido validado por la comunidad.
- El adaptador debe fusionarse con el base para un rendimiento óptimo; su uso sin merge añade latencia y complejidad de despliegue.
- No se documenta el tratamiento de datos personales en el dataset de helpdesk, lo que supone un riesgo de privacidad si se usa con datos reales de estudiantes.

## Enlaces

- Hugging Face: https://huggingface.co/girigg/adaption_campus_helpdesk_routing
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
- PEFT (librería): https://github.com/huggingface/peft
