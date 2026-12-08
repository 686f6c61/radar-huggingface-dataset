# minjunglee27/connectailab-rl-highj-v1

## Resumen

connectailab-rl-highj-v1 es un adaptador LoRA construido sobre Qwen/Qwen3.5-0.8B, orientado a la toma de decisiones autónoma en un simulador de gestión empresarial llamado CONNECT TYCOON. Lo desarrolla Minjung Lee (Highj) dentro de CONNECT AI LAB, en colaboración con AI CITY BUILDERS, y se presenta como el primer hito de una línea de investigación sobre agentes de decisión con aprendizaje por refuerzo aplicado a modelos de lenguaje pequeños.

El modelo no es un LM generativo de propósito general, sino una política de decisión: recibe el estado de una empresa simulada (personal, inventario, marketing, atención al cliente, reembolsos y seguridad antifraude) y elige entre opciones de acción puntuadas por un simulador. El pipeline declarado es reinforcement-learning y el formato de pesos es un adaptador PEFT en safetensors, que requiere cargar el modelo base Qwen3.5-0.8B por separado.

Su relevancia es fundamentalmente metodológica y educativa: demuestra que un modelo de 0,8B de parámetros, ajustado con LoRA sobre trayectorias de decisión, puede superar ligeramente a un SFT equivalente en precisión sobre un banco de pruebas de 840 preguntas y mantener una operación simulada en beneficios. No está pensado para producción real, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8B en el modelo base; el adaptador LoRA no especifica su número de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | coreano (ko) e inglés (en) según la model card; la etiqueta de idioma del repo indica solo ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de 0,8B parámetros (Qwen3.5-0.8B), sobre el que se aplica un ajuste LoRA. El entrenamiento se describe en cuatro fases: primero se entrena una política pequeña con PPO dentro del simulador CONNECT TYCOON, que actúa como "profesor"; después se genera un "cuaderno de problemas" contrarrestando cada decisión del profesor con las alternativas disponibles y reejecutando el mes completo para puntuar cada opción; a continuación se hace aprendizaje supervisado sobre la opción de mayor puntuación; y finalmente se aplica una fase de refuerzo tipo GRPO, con normalización por grupo de ventajas y penalización KL respecto al modelo de partida.

El conjunto de datos se compone de empresas de distribución "general", ajustadas con datos públicos, y se divide en 4082 ejemplos de entrenamiento, 832 de validación y 840 de test. No se especifican el número de tokens de entrenamiento ni la composición detallada del corpus más allá de esta descripción del simulador.

## Capacidades

- Toma de decisiones discretas entre opciones de acción en seis áreas operativas: personal, inventario, marketing, atención al cliente, reembolsos y seguridad antifraude (FDS).
- Razonamiento situacional sobre el estado de una empresa simulada a partir de observaciones estructuradas.
- Detección de fraude en transacciones de tarjeta dentro del entorno de simulación, con métrica de pérdidas evitadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: parcial, en el sentido de que opera como política de decisión dentro de un bucle de simulación; no se documenta planificación multi-paso libre.
- Capacidades multilingües: limitadas a coreano e inglés según la model card.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a LLM: sirve como caso reproducible de pipeline PPO → SFT → GRPO sobre un simulador, útil para estudiar cómo se transfieren decisiones de una política pequeña a un modelo de lenguaje.
- Simulación de gestión empresarial con fines educativos: el modelo puede operar el simulador CONNECT TYCOON en ejercicios de clase o talleres, eligiendo acciones mes a mes y permitiendo comparar resultados con el profesor PPO.
- Evaluación de detección de fraude en entornos sintéticos: con 713 transacciones de prueba y 177 casos fraudulentos, permite medir la tasa de bloqueo y las pérdidas evitadas antes de plantear un sistema real.
- Benchmarking de adaptadores LoRA pequeños: al ser un adaptador de bajo coste sobre 0,8B, es útil como referencia para comparar técnicas de ajuste en tareas de decisión con espacio de acciones discreto.
- Generación de trayectorias sintéticas para aumentar datos: las decisiones del modelo pueden usarse como material de entrenamiento o validación en pipelines de RL posteriores.
- Prototipado de agentes de negocio en local: al caber en hardware de consumo, permite experimentar con agentes de decisión sin depender de APIs externas, siempre con datos simulados.

## Benchmarks y rendimiento

| Modelo | Precisión en test | Regret (menor es mejor) | Beneficio mensual simulado | Pérdidas evitadas en FDS real |
|---|---|---|---|---|
| Qwen base (sin entrenar) | 31,2% | 2,50 | no disponible | no disponible |
| SFT | 78,4% | 1,82 | no disponible | no disponible |
| connectailab-rl-highj-v1 | 78,9% | 1,81 | 3,62 M KRW | 37,3% (91/177) |

Detalles adicionales reportados por el autor: en la simulación de dos meses el modelo logra una satisfacción de cliente del 96,5% (sat: 0,9655) y 17,5 incidentes de riesgo al mes. La política profesora (PPO especializado en el simulador) alcanza 14,01 M KRW, muy por encima del modelo. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B en fp16 requiere aproximadamente 1,6 GB de pesos; con el adaptador LoRA y overhead de inferencia, cabe holgadamente en 4-6 GB. En cuantización de 4 bits el base ocuparía en torno a 0,5 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; también A100/H100 si se integra en pipelines mayores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con al menos 6-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (documentado en la model card); llama.cpp y Ollama requerirían convertir el adaptador y el base, sin soporte oficial documentado; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-highj-v1 | 0,8B + LoRA | no disponible | Decisión en simulador empresarial | apache-2.0 | Hugging Face |
| connectailab-rl-highj-v2 | 0,8B + LoRA (mismo base) | no disponible | Decisión en simulador, con mejoras en FDS (70,6% de pérdidas evitadas) | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | LM generativo generalista | no disponible en la información | Hugging Face |
| Política PPO del simulador (profesora) | no disponible | no disponible | Control especializado en CONNECT TYCOON | no disponible | no disponible |

La comparación más directa es con su versión posterior, connectailab-rl-highj-v2, que según el autor eleva la defensa antifraude del 37,3% al 70,6% de pérdidas evitadas. Frente al base Qwen3.5-0.8B, la diferencia clave es la especialización en un espacio de acciones cerrado, no una mejora en capacidades generativas generales.

## Limitaciones y advertencias

- Entrenado exclusivamente en un simulador: el propio autor advierte que no es un modelo aplicable directamente a entornos empresariales reales.
- Muestra pequeña: la evaluación de negocio se basa en dos meses simulados, con alta varianza y sin intervalos de confianza reportados.
- Rendimiento inferior al profesor PPO: 3,62 M KRW frente a 14,01 M KRW mensuales, lo que indica que la destilación al LM pierde buena parte de la capacidad de la política original.
- Detección de fraude limitada: 37,3% de pérdidas evitadas sobre 177 casos es insuficiente para cualquier uso real en FDS.
- Idiomas restringidos a coreano e inglés; no hay evidencia de comportamiento en castellano.
- Riesgo de alucinación y de decisiones fuera de distribución si el estado del simulador se aleja de la distribución "general" con la que se entrenó.
- Licencia apache-2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de explotarlo en producción.
- Sin datos publicados sobre contexto máximo, cuantizaciones oficiales ni latencia, lo que dificulta planificar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-v1
- Versión posterior v2: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2
- Repositorio del simulador CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
