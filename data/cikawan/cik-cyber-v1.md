# Cikawan/CIK-CYBER-V1

## Resumen

CIK-CYBER-V1 es un adaptador LoRA publicado por el usuario Cikawan sobre el modelo base Qwen/Qwen2.5-3B-Instruct. La model card lo presenta bajo el nombre "INDO-PENTEST AI" y lo describe como un ajuste fino orientado a tareas de seguridad defensiva: triaje de hallazgos en auditorias de seguridad web autorizadas, identificacion de riesgos de falsos positivos y recomendaciones de remediacion, con salida principalmente en indonesio.

El modelo se distribuye como adaptador LoRA con licencia Apache 2.0 y etiquetas que cubren ciberseguridad, AppSec, seguridad defensiva y asistencia en pentesting. Su relevancia actual es limitada pero acotada: ocupa un nicho poco cubierto, el de asistentes de seguridad en indonesio sobre un modelo pequeño de 3.000 millones de parametros, desplegable en hardware modesto mediante PEFT y transformers.

La ficha se basa unicamente en la informacion disponible en Hugging Face: no se han publicado resultados de benchmarks ni metricas de evaluacion, y el repositorio registra 0 descargas y 0 likes en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (modelo base de 3.000 millones; rango del adaptador no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16; el adaptador es compatible con cuantizacion del modelo base via PEFT) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA para PEFT (pesos del base en safetensors via Hugging Face) |

## Arquitectura y entrenamiento

CIK-CYBER-V1 no es un modelo entrenado desde cero, sino un adaptador LoRA montado sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. La model card menciona que el ajuste se realizo sobre un dataset de conocimiento defensivo denominado `indo-pentest-ai` (`hf_dataset/train.jsonl`), orientado a triaje de hallazgos de auditoria web, analisis de falsos positivos y propuestas de remediacion en indonesio.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la configuracion del adaptador (rango, alpha, modulos objetivo), la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card tambien menciona compatibilidad con una variante de 7B, aunque el identificador publicado corresponde a la variante de 3B.

## Capacidades

- Generacion de texto en indonesio e ingles, con foco en seguridad defensiva.
- Triaje de hallazgos de auditoria de seguridad web: clasificacion de severidad y priorizacion.
- Identificacion de riesgos de falsos positivos en resultados de escaneo.
- Recomendaciones de remediacion para vulnerabilidades y configuraciones inseguras (por ejemplo, cabeceras de seguridad ausentes).
- Conversacion multi-turno mediante plantilla de chat de Qwen2.5 (system/user/assistant).
- Soporte multilingue limitado a indonesio e ingles.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Triaje de hallazgos de auditoria web: el modelo recibe la descripcion de un hallazgo y devuelve una propuesta de severidad, justificacion y remediacion en indonesio, adecuado para equipos de seguridad locales que trabajan en ese idioma.
- Revision de cabeceras de seguridad: consultas como la del ejemplo de la model card permiten obtener explicaciones y pasos de correccion para cabeceras ausentes o mal configuradas.
- Filtrado de falsos positivos: el adaptador esta entrenado para senalar cuando un hallazgo de un escaner es probablemente un falso positivo, reduciendo el trabajo manual del analista.
- Asistencia a desarrolladores en revisiones de codigo: integrable en flujos de revision para explicar riesgos de seguridad en fragmentos de codigo y sugerir correcciones.
- Generacion de informes de remediacion: a partir de una lista de hallazgos, el modelo puede redactar borradores de informe en indonesio con recomendaciones priorizadas.
- Formacion interna en AppSec: uso como asistente conversacional para explicar conceptos de seguridad defensiva a desarrolladores no especializados, con coste de inferencia bajo gracias al tamano de 3B.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 3B, puede ejecutarse en una unica GPU de consumo, lo que facilita pruebas internas de equipos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K ni evaluaciones especificas de seguridad) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el modelo base de 3B requiere aproximadamente 6-7 GB de VRAM, mas el pequeno overhead del adaptador LoRA; en cuantizacion de 4 bits puede reducirse a unos 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060, RTX 4090, A10, L4); para cuantizacion de 4 bits basta con 4 GB.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o superiores.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); el adaptador puede fusionarse con el base para usarse con vLLM, llama.cpp, Ollama o TGI, aunque estos flujos no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIK-CYBER-V1 (LoRA sobre Qwen2.5-3B-Instruct) | 3B (base) + adaptador | No disponible (base: 32.768) | Seguridad defensiva en indonesio | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Otros asistentes de seguridad en indonesio | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la mejora frente al modelo base en tareas de seguridad.
- El modelo esta disenado exclusivamente para auditorias autorizadas; la model card prohibe explicitamente su uso para explotacion sin permiso o para eludir controles de seguridad y WAF. No hay garantia tecnica de que el modelo rechace solicitudes ofensivas.
- Riesgo de alucinacion inherente a un modelo de 3B: puede inventar CVE, configuraciones o remediaciones incorrectas; toda salida debe revisarse por un analista humano.
- Cobertura linguistica limitada a indonesio e ingles; el rendimiento en castellano no esta documentado.
- El adaptador no especifica configuracion LoRA (rango, modulos) ni hiperparametros de entrenamiento, lo que dificulta reproducir el ajuste.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (30 de diciembre de 2026), por lo que es un artefacto sin validacion comunitaria.
- La model card menciona un identificador de adaptador distinto (`<USERNAME>/indo-pentest-ai-3b-lora`) y compatibilidad con una variante de 7B, lo que genera ambiguedad sobre el artefacto exacto publicado.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial esta sujeto a las condiciones del modelo base Qwen2.5-3B-Instruct, tambien Apache 2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cikawan/CIK-CYBER-V1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
