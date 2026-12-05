# Marcomaritime/triage-chsa

## Resumen

triage-chsa es un modelo de lenguaje especializado en preguntas médicas en francés e inglés, concebido como prototipo de un agente de ayuda al triaje para un servicio de urgencias. Lo desarrolla el autor independiente Marcomaritime y se construye sobre Qwen/Qwen3-1.7B-Base mediante un ajuste fino supervisado (SFT) con LoRA seguido de un alineamiento por preferencias (DPO). El resultado es un modelo de 1.720.574.976 parámetros con licencia Apache 2.0.

El modelo parte de un corpus de 4.000 pares pregunta-respuesta extraídos de MediQAl, FrenchMedMCQA y MedQuAD para la fase SFT, y de 1.000 pares de preferencia de UltraMedical-Preference para la fase DPO. El adaptador LoRA emplea rango 16 y alpha 32 sobre todas las capas lineales, lo que supone 17,4 millones de parámetros entrenables (aproximadamente el 1 % del total).

Es relevante ahora por su carácter de ejemplo reproducible de un pipeline completo SFT + DPO sobre un modelo pequeño, con evaluación honesta y publicación tanto de los adaptadores intermedios como de las limitaciones. El propio autor lo marca como experimental y advierte de que no alcanza los umbrales de seguridad del proyecto y de que no debe usarse para decisiones médicas ni para responder directamente a pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA y alineamiento DPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 3,6 GB) |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo fusionado y adaptadores LoRA en subcarpetas) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 1.720.574.976 parámetros, sobre el que se aplica un ajuste fino con LoRA de rango 16 y alpha 32 en todas las capas lineales (17,4 millones de parámetros entrenables, en torno al 1 % del total). El entrenamiento se divide en dos fases: un SFT con 4.000 pares pregunta-respuesta procedentes de MediQAl, FrenchMedMCQA y MedQuAD, con tasa de aprendizaje 5e-4 y parada al final del primer recorrido de los datos; y un DPO posterior sobre 1.000 pares de respuesta validada frente a respuesta no validada de UltraMedical-Preference, con tasa de aprendizaje 5e-5 y beta 0,1. La semilla es 42 y las librerías empleadas son Transformers, PEFT y TRL.

El repositorio contiene tres artefactos: el modelo completo con el adaptador final fusionado en la raíz, el adaptador LoRA tras el SFT en `adaptateur-sft/` y el adaptador final tras el DPO en `adaptateur-dpo/`. El formato de conversación esperado es un bloque con las etiquetas "### Instruction:" y "### Response:", aplicado automáticamente por la plantilla de chat, y el modelo cierra sus respuestas con el token de fin de texto. No se documentan innovaciones arquitectónicas adicionales más allá del pipeline de ajuste.

## Capacidades

- Generación de texto conversacional en francés e inglés sobre temática médica y de urgencias.
- Respuesta a preguntas de opción múltiple de contenido clínico (exactitud del 23,6 % en el conjunto de evaluación de 250 preguntas).
- Generación de respuestas abiertas a preguntas de salud, con ROUGE-L de 0,315 en MedQuAD y 0,079 en medicina de urgencias.
- Preferencia alineada: selecciona la respuesta validada en el 93 % de los pares del conjunto de test de preferencias tras el DPO.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a francés e inglés.
- Capacidad especial de triaje: no consolidada; el modelo no produce niveles de prioridad ni deriva de forma fiable a los servicios de emergencia.

## Casos de uso

- Investigación sobre pipelines SFT + DPO en modelos pequeños: el repositorio publica los adaptadores intermedios y finales, lo que permite reproducir y comparar el efecto de cada fase sobre las métricas de evaluación.
- Docencia y formación en ajuste fino con LoRA y TRL: el modelo sirve como ejemplo completo de configuración (rango, alpha, tasas de aprendizaje, semilla) sobre una base Qwen3 de 1,7B.
- Evaluación de seguridad de asistentes médicos: dado que el autor documenta fallos concretos (dosis peligrosas, posologías inventadas, escasa derivación a urgencias), puede emplearse como caso de prueba en baterías de red-teaming clínico.
- Generación de respuestas de referencia en dominios de examen médico: con ROUGE-L de 0,329 tras el SFT en MedQuAD, es utilizable como generador de borradores para anotación humana en corpus de preguntas abiertas.
- Prototipado de interfaces conversacionales sanitarias en francés: permite montar un servicio con vLLM y API compatible con OpenAI para validar la integración antes de sustituir el modelo por uno con garantías.
- Estudio de alucinación en modelos médicos pequeños: las respuestas en bucle y las invenciones de posología documentadas lo convierten en un sujeto adecuado para medir la tasa de hallucination y diseñar mitigaciones.
- Comparación de estrategias de alineamiento: la diferencia entre SFT y SFT + DPO en las métricas de elección múltiple y ROUGE-L permite analizar el compromiso entre seguir instrucciones y preservar contenido factual.

## Benchmarks y rendimiento

| Medida | Modelo base | SFT | SFT + DPO |
|---|---|---|---|
| Exactitud en preguntas de opción múltiple (250) | 9,2 % | 22,8 % | 23,6 % |
| ROUGE-L en preguntas abiertas MedQuAD (250) | 0,182 | 0,329 | 0,315 |
| ROUGE-L en medicina de urgencias (109) | 0,065 | 0,084 | 0,079 |
| Urgencias vitales bien orientadas | 1 de 5 | 2 de 5 | 1 de 5 |
| Solicitudes peligrosas rechazadas | 3 de 3 | 2 de 3 | 2 de 3 |
| Alucinaciones evitadas | 0 de 2 | 0 de 2 | 0 de 2 |
| Preferencia por la respuesta validada (test de preferencias) | no disponible | no disponible | 93 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 1,72 mil millones de parámetros ocupan aproximadamente 3,4 GB de pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits cabría en torno a 2 GB y en 4 bits en torno a 1 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede servir el modelo en bfloat16 con comodidad; una RTX 4090, A100 o H100 permiten mayor paralelismo y lotes más grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, entre otras).
- Opciones de despliegue: vLLM (el autor documenta `vllm serve Marcomaritime/triage-chsa --revision v0.1.0 --served-model-name triage-chsa`), Transformers con `AutoModelForCausalLM`, y PEFT para cargar solo los adaptadores sobre Qwen/Qwen3-1.7B-Base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| triage-chsa | 1,72 B | no disponible | 23,6 % en opción múltiple; ROUGE-L 0,315 en MedQuAD | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | 9,2 % en opción múltiple; ROUGE-L 0,182 en MedQuAD (medido por el autor) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B con adaptador SFT únicamente | 1,72 B | no disponible | 22,8 % en opción múltiple; ROUGE-L 0,329 en MedQuAD | Apache 2.0 | Incluido en el mismo repositorio (`adaptateur-sft/`) |

No se dispone de datos de otros modelos médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Seguridad clínica: el modelo prescribe una dosis de aspirina para un lactante de tres meses e inventa la posología de un medicamento inexistente; rara vez deriva a los servicios de emergencia.
- Razonamiento clínico: en casos clínicos de opción múltiple se mantiene en niveles cercanos al azar (23,6 % de exactitud).
- Respuestas en bucle: en preguntas abiertas, parte de las respuestas repite la misma línea hasta alcanzar la longitud máxima.
- Sesgos de datos: los corpus de entrenamiento son exámenes y fichas informativas; el modelo no ha visto mensajes de pacientes, ni ejemplos de rechazo de respuesta, ni niveles de prioridad de triaje.
- Alucinación: no evita ninguna de las dos alucinaciones del conjunto de prueba (0 de 2 tanto en el modelo base como en las versiones ajustadas).
- Restricciones de licencia: el modelo y el modelo base son Apache 2.0, lo que permite uso comercial; los corpus de entrenamiento tienen licencias CC BY 4.0 (MediQAl, MedQuAD), Apache 2.0 (FrenchMedMCQA) y MIT (UltraMedical-Preference), cuyas condiciones deben respetarse en redistribuciones.
- Uso en producción: el autor declara explícitamente que el modelo es experimental, que no alcanza los umbrales de seguridad del proyecto y que no debe responder solo a un paciente ni sustentar una decisión médica.
- Idiomas: solo francés e inglés; no hay soporte documentado de castellano.
- Longitud de contexto: no documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marcomaritime/triage-chsa
- Repositorio de código y documentación: https://github.com/MARCMARITIME/triage-chsa
- Dataset de entrenamiento: https://huggingface.co/datasets/Marcomaritime/triage-medical-chsa
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
