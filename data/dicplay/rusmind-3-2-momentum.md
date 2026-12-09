# DICPlay/RusMind-3.2-Momentum

## Resumen

RusMind 3.2 Momentum es un modelo de lenguaje de 4.647 millones de parámetros (4,65B) desarrollado por DICPlay, un laboratorio ruso, y publicado en Hugging Face bajo el identificador DICPlay/RusMind-3.2-Momentum. Se presenta como una versión "obлегчённая" (aligerada) de la familia RusMind 3.2, diseñada específicamente para ejecutarse en smartphones y ordenadores de bajos recursos, de forma totalmente offline y con un tamaño de descarga de aproximadamente 2,5 GB en su variante cuantizada Lite.

El modelo parte de google/gemma-4-E2B-it como base y ha sido objeto de un ajuste fino orientado a contenido ruso: historia y cultura de Rusia, legislación, regiones y pueblos del país, así como valores familiares tradicionales, según declara el autor. El resultado se distribuye exclusivamente en formato GGUF, lo que lo hace compatible con llama.cpp, Ollama, LM Studio, PocketPal y wllama para ejecución en navegador.

La relevancia actual del modelo radica en su enfoque en el despliegue on-device para el mercado rusoparlante, un nicho con poca oferta de modelos ligeros y localizados. La model card reporta 2.868 descargas en el repositorio y cita 41.000 descargas mensuales de la variante Momentum, aunque estos datos de popularidad no son verificables de forma independiente. La licencia es propietaria (RusMind License), con uso comercial restringido a acuerdo escrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda de google/gemma-4-E2B-it; familia Gemma, transformer) |
| Parametros totales | 4.647.450.147 (4,65B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (según model card, variante de navegador) |
| Tipos de cuantizacion | Q4_K_M (principal), Q8_0, variante "Lite" con embeddings aligerados |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | RusMind License (DICPlay), propietaria; uso comercial solo por contrato |
| Formato de pesos | GGUF (no se distribuyen safetensors) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de que el modelo deriva de google/gemma-4-E2B-it, un modelo de la familia Gemma con aproximadamente 4,65B de parámetros. El autor no publica detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un "дообучение" (ajuste fino adicional) sobre conjuntos de datos rusoparlantes propios de DICPlay centrados en historia y cultura de Rusia, leyes, regiones y pueblos, y valores familiares tradicionales, en ruso e inglés.

La innovación técnica destacable es la optimización para despliegue on-device: cuantización Q4_K_M con embeddings aligerados en la variante Lite, división del GGUF en nueve partes de menos de 1 GB para carga progresiva en navegador mediante wllama, y un contexto reducido a 4096 tokens que permite mantener la huella de memoria baja. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con enfoque en contexto cultural ruso.
- Respuesta a preguntas de ámbito educativo y cotidiano (estudios, dudas generales).
- Redacción de textos en ruso.
- Declaración explícita de incertidumbre ("no lo sé") cuando el modelo no está seguro, según la model card.
- Ejecución offline completa, sin envío de datos a servidores externos.
- Compatibilidad con interfaces conversacionales de llama.cpp (`-cnv`) y con motores GGUF de terceros.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes conversacionales offline en smartphones: el modelo, con 4,65B parámetros y cuantización Q4_K_M de 3,4 GB, puede ejecutarse en dispositivos móviles de gama media-alta mediante PocketPal o llama.cpp, ofreciendo respuestas sin conexión y sin enviar datos a la nube.
- Atención al cliente en ruso con requisitos de privacidad: al ejecutarse localmente, permite gestionar conversaciones multi-turno dentro de la ventana de 4096 tokens sin que el contenido salga del dispositivo, adecuado para entornos con normativa estricta de protección de datos.
- Apoyo educativo en ruso: resolución de dudas de estudiantes sobre historia, cultura y materias escolares, aprovechando el ajuste fino sobre datasets rusos.
- Consulta de información normativa y legal de referencia: el modelo ha sido entrenado con datos de leyes rusas, por lo que puede orientar sobre legislación, siempre con la advertencia de que las respuestas son informativas y no sustituyen asesoramiento profesional.
- Integración en aplicaciones de escritorio con LM Studio u Ollama: desarrolladores que necesiten un modelo ligero en ruso para prototipos, clasificación de texto o generación de borradores dentro de una aplicación de escritorio con recursos limitados.
- Despliegue en navegador mediante wllama: la división en nueve partes de menos de 1 GB permite cargar el modelo de forma progresiva en una web (rusmind.ru), habilitando asistentes embebidos que funcionan tras la primera descarga.
- Explicación de amenazas de seguridad en lenguaje llano: DICPlay lo usa en su producto DIC.Антивирус PRO para describir al usuario qué es una amenaza detectada y qué hacer, un caso de generación de texto corto y controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con otros modelos. Los únicos datos numéricos reportados son de descargas (2.868 en el repositorio; 41.000 mensuales citadas para Momentum), que no constituyen una medida de rendimiento técnico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB para la variante Lite (Q4_K_M con embeddings aligerados), 3,4 GB para Q4_K_M estándar y 5,0 GB para Q8_0.
- GPU recomendadas: no se especifican. Por tamaño, una GPU consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) puede alojar las variantes Q4_K_M y Q8_0; la variante Lite cabe en 4 GB.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM para Lite y 6 GB para Q8_0. También puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`), Ollama, LM Studio, PocketPal, wllama (navegador) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni de latencia en dispositivos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind 3.2 Momentum | 4,65B | 4096 | ru, en | RusMind License (propietaria) | GGUF |
| google/gemma-4-E2B-it (base) | ~4,65B (no confirmado) | No disponible | Multilingüe | Términos de Gemma | safetensors, GGUF |
| RusMind Vspyshka (misma familia) | No disponible | No disponible | ru, en | RusMind License | GGUF |
| RusMind Znanie (misma familia) | No disponible | No disponible | ru, en | RusMind License | No disponible |

La comparación con modelos de otras familias rusoparlantes (T-Bank T-Pro/T-Lite, Sber GigaChat, YandexGPT) no es posible con datos verificables: la model card solo aporta cifras de descargas, no de rendimiento ni de especificaciones técnicas de esos modelos. No se dispone de benchmarks que permitan una comparación objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste fino sobre datasets propios centrados en "historia y cultura de Rusia", "leyes", "regiones y pueblos" y "valores familiares tradicionales" puede introducir sesgos editoriales y una perspectiva nacional concreta; no se documenta ningún proceso de mitigación.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual; el modelo declara en la model card que dice "no lo sé" cuando no está seguro, pero no hay evidencia independiente de que esto funcione de forma fiable.
- Limitaciones de contexto: 4096 tokens es una ventana reducida para conversaciones largas o documentos extensos; las tareas que requieran contexto amplio no son adecuadas.
- Limitaciones de idioma: solo ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Restricciones de licencia: la RusMind License permite uso personal, no comercial, investigación y evaluación gratuitos, pero prohíbe el uso comercial, la reventa, la distribución de versiones modificadas o reentrenadas y la integración en productos sin contrato escrito con DICPlay. Esto limita seriamente su adopción en producción.
- Caveat de producción: no se publican detalles de entrenamiento, benchmarks ni evaluaciones de seguridad; la afirmación de "más descargas que modelos de T-Bank, Sber y Yandex" procede únicamente del autor y no es verificable de forma independiente.
- Advertencia de uso: las respuestas sobre medicina, derecho y finanzas son solo informativas, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.2-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo web: https://rusmind.ru
- Repositorio de versiones anteriores: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo hermano Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo hermano Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo hermano Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo hermano Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo hermano Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
