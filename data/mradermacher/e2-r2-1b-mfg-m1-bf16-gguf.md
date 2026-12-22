# mradermacher/E2-R2-1B-MFG-M1-BF16-GGUF

## Resumen

E2-R2-1B-MFG-M1-BF16 es un modelo de lenguaje de 895.776.032 parámetros (aproximadamente 1B) especializado en fabricación y ingeniería mecánica, desarrollado por el grupo XJTU-Intelligent-Manufacturing1 (Universidad Xi'an Jiaotong). Esta ficha corresponde a la versión cuantizada en GGUF publicada por mradermacher a partir del checkpoint base en BF16. La arquitectura declarada en las etiquetas es `qwen3_5`, lo que indica una familia derivada de Qwen 3.5, y el modelo está orientado a conversación (`conversational`) en chino (`zh`).

El modelo resuelve la necesidad de un asistente de dominio específico para el ámbito manufacturero: consultas técnicas, terminología de ingeniería mecánica y conversaciones técnicas en chino. Su relevancia radica en que un modelo de ~1B parámetros puede ejecutarse en hardware muy modesto (incluso en CPU o GPU de consumo con cuantizaciones Q4), lo que facilita su despliegue local en entornos industriales con requisitos de privacidad o conectividad limitada.

La ficha se centra en la versión GGUF, que ofrece 12 variantes de cuantización desde Q2_K (0,6 GB) hasta f16 (1,9 GB), con licencia Apache 2.0. No se dispone de información pública sobre el contexto máximo, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia qwen3_5 (según etiqueta del repo); detalles internos no disponibles |
| Parámetros totales | 895.776.032 (~1B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `qwen3_5`, lo que sugiere que el modelo base parte de la familia Qwen 3.5 de Alibaba, aunque no se proporcionan detalles sobre número de capas, dimensiones de atención, tipo de normalización ni mecanismos de atención. El tamaño de 895.776.032 parámetros es consistente con un modelo denso de aproximadamente 1B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. El modelo está especializado en fabricación e ingeniería mecánica según las etiquetas (`manufacturing`, `mechanical-engineering`), pero no se detalla el proceso de ajuste ni los datos de dominio utilizados. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en chino, orientada a consultas técnicas de fabricación e ingeniería mecánica.
- Conversación multi-turno (etiqueta `conversational` en el repo).
- Dominio especializado: terminología y conceptos de manufactura y mecánica según las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al chino según el campo `language: zh`.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente técnico de planta en chino: el modelo puede responder consultas sobre procesos de fabricación y terminología mecánica en conversaciones multi-turno, desplegado localmente en un servidor de planta sin conexión a internet.
- Documentación técnica automatizada: generación de borradores de fichas de proceso o descripciones de piezas en chino, aprovechando su especialización de dominio y su reducido tamaño para ejecutarse en hardware de bajo coste.
- Chatbot de soporte interno para operarios: integrado en una intranet industrial, el modelo de ~1B en cuantización Q4 (0,7 GB) puede correr en CPU o en una GPU de gama baja, ofreciendo respuestas en chino sobre procedimientos y equipos.
- Prototipado rápido de asistentes de dominio: al ser un modelo pequeño con licencia Apache 2.0, sirve como base para fine-tuning adicional en subdominios concretos (por ejemplo, control de calidad o mantenimiento predictivo) sin costes de licencia.
- Evaluación de pipelines GGUF: la disponibilidad de 12 cuantizaciones permite comparar calidad y latencia en llama.cpp/Ollama para decidir el equilibrio adecuado en un despliegue embebido.
- Clasificación y resumen de incidencias en chino: el modelo puede resumir informes de averías o incidencias de producción y categorizarlas, siempre que se valide su calidad en la tarea concreta, ya que no hay benchmarks publicados.
- Educación y formación técnica: uso como tutor conversacional en chino para conceptos básicos de ingeniería mecánica en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB en Q2_K/Q3_K/Q4_K; 0,9-1,1 GB en Q6_K/Q8_0; 1,9 GB en f16 (más overhead de contexto KV, no cuantificado en la información disponible).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente para las cuantizaciones Q4-Q8; no se requiere A100/H100. Una RTX 3060, RTX 4060 o incluso iGPU con memoria compartida puede alojar el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1650 4 GB o superior) y también en CPU con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo base usa `transformers` con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (~1B) se espera inferencia en tiempo real en GPU de consumo y velocidad aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de contexto que permitan una comparativa rigurosa. Como referencia cualitativa de la categoría (~1B, licencia permisiva, orientado a chino):

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| E2-R2-1B-MFG-M1-BF16 (GGUF) | ~0,9B | No disponible | Apache 2.0 | Especializado en fabricación/ingeniería mecánica, solo chino |
| Qwen 2.5 1.5B | ~1,5B | No disponible en esta ficha | Apache 2.0 | Modelo generalista multilingüe de la misma familia base |
| Llama 3.2 1B | ~1,2B | No disponible en esta ficha | Llama Community License | Generalista, multilingüe, licencia con restricciones |

La comparativa detallada de rendimiento no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado principalmente en chino y en un dominio técnico concreto, puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluaciones publicadas. En un modelo de ~1B especializado, la precisión factual en detalles técnicos debe validarse antes de uso en producción.
- Limitaciones de contexto o idioma: el modelo declara únicamente chino (`zh`); no hay garantía de buen rendimiento en castellano u otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar la licencia del modelo base original (XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16), que también figura como Apache 2.0 en los metadatos.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad (el propio autor marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación. No hay información sobre el chat template ni sobre el formato exacto de prompts, por lo que debe consultarse el modelo base para el uso correcto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/E2-R2-1B-MFG-M1-BF16-GGUF
- Modelo base: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16
- Página de descargas del cuantizador: https://hf.tst.eu/model#E2-R2-1B-MFG-M1-BF16-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
