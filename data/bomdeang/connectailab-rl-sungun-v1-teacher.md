# Bomdeang/connectailab-rl-sungun-v1-teacher

## Resumen

connectailab-rl-sungun-v1-teacher es un modelo de aprendizaje por refuerzo (RL) desarrollado por Bomdeang dentro del ecosistema CONNECT AI LAB y AI CITY BUILDERS. No es un modelo de lenguaje generativo, sino una política de decisión entrenada para operar una empresa simulada durante un ciclo de 20 días laborables (un "mes" de simulación) en el entorno CONNECT TYCOON. El modelo actúa como un "director ejecutivo" que decide sobre asignación de personal, reposición de inventario, marketing, atención al cliente, reembolsos y seguridad.

El modelo sigue un enfoque de dos fases: primero aprende por imitación de un "director basado en reglas" (aprendizaje supervisado) y después ajusta sus decisiones mediante PPO (Proximal Policy Optimization) usando una función de recompensa compuesta por tres valores de empresa: beneficio, satisfacción del cliente y riesgo. Las respuestas se emiten en el formato estructurado JEV (typesafe/jev-1.13), lo que permite integrarlo como "cerebro" en el simulador y en aplicaciones de decisión.

Es relevante como ejemplo práctico de RL aplicado a toma de decisiones empresariales en un entorno gymnasium, con resultados declarados sustancialmente superiores a la política de referencia basada en reglas. El modelo está etiquetado como educativo y no garantiza resultados de gestión reales. La información disponible no detalla arquitectura de red ni tamaño de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO; el autor no detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre el estado estructurado de la simulación, no sobre texto libre) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería declarada: numpy) |

## Arquitectura y entrenamiento

El modelo es una política de decisión para un entorno de simulación empresarial (CONNECT TYCOON), construido sobre Gymnasium y entrenado con aprendizaje por refuerzo profundo. El proceso descrito en la model card es en dos etapas: un aprendizaje supervisado inicial que imita a un "director basado en reglas" y un ajuste posterior con PPO guiado por una recompensa basada en los valores de la empresa (beneficio, satisfacción del cliente y riesgo). Las decisiones cubren áreas como plantilla, pedidos de inventario, marketing, atención al cliente, reembolsos y seguridad.

La salida se estructura en el formato JEV (typesafe/jev-1.13), que define preguntas tipadas (por ejemplo, elección entre opciones) y devuelve la opción seleccionada junto con un vector de probabilidades y un nivel de confianza. El autor no especifica el número de tokens de entrenamiento, la composición del dataset, la arquitectura exacta de la red neuronal ni detalles de la función de recompensa más allá de los tres valores citados.

## Capacidades

- Toma de decisiones discretas en un entorno empresarial simulado: asignación de personal, reposición de inventario, campañas de marketing, atención al cliente, gestión de reembolsos y seguridad.
- Emisión de respuestas en formato estructurado JEV con opción elegida, distribución de probabilidades y confianza.
- Razonamiento de política orientado a objetivos múltiples (beneficio, satisfacción, riesgo) en lugar de generación de lenguaje libre.
- Integración con el simulador CONNECT TYCOON mediante `CompanyBrain.from_hub` y el comando `connect-tycoon play`.
- Ejecución sobre estados estructurados (departamento, motivo, nivel de cliente, importe, puntuación de fraude), no sobre texto conversacional.
- Soporte lingüístico limitado al coreano en la documentación y ejemplos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Simulación educativa de gestión empresarial: el modelo se sienta como "director" en CONNECT TYCOON y opera la empresa durante 20 días laborables, permitiendo a estudiantes comparar sus decisiones con las de la política entrenada.
- Investigación en RL aplicado a decisiones de negocio: sirve como política de referencia (baseline) para experimentos con PPO y funciones de recompensa multiobjetivo en entornos tipo gymnasium.
- Evaluación de políticas de reembolso: el ejemplo de la model card muestra cómo decide entre reembolso total, parcial, denegación o revisión humana a partir del importe y la puntuación de fraude, con probabilidades calibradas.
- Docencia de formatos estructurados de decisión: el uso de JEV permite enseñar cómo se define una pregunta tipada y cómo se interpreta una respuesta con distribución de probabilidades.
- Prototipado de sistemas de decisión con valores ponderados: el esquema de recompensa (beneficio, satisfacción, riesgo) puede trasladarse a entornos simulados propios para estudiar compensaciones entre objetivos.
- Benchmarking de agentes en entornos de simulación: comparar políticas basadas en reglas frente a políticas entrenadas con RL usando las métricas declaradas (beneficio mensual, satisfacción, incidentes, días sin stock).
- Demostraciones y talleres: el notebook de Colab y el comando de juego permiten reproducir el entrenamiento y la inferencia sin infraestructura propia.

## Benchmarks y rendimiento

La model card incluye una comparación de la política entrenada frente al "director basado en reglas" sobre la media de 40 meses no vistos previamente:

| Métrica (media de 40 meses) | Director basado en reglas | jay-company (modelo) |
|---|---|---|
| Beneficio mensual | 7,08 millones de wones | 17,19 millones de wones |
| Satisfacción del cliente | 71 % | 96 % |
| Incidentes de riesgo | 11,5 | 1,9 |
| Escalados a revisión humana | 69,5 | 14,8 |
| Días sin stock | 9,1 | 0,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no publica el tamaño de la red ni los pesos.
- GPU recomendadas: no disponible; al declararse librería `numpy`, es plausible que la inferencia se ejecute en CPU, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: paquete `connect-tycoon` (extra `game`) mediante `pip install "connect-tycoon[game]"` y carga con `ct.CompanyBrain.from_hub`; también disponible un notebook de Colab para entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (políticas de RL para simulación empresarial) en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-sungun-v1-teacher | no disponible | no disponible | Beneficio 17,19 M KRW/mes; satisfacción 96 % (40 meses) | Apache 2.0 | Hugging Face |
| Director basado en reglas (referencia del entorno) | no aplica | no aplica | Beneficio 7,08 M KRW/mes; satisfacción 71 % | no disponible | Incluido en CONNECT TYCOON |
| Otras políticas RL comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo educativo sobre un simulador sintético: el propio autor advierte que no garantiza ni predice resultados de gestión reales.
- Ámbito restringido: solo funciona sobre el estado estructurado del entorno CONNECT TYCOON; no es un modelo de lenguaje ni un asistente conversacional general.
- Idioma: documentación y ejemplos en coreano; no se declara soporte de otros idiomas.
- Riesgo de sobreajuste al simulador: el rendimiento reportado corresponde a un entorno concreto y a una configuración de empresa determinada (`warehouse` 250, `base_demand` 40, entre otros), por lo que puede no transferirse a otras configuraciones.
- Trazabilidad limitada: no se publican detalles de arquitectura, datos de entrenamiento, semillas ni curvas de aprendizaje, lo que dificulta la reproducibilidad.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las probabilidades emitidas reflejan la política entrenada y no una calibración verificada de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero el uso en producción sobre decisiones reales requiere validación propia y no está respaldado por el autor.
- Sin descargas ni valoraciones en el momento de la consulta, lo que limita la evidencia externa sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Bomdeang/connectailab-rl-sungun-v1-teacher
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab (entrenamiento): https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS (curso de RL): https://www.aicitybuilders.com/robot
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Connect AI: https://www.ezerai.xyz
