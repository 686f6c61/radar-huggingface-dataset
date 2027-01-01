# mmontilla/alpenblick-secops-qwen3-8b

## Resumen
Alpenblick SecOps Qwen3-8B v0.1 es un adaptador LoRA (con versión también en GGUF Q4_K_M) sobre el modelo base Qwen/Qwen3-8B, desarrollado por Markus Montilla como proyecto de investigación personal. El objetivo es especializar un modelo abierto de 8B parámetros en tareas estructuradas de SecOps e ITSM: triaje de incidentes, evaluación de riesgo de cambios, respuesta a vulnerabilidades y correlación de alertas. El modelo devuelve siempre un único objeto JSON válido como respuesta.

Se trata de un proof-of-concept con 3.000 ejemplos sintéticos y basados en reglas, mitad en alemán y mitad en inglés, construidos a partir de fuentes públicas (CISA KEV, MITRE ATT&CK, NIST SP 800-61r3, OCSF) y un entorno empresarial ficticio. No contiene datos reales de clientes ni empleadores.

Es relevante como caso de estudio de especialización de bajo coste: el adaptador LoRA entrena solo 87,3 M de parámetros (1,05 % del total) en 39,6 minutos sobre una RTX PRO 6000, y mejora el rendimiento del base en un benchmark privado de 105 tareas del 73,06 % al 81,01 % en precisión global, manteniendo el formato JSON sin errores de parseo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con adaptador LoRA/PEFT |
| Parámetros totales | 8,28 B (modelo base); 87,3 M entrenables en el adaptador (1,05 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la evaluación (contexto del base Qwen3-8B); entrenamiento con secuencia máxima de 3.072 tokens |
| Tipos de cuantización | GGUF Q4_K_M (publicado); entrenamiento LoRA en bf16 |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT en `lora/`) y GGUF Q4_K_M con Modelfile de Ollama en `gguf/` |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only denso. El entrenamiento se realizó con LoRA en bf16 (sin cuantización durante el entrenamiento) usando PEFT 0.22.0 y TRL 1.21.0 (SFTTrainer). La configuración de LoRA es r = 32, alpha = 64, dropout 0,05 y módulos objetivo q, k, v, o, gate, up y down projections. Se entrenaron solo los tokens de la respuesta del asistente, con plantilla de chat de Qwen3 y etiquetas think desactivadas.

Los datos consisten en 3.000 ejemplos sintéticos, basados en reglas y plantillas, en formato chat (system, user, assistant), 50 % en alemán y 50 % en inglés, repartidos en 2.850 de entrenamiento y 150 de evaluación. El entrenamiento fue de 2 épocas (358 pasos de optimizador), learning rate 1e-4 con schedule coseno, 10 pasos de warmup, batch efectivo de 16, longitud máxima de 3.072 tokens sin truncar ejemplos y pérdida media de entrenamiento de 0,104. La pérdida de evaluación pasó de 2,323 antes del entrenamiento a 0,0102 después, aunque el autor advierte que este valor sobrestima la generalización al ser los datos plantillados.

## Capacidades
- Triaje de incidentes de seguridad con salida en JSON estructurado.
- Evaluación de riesgo de cambios (change risk) en procesos ITSM.
- Respuesta a vulnerabilidades apoyada en conocimiento público como CISA KEV.
- Correlación de alertas de seguridad.
- Generación de texto conversacional en alemán e inglés.
- Salida estrictamente en un único objeto JSON válido (0 errores de parseo en la evaluación).
- Compatible con endpoints y con Ollama mediante el Modelfile incluido.
- Entrenado con las etiquetas think desactivadas; el autor recomienda desactivar el modo thinking (`think: false` o `/no_think`) para respuestas JSON.
- No se documentan capacidades de tool calling, uso de agentes, visión ni audio.

## Casos de uso
- Triaje asistido de incidentes: el modelo clasifica y prioriza alertas de seguridad y devuelve un JSON con campos estructurados, integrándose en una cola de tickets con revisión humana obligatoria.
- Evaluación preliminar de riesgo de cambios: en pipelines de gestión de cambios ITSM, el modelo produce una valoración JSON de riesgo que un operador valida antes de aprobar o rechazar.
- Respuesta a vulnerabilidades: con contexto sobre CVE y entradas de CISA KEV, genera una recomendación JSON de priorización y mitigación para el equipo de seguridad.
- Correlación de alertas en demos y prototipos: agrupa alertas relacionadas en un JSON de incidentes candidatos, útil para validar diseños de SOC antes de invertir en modelos mayores.
- Evaluación académica de especialización LoRA: sirve como referencia reproducible para comparar el efecto de un adaptador pequeño sobre un base de 8B en un dominio acotado.
- Despliegue local en estaciones de trabajo: el GGUF Q4_K_M con Modelfile permite ejecutar el modelo con Ollama en un portátil (el autor reportó ejecución del base en MacBook en la misma harness).
- Generación de plantillas de respuesta operativa en alemán e inglés: redacta borradores JSON de comunicación interna de incidentes y cambios para revisión del analista.

## Benchmarks y rendimiento
Evaluación sobre el benchmark privado `mmontilla/alpenblick-secops-bench` v0.2.1 (105 tareas en cuatro categorías), ejecutada con Ollama, temperatura 0, contexto 16.384, máximo 1.024 tokens de respuesta y thinking desactivado. Base y fine-tuned medidos como Q4_K_M en el mismo servidor GPU.

| Modelo | Global | Triaje de incidentes | Riesgo de cambios | Respuesta a vulnerabilidades | Correlación de alertas | Errores de parseo |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-8B base | 73,06 % | 74,57 % | 58,95 % | 87,52 % | 86,18 % | 0 |
| Alpenblick SecOps Qwen3-8B | 81,01 % | 83,31 % | 71,81 % | 88,24 % | 87,21 % | 0 |

Como referencia, el mismo base obtiene 72,67 % en un MacBook con la misma harness. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato oficial; el repo pesa 5,4 GB y la publicación principal es GGUF Q4_K_M, lo que orienta a un consumo en el rango de varios GB para el modelo cuantizado.
- GPU recomendadas: no disponibles; el autor entrenó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB (alquilada en SwissGPU), y la evaluación se ejecutó en servidor GPU como Q4_K_M.
- Cabida en GPU de consumo: no confirmada; el autor reporta ejecución del base en un MacBook con la misma harness (72,67 %), lo que sugiere viabilidad en equipos personales con el GGUF.
- Opciones de despliegue: Ollama (Modelfile incluido en `gguf/`), Transformers + PEFT (código de ejemplo en la model card), y por herencia del base, formatos GGUF compatibles con llama.cpp; no se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de otros modelos especializados en SecOps/ITSM en la información proporcionada. Comparativa estructural con el base y variantes cercanas:

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | 8,28 B | 16.384 en evaluación | 73,06 % global (Q4_K_M) | Apache-2.0 | Público en HF |
| Alpenblick SecOps Qwen3-8B (este) | 8,28 B + LoRA 87,3 M | 16.384 en evaluación | 81,01 % global (Q4_K_M) | Apache-2.0 | Público en HF (repo creado 2027-01-01) |
| Otros modelos SecOps especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los datos de entrenamiento son sintéticos, plantillados y basados en reglas; la pérdida de evaluación de 0,0102 sobrestima la generalización y la métrica relevante es el benchmark (105 tareas).
- El benchmark es pequeño y algunas categorías tienen muy pocas tareas (correlación de alertas: 6).
- El modelo ha sido entrenado sobre un entorno empresarial ficticio; no conoce organizaciones, sistemas ni políticas reales.
- Puede producir salidas JSON válidas pero incorrectas o incompletas; la revisión humana es obligatoria.
- Solo admite alemán e inglés; no se garantiza comportamiento en español.
- Uso previsto restringido a investigación, aprendizaje, demos y evaluación; el autor declara fuera de alcance decisiones autónomas de seguridad, aprobaciones, escalados o cierre de incidentes y cambios, así como el uso en producción.
- Licencia Apache-2.0, igual que el base; los datos de entrenamiento no están publicados y su licencia está pendiente de decisión.
- Versión v0.1 proof-of-concept; sin datos de sesgo publicados.
- Riesgo de alucinación no cuantificado en la documentación disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mmontilla/alpenblick-secops-qwen3-8b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Página del proyecto: https://www.montilla.ch/llm
