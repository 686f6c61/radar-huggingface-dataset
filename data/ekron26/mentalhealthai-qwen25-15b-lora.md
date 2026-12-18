# ekron26/mentalhealthai-qwen25-15b-lora

## Resumen

MentalHealthAI-Qwen2.5-1.5B es un ajuste fino experimental del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario ekron26 en Hugging Face, orientado a conversaciones de apoyo emocional y bienestar mental no clinico. El modelo se ha adaptado mediante Supervised Fine-Tuning (SFT) con Low-Rank Adaptation (LoRA), lo que permite especializar el comportamiento conversacional del modelo base sin reentrenar todos sus parametros.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de aproximadamente 1.540 millones de parametros con una ventana de contexto de 32.768 tokens (segun el informe tecnico de Qwen2.5, arXiv:2412.15115). El ajuste fino se ha realizado sobre un pequeno conjunto de conversaciones sinteticas de bienestar mental en ingles, con el objetivo de mejorar la empatia, la comunicacion de apoyo y el establecimiento de limites de seguridad apropiados.

Es relevante ahora porque explora el uso de modelos open-weight ligeros (1,5B) para aplicaciones de chatbot de salud mental accesibles, demostrando la aplicacion de PEFT (LoRA) a un caso de uso sensible. No obstante, el propio autor lo describe como experimental y no validado clinicamente, por lo que su uso debe limitarse a investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | Aproximadamente 1.540 millones (modelo base); adaptador LoRA de bajo rango |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (dataset de ajuste fino); el modelo base soporta multiples idiomas, pero el ajuste no se ha evaluado en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, libreria PEFT) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en la arquitectura Qwen2.5, con aproximadamente 1.540 millones de parametros. El ajuste fino se ha realizado mediante Supervised Fine-Tuning (SFT) combinado con Low-Rank Adaptation (LoRA), tecnicas implementadas con las librerias Hugging Face Transformers, PEFT y TRL. LoRA congela los pesos originales e introduce matrices de bajo rango entrenables, lo que reduce drasticamente el coste computacional y el tamano del artefacto resultante (0,1 GB en el repositorio).

El dataset de entrenamiento consiste en una coleccion pequena de conversaciones sinteticas de bienestar mental en ingles. No se han publicado detalles sobre el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el ajuste se centra en la capacidad de respuesta conversacional, la comunicacion empatica, el lenguaje de apoyo y el establecimiento de limites de seguridad apropiados. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas empaticas y de apoyo.
- Comprension y respuesta a preguntas generales sobre bienestar emocional y salud mental no clinica.
- Fomento de la busqueda de ayuda profesional y derivacion a recursos apropiados cuando es necesario.
- Mantenimiento de conversaciones multi-turno con contexto largo (hasta 32.768 tokens, heredado del modelo base).
- Capacidad multilingue limitada: el modelo base soporta varios idiomas, pero el ajuste fino se ha realizado solo en ingles y no se ha evaluado en otros idiomas (el autor menciona explicitamente Kiswahili como no evaluado).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (etiquetas think), vision ni audio en la informacion proporcionada.
- Integracion prevista via API de inferencia o backend de aplicacion (FastAPI), segun la model card.

## Casos de uso

- Chatbot educativo de bienestar emocional: el modelo puede gestionar conversaciones multi-turno sobre estres, ansiedad o estado de animo general, ofreciendo respuestas de apoyo no clinicas y derivando a profesionales cuando detecta situaciones que lo requieren. Es adecuado por su ventana de contexto amplia y su ajuste especifico en lenguaje empatico.
- Prototipo de investigacion en IA conversacional responsable: sirve como base para estudiar el impacto de SFT+LoRA en modelos ligeros aplicados a dominios sensibles, permitiendo iterar rapidamente sobre el adaptador sin reentrenar el modelo completo.
- Demostracion de PEFT en salud digital: el adaptador LoRA de bajo rango (0,1 GB) facilita desplegar y comparar variantes del modelo en entornos con recursos limitados, util para equipos que investigan tecnicas de adaptacion eficiente.
- Backend de aplicacion web de apoyo emocional: la model card describe una integracion concreta con un frontend que recoge la entrada del usuario, un backend FastAPI que gestiona las peticiones y el modelo alojado que genera las respuestas, con controles de seguridad y privacidad alrededor de la interaccion.
- Generacion de informacion general sobre bienestar mental: el modelo puede responder preguntas frecuentes sobre tecnicas de autocuidado, higiene del sueno o gestion del estres, siempre con la advertencia de que no sustituye a un profesional.
- Fomento de conductas de busqueda de ayuda: en escenarios educativos, el modelo puede orientar al usuario hacia recursos profesionales o lineas de atencion, funcionando como primer punto de contacto no clinico.
- Evaluacion de sesgos y seguridad en modelos ligeros: investigadores pueden usar este ajuste para analizar como un modelo de 1,5B maneja mensajes sensibles y si el SFT+LoRA introduce o mitiga comportamientos inseguros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 1,54B parametros, en precision FP16 requiere alrededor de 3-4 GB de VRAM; en cuantizacion de 8 bits, aproximadamente 2 GB; en 4 bits, alrededor de 1-1,5 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados por el autor.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, asi como en GPUs de datacenter como A100 o H100, aunque estas ultimas son sobredimensionadas para 1,5B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM en FP16, o menos con cuantizacion.
- Opciones de despliegue: Hugging Face Transformers con PEFT (cargando el adaptador LoRA sobre el modelo base), vLLM (previa fusion del adaptador), llama.cpp u Ollama (previa conversion a GGUF y fusion del adaptador), TGI. La model card menciona integracion via API de inferencia y backend FastAPI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MentalHealthAI-Qwen2.5-1.5B (este) | ~1,54B (base) + LoRA | 32.768 tokens | Apache 2.0 | Bienestar mental no clinico, ingles | Hugging Face (ekron26) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | Apache 2.0 | Instrucciones generales, multilingue | Hugging Face (oficial) |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32.768 tokens | Apache 2.0 | Instrucciones generales, multilingue | Hugging Face (oficial) |
| Llama-3.2-1B-Instruct | ~1,24B | 128.000 tokens | Llama 3.2 Community License | Instrucciones generales | Hugging Face (Meta) |

El modelo se diferencia de los modelos base generalistas por su ajuste especifico en conversaciones de bienestar mental, pero carece de evaluaciones publicadas que permitan comparar su rendimiento real frente a alternativas. Frente a Qwen2.5-1.5B-Instruct comparte arquitectura y licencia, anadiendo el adaptador LoRA especializado. Frente a Llama-3.2-1B-Instruct, este ultimo ofrece mayor contexto (128K) pero una licencia comunitaria con restricciones adicionales.

## Limitaciones y advertencias

- Dataset de entrenamiento limitado: consiste en una coleccion pequena de conversaciones sinteticas de bienestar mental, que no representa la diversidad de experiencias reales en salud mental.
- Riesgo de alucinacion: el modelo puede generar informacion inexacta, enganosa o sin respaldo.
- Limitaciones culturales y linguisticas: el ajuste se ha realizado en ingles y no se ha evaluado en otros idiomas (el autor menciona Kiswahili explicitamente) ni en contextos culturales diversos.
- Sin validacion clinica: el modelo no ha pasado validacion clinica y no debe usarse para diagnostico, tratamiento ni evaluacion profesional de salud mental.
- Limitaciones de seguridad: puede no reconocer mensajes de crisis o producir respuestas inadecuadas ante situaciones sensibles; el ajuste fino por si solo no garantiza comportamiento seguro.
- Sesgos heredados: el modelo base puede contener sesgos demograficos, culturales y linguisticos que el ajuste fino no elimina automaticamente.
- Restricciones de uso: la licencia Apache 2.0 aplica al modelo, pero esta sujeta a los terminos de licencia y redistribucion de los componentes y datos de entrenamiento incluidos.
- Usos fuera de alcance: no debe usarse para diagnosticar condiciones de salud mental, recomendar o prescribir medicacion, elaborar planes de tratamiento individualizados, sustituir a profesionales cualificados, realizar evaluaciones clinicas autonomas, determinar riesgo de suicidio o autolesion, proporcionar intervencion en crisis de forma independiente, tomar decisiones clinicas ni procesar registros de pacientes identificables sin autorizacion y salvaguardas adecuadas.
- No debe presentarse como terapeuta cualificado, profesional medico ni sistema de salud mental validado clinicamente.
- El autor recomienda usar el modelo solo para investigacion y experimentacion educativa, comunicar claramente que las respuestas son generadas por IA, no basar decisiones clinicas en el contenido generado y evitar introducir datos identificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ekron26/mentalhealthai-qwen25-15b-lora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Informe tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentacion de Transformers: https://huggingface.co/docs/transformers/
- Documentacion de PEFT: https://huggingface.co/docs/peft/
- Documentacion de TRL: https://huggingface.co/docs/trl/
