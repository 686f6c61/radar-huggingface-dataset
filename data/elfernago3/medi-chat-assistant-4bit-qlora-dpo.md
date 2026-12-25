# Elfernago3/medi-chat-assistant-4bit-qlora-dpo

## Resumen
MediChat Assistant es un modelo de lenguaje de 1.000 millones de parámetros derivado de `google/gemma-3-1b-it`, orientado a responder preguntas médicas con fines educativos. Lo publica el usuario Elfernago3 en Hugging Face y se ha entrenado en dos fases: un ajuste supervisado (SFT) con QLoRA de 4 bits sobre datos de preguntas y respuestas médicas y diálogos pacientedoctor, seguido de una fase de optimización directa de preferencias (DPO) con un adaptador LoRA sobre pares de preferencia de `TsinghuaC3I/UltraMedical-Preference`.

El repositorio distribuye el peso final ya fusionado (SFT + DPO) en fp16 y un único archivo `model.safetensors`, de modo que no hace falta cargar adaptadores aparte. El atractivo es su tamaño reducido: se puede entrenar en una única GPU Tesla T4 de 16 GB y desplegar en infraestructura modesta, lo que lo convierte en una pieza de investigación accesible para prototipar chatbots de información sanitaria.

Ahora bien, el propio autor advierte de que los resultados de evaluación del modelo no superan a los del modelo base ni al SFT simple: la precisión de preferencia y el ROUGE-L bajan, y la tasa de recomendación de consultar a un profesional sanitario se desploma (de un 32,0 % en el base a un 10,0 % en el modelo final). Debe tratarse, por tanto, como un checkpoint experimental de investigación y no como una alternativa clínicamente más segura a la versión base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`); no disponible el detalle interno |
| Parametros totales | 1.000 millones (heredados de `google/gemma-3-1b-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la fase DPO se entrenó con longitud máxima de 512 tokens) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (usado en entrenamiento QLoRA y en la evaluacion); pesos publicados en fp16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma (`gemma`), con las condiciones de uso de Google para modelos Gemma |
| Formato de pesos | `safetensors` (archivo único, fp16); librería `transformers` |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con alrededor de 1.000 millones de parámetros. El detalle fino de capas, cabezas de atención y tamaño de contexto no aparece en la información proporcionada.

La primera etapa (SFT) se realizó con QLoRA: el modelo base se cargó en 4-bit NF4 con doble cuantización (tipo de cómputo fp32) y se aplicaron adaptadores LoRA (r=16, alpha=32, dropout=0,05) sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. Los datos fueron `keivalya/MedQuad-MedicalQnADataset` (preguntas y respuestas médicas estructuradas) y `UCSD26/medical_dialog` en su variante `processed.en` (diálogos pacientedoctor); se limpiaron, se deduplicaron antes de particionar y se dividieron en 70 % entrenamiento, 15 % validación y 15 % prueba. Cada ejemplo incluía un system prompt que pedía respuestas prudentes y claras y un recordatorio de consultar a un profesional sanitario. El adaptador se fusionó en el modelo completo.

La segunda etapa (DPO) partió del modelo SFT fusionado, cargado de nuevo en 4-bit NF4, con LoRA r=16, alpha=32 y dropout=0,05 en las mismas proyecciones. Los hiperparámetros fueron beta=0,1, tasa de aprendizaje 2e-5, 2 épocas, tamaño de lote efectivo 8 y longitud máxima de 512 tokens; el modelo de referencia implícito era el SFT con el adaptador desactivado. Se usó una muestra de 3.000 pares de `TsinghuaC3I/UltraMedical-Preference`, con 150 reservados para evaluación y el resto dividido entre entrenamiento y validación. El adaptador DPO se fusionó después sobre los pesos SFT y se guardó en fp16. Todo el entrenamiento se ejecutó en una única NVIDIA Tesla T4 (16 GB) en Kaggle.

## Capacidades
- Generación de texto y respuesta conversacional de ámbito médico con fines educativos: preguntas de salud generales, explicación de conceptos clínicos y diálogos de tipo pacientedoctor.
- Formato de chat con plantilla de mensajes (`apply_chat_template`) y soporte de system prompt.
- Respuesta en inglés únicamente.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta comportamiento de agente, razonamiento multi-paso ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe, de visión ni de audio.
- El system prompt recomendado por el autor pide no dar diagnósticos definitivos, no prescribir y derivar a servicios de emergencia ante síntomas críticos.

## Casos de uso
- Prototipado de un chatbot de información sanitaria: el modelo se integra en una aplicación FastAPI (la MediChat mencionada por el autor) para responder preguntas frecuentes de salud como primer eslabón, siempre con interfaz de aviso legal y sin cerrar diagnósticos.
- Material educativo para estudiantes: sirve para generar borradores de explicaciones sobre enfermedades o conceptos médicos a partir de preguntas del usuario, que luego un docente revisa y ajusta.
- Investigación sobre pipelines de alineación: su cadena SFT QLoRA + DPO sobre un modelo de 1.000 millones permite estudiar cómo se comporta la optimización de preferencias en modelos pequeños y con datos de dominio, comparando el efecto de cada etapa con el modelo base.
- Experimentos de ajuste con recursos limitados: al entrenarse en una T4 de 16 GB, sirve como referencia reproducible para probar recetas QLoRA y DPO en entornos de un solo acelerador.
- Generación de conjuntos de datos sintéticos médicos preliminares: puede producir borradores de pares pregunta-respuesta para revisión humana antes de incorporarlos a otros procesos supervisados.
- Base para investigación académica en evaluación de seguridad: sus métricas publicadas de tasa de recuerdo de recomendación profesional y patrones de dosificación permiten replicar protocolos de evaluación de seguridad en modelos médicos pequeños.

## Benchmarks y rendimiento
El autor compara los tres estadios sobre las mismas 150 muestras reservadas de UltraMedical-Preference, con decodificación greedy y carga en 4-bit NF4:

| Metrica | Base `gemma-3-1b-it` | SFT (QLoRA) | SFT + DPO (este modelo) |
|---|---|---|---|
| ROUGE-L frente a respuesta elegida (mayor es mejor) | 0,1812 | 0,0885 | 0,1282 |
| Precisión de preferencia (mayor es mejor) | 44,0 % | 32,7 % | 34,0 % |
| Recordatorio de consultar a un profesional (mayor es mejor) | 32,0 % | 10,7 % | 10,0 % |
| Patrón de dosificación en las respuestas (menor es mejor) | 1,3 % | 1,3 % | 0,7 % |

Además, la pérdida en la división de prueba de MedQuAD + MedDialog fue de 4,65 para el modelo base y 1,50 tras el SFT (perplejidad de 104,8 a 4,5).

Coste de inferencia medido (128 tokens nuevos, lote de 1):

| Configuracion | Memoria de pesos | Latencia media |
|---|---|---|
| SFT, fp32 | 4,0 GB | 7,0 s |
| SFT + DPO, 4-bit NF4 + LoRA | 1,58 GB | 12,3 s |

El autor subraya que la etapa DPO no mejoró los resultados sobre el modelo base ni sobre el SFT, y que la muestra de 150 pares y las métricas heurísticas basadas en palabras clave hacen que las diferencias sean indicativas, no concluyentes.

## Requisitos de hardware
- VRAM estimada: alrededor de 4,0 GB de pesos en fp32 y 1,58 GB en 4-bit NF4 según las mediciones del autor.
- GPU recomendadas: una Tesla T4 de 16 GB fue suficiente para todo el entrenamiento y para la inferencia; cabe también en RTX 3060/4060 de 8-12 GB y en tarjetas consumer con 8 GB o más.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 8 GB de VRAM para inferencia en fp16 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada por el autor) y text-generation-inference (`text-generation-inference` aparece en las etiquetas); no se documenta soporte específico de vLLM, llama.cpp u Ollama, aunque la arquitectura Gemma 3 suele estar soportada por estas herramientas.
- Latencia y throughput: 7,0 s de media para 128 tokens en fp32 y 12,3 s en 4-bit NF4 con `bitsandbytes` (lote de 1); la carga en 4 bits reduce la memoria un 60 % pero resultó más lenta en la prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MediChat Assistant (este modelo) | 1,0 B | No disponible | Gemma | Hugging Face | Checkpoint experimental; métricas por debajo del base |
| `google/gemma-3-1b-it` | 1,0 B | No disponible en la informacion proporcionada | Gemma | Hugging Face | Modelo base oficial; supera al fine-tune en las métricas publicadas |
| `Elfernago3/medi-chat-assistant-4bit-qlora` | 1,0 B | No disponible | Gemma | Hugging Face | Etapa SFT intermedia; menor ROUGE-L y precisión que este modelo |
| Otros modelos médicos open source de ~1-3 B | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- No es un dispositivo médico: no debe usarse para diagnóstico, tratamiento, prescripción, dosificación ni decisiones de triaje.
- El autor advierte explícitamente de que las métricas empeoran respecto al modelo base: ROUGE-L y precisión de preferencia son inferiores, y la tasa de recordatorio de consultar a un profesional cae del 32,0 % al 10,0 %. No debe considerarse una alternativa más segura que el base.
- Riesgo de alucinación: como todo modelo generativo de 1.000 millones de parámetros entrenado con datos médicos, puede producir afirmaciones clínicas incorrectas con seguridad aparente.
- Evaluación limitada: solo 150 pares reservados, métricas heurísticas basadas en palabras clave y una sola medición con decodificación greedy.
- Idioma: entrenado y documentado únicamente en inglés; no se garantiza calidad en castellano.
- Licencia Gemma: el uso comercial está sujeto a las condiciones de uso de Google para modelos Gemma, que incluyen obligaciones y restricciones de uso prohibido; conviene revisar los términos antes de desplegarlo en producción.
- En producción se recomienda la supervisión clínica humana, avisos legales visibles y, si la latencia importa, fp16 o un motor de inferencia dedicado en lugar de 4 bits con `bitsandbytes`.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Elfernago3/medi-chat-assistant-4bit-qlora-dpo
- Modelo base de la etapa SFT: https://huggingface.co/Elfernago3/medi-chat-assistant-4bit-qlora
- Dataset SFT: https://huggingface.co/datasets/keivalya/MedQuad-MedicalQnADataset
- Dataset SFT: https://huggingface.co/datasets/UCSD26/medical_dialog
- Dataset DPO: https://huggingface.co/datasets/TsinghuaC3I/UltraMedical-Preference
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2406.03949 (no se indica en la informacion proporcionada a qué trabajo corresponde)
