# DICPlay/RusMind-Malysh-4.7

## Resumen

RusMind 4.7 · Malysh (Малыш, "pequeño" en ruso) es un modelo de lenguaje de 752 millones de parámetros desarrollado por DICPlay, un estudio ruso centrado en modelos de IA de despliegue local. Es el miembro más compacto de la familia RusMind y se presenta como un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, orientado a ejecución totalmente offline en dispositivos de gama baja: teléfonos económicos, portátiles sin GPU y sistemas embebidos. Su propuesta de valor es clara: ofrecer competencia en ruso (cultura, regiones, ortografía y puntuación) en un tamaño que quepa en cualquier sitio.

El modelo se distribuye en formato transformers con pesos safetensors y también en GGUF, lo que permite usarlo con llama.cpp, Ollama o LM Studio. Soporta ruso e inglés, y su licencia es propietaria ("rusmind-license", etiquetada como "other"), con un canal de contacto para licencias organizacionales. El repositorio ocupa 4,4 GB e incluye los pesos completos más las cuantizaciones GGUF.

La relevancia actual del modelo radica en su posicionamiento dentro del benchmark ruso MERA v2, donde DICPlay afirma que Malysh supera en varias categorías a modelos varias veces mayores, como Qwen3.5-9B, Gemma 4 E2B/E4B o A-Vibe. Estas cifras provienen de la model card del autor y deben tratarse con cautela hasta verificación independiente. El modelo acumula 1096 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (0,75 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); niveles concretos no especificados |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (etiqueta `other`; requiere contacto para uso organizacional) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Malysh es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-0.8B de Alibaba, según declara la model card con la relación `base_model_relation: finetune`. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, etiquetado en Hugging Face como `qwen3_5_text`, con 752 millones de parámetros reales según los safetensors. No se especifica si emplea mecanismos adicionales como atención lineal, decodificación especulativa o mezcla de expertos; por el tamaño y la familia, se trata de un transformer denso convencional.

La información sobre el proceso de entrenamiento es muy escasa. La model card no detalla el número de tokens de ajuste, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Sí se indica que el modelo está especializado en conocimiento de Rusia (historia, cultura, regiones, pueblos y tradiciones) y en corrección ortográfica y de puntuación en ruso, lo que sugiere un dataset de ajuste centrado en contenido cultural ruso y tareas de normalización lingüística. No se han publicado detalles técnicos adicionales sobre el pipeline de entrenamiento.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con respuestas orientadas a un asistente de uso general.
- Conocimiento específico de Rusia: historia, cultura, regiones, pueblos y tradiciones.
- Corrección ortográfica y de puntuación en ruso (la model card cita una puntuación de 0,719 en esta tarea dentro de MERA).
- Generación de código simple en HTML, Python y JavaScript.
- Razonamiento básico de múltiples pasos (la model card reporta 0,158 en la categoría de razonamiento de MERA).
- Soporte limitado de tareas agénticas (0,030 en la categoría agéntica de MERA), incluyendo invocación de herramientas según la model card.
- Ejecución totalmente offline, sin conexión a internet, con la conversación permaneciendo en el dispositivo.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estándar.

## Casos de uso

- Asistente personal offline en teléfonos de gama baja: al ocupar menos de 1 GB en cuantización de 4 bits, puede ejecutarse en dispositivos Android modestos sin conexión, gestionando conversaciones cotidianas y consultas generales sin enviar datos a la nube.
- Corrección y normalización de texto en ruso: útil para pipelines de edición, publicación o preprocesamiento de corpus, donde el modelo aplica ortografía y puntuación con un rendimiento declarado de 0,719 en MERA.
- Tutor cultural y educativo sobre Rusia: responde preguntas sobre historia, regiones, pueblos y tradiciones rusas, adecuado para aplicaciones educativas o de divulgación dirigidas a hablantes de ruso.
- Generación de fragmentos de código sencillos: puede producir plantillas HTML, scripts Python o funciones JavaScript básicas en entornos de prototipado rápido o asistentes de programación integrados en editores ligeros.
- Chatbot de atención al cliente en ruso para pymes: su tamaño permite desplegarlo en un servidor modesto o incluso en local, gestionando consultas frecuentes y derivando casos complejos a un humano.
- Procesamiento de texto en dispositivos embebidos: en sistemas con recursos muy limitados (Raspberry Pi, mini-PC, electrónica de consumo), puede realizar tareas de resumen, clasificación o respuesta a preguntas simples sin dependencia de red.
- Preprocesamiento lingüístico en pipelines de datos: como corrector ortográfico y de puntuación previo a tareas de indexación, traducción o análisis, reduciendo ruido en corpus rusos.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor, que cita el benchmark MERA v2 (Multimodal Evaluation for Russian-language Architectures), gestionado por la Alianza de IA rusa. No se han verificado de forma independiente.

| Benchmark (MERA v2) | RusMind Malysh (0,75B) | Referencia citada |
|---|---|---|
| Puntuación global | 0,087 | Supera a GFusion-10B (10,7B) y SmolLM-3B; casi a la par de Gemma 4 E4B (8B) |
| Razonamiento | 0,158 | Por encima de GFusion-10B y SmolLM-3B |
| Cultura y regiones de Rusia | 0,192 | Por encima de Qwen3.5-9B, Gemma 4 E4B/E2B, A-Vibe, RuadaptQwen3-8B, meno-lite y LFM2.5 |
| Tareas agénticas | 0,030 | Por delante de Gemma 4 E4B, Zero-Mistral-Small (24B), GFusion-10B y meno-lite |
| Corrección ortográfica y de puntuación | 0,719 | No se ofrece comparativa directa en la información disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en FP16 (0,75B parámetros × 2 bytes), unos 0,8 GB en cuantización de 8 bits y alrededor de 0,4-0,5 GB en 4 bits, más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; funciona en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores. En A100/H100 es viable pero sobredimensionado para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- CPU: puede ejecutarse en CPU sin GPU, siendo esta su vía principal de despliegue en portátiles y mini-PC.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (vía GGUF), transformers con safetensors, vLLM y TGI (compatibilidad con endpoints declarada).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en tiempo real en hardware modesto, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Malysh 4.7 | 0,75B | No disponible | 0,087 | rusmind-license (propietaria) | Hugging Face (safetensors + GGUF) |
| Gemma 4 E4B (Google) | 8B | No disponible | No citado en la información | Gemma license | Hugging Face |
| Qwen3.5-9B (Alibaba) | 9B | No disponible | No citado en la información | Apache 2.0 (según familia Qwen) | Hugging Face |
| SmolLM-3B | 3B | No disponible | Inferior a Malysh según la model card | Apache 2.0 | Hugging Face |

La comparativa se basa exclusivamente en las afirmaciones de la model card; no se dispone de datos independientes que permitan verificar las diferencias de rendimiento. En términos de tamaño, Malysh es entre 4 y 12 veces más pequeño que sus competidores citados, lo que constituye su principal ventaja diferencial para despliegue en dispositivos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar ajustado sobre contenido ruso, puede presentar sesgos culturales y geográficos propios del dataset de ajuste.
- Riesgo de alucinación: elevado en un modelo de 0,75B, especialmente en tareas de conocimiento factual, matemáticas complejas o razonamiento de múltiples pasos.
- Limitaciones de contexto: la longitud de contexto no está especificada; en modelos de esta familia suele ser moderada, pero no se puede confirmar.
- Limitaciones de idioma: solo ruso e inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Restricciones de licencia: la licencia "rusmind-license" es propietaria y requiere contacto con el autor para uso organizacional; no es una licencia de código abierto estándar, lo que puede limitar el uso comercial sin acuerdo previo.
- Caveat para producción: las cifras de MERA provienen del propio autor y no han sido verificadas de forma independiente; conviene validar el modelo en el caso de uso concreto antes de desplegarlo.
- Tamaño muy reducido: no es adecuado para tareas que requieran conocimiento profundo, generación de código complejo o razonamiento avanzado; su uso debe limitarse a tareas simples y bien acotadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Demo / servicio RusMind: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo hermano RusMind Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo hermano RusMind Vspyshka 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Modelo RusMind Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo RusMind Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
