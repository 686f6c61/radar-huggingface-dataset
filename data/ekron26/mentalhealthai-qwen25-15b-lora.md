# ekron26/mentalhealthai-qwen25-15b-lora

## Resumen

MentalHealthAI-Qwen2.5-1.5B es un ajuste fino experimental del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario ekron26, orientado a conversaciones de apoyo sobre bienestar emocional. El modelo parte de la arquitectura decoder-only de Qwen2.5 (1.540 millones de parametros) y se adapta mediante Supervised Fine-Tuning (SFT) con Low-Rank Adaptation (LoRA), lo que permite especializar el comportamiento conversacional sin reentrenar todos los parametros originales. El objetivo declarado es ofrecer respuestas empaticas y no clinicas, ademas de informacion general sobre salud mental y derivacion hacia apoyo profesional.

El modelo se presenta como una prueba de concepto para explorar el uso de modelos abiertos ligeros en aplicaciones de chatbot de bienestar mental accesibles. No esta validado clinicamente y su dataset de ajuste consiste en un pequeno conjunto de conversaciones sinteticas en ingles. La relevancia actual radica en su caracter experimental y en la documentacion explicita de limites de seguridad, mas que en un rendimiento competitivo.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | Aproximadamente 1.540 millones (1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct; valor no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (adaptador LoRA en safetensors; cuantizaciones del modelo fusionado no publicadas) |
| Idiomas soportados | Ingles (datos de ajuste); el modelo base soporta varios idiomas, pero el ajuste no se ha evaluado en otros idiomas |
| Licencia | Apache 2.0, sujeta a los terminos de los componentes y datos de entrenamiento incluidos |
| Formato de pesos | Safetensors (adaptador LoRA via PEFT); el repositorio reporta 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen2.5-1.5B-Instruct, con aproximadamente 1.540 millones de parametros. Sobre esta base se aplica un ajuste supervisado (SFT) combinado con LoRA, tecnica de adaptacion eficiente en parametros que congela los pesos originales e introduce matrices de bajo rango entrenables. El entrenamiento se realizo con las librerias Hugging Face Transformers, PEFT y TRL.

El dataset de ajuste consiste en una coleccion pequena de conversaciones sinteticas sobre bienestar mental en ingles. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango y alpha de LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes tecnico reside en el uso de LoRA para adaptar un modelo pequeno a un dominio sensible con recursos limitados.

## Capacidades

- Generacion de texto conversacional en ingles con tono empatico y no enjuiciador.
- Respuestas de apoyo sobre bienestar emocional general y informacion no clinica de salud mental.
- Fomento de la busqueda de ayuda profesional y derivacion hacia recursos de apoyo.
- Conversaciones multi-turno dentro de los limites de contexto del modelo base.
- Capacidad multilingue heredada del modelo base, aunque no evaluada tras el ajuste.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado para este ajuste.
- Modo de razonamiento explicito (etiquetas think): no documentado para este ajuste.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Prototipo de chatbot de bienestar emocional: el modelo puede mantener conversaciones de apoyo multi-turno con respuestas empaticas, adecuado para validar interfaces y flujos antes de invertir en modelos mayores.
- Investigacion sobre IA conversacional responsable: sirve como banco de pruebas para estudiar como un modelo pequeno ajustado con LoRA maneja limites de seguridad y derivacion a profesionales.
- Demostracion educativa de fine-tuning eficiente: permite ilustrar un pipeline completo de SFT con LoRA sobre un modelo de 1.5B en entornos con recursos modestos.
- Backend de aplicaciones de bienestar con FastAPI: la model card describe una integracion frontend, backend FastAPI y modelo alojado, por lo que encaja en arquitecturas de servicio sencillas.
- Generacion de material informativo no clinico: el modelo puede redactar explicaciones generales sobre habitos saludables, gestion del estres o busqueda de apoyo, siempre con supervision humana.
- Evaluacion de riesgos en dominios sensibles: util para estudiar fallos de reconocimiento de mensajes de crisis y disenar capas de seguridad externas antes de un despliegue real.
- Filtrado y derivacion en aplicaciones de triaje no clinico: puede orientar al usuario hacia recursos profesionales cuando detecta necesidades que exceden su alcance, como paso previo a un sistema con validacion clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16: aproximadamente 3-4 GB para los pesos del modelo base de 1.5B, mas memoria para el adaptador LoRA y el contexto.
- VRAM estimada en cuantizacion de 8 bits: del orden de 2 GB; en 4 bits, alrededor de 1-1.5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM, especialmente con cuantizacion.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama si se generan pesos GGUF del modelo fusionado (no publicados).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MentalHealthAI-Qwen2.5-1.5B (este modelo) | 1.5B | No disponible | Apache 2.0 | Hugging Face, adaptador LoRA | Ajuste experimental en bienestar mental, solo ingles, sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base generalista, sin especializacion en salud mental |
| Modelos de bienestar mental de mayor tamano | Variable | Variable | Variable | Variable | No disponible una comparativa verificable en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dataset de ajuste limitado: coleccion pequena de conversaciones sinteticas que no representa la diversidad real de experiencias de salud mental.
- Riesgo de alucinacion: puede generar informacion inexacta, enganosa o sin respaldo.
- Limitacion idiomatica: el ajuste se realizo en ingles; no se ha evaluado adecuadamente en otros idiomas ni contextos culturales.
- Sin validacion clinica: no debe usarse para diagnostico, tratamiento ni evaluacion profesional de salud mental.
- Limitaciones de seguridad: puede no reconocer mensajes de crisis o responder de forma inadecuada ante situaciones sensibles; el fine-tuning no garantiza comportamiento seguro.
- Sesgos heredados: el modelo base puede contener sesgos demograficos, culturales y linguisticos que el ajuste no elimina.
- Restricciones de uso: la licencia Apache 2.0 esta sujeta a los terminos de los componentes y datos de entrenamiento incluidos; el uso comercial requiere revision legal propia.
- Prohibiciones explicitas: no usar para prescribir medicacion, planes de tratamiento individualizados, evaluacion autonoma de riesgo suicida ni intervencion en crisis de forma independiente.
- Repositorio sin pesos visibles: el tamano reportado es 0.0 GB, por lo que la disponibilidad efectiva de los archivos del adaptador debe verificarse antes de su uso.
- Cero descargas y un solo like en el momento de la consulta: escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekron26/mentalhealthai-qwen25-15b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Informe tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentacion de Transformers: https://huggingface.co/docs/transformers/
- Documentacion de PEFT: https://huggingface.co/docs/peft/
- Documentacion de TRL: https://huggingface.co/docs/trl/
