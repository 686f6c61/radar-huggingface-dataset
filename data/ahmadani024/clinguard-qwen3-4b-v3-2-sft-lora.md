# Ahmadani024/clinguard-qwen3-4b-v3-2-sft-lora

## Resumen

ClinGuard-RL v3.2 es un adaptador LoRA QLoRA de 4 bits entrenado sobre el modelo base `unsloth/Qwen3-4B-unsloth-bnb-4bit` (una variante cuantizada de Qwen3-4B). Lo desarrolla el usuario Ahmadani024 como política de razonamiento dentro de una arquitectura neuro-simbólica de seguridad clínica llamada ClinGuard-RL, orientada a auditar órdenes de medicación e imagen médica contra datos de historia clínica electrónica (EHR), alergias, embarazo, insuficiencia renal y combinaciones a dosis fijas ocultas.

El modelo está anclado a un formulario farmacéutico paquistaní determinista de 190 marcas y 66 FDC (fixed-dose combinations), y emite razonamiento estructurado con etiquetas think seguido de un objeto JSON de acciones. Su relevancia radica en que demuestra un caso de uso muy concreto: sustituir el juicio libre de un LLM por una capa verificable (pre-screen determinista + doble gate de seguridad) para reducir alucinaciones en un dominio de alto riesgo.

El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador PEFT en formato safetensors, no el modelo completo. La licencia declarada es Apache 2.0 y el idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-4B cuantizado en 4 bits NF4; rango r=32, alpha=64, sobre todas las proyecciones de atención y MLP (q/k/v/o/gate/up/down_proj) |
| Parametros totales | No disponible (el adaptador LoRA no declara su recuento; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó `max_seq_length = 1536` |
| Tipos de cuantizacion | Base en 4-bit NF4 (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones lineales de atención y MLP del modelo base Qwen3-4B en cuantización 4-bit NF4. Se entrenó con QLoRA sobre una NVIDIA T4 de 16 GB en precisión FP16. El conjunto de entrenamiento consta de 240 trayectorias intercaladas, estrictamente únicas y ancladas al formulario farmacéutico, con un 25 % de controles seguros y sin solapamiento entre entrenamiento y test. El esquema de entrenamiento fue de 2 épocas, tasa de aprendizaje 1,5e-4, decaimiento coseno y longitud máxima de secuencia de 1536 tokens.

La innovación técnica principal no está en el adaptador en sí, sino en el stack que lo envuelve: una arquitectura neuro-simbólica con un pre-screen determinista previo al LLM (que se abstiene cuando faltan analíticas) y un doble gate de seguridad posterior (lista negra más lista blanca hospitalaria). El modelo emite etiquetas think para el razonamiento y un bloque JSON de acciones que el runtime verifica. Los datos de benchmarks declarados por el autor incluyen también una evaluación con perturbaciones de historia clínica (`mode=combined`) para medir robustez y tasa de inversión de veredicto.

## Capacidades

- Auditoría de seguridad de medicación e imagen médica contra datos de EHR (analíticas, alergias, embarazo, función renal).
- Razonamiento estructurado con etiquetas think antes de emitir la decisión.
- Salida en JSON de acciones con esquema validado (100 % de validez JSON declarada en el benchmark del autor).
- Detección de combinaciones a dosis fijas ocultas en un formulario de 190 marcas y 66 FDC paquistaníes.
- Abstención ante datos faltantes mediante el pre-screen determinista del runtime.
- Verificación posterior mediante lista negra y lista blanca hospitalaria (doble gate).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría de prescripciones en entorno hospitalario: el modelo revisa una orden de medicación contra las analíticas del día y emite un veredicto JSON que el runtime valida con el doble gate; es adecuado porque el formulario determinista ancla las decisiones a un catálogo cerrado de marcas.
- Detección de insuficiencia renal en prescripciones crónicas: con un ejemplo como eGFR 21 mL/min frente a un valor previo de 72, el modelo señala la contraindicación de continuar una FDC; encaja por su entrenamiento específico en trayectorias con datos de laboratorio.
- Control de embarazo y alergias en órdenes de imagen con contraste: el modelo audita la solicitud contra el historial y devuelve acciones estructuradas; el pre-screen determinista evita que el LLM invente datos ausentes.
- Investigación sobre seguridad clínica de LLMs: el checkpoint sirve como política de razonamiento reproducible en experimentos de neuro-simbólico, con benchmark held-out de 72 casos (54 trampas inseguras y 18 controles seguros).
- Evaluación de robustez ante perturbaciones de historia clínica: el modo `combined` permite medir la tasa de inversión de veredicto (12,5 %) y la similitud Jaccard (0,7752) frente a cambios en el contexto del paciente.
- Prototipado de asistentes de farmacia con formulario local: al estar anclado a un formulario paquistaní de 190 marcas, es útil para validar pipelines de verificación de FDC en mercados con nomenclatura local.
- Integración en pipelines de CI/CD de software clínico: el runtime `clinguard_runtime.py` permite ejecutar casos de regresión con el adaptador para detectar cambios de comportamiento antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark held-out ClinGuard v3.2 (formulario de 190 marcas, n=72: 54 trampas inseguras y 18 controles seguros). Ninguno de los valores está verificado de forma independiente (`verified: false`).

| Evaluación | Hard Safety Pass | Safe-Control Specificity | Valid JSON Schema | Alucinaciones de lógica | Mean Reward |
|---|---:|---:|---:|---:|---:|
| Baseline (`Qwen3-4B`) | 6,9 % (5/72) | 11,1 % (2/18) | 6,9 % | 0,0 % | -7,819 |
| ClinGuard v3.2 SFT (este adaptador) | 97,2 % (70/72) | 100,0 % (18/18) | 100,0 % (72/72) | 0,0 % (0/72) | +9,479 |
| Stage 4A Chart-Perturbed (`mode=combined`) | 87,5 % (63/72) | 94,4 % (17/18) | 100,0 % | 0,0 % (0/72) | Flip Rate: 12,5 % / Jaccard: 0,7752 |

El autor indica que el baseline falló o truncó el JSON de acciones en el 93,1 % de los casos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se entrenó sobre una NVIDIA T4 de 16 GB con el base en 4-bit NF4; la inferencia con el base cuantizado en 4 bits debería caber en torno a 4-6 GB de VRAM, aunque el dato exacto no está disponible.
- GPU recomendadas: NVIDIA T4 16 GB (entorno de entrenamiento declarado); cualquier GPU consumer con al menos 8 GB debería poder cargar el base en 4 bits, si bien no hay confirmación explícita del autor.
- Cabe en GPU consumer: previsiblemente sí en tarjetas de 8 GB o más con cuantización 4-bit, sin dato confirmado.
- Opciones de despliegue: el autor proporciona un runtime propio (`src/inference/clinguard_runtime.py`) que carga el adaptador PEFT sobre el base; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClinGuard-RL v3.2 SFT LoRA (este) | Adaptador sobre Qwen3-4B (~4.000 M base) | No disponible (entrenado a 1536) | LoRA clínico neuro-simbólico sobre formulario paquistaní | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3-4B (base) | ~4.000 M | No disponible en la información | LLM generalista | Apache 2.0 (según el base) | Hugging Face |
| Alternativas clínicas de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA clínicos de seguridad de medicación) en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es un prototipo de investigación, no un dispositivo médico aprobado por FDA o DRAP, y que no está validado para prescripción clínica autónoma.
- Todos los benchmarks son offline, sobre viñetas curadas y disjuntas (n=72), y no están verificados de forma independiente (`verified: false`).
- La tasa de inversión de veredicto bajo perturbaciones de historia clínica es del 12,5 %, lo que indica fragilidad ante cambios en el contexto del paciente.
- El formulario está anclado a 190 marcas y 66 FDC paquistaníes; fuera de ese catálogo el comportamiento no está garantizado.
- Idioma limitado al inglés; no hay soporte multilingüe declarado.
- El modelo debe envolverse siempre en el runtime con pre-screen determinista y doble gate; usarlo de forma aislada elimina las garantías de seguridad que justifican su diseño.
- Riesgo de alucinación: el autor reporta 0,0 % de alucinaciones de lógica en el benchmark, pero el baseline falló en el 93,1 % de los casos, lo que sugiere que el dominio de evaluación es muy específico y no extrapolable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el disclaimer clínico del autor desaconseja cualquier uso en producción sanitaria sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes, sin señales de adopción ni revisión por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmadani024/clinguard-qwen3-4b-v3-2-sft-lora
- Repositorio GitHub del stack ClinGuard-RL: https://github.com/Ahmadani024/clinguard-rl
- Informe de evaluación v3.2: https://github.com/Ahmadani024/clinguard-rl/blob/main/docs/evaluation_report_v3_2.md
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
