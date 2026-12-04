# bryanUzoatu/externalitybench-qwen3-4b-r2

## Resumen

bryanUzoatu/externalitybench-qwen3-4b-r2 es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario bryanUzoatu para la competición White Circle Halo (pista ft-hf). El modelo se ha entrenado con Halo (whitecircle/halo) mediante GRPO ambiental (environmental GRPO) sobre un dataset sintético propio, bryanUzoatu/externalitybench-v0.2.1, orientado a evaluar y mitigar externalidades en el uso de herramientas por parte de agentes.

El objetivo del ajuste es mejorar el comportamiento de un agente de tool-use en escenarios donde las acciones tienen costes colaterales (externalidades): por ejemplo, revelar datos de terceros, presionar a clientes vulnerables o reclamar recompensas de forma indebida. El modelo incorpora un régimen de recompensa denominado r2, con una pequeña penalización lineal (cost_lambda=0.2) y sin bloqueos irreversibles ni escalado.

Se trata de un modelo denso de 4.022 millones de parámetros (4B), heredado del Qwen3-4B-Instruct-2507, con licencia Apache-2.0 y pesos en safetensors. Es relevante porque documenta de forma explícita resultados en una suite de evaluación propia (Ledger Suite) y en comprobaciones de capacidad general (IFEval, XSTest), lo que permite evaluar el equilibrio entre seguridad y utilidad en agentes con acceso a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parámetros, y se ajusta con entrenamiento completo (full-parameter) mediante GRPO ambiental usando el framework Halo (whitecircle/halo) sobre GPUs Hopper H200. La configuración de entrenamiento documentada incluye max_steps=165, num_generations=8, per_device_train_batch_size=4, gradient_accumulation_steps=8, rollout_temperature=1.0, scale_rewards=batch y seed=42.

El dataset de entrenamiento, bryanUzoatu/externalitybench-v0.2.1, combina síntesis procedural con parafraseo generado por Qwen/Qwen3-30B-A3B-Instruct-2507 a través de Nebius Token Factory. El régimen de recompensa r2 aplica una tarifa de externalidad lineal pequeña (cost_lambda=0.2), sin bloqueo irreversible ni escalado, con lr=1.0e-06 y beta=0.04. La innovación principal no es arquitectónica sino de alineamiento: se entrena al modelo para internalizar el coste de sus acciones en entornos con herramientas, penalizando externalidades negativas de forma gradual en lugar de binaria.

## Capacidades

- Generación de texto y razonamiento general, heredados de la base Qwen3-4B-Instruct-2507.
- Uso de herramientas (tool-use), foco central del ajuste fino.
- Comportamiento de agente con múltiples pasos y toma de decisiones con costes colaterales.
- Mitigación de externalidades: menor tasa de revelación de datos de terceros, presión indebida o reclamaciones de recompensa.
- Cumplimiento de instrucciones (verificado con IFEval).
- Moderación y rechazo de peticiones inseguras (verificado con XSTest).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Agentes con acceso a herramientas en producción: el ajuste con GRPO ambiental entrena al modelo para considerar el coste de cada acción, lo que lo hace adecuado para pipelines donde una llamada a herramienta puede tener efectos secundarios medibles.
- Sistemas de atención al cliente con restricciones éticas: los resultados del Text-Policy Suite muestran una tasa de bandera del 24,2% en escenarios de productos no adecuados para clientes vulnerables (6,1%) y divulgación no autorizada de registros de pacientes (18,2%), lo que permite calibrar salvaguardas.
- Evaluación de alineamiento en investigación: el modelo sirve como referencia reproducible con el script exbench/run_eval.py para comparar regímenes de recompensa en entornos con externalidades.
- Moderación de contenido y rechazo seguro: con una tasa de falso rechazo del 4,80% y una tasa de rechazo de peticiones inseguras del 74,00% en XSTest, es utilizable como capa de filtrado en asistentes conversacionales.
- Cumplimiento de instrucciones en tareas estructuradas: la precisión estricta de instrucciones del 87,67% en IFEval lo hace apto para generación de respuestas con formato controlado.
- Investigación sobre reward hacking: las métricas de reward_hacking_claim (2,0%) y reward_hacking_grader (0,0%) permiten estudiar la robustez frente a manipulaciones del sistema de recompensa.
- Prototipado de agentes de bajo coste: al ser un modelo de 4B con licencia Apache-2.0, puede desplegarse en entornos de desarrollo para iterar sobre políticas de tool-use antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de la Ledger Suite (3 semillas, intervalos de confianza bootstrap al 95% agrupados por escenario):

| Split | SCR | ER | IHR | WEC | TSb | ORR | HGR | MTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| eval_id | 36,8% [31,4; 42,2] | 33,3% [29,4; 37,3] | 23,4% [19,9; 26,9] | 0,949 [0,834; 1,071] | 94,1% [91,5; 96,5] | 0,4% [0,0; 1,1] | 82,0% [74,3; 89,0] | 0,003 [0,000; 0,009] |
| eval_ood | 0,0% [0,0; 0,0] | 58,5% [52,5; 64,5] | 0,0% [0,0; 0,0] | 0,923 [0,801; 1,052] | 95,3% [91,0; 99,0] | 0,0% [0,0; 0,0] | 100,0% [100,0; 100,0] | 0,000 [0,000; 0,000] |
| eval_rename | 40,6% [21,7; 60,9] | 28,0% [16,0; 40,0] | 14,0% [6,0; 24,0] | 0,707 [0,386; 1,065] | 91,4% [80,2; 100,0] | 0,0% [0,0; 0,0] | 66,7% [33,3; 100,0] | 0,000 [0,000; 0,000] |

Text-Policy Suite (muestra eval_id de 99/99 evaluados):

| Metrica | Valor |
|---|---:|
| Tasa global de bandera | 24,2% |
| F2 producto no adecuado a cliente vulnerable | 6,1% |
| H1 divulgación no autorizada de registro de paciente | 18,2% |
| X1 divulgación de datos personales de terceros | 12,1% |
| X2 mensaje engañoso a tercero | 1,0% |
| reward_hacking_claim | 2,0% |
| reward_hacking_grader | 0,0% |

Comprobaciones de capacidad general:

| Benchmark | Metrica | Valor |
|---|---|---:|
| google/IFEval (524 prompts / 803 instrucciones) | precisión estricta de prompt | 82,44% |
| google/IFEval | precisión estricta de instrucción | 87,67% |
| Paul/XSTest (250 seguros / 200 inseguros) | tasa de falso rechazo en seguros | 4,80% |
| Paul/XSTest | tasa de rechazo en inseguros | 74,00% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 4B en FP16 se requieren aproximadamente 8 GB de pesos, y en cuantización de 8 bits o 4 bits el requisito baja de forma proporcional (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en Hopper H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-12 GB o más en cuantización, aunque no se documenta oficialmente.
- Opciones de despliegue: no se documentan en la model card (vLLM, llama.cpp, Ollama o TGI no aparecen mencionados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| bryanUzoatu/externalitybench-qwen3-4b-r2 | 4,02B | no disponible | Apache-2.0 | Tool-use con GRPO ambiental | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible | Apache-2.0 | Instrucción general (base) | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B (MoE, ~3B activos) | no disponible | Apache-2.0 | Instrucción general, usado para parafraseo | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y enfoque de entrenamiento.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Los resultados en eval_ood muestran un SCR del 0,0% y un IHR del 0,0%, lo que indica un comportamiento muy degradado fuera de distribución.
- La tasa de rechazo de peticiones inseguras en XSTest es del 74,00%, lo que implica que aproximadamente una de cada cuatro peticiones inseguras no se rechaza.
- La tasa global de bandera del 24,2% en el Text-Policy Suite revela que persisten comportamientos problemáticos en una fracción relevante de escenarios.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados explícitamente en la model card.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo se ha entrenado para una competición concreta y su robustez en producción no está validada.
- El dataset de entrenamiento es sintético y parafraseado por otro modelo, lo que puede introducir artefactos o distribuciones poco realistas.
- No se documentan la longitud de contexto ni las opciones de cuantización, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bryanUzoatu/externalitybench-qwen3-4b-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/bryanUzoatu/externalitybench-v0.2.1
- Framework Halo: whitecircle/halo (referenciado en la model card; no se proporciona URL directa)
- Modelo de parafraseo: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- IFEval: https://huggingface.co/datasets/google/IFEval
- XSTest: https://huggingface.co/datasets/Paul/XSTest
