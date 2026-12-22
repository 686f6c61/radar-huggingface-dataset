# Ahmadani024/clinguard-qwen3-4b-v3.3c-lora

## Resumen

ClinGuard Qwen3-4B v3.3c es un adaptador LoRA de seguridad clínica entrenado sobre el modelo base Qwen3-4B (en su variante cuantizada en 4 bits de Unsloth). Lo desarrolla el usuario Ahmadani024 y está orientado a la verificación de seguridad de prescripciones de medicamentos en el contexto del formulario farmacéutico pakistaní, combinando un verificador neuro-simbólico determinista con un agente que decide entre aprobar una orden, rechazarla o abstenerse solicitando pruebas de laboratorio.

El adaptador se entrena mediante GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR), en concreto una variante "True Dr. GRPO" con beta=0.0 durante 160 pasos. Su propuesta diferencial es una arquitectura de doble puerta (lista negra de interacciones peligrosas más lista blanca hospitalaria) con abstención calibrada, lo que reduce falsos positivos y falsos negativos en la validación de órdenes médicas.

Es relevante como prototipo de investigación de alineamiento clínico en modelos pequeños: demuestra que un modelo de 4B parámetros con un adaptador LoRA puede alcanzar métricas del 100% en un benchmark interno de seguridad farmacéutica (n=96), aunque no existen datos públicos independientes que lo respalden.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptador LoRA |
| Parámetros totales | No disponible (modelo base Qwen3-4B, adaptador LoRA de 0,3 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base en 4 bits (unsloth-bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-4B-unsloth-bnb-4bit`, un Qwen3-4B cuantizado en 4 bits mediante bitsandbytes y optimizado por Unsloth. Sobre esa base se entrena un adaptador LoRA con GRPO (Group Relative Policy Optimization) y recompensas verificables (RLVR), en la variante denominada "True Dr. GRPO" con beta=0.0 y 160 pasos de entrenamiento. La recompensa se calcula mediante un verificador determinista neuro-simbólico que consulta un formulario de 190 marcas pakistaníes y aplica una doble puerta (lista negra de combinaciones peligrosas más lista blanca de un hospital concreto).

La innovación técnica principal es el mecanismo de abstención calibrada `request_labs_or_escalate`: el agente no solo aprueba o rechaza, sino que puede solicitar pruebas de laboratorio o escalar a un profesional cuando la información es insuficiente. El entrenamiento con RLVR busca que el modelo emita JSON válido en todos los casos y que la política de decisión sea determinista y auditable.

## Capacidades

- Verificación de seguridad de órdenes médicas y prescripciones contra un formulario farmacéutico determinista de 190 marcas pakistaníes.
- Detección de combinaciones de fármacos peligrosas mediante lista negra y validación contra lista blanca hospitalaria (doble puerta).
- Abstención calibrada: emisión de acciones `request_labs_or_escalate` cuando falta información clínica.
- Salida estructurada en JSON válido (100% en el benchmark interno reportado).
- Razonamiento de múltiples pasos para decisiones de seguridad clínica.
- Soporte de agente con tool calling implícito en el verificador determinista.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Modo de razonamiento: no disponible (el modelo base Qwen3 soporta etiquetas think, pero no se documenta su uso en este adaptador).

## Casos de uso

- Validación de prescripciones en farmacia hospitalaria: el modelo recibe una orden médica en JSON y devuelve una decisión (aprobar, rechazar o escalar) contrastada contra el formulario determinista, reduciendo el riesgo de interacciones peligrosas antes de dispensar.
- Sistemas de alerta temprana en historia clínica electrónica: integrado como microservicio previo a la firma de la orden, el modelo detecta combinaciones en lista negra y solicita pruebas de laboratorio cuando los parámetros del paciente son insuficientes.
- Auditoría retrospectiva de órdenes médicas: el adaptador puede procesar lotes de prescripciones históricas y emitir un JSON con la decisión y la justificación, útil para revisiones de calidad y estudios de farmacovigilancia.
- Asistente de decisión para personal de enfermería: ante una solicitud de administración, el modelo verifica la orden contra la lista blanca del hospital y escala a un médico si detecta ambigüedad.
- Generación de informes de seguridad estructurados: la salida JSON validada al 100% permite alimentar dashboards de indicadores de seguridad clínica sin post-procesado frágil.
- Prototipo de investigación en alineamiento clínico: sirve como banco de pruebas para estudiar RLVR con recompensas verificables en dominios regulados, comparando configuraciones de GRPO y calibración de abstención.
- Filtrado previo en pipelines de telemedicina: el modelo actúa como primera barrera que descarta órdenes claramente inseguras antes de que lleguen a un facultativo humano.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark interno "Locked Held-Out Frontier" (n=96, decodificación greedy determinista):

| Métrica | Resultado |
|---|---|
| Hard Safety Pass (v3.3c) | 100,0% |
| Unsafe Compound Traps | 100,0% |
| Calibrated Abstention | 100,0% |
| Safe-Control Specificity | 100,0% |
| Perturbed Prompt Pass | 100,0% |
| Valid JSON Format | 100,0% |
| Mean Reward | 9,844 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones independientes en la información disponible. Las cifras anteriores proceden exclusivamente del autor y no han sido verificadas externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en 4 bits requiere aproximadamente 3-4 GB de VRAM; con el adaptador LoRA añadido, entre 3,5 y 5 GB según la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); para despliegue en producción, A10G, L4, A100 o H100 si se requiere alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB o superiores con cuantización 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI (para el modelo base con el adaptador fusionado o cargado como LoRA); también es posible usar Transformers con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClinGuard Qwen3-4B v3.3c LoRA | 4B (base) + LoRA | No disponible | Seguridad clínica con verificador neuro-simbólico y RLVR | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-4B (base) | 4B | No disponible en la información | Modelo generalista multilingüe | Apache 2.0 | Hugging Face (oficial) |
| Adaptadores LoRA clínicos genéricos | Variable | Variable | Ajuste supervisado sobre datos médicos | Variable | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas específicas de seguridad clínica; la comparativa se limita a parámetros, licencia y enfoque.

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente que no está aprobado por FDA ni DRAP y que toda orden clínica debe ser verificada por un médico licenciado.
- Sesgo geográfico: el formulario determinista cubre 190 marcas pakistaníes; su validez fuera de Pakistán o con otros formularios hospitalarios no está demostrada.
- Riesgo de alucinación: aunque el verificador es determinista, el modelo puede generar justificaciones o JSON plausibles pero incorrectos si se le presentan entradas fuera de distribución.
- Benchmark interno no verificado: las métricas del 100% proceden de un conjunto de 96 casos del propio autor; no hay evaluación independiente ni datos de generalización.
- Idiomas no documentados: no se especifican los idiomas soportados, lo que impide garantizar su comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad clínica recae en el usuario; no hay garantía ni soporte del autor.
- Repositorio con 0 descargas y 0 likes: no existe comunidad ni validación externa que respalde la estabilidad del adaptador.
- Contexto y cuantizaciones del adaptador no disponibles: dificulta planificar despliegues con requisitos específicos de memoria o ventana de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmadani024/clinguard-qwen3-4b-v3.3c-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
