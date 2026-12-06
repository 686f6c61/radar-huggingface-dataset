# mradermacher/Guardrail-Censor-8B-GGUF

## Resumen

Guardrail-Censor-8B es un modelo de clasificación y moderación de contenido orientado a la seguridad de agentes, desarrollado originalmente por cloud-ru-tech y cuantizado a GGUF por mradermacher. Su función principal es actuar como una barrera de seguridad (guardrail) que detecta contenido nocivo y, de forma destacable, ataques de inyección de prompt (incluida la inyección indirecta a través de tool calls y conversaciones multi-turno), que son vectores de ataque habituales contra agentes basados en LLM.

El modelo parte de una arquitectura tipo Qwen3 de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones), destilada mediante conocimiento y afinada con SimPO, según los tags de la model card. Está pensado para integrarse en pipelines de agentes y sistemas de moderación dinámica con políticas configurables (whitelist/blocklist), y soporta ruso e inglés como idiomas principales.

Esta ficha describe la versión cuantizada GGUF publicada por mradermacher, que ofrece múltiples niveles de cuantización (desde Q2_K de 3,4 GB hasta f16 de 16,5 GB) para facilitar el despliegue en hardware de consumo y en entornos con llama.cpp u Ollama. Su licencia Apache 2.0 y su enfoque específico en seguridad de agentes lo hacen relevante para equipos que necesitan una capa de defensa local y de baja latencia frente a la inyección de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags de la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna más allá de los tags, que apuntan a una base Qwen3 y a un proceso de destilación de conocimiento (knowledge-distillation) seguido de optimización con SimPO (Simple Preference Optimization). El modelo base es cloud-ru-tech/Guardrail-Censor-8B, con 8.190.735.360 parámetros totales según los safetensors publicados.

Los tags indican que el modelo está especializado en seguridad: moderación de contenido, detección de inyección de prompt (directa e indirecta), seguridad de agentes, conversaciones multi-turno, tool calls y políticas dinámicas con whitelist y blocklist. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de RLHF/DPO más allá de la mención a SimPO. Esta versión concreta es una cuantización estática (quantize_version 2, output_tensor_quantised 1) realizada por mradermacher; no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación.

## Capacidades

- Clasificación de seguridad y moderación de contenido: detección de contenido nocivo en entradas y salidas de un LLM.
- Detección de inyección de prompt directa e indirecta (incluida la inyección indirecta vía tool calls y resultados de herramientas).
- Análisis de conversaciones multi-turno para detectar ataques que se construyen a lo largo de varios turnos.
- Evaluación de tool calls y argumentos de herramientas para identificar llamadas maliciosas o manipuladas.
- Aplicación de políticas dinámicas configurables mediante whitelist y blocklist.
- Soporte multilingüe limitado a ruso e inglés.
- Integración con transformers y con ecosistema GGUF (llama.cpp, Ollama, vLLM según tags).
- Orientado a despliegue como guardrail en pipelines de agentes y sistemas de moderación.

## Casos de uso

- Moderación de entrada en agentes conversacionales: el modelo se coloca antes del LLM principal para filtrar mensajes de usuario que contengan intentos de inyección de prompt o contenido nocivo, aprovechando su entrenamiento específico en seguridad de agentes.
- Protección frente a inyección indirecta en tool calls: se evalúan los resultados devueltos por herramientas externas (APIs, navegación web, correo) antes de pasarlos al agente, detectando instrucciones maliciosas embebidas en esos datos.
- Cumplimiento de políticas en plataformas de contenido generado: se usa como clasificador de salida para bloquear respuestas que violen las políticas configuradas mediante listas de permitidos y bloqueados.
- Seguridad en pipelines multi-turno: análisis del historial completo de una conversación para detectar ataques por acumulación de contexto que no se detectarían turno a turno.
- Filtro de seguridad en asistentes de atención al cliente: capa de bajo coste (cuantización Q4_K_M de 5,1 GB) que se ejecuta en local antes de derivar al modelo generativo principal.
- Auditoría y registro de intentos de ataque: clasificación de tráfico sospechoso para generar alertas y métricas de seguridad en despliegues de agentes en producción.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en GGUF con llama.cpp en hardware de consumo, permite moderar contenido sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,4 GB, Q4_K_M ~5,1 GB, Q5_K_M ~6,0 GB, Q6_K ~6,8 GB, Q8_0 ~8,8 GB, f16 ~16,5 GB (tamaños de archivo; la VRAM real requiere margen adicional para contexto y overhead).
- GPU recomendadas: para f16, GPU con 24 GB o más (RTX 3090/4090, A100, H100); para Q4_K_M y Q5_K_M, GPU de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q2_K a Q8_0) en tarjetas de 8 GB o más; f16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags), transformers con el modelo base en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Guardrail-Censor-8B (esta ficha) | 8,19 B | no disponible | Guardrail / seguridad de agentes, inyección de prompt | Apache 2.0 | GGUF, safetensors |
| Llama Guard (familia) | variable (1B-8B+) | no disponible | Moderación de contenido | Licencia Llama | safetensors, GGUF |
| ShieldGemma | variable | no disponible | Moderación de contenido | Términos Gemma | safetensors, GGUF |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y enfoque. La ventaja diferencial de Guardrail-Censor-8B frente a moderadores genéricos es su especialización declarada en inyección de prompt indirecta, tool calls y políticas dinámicas, además de una licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se dispone de información sobre la longitud de contexto soportada, lo que dificulta planificar despliegues con historiales largos.
- Riesgo de falsos positivos y falsos negativos inherente a los clasificadores de seguridad; requiere validación con datos propios antes de producción.
- Al ser un modelo de moderación, puede presentar sesgos en la definición de "contenido nocivo" heredados de sus datos de entrenamiento y de la política de destino.
- No se documentan benchmarks ni evaluaciones de robustez frente a ataques adversariales, por lo que su eficacia real frente a inyección de prompt no está cuantificada en la información disponible.
- Esta versión es una cuantización de terceros (mradermacher); las cuantizaciones de baja precisión (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar la precisión de clasificación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base cloud-ru-tech/Guardrail-Censor-8B y de los datos de entrenamiento antes de un uso comercial crítico.
- El repositorio cuantizado no incluye la model card completa del modelo original, por lo que faltan detalles de entrenamiento y evaluación.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Guardrail-Censor-8B-GGUF
- Modelo base: https://huggingface.co/cloud-ru-tech/Guardrail-Censor-8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Guardrail-Censor-8B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
