# joshuarock/studyverse-qwen25-3b-tutor

## Resumen

StudyVerse Qwen 2.5 3B Tutor es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, desarrollado por el usuario joshuarock bajo el paraguas del proyecto StudyVerse. El modelo está especializado en tareas educativas: explicaciones académicas ancladas a un temario, generación de cuestionarios en JSON, análisis de errores y acompañamiento emocional del estudiante. Se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF (cuantización q4_k_m), lo que facilita su despliegue en entornos con recursos limitados.

El modelo parte de la arquitectura transformer densa de Qwen2.5, con 3.085.938.688 parámetros totales, y se ha entrenado mediante QLoRA con la librería Unsloth sobre una versión cuantizada a 4 bits del modelo base. Su propuesta diferencial no es tanto el rendimiento bruto como la incorporación de modos de operación explícitos (tutor, quiz, diagnostic, companion) que estructuran la respuesta según el contexto pedagógico.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: adaptar un modelo pequeño y permisivo a un dominio vertical concreto (educación STEM) y publicarlo con formatos ligeros para inferencia en CPU o en GPU de consumo. Su ventana de contexto heredada de Qwen2.5 y su tamaño contenido lo hacen apto para demos en Hugging Face Spaces o despliegues locales con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | GGUF q4_k_m; base entrenado en bnb-4bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen2.5-3B-Instruct, un transformer denso decoder-only de la familia Qwen2, con 3.085.938.688 parámetros. El ajuste se realizó mediante QLoRA sobre la versión `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, es decir, el modelo base cuantizado a 4 bits con bitsandbytes y optimizado con Unsloth para reducir el coste de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

La model card indica que el ajuste se realizó sobre el currículo académico de StudyVerse, fórmulas, errores comunes en exámenes y soporte de bienestar estudiantil. La innovación principal no es arquitectónica sino de diseño de instrucciones: el modelo expone cuatro modos de operación (`tutor`, `quiz`, `diagnostic`, `companion`) que condicionan el formato y el tono de la respuesta, incluyendo salida JSON estricta para cuestionarios y formato KaTeX para fórmulas matemáticas.

## Capacidades

- Generación de texto conversacional orientada a explicaciones académicas concisas y ancladas a un temario.
- Formateo de fórmulas matemáticas en KaTeX dentro de las respuestas del modo tutor.
- Generación de cuestionarios de práctica en JSON estricto, pensados para consumo directo por una interfaz interactiva.
- Análisis diagnóstico de errores: identificación de la causa raíz de un fallo y propuesta de pasos de remediación.
- Acompañamiento emocional con soporte de líneas de crisis, según la model card.
- Soporte de conversación multi-turno (pipeline text-generation, conversational).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Tutoría académica automatizada: el modelo se invoca con el prefijo `[Mode: tutor]` para generar explicaciones concisas de conceptos STEM con fórmulas en KaTeX, adecuado para integrarse en una plataforma de estudio que renderice matemáticas en el navegador.
- Generación de cuestionarios interactivos: con `[Mode: quiz]` produce preguntas de práctica en JSON estricto, lo que permite a un frontend consumirlas sin postprocesado y construir tests autoevaluables.
- Diagnóstico de errores del estudiante: en `[Mode: diagnostic]` analiza una respuesta incorrecta, identifica la causa raíz y propone pasos de remediación, útil en sistemas de feedback automático sobre ejercicios.
- Acompañamiento y bienestar estudiantil: en `[Mode: companion]` ofrece respuestas empáticas con derivación a líneas de ayuda, apropiado para un chat de apoyo dentro de una app educativa, siempre con supervisión humana.
- Despliegue en demos de bajo coste: al publicarse en GGUF q4_k_m, puede servirse en Hugging Face Spaces con CPU Basic o localmente con Ollama, lo que facilita prototipos y pruebas de concepto sin GPU.
- Asistente de repaso para exámenes: combinando los modos tutor y quiz, el modelo puede generar un plan de repaso con explicaciones y preguntas de comprobación sobre un temario concreto.
- Integración en pipelines de generación de material docente: dado su tamaño de 3B y su licencia Apache 2.0, puede ejecutarse en servidores modestos para producir borradores de explicaciones y ejercicios que luego revisa un docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 6,2 GB solo para pesos; en GGUF q4_k_m, en torno a 2 GB de pesos más overhead de contexto.
- GPU recomendadas: A100 o H100 para servir en FP16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para FP16 en una sola GPU.
- Cabe en GPU de consumo: sí; en q4_k_m es viable en GPUs con 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) e incluso en CPU.
- Opciones de despliegue: llama.cpp / llama-cpp-python, Ollama, Hugging Face Spaces (CPU Basic), transformers con safetensors; vLLM y TGI no están documentados en la información disponible para este ajuste.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| StudyVerse Qwen 2.5 3B Tutor | 3,09 B | no disponible | Apache 2.0 | HF (safetensors, GGUF) | Fine-tuning educativo con modos explícitos |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según documentación del base) | Apache 2.0 | HF, Ollama | Modelo base generalista; mayor cobertura idiomática |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | HF, Ollama | Licencia con restricciones de uso comercial |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | HF, Ollama | Enfoque fuerte en razonamiento y código |

La comparativa se basa en datos públicos de los modelos alternativos; los valores de contexto del modelo StudyVerse no se detallan en su model card y se asume que hereda los del base, aunque no se confirma en la información disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad.
- Al ser un fine-tuning sobre un dataset educativo propietario no documentado, existe riesgo de sobreajuste al temario de StudyVerse y de respuestas pobres fuera de ese dominio.
- Riesgo de alucinación en contenido académico: las fórmulas y explicaciones deben verificarse, especialmente en matemáticas y ciencias.
- El modo `companion` aborda soporte emocional y líneas de crisis; no debe usarse como sustituto de atención profesional y requiere supervisión y salvaguardas en producción.
- No se documentan evaluaciones de sesgo, seguridad ni red-teaming en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de entrenamiento deben cumplir también sus respectivas condiciones.
- No se especifican la longitud de contexto efectiva ni el comportamiento del modelo con prompts largos; conviene validarlo antes de desplegarlo en producción.
- El número de descargas (325) y la ausencia de likes sugieren un modelo poco validado por la comunidad; no hay evidencia independiente de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshuarock/studyverse-qwen25-3b-tutor
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo original Qwen2.5-3B-Instruct: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
