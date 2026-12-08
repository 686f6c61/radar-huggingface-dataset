# hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1

## Resumen

connectailab-rl-CHOCO-BRAIN_GUARD-v1 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Hwihwa Lab. Se presenta como un "motor de decisión de defensa contra el fraude" orientado a comercio electrónico autónomo, FinTech y gestión de riesgos empresariales. El modelo no es un generador de texto generalista, sino un componente de decisión que aplica el denominado protocolo JEV (Judgment-Evaluation-Verification) para filtrar transacciones fraudulentas, aislar solicitudes de reembolso sospechosas y escalar señales de riesgo legal o de cumplimiento.

El adaptador se entrena mediante aprendizaje por refuerzo profundo (PPO) sobre un modelo base de tan solo 0,8 mil millones de parámetros, lo que lo orienta a despliegue en dispositivo (on-device) con baja latencia. El autor declara una latencia de decisión de 0,05 segundos y un 88 % de reducción de pérdidas financieras en una validación con 713 transacciones reales de tarjeta de crédito, de las cuales 177 eran intentos de fraude confirmados.

La relevancia del modelo reside en su enfoque de "guardrail" especializado: en lugar de usar un LLM conversacional genérico para auditorías financieras críticas, propone un cortex prefrontal externo entrenado con una función de recompensa que penaliza agresivamente los incidentes de seguridad. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks estandarizados es limitada; la mayoría de los datos provienen de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe una variante GGUF publicada por el autor |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variante GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parámetros. El adaptador se entrena con aprendizaje por refuerzo profundo mediante PPO (Proximal Policy Optimization), según los tags y la model card. La función de recompensa declarada es: `Reward = 0.8 · (Profit/10) + 1.0 · (ΔSatisfaction × 100) − 3.0 · (Incidents × 5)`, lo que penaliza fuertemente los incidentes de seguridad frente a la ganancia y la satisfacción.

El entrenamiento se realizó, según el autor, en el simulador CONNECT TYCOON, un entorno estocástico de operaciones empresariales durante 40 meses simulados. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT previas al RL. La innovación principal declarada es el protocolo JEV de decisión en tres fases y el ajuste agresivo de pesos hacia la seguridad (penalización de incidentes 3 veces superior a la recompensa por beneficio). No se dispone de información sobre decodificación especulativa, atención lineal ni otras innovaciones de arquitectura.

## Capacidades

- Decisión de filtrado de fraude: bloqueo duro cuando la puntuación de fraude de una transacción es igual o superior a 0,70 (frente al estándar de la industria de 0,95).
- Aislamiento de reembolsos sospechosos: enrutamiento automático a revisión humana cuando la puntuación de riesgo de reembolso es igual o superior a 0,60.
- Centinela legal y de cumplimiento: escalado inmediato ante señales críticas de atención al cliente (litigios, cumplimiento normativo, amenazas de difamación).
- Toma de decisiones en agentes autónomos de comercio electrónico y FinTech.
- Razonamiento orientado a riesgo y gestión de incidentes.
- Soporte multilingüe limitado a inglés y coreano.
- Integración como guardrail en pipelines de agentes de empresa (enterprise-agent).
- No se ha documentado soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de transacciones en pasarelas de pago: el modelo evalúa cada transacción con una puntuación de riesgo y bloquea automáticamente las que superan 0,70, reduciendo la exposición a fraude con tarjeta en tiempo real.
- Gestión de reembolsos en comercio electrónico: ante solicitudes de devolución, el modelo puntúa el riesgo y deriva a revisión humana las que superan 0,60, evitando explotación de políticas de devolución.
- Guardrail en agentes autónomos de atención al cliente: actúa como capa de decisión que intercepta conversaciones con señales de litigio, amenazas legales o incumplimiento normativo y las escala a un humano.
- Detección de fraude en FinTech on-device: al ser un adaptador sobre un modelo de 0,8 B, puede desplegarse en dispositivos con recursos limitados para prefiltrar operaciones sospechosas antes de enviarlas a un sistema central.
- Automatización de cumplimiento normativo: el modelo revisa interacciones y operaciones para marcar casos que requieren auditoría legal o regulatoria.
- Simulación y entrenamiento de políticas de riesgo: el modelo puede usarse en el simulador CONNECT TYCOON para evaluar decisiones de negocio bajo distintos escenarios de fraude y reembolso.
- Asistencia a solopreneurs y pequeñas empresas: como "cortex ejecutivo" que toma decisiones de riesgo sin necesidad de un equipo dedicado de prevención de fraude.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, sobre 713 transacciones reales no vistas (177 intentos de fraude confirmados) y 40 meses de operaciones simuladas:

| Metrica | Baseline basado en reglas | CHOCO-BRAIN_GUARD-v1 | Ventaja neta |
|---|---|---|---|
| Ataques de fraude detectados | 138 / 177 | 158 / 177 | +20 fraudes bloqueados |
| Pérdida financiera prevenida | 68 % | 88 % de reducción | +20 puntos porcentuales |
| Beneficio operativo mensual | 3,05 M KRW/mes | 10,62 M KRW/mes | +248 % |
| Gobernanza operativa | Reglas estáticas | Gobernanza prefrontal de riesgo | Protección de capital resiliente |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 0,8 B, la inferencia en FP16 requiere aproximadamente 1,6 GB para los pesos del modelo base, más el adaptador y el overhead de activaciones. En cuantización de 4 bits podría situarse por debajo de 1 GB, aunque no se especifican los tipos de cuantización exactos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también es viable en CPU y en dispositivos móviles o edge por el tamaño reducido.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con PEFT, llama.cpp y Ollama mediante la variante GGUF publicada, LM Studio (según los badges de la model card). vLLM y TGI no están confirmados para adaptadores PEFT de este tipo.
- Latencia y throughput: el autor declara una latencia de decisión de 0,05 segundos; no se especifica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-CHOCO-BRAIN_GUARD-v1 | 0,8 B (base) + LoRA | no disponible | Guardrail de fraude FinTech | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| Modelos guardrail especializados de 1-3 B | 1-3 B | no disponible | Moderación y seguridad | varía | Hugging Face |

No se dispone de datos de benchmarks estandarizados que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los benchmarks presentados son autoinformados por el autor y se basan en un conjunto de 713 transacciones y un simulador propietario; no han sido validados de forma independiente.
- El modelo solo soporta inglés y coreano; no se ha documentado rendimiento en castellano ni en otros idiomas.
- No se especifica la longitud de contexto, lo que limita la evaluación de su uso en conversaciones o documentos largos.
- Riesgo de alucinación: aunque el modelo está orientado a decisión y no a generación libre, no se documentan mecanismos de calibración de confianza ni de abstención.
- El umbral de bloqueo de fraude (0,70) es más agresivo que el estándar de la industria (0,95); esto puede aumentar los falsos positivos y la fricción con clientes legítimos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propias condiciones que deben verificarse.
- El adaptador se distribuye como PEFT; requiere cargar el modelo base por separado, lo que añade complejidad de despliegue.
- No hay información sobre sesgos demográficos, geográficos o de otro tipo en los datos de entrenamiento.
- El tamaño del repositorio (0,0 GB) sugiere que los pesos del adaptador pueden ser muy pequeños o que el repositorio no incluye artefactos completos; conviene verificar la integridad de los archivos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante GGUF: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1-GGUF
- Modelo teacher (brain.json): https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1-teacher
- Repositorio GitHub de Hwihwa Lab: https://github.com/Hwihwa-Lab
- Simulador CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Documentación en coreano (README_KR): https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1/blob/main/README_KR.md
- Licencia: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1/blob/main/LICENSE
