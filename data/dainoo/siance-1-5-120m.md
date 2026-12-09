# DAINOO/Siance-1.5-120M

## Resumen

Siance-1.5-120M es un modelo de lenguaje pequeño (SLM) de aproximadamente 120 millones de parámetros desarrollado desde cero por DAINOO. Se distribuye bajo licencia Apache 2.0 y está orientado a conversación bilingüe castellano-inglés con un diseño explícito de memoria externa: el modelo consulta fuentes separadas para la conversación (`conv`), el conocimiento factual (`kb`) y los cálculos (`math`), en lugar de intentar retenerlo todo en los pesos. La versión 1.5 corresponde a la corrida interna `medium2` y refina la receta de ajuste supervisado con LoRA de la versión 1.4.

El objetivo declarado del proyecto es que el modelo prefiera responder "no lo sé" antes que inventar datos. Según la model card, en la batería propia de 55 casos no produjo invenciones sin evidencia (0/8 fallos), aunque empeoró en tareas de agregación de varios hechos y en recordar el nombre del interlocutor respecto a 1.4.

Es relevante ahora por su enfoque poco habitual: un modelo entrenado desde cero, en castellano, con arquitectura estilo Llama, tool use y memoria externa, empaquetado en un formato propio (SIAN) para su motor web y no como checkpoint de `transformers`. Esto limita su uso directo con el ecosistema estándar, pero lo convierte en un caso interesante para investigar SLM con memoria aumentada y calibración de abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, entrenado desde cero |
| Parametros totales | ~120M (la model card cita ~125M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | Castellano (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio `SIAN` / `siance-web-1` (`siance_web_15_medium2.bin`, fp16) + `tokenizer.json`; no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

La model card describe Siance como una familia de modelos estilo Llama construidos desde cero, con ajuste supervisado (SFT) mediante LoRA. La versión 1.5 (`medium2`) mantiene la misma receta de SFT que 1.4 (`medium`) e introduce datos nuevos: un banco de hechos ampliado (114 países y unos 195 hechos libres), mayor peso a la memoria y una mezcla pequeña de charla y cuentos en inglés (3 % + 1 %).

La innovación principal no está en la arquitectura del transformer, sino en el diseño de memoria externa: el modelo se apoya en fuentes separadas para conversación, conocimiento y matemáticas, y se entrena para abstenerse cuando no hay evidencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo RLHF o DPO. Tampoco se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en castellano e inglés.
- Uso de herramientas y memoria externa: consulta de `conv`, `kb` y `math` para conversación, conocimiento y cuentas.
- Tool calling / function calling orientado a esas fuentes de memoria.
- Abstención calibrada: el modelo está entrenado para responder "no lo sé" en lugar de inventar.
- Recuperación de hechos de un banco de conocimiento de 114 países y unos 195 hechos libres.
- Razonamiento aritmético básico mediante el módulo `math`.
- Capacidad multilingüe limitada a castellano e inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional de dominio acotado: el modelo puede gestionar diálogos multi-turno apoyándose en la memoria `conv` y en el banco de hechos `kb`, lo que lo hace adecuado para un bot de información factual con respuestas verificables.
- Atención al cliente con base de conocimiento controlada: al consultar `kb` en lugar de generar de memoria, reduce el riesgo de respuestas inventadas en preguntas sobre países, datos y hechos del banco.
- Cálculos sencillos en conversación: el módulo `math` permite resolver operaciones aritméticas dentro del diálogo sin delegar en un servicio externo.
- Prototipado educativo e investigación: al ser un modelo de 120M entrenado desde cero y con licencia Apache 2.0, sirve para estudiar SLM, ajuste con LoRA y estrategias de abstención en un entorno de bajo coste.
- Despliegue en entornos con recursos muy limitados: su tamaño permite ejecutarlo en hardware modesto, útil para demos, pruebas de concepto o integración en el chat web de Siance.
- Filtrado y respuestas de "no lo sé" en pipelines de verificación: puede usarse como capa que detecta cuándo falta evidencia antes de escalar a un modelo mayor.
- Experimentos de memoria aumentada: su separación entre `conv`, `kb` y `math` lo convierte en banco de pruebas para arquitecturas de memoria externa en modelos pequeños.

## Benchmarks y rendimiento

La model card reporta una batería externa propia del 28 de noviembre de 2026, con 55 casos y `wiki:false`, en una sola corrida y comparada con la versión 1.4:

| Metrica | Siance 1.5 | Siance 1.4 |
|---|---|---|
| Memoria (aciertos) | 7/7 | 5/7 |
| Mensajes con varios hechos (multi) | 1/4 | 3/4 |
| Recordar el nombre | 1/4 | 3/4 |
| Invención sin evidencia (fallos) | 0/8 | 0/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los propios exámenes del autor proceden de los mismos generadores del entrenamiento y no garantizan desempeño con usuarios reales.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, unos 0,25 GB solo para los pesos; el consumo real depende del motor y del contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: el formato de pesos es propio del motor web de Siance; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Siance-1.5-120M | ~120M | no disponible | Apache 2.0 | SIAN (propio) | Castellano/inglés, memoria externa, abstención |
| SmolLM2-135M | 135M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo pequeño generalista con amplio soporte de herramientas |
| Qwen2.5-0.5B | 500M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Mayor tamaño y ecosistema estándar de despliegue |

La comparación con alternativas de la misma categoría debe tomarse con cautela: Siance se distingue por su enfoque en castellano y memoria externa, pero su formato propietario y la ausencia de benchmarks estándar dificultan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Es un modelo de 120M: falla y se equivoca con frecuencia; no sustituye a un modelo grande.
- Empeora respecto a 1.4 en mensajes con varios hechos (1/4 frente a 3/4) y en recordar el nombre (1/4 frente a 3/4).
- Los pesos no son un checkpoint de `transformers`; requieren el motor propio de Siance, lo que limita su integración en pipelines estándar.
- Los exámenes del autor se generan con los mismos generadores del entrenamiento, por lo que pueden sobreestimar el rendimiento real.
- No se documentan sesgos conocidos, longitud de contexto ni comportamiento fuera de castellano e inglés.
- Riesgo de alucinación reducido en el banco de hechos, pero no eliminado en conversación abierta.
- Licencia Apache 2.0 permite uso comercial, pero la falta de soporte de herramientas estándar y de documentación técnica limita su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAINOO/Siance-1.5-120M
- Chat web: https://siance-chat.vercel.app
- Todos los modelos de DAINOO: https://huggingface.co/DAINOO
- Siance 1.4: https://huggingface.co/DAINOO/siance-1.4-medium
- Siance 1.3: https://huggingface.co/DAINOO/Siance-1.3-120M
- Siance 1.2: https://huggingface.co/DAINOO/Siance-1.2-120M
- Siance 1.1: https://huggingface.co/DAINOO/Siance-1.1-120M
- Siance 1.0: https://huggingface.co/DAINOO/Siance-1-120M
- Siance piloto: https://huggingface.co/DAINOO/Siance-1-piloto
