# Burakcelik/meddroid-v9-clinical-v2

## Resumen

meddroid-v9-clinical-v2 es un ajuste fino mediante LoRA del modelo médico MedGemma-4B-it de Google, desarrollado por el usuario Burakcelik. Se trata de un modelo de 3.880 millones de parámetros orientado a la generación de "segundas opiniones" clínicas estructuradas en dos etapas, pensado como herramienta de apoyo a la decisión para personal sanitario cualificado. El modelo parte de un LoRA previo (meddroid-v9-lora de CryptoGod97) sobre la base MedGemma-4B-it y añade un entrenamiento adicional con 5746 ejemplos estructurados.

La propuesta del modelo es concreta: generar razonamiento clínico en dos fases (una primera etapa de segunda opinión y una segunda de razonamiento diagnóstico) a partir de casos médicos. Se distribuye tanto en safetensors como en GGUF cuantizado a Q4_K_M, lo que facilita su despliegue offline. Su relevancia radica en la combinación de un modelo base especializado en salud con un ajuste orientado a la estructura de decisión clínica, aunque su ecosistema (cero descargas, cero likes) y sus restricciones de licencia limitan por ahora su adopción.

El modelo se publica con licencia "other", heredando los términos de Health AI Developer Foundations de Google y condiciones no comerciales del hackathon de MedDroid, por lo que su uso está restringido a fines educativos y de apoyo a decisión por parte de clínicos cualificados, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/medgemma-4b-it, ajuste LoRA) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (Health AI Developer Foundations Terms + condiciones no comerciales de MedDroid) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre google/medgemma-4b-it, un transformer de aproximadamente 3.900 millones de parámetros especializado en dominio médico, al que se le aplica un ajuste fino LoRA. El autor indica que meddroid-v9-clinical-v2 es un ajuste fino LoRA continuado sobre el LoRA previo CryptoGod97/meddroid-v9-lora, es decir, una cadena de dos adaptaciones sucesivas sobre la misma base.

El entrenamiento utilizó 5746 ejemplos estructurados de "segunda opinión" en dos etapas más turnos de razonamiento clínico, reconstruidos a partir del split de entrenamiento de zou-lab/MedCaseReasoning (licencia MIT). Los datos fueron sintetizados con Qwen/Qwen3-32B-FP8 (Apache-2.0) y validados offline contra la codificación WHO ICD-10 mediante simple-icd-10 (CC0 1.0). La pérdida final de entrenamiento reportada es de 0.4927. El código de entrenamiento y evaluación está disponible en el repositorio de GitHub del autor. No se detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento clínico estructurado en dos etapas (segunda opinión y razonamiento diagnóstico).
- Apoyo a la decisión clínica a partir de casos médicos descritos en lenguaje natural.
- Codificación y validación de diagnósticos contra WHO ICD-10 (según el proceso de validación del entrenamiento).
- Formato conversacional (tag "conversational" en Hugging Face).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el flujo de dos etapas sugiere razonamiento secuencial.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Segunda opinión clínica estructurada: el modelo genera una respuesta en dos etapas (segunda opinión y razonamiento diagnóstico) que un clínico puede contrastar con su propia evaluación, aprovechando el ajuste específico sobre casos de MedCaseReasoning.
- Apoyo a la decisión en entornos con conectividad limitada: la versión GGUF Q4_K_M permite ejecución offline en hardware modesto, útil en consultas rurales o entornos aislados.
- Formación médica y simulación de casos: los turnos de razonamiento clínico permiten generar explicaciones paso a paso para residentes que practican el razonamiento diagnóstico.
- Triaje asistido y estructuración de historias clínicas: el modelo puede transformar descripciones de casos en razonamientos estructurados que faciliten la revisión posterior por parte del profesional.
- Validación y codificación diagnóstica: dado que el entrenamiento se validó contra ICD-10, puede emplearse como borrador de codificación que el clínico verifique.
- Investigación en NLP clínico: sirve como punto de partida para experimentos de ajuste fino sobre MedGemma en tareas de razonamiento médico estructurado, con código de entrenamiento reproducible disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una pérdida final de entrenamiento de 0.4927, que no constituye una métrica de evaluación clínica ni comparable con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, el tamaño del repo es de 2,6 GB, por lo que la inferencia en esa cuantización requiere aproximadamente 3-4 GB de VRAM (incluyendo overhead de contexto).
- En safetensors sin cuantizar (fp16), se estiman en torno a 7,8 GB de VRAM para los pesos, más overhead.
- GPU recomendadas: para Q4_K_M cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; para fp16 se recomienda al menos una RTX 3090/4090 o una A100/H100 en entornos de producción.
- Cabe en GPU de consumo: sí, especialmente en la versión GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors; también es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-clinical-v2 | 3.880 M | no disponible | other (no comercial) | Hugging Face, safetensors + GGUF |
| google/medgemma-4b-it | ~4.000 M | no disponible | Health AI Developer Foundations Terms | Hugging Face |
| CryptoGod97/meddroid-v9-lora | no disponible | no disponible | no disponible | Hugging Face (LoRA) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico ni un sistema de diagnóstico: el autor lo restringe explícitamente a apoyo a decisión por clínicos cualificados y uso educativo.
- Licencia restrictiva: hereda los términos de Health AI Developer Foundations de Google y las condiciones no comerciales del hackathon de MedDroid, lo que impide su uso comercial sin autorización.
- Riesgo de alucinación: como todo modelo generativo, puede producir razonamientos o codificaciones ICD-10 incorrectas; la validación offline contra ICD-10 no garantiza corrección en producción.
- Sesgos conocidos: no disponible; el dataset de entrenamiento proviene de una única fuente (MedCaseReasoning) sintetizada con Qwen3-32B, lo que puede introducir sesgos del generador.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible, lo que dificulta planificar su uso con historiales clínicos largos.
- Ecosistema incipiente: cero descargas y cero likes en el momento de la ficha, sin evidencia de uso en producción ni evaluaciones independientes.
- Cadena de ajustes sucesivos: al ser un LoRA sobre otro LoRA, pueden acumularse degradaciones respecto a la base original no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Burakcelik/meddroid-v9-clinical-v2
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- LoRA previo: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Código de entrenamiento y evaluación: https://github.com/Burakceliks/MedDroid-v9-Working
- Dataset de referencia: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
