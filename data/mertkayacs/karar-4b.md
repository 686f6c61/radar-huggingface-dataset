# mertkayacs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje de 4.539 millones de parámetros (4B) especializado en clasificación de texto y toma de decisiones con probabilidades calibradas, desarrollado por Eschatia Labs (laboratorio independiente sin ánimo de lucro) y publicado por el autor mertkayacs. No es un modelo generativo de propósito general: está diseñado para recibir una situación, una pregunta y un conjunto de opciones, y devolver una decisión con una probabilidad asociada, con soporte para abstención y preguntas de tipo sí/no.

El modelo parte de `internlm/Intern-Decision-4B` mediante fine-tuning y se distribuye bajo licencia Apache 2.0. Su enfoque técnico combina razonamiento opcional, calibración de probabilidades y predicción conformal, orientado a casos de enrutamiento, triaje y clasificación en producción. Está optimizado para turco e inglés, con pesos completos en safetensors y builds GGUF para ejecución local.

Su relevancia actual radica en que ofrece un modelo pequeño (4B) que cabe en hardware de consumo (unos 3 GB de RAM en Q4_K_M) y que prioriza la fiabilidad probabilística sobre la generación libre de texto, un nicho poco cubierto por los modelos generalistas. La model card reporta un 96,8% de precisión en decisiones turcas retenidas, frente al 87,1% de un modelo comparable (Kev-4B).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer (base: internlm/Intern-Decision-4B, tag qwen3_5) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se menciona contexto de 4k en pruebas de RAM) |
| Tipos de cuantización | Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en `internlm/Intern-Decision-4B`, un transformer afinado para tareas de decisión. La model card etiqueta la arquitectura con `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque no se detalla la composición interna (número de capas, atención, etc.). El fine-tuning se realizó sobre el dataset `mertkayacs/jevalt-data`, orientado a decisiones con opciones y criterios, y el modelo conserva un formato de "decision-token" que el backend de JevAlt respeta para mantener la calibración.

La innovación principal es el tratamiento de la incertidumbre: el modelo produce probabilidades calibradas (Brier score de 0,058) y admite predicción conformal, además de una opción de abstención (`abstain: true`) que devuelve una categoría `unknown`. También soporta un modo de razonamiento opcional (`reasoning: on/off`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto con probabilidades por clase (choice, sí/no, puntuaciones ordenadas).
- Toma de decisiones con criterios definidos por el usuario (por ejemplo, asignar un ticket a un equipo según reglas).
- Abstención explícita cuando la información es insuficiente (opción `unknown`).
- Modo de razonamiento opcional para decisiones más complejas.
- Calibración de probabilidades y predicción conformal.
- Soporte de instrucciones en turco e inglés.
- Ejecución local en formato GGUF mediante llama.cpp y Ollama.
- Integración con servidor local vía API compatible (endpoint `/v1/systemone`).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y las categorías de equipo (facturación, técnico, ventas, cuenta) y devuelve la asignación con probabilidad, como muestra el ejemplo de la model card (Fatura al 91,4%).
- Triaje de incidencias: clasificar la gravedad de un incidente (por ejemplo, "Kritik" al 83,7%) para priorizar la respuesta operativa.
- Cualificación de leads comerciales: etiquetar prospectos como "caliente" u otras categorías con una puntuación de confianza (ejemplo: Sıcak al 91,0%).
- Verificación de políticas: responder preguntas de sí/no sobre reglas de negocio, como si un cliente está dentro de la ventana de devolución de 14 días (Hayır al 97,0%).
- Detección de phishing con instrucciones inyectadas: clasificar correos sospechosos en cuarentena (Karantina al 84,2%), con resistencia medida a "planted instruction flips" del 19,0%.
- Gestión de datos incompletos: detectar mensajes que carecen de información clave y devolver `unknown` en lugar de forzar una respuesta (ejemplo: reserva de hotel sin detalle, 96,6%).
- Asistencia en decisiones operativas locales: el ejemplo del incendio de un granero devuelve una acción recomendada con un 64,0% de confianza, útil en sistemas de apoyo a la decisión.

## Benchmarks y rendimiento

| Métrica | Karar-4B | Kev-4B (comparación) |
|---|---|---|
| Precisión en decisiones turcas retenidas | 96,8% | 87,1% |
| Brier score | 0,058 | 0,214 |
| Planted instruction flips | 19,0% | 36,0% |
| Test en vivo (4 oct 2026) | 113/130 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 2,71 GB en disco y consume 3,03 GB de RAM en contexto de 4k.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más de VRAM puede ejecutar la versión cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) y en CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/karar-4b`), servidor JevAlt (`jevalt serve`), backend Transformers con pesos completos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión turca | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B | 4,5B | no disponible | 96,8% | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Kev-4B | no disponible | no disponible | 87,1% | no disponible | no disponible |
| Intern-Decision-4B (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a Kev-4B, citado en la propia model card; no se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test procede del mismo pipeline de datos que el entrenamiento, lo que puede inflar la precisión reportada.
- Solo soporta turco e inglés; no se ha validado en otros idiomas.
- El modelo está diseñado para clasificación y decisión, no para generación libre de texto.
- Riesgo de alucinación en la selección de opciones cuando la situación es ambigua; la abstención mitiga pero no elimina el problema.
- Los "planted instruction flips" del 19,0% indican cierta vulnerabilidad a instrucciones inyectadas en el texto de entrada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `internlm/Intern-Decision-4B`.
- No se especifican sesgos conocidos ni evaluación de robustez fuera del dominio turco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertkayacs/Karar-4B
- Builds GGUF: https://huggingface.co/mertkayacs/Karar-4B-GGUF
- Página del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Dataset de entrenamiento: https://huggingface.co/datasets/mertkayacs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/mertkayacs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
