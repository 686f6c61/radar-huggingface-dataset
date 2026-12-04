# DICPlay/RusMind-Vspyshka-4.7

## Resumen

RusMind 4.7 · Вспышка es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E4B-it desarrollado por DICPlay, orientado a tareas en ruso y en inglés y diseñado para ejecutarse en local ("on-device") sin conexión a internet. Con aproximadamente 8.000 millones de parámetros totales (7,996 mil millones según los pesos safetensors), se posiciona como la segunda mejor variante de la familia RusMind por debajo de los 10.000 millones de parámetros en el benchmark independiente MERA v2, con una puntuación global de 0,191.

El modelo hereda la arquitectura, la ventana de contexto y las capacidades multimodales (image-text-to-text) de la familia Gemma 4, e incorpora un ajuste específico para el idioma ruso: corrección ortográfica y de puntuación, conocimiento de la cultura e historia de Rusia, comprensión de personajes, humor y tareas de razonamiento. Se distribuye con pesos en safetensors y en formato GGUF, lo que permite su despliegue mediante llama.cpp, Ollama o LM Studio en equipos de consumo.

Su relevancia actual radica en la combinación de un tamaño contenido (apto para portátiles y teléfonos de gama alta) con resultados competitivos frente a modelos tres o cuatro veces mayores en tareas centradas en ruso, además de una licencia propia (rusmind-license) que requiere contacto con el autor para uso organizacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de google/gemma-4-E4B-it |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); niveles concretos no especificados |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | rusmind-license (license: other), con contacto para licencias organizacionales |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 que procesa entradas de imagen y texto y genera texto. El ajuste realizado por DICPlay (relación "finetune" respecto al modelo base) se centra en el idioma ruso: corrección ortográfica y de puntuación, conocimiento de la cultura y las regiones de Rusia, comprensión de personajes, humor, adivinanzas y antónimos, así como una mejora en el seguimiento de instrucciones complejas con múltiples requisitos y en la invocación de herramientas.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias más allá de las heredadas del modelo base. La información disponible se limita a los resultados comparativos en MERA v2 y a la descripción cualitativa de las mejoras de la versión 4.7 frente a la 4.5 (un incremento del 18 % en la puntuación global).

## Capacidades

- Generación de texto conversacional en ruso e inglés, con soporte multirretorno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de Gemma 4.
- Razonamiento paso a paso: puntuación de 0,385 en el apartado de razonamiento de MERA v2.
- Corrección ortográfica y de puntuación en ruso (0,719 en la tarea SAGE; 0,760 en signos de puntuación).
- Respuestas en personaje (role-play) y comprensión de humor, adivinanzas y antónimos.
- Conocimiento de historia, cultura, regiones y pueblos de Rusia.
- Seguimiento de instrucciones complejas con múltiples requisitos simultáneos.
- Invocación de herramientas (tool calling / function calling) reforzada en la versión 4.7.
- Ejecución local y sin conexión ("on-device", "offline") en PC potentes, portátiles y teléfonos de gama alta.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue vía llama.cpp, LM Studio, Ollama y GGUF.

## Casos de uso

- Corrección y edición de textos en ruso: el modelo puede revisar ortografía y puntuación en documentos y publicaciones, dado su rendimiento de 0,719 en la tarea SAGE, integrándose en un editor o en un pipeline de prepublicación.
- Asistentes conversacionales en ruso sin conexión: al ejecutarse en local, es adecuado para aplicaciones de atención al usuario en entornos con conectividad limitada o con requisitos de privacidad, manteniendo conversaciones multiturno en ruso e inglés.
- Atención al cliente en ruso: puede gestionar diálogos multi-turno y responder consultas frecuentes en un servicio de soporte, con la ventaja de no enviar datos a la nube.
- Role-play y generación de personajes: su capacidad de "respuestas en personaje" y de comprensión del humor lo hace útil en videojuegos, narrativa interactiva o chatbots de entretenimiento en ruso.
- Asistente educativo sobre cultura e historia de Rusia: puede responder preguntas sobre regiones, pueblos y patrimonio cultural, aprovechando su conocimiento específico del dominio.
- Automatización con herramientas: gracias al tool calling reforzado, puede integrarse en agentes que invoquen APIs (calendario, búsqueda, bases de datos) en flujos de trabajo multi-paso.
- Procesamiento de documentos con imágenes: al aceptar entradas image-text, puede extraer y resumir información de capturas o formularios escaneados en ruso.
- Despliegue en dispositivos de consumo: distribución en GGUF para ejecutarse en portátiles y teléfonos de gama alta, útil para demos, prototipos y aplicaciones de campo.

## Benchmarks y rendimiento

Resultados del benchmark independiente MERA v2 (puntuaciones normalizadas):

| Seccion MERA v2 | RusMind Vspyshka (7,5B) | Qwen3.5-9B (9B) | Gemma 4 E4B (8B) | T-lite (8B) | A-Vibe (8B) |
|---|---|---|---|---|---|
| Puntuacion global | 0,191 | 0,186 | 0,170 | 0,130 | 0,113 |
| Razonamiento | 0,385 | 0,339 | 0,367 | 0,218 | 0,187 |
| Comprension de personas | 0,257 | 0,218 | 0,172 | 0,169 | 0,132 |
| Cultura y regiones de Rusia | 0,228 | 0,118 | 0,199 | 0,196 | 0,171 |

Comparativa frente a modelos de mayor tamano:

| Seccion MERA v2 | RusMind Vspyshka (7,5B) | RuadaptQwen3-32B (32B) | Zero-Mistral (24B) |
|---|---|---|---|
| Puntuacion global | 0,191 | 0,163 | 0,160 |
| Razonamiento | 0,385 | 0,342 | 0,213 |
| Comprension de personas | 0,257 | 0,177 | 0,235 |

Resultados por tarea destacados:

| Tarea | Puntuacion |
|---|---|
| Correccion ortografica y de puntuacion (SAGE) | 0,719 |
| Signos de puntuacion (SAGE) | 0,760 |
| Comprension de personas (frente a T-pro 33B: 0,249) | 0,257 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8.000 millones de parámetros, en FP16 requiere aproximadamente 16 GB; en cuantizaciones de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para FP16 y máximo rendimiento; RTX 4090 o RTX 3090 para FP16 en un solo dispositivo; RTX 4060 Ti 16 GB o superiores para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4-8 bits en tarjetas con 6-16 GB de VRAM; también en portátiles y teléfonos de gama alta según el autor.
- Opciones de despliegue: transformers, llama.cpp, Ollama, LM Studio y endpoints compatibles; el repo incluye pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Vspyshka 4.7 | ~8B | no disponible | 0,191 | rusmind-license (other) | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (Alibaba) | 9B | no disponible | 0,186 | no disponible | Hugging Face |
| Gemma 4 E4B (Google) | 8B | no disponible | 0,170 | no disponible | Hugging Face |
| T-lite (T-Bank) | 8B | no disponible | 0,130 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar especializado en ruso y en la cultura de Rusia, su cobertura de otras culturas puede ser limitada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en tareas factuales fuera de su dominio de entrenamiento.
- Limitaciones de idioma: solo ruso e inglés declarados; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: la licencia rusmind-license (license: other) exige contactar con el autor para obtener licencia organizacional; conviene revisar el archivo LICENSE antes de un uso comercial.
- Caveat para produccion: las cifras de rendimiento proceden de un único benchmark (MERA v2) y de la propia model card; no hay datos independientes sobre latencia, throughput ni estabilidad en producción.
- El modelo base es un fine-tune de Gemma 4, por lo que hereda las limitaciones y condiciones de uso del modelo original de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Demo / plataforma: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo relacionado (Sokol 4.7): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo relacionado (Malysh 4.7): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo relacionado (Zernyshko 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo relacionado (Momentum): https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo relacionado (Znanie): https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
