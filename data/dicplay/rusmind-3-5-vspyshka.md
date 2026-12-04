# DICPlay/RusMind-3.5-Vspyshka

## Resumen

RusMind 3.5 · Vspyshka (Вспышка, "destello") es un modelo de lenguaje afinado por DICPlay a partir de google/gemma-4-E4B-it, empaquetado exclusivamente en formato GGUF para inferencia local en llama.cpp, LM Studio, Ollama y navegador. Su propuesta es un asistente conversacional "on-device" y offline, con foco explícito en ruso (historia, legislación, regiones y cultura de Rusia) y capacidades secundarias en inglés. El repositorio aloja 7.518.069.290 parámetros en safetensors según los metadatos, aunque la model card lo describe como una familia de 7,5 mil millones de parámetros derivada de un modelo base de 8 mil millones.

El modelo se distribuye en cinco cuantizaciones GGUF (Mini, Lite, Q4_K_M, Q8_0 y BF16), con tamaños de 3,8 GB a 15,1 GB, lo que permite desplegarlo desde teléfonos de gama alta hasta equipos de escritorio sin GPU dedicada. La model card lo posiciona con 0,191 puntos en el benchmark ruso MERA v2, por delante de Qwen3.5-9B (0,186) y Gemma 4 E4B (0,170) según los datos del propio autor.

Es relevante ahora porque el autor ya ha publicado una versión posterior (RusMind 4.7 · Vspyshka) que recomienda como reemplazo, y porque ejemplifica una tendencia concreta: modelos pequeños, con licencia propia y orientados a un mercado lingüístico específico, distribuidos como artefactos listos para ejecución local en lugar de pesos para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; sin detalle de transformer, MoE o híbrida en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 (safetensors); la model card lo cita como 7,5 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mini (3,8 GB), Lite (4,2 GB), Q4_K_M (5,3 GB), Q8_0 (8,0 GB), BF16 (15,1 GB) |
| Idiomas soportados | ruso (principal), inglés |
| Licencia | rusmind-license (license: other, con enlace a LICENSE en el repo) |
| Formato de pesos | GGUF (unico formato publicado en el repositorio) |

## Arquitectura y entrenamiento

No se detalla en la informacion proporcionada la arquitectura interna del modelo base google/gemma-4-E4B-it ni el proceso de afinado aplicado por DICPlay. La model card describe el resultado como un fine-tune (base_model_relation: finetune) orientado a tareas cotidianas: redacción, explicación, apoyo al estudio y código. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación.

Las mejoras declaradas para la versión 3.5 son tres: ejecución más precisa de instrucciones (completar código, resolver preguntas breves por analogía), mayor conocimiento de historia y legislación rusas, y mejor calidad en la generación de poesía. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícitos.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Ejecución de instrucciones, incluidas instrucciones complejas según las afirmaciones del autor.
- Generación y completado de código.
- Conocimiento específico de historia, cultura, legislación, regiones y pueblos de Rusia.
- Comprensión de personajes, humor y antónimos, según la model card.
- Corrección ortográfica y de puntuación en ruso (0,719 declarado en la prueba correspondiente de MERA v2).
- Llamada a herramientas (tool calling), mencionada explícitamente en la model card.
- Funcionamiento offline y en dispositivo, sin conexión a internet.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente educativo offline para estudiantes rusohablantes: el modelo puede explicar conceptos, resolver dudas de historia y apoyar el estudio en equipos sin conexión, gracias a su empaquetado GGUF y a su conocimiento específico del currículo ruso.
- Corrección y mejora de textos en ruso: dado su rendimiento declarado en ortografía y puntuación (0,719), encaja en flujos de revisión de borradores, informes o trabajos académicos antes de su publicación.
- Chat de atención al cliente en ruso sobre normativa y trámites: su conocimiento de leyes y regiones permite responder preguntas frecuentes de carácter administrativo, siempre con revisión humana por el riesgo de alucinación en materia legal.
- Autocompletado y asistencia de código en entornos sin red: integrable en editores que consuman GGUF vía llama.cpp, útil en entornos con requisitos de confidencialidad o conectividad limitada.
- Despliegue en dispositivos de gama alta: las variantes Mini (3,8 GB) y Lite (4,2 GB) permiten ejecutar el asistente en navegador o teléfonos, por ejemplo para aplicaciones de productividad personal que no pueden enviar datos a la nube.
- Generación de contenido creativo breve en ruso: la versión 3.5 declara mejoras en poesía, por lo que resulta adecuada para borradores de textos creativos, dedicatorias o material divulgativo.
- Integración en pipelines con tool calling: la llamada a funciones permite conectar el modelo a APIs locales para tareas de extracción de datos o automatización de flujos sencillos.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y corresponden a la versión 4.7, no a la 3.5. Se incluyen como referencia del linaje, advirtiendo que no son resultados de este modelo concreto.

| Benchmark | RusMind Vspyshka 4.7 (7,5 mM) | Qwen3.5-9B (9 mM) | Gemma 4 E4B (8 mM) | RuadaptQwen3-32B (32 mM) | Zero-Mistral (24 mM) | T-lite (8 mM) |
|---|---|---|---|---|---|---|
| MERA v2 (global) | 0,191 | 0,186 | 0,170 | 0,163 | 0,160 | 0,130 |
| Corrección ortográfica y puntuación (4.7) | 0,719 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de la versión 3.5 en la informacion disponible. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Mini ~3,8 GB, Lite ~4,2 GB, Q4_K_M ~5,3 GB, Q8_0 ~8,0 GB, BF16 ~15,1 GB. En la práctica se necesita margen adicional para el contexto KV.
- Consumer GPU: las variantes Mini, Lite y Q4_K_M caben en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070). Q8_0 requiere 10-12 GB (RTX 3080, RTX 4070 Ti). BF16 requiere 16 GB o más (RTX 4080, RTX 4090) o bien ejecución parcial en CPU.
- Ejecución en CPU: viable con llama.cpp en equipos de escritorio y portátiles; las variantes Mini y Lite están pensadas para teléfonos de gama alta y navegador.
- GPU de centro de datos: A100 y H100 son sobredimensionadas para este tamaño; no se documenta soporte de vLLM ni TGI, y el repositorio solo publica GGUF.
- Opciones de despliegue: llama.cpp (llama-cli -m ... -cnv), LM Studio, Ollama, PocketPal y el entorno web rusmind.ru.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 | Licencia | Formatos |
|---|---|---|---|---|---|
| RusMind 3.5 Vspyshka | 7,5 mM | no disponible | no disponible (0,191 en la 4.7) | rusmind-license (propia) | GGUF |
| google/gemma-4-E4B-it | ~8 mM | no disponible | 0,170 (según la model card) | licencia de Google (no detallada aquí) | safetensors y otros |
| Qwen3.5-9B | 9 mM | no disponible | 0,186 (según la model card) | no disponible | no disponible |
| T-lite (T-Bank) | 8 mM | no disponible | 0,130 (según la model card) | no disponible | no disponible |

La comparación se limita al benchmark ruso MERA v2 y a los datos aportados por el propio autor; no hay resultados independientes verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor recomienda migrar a RusMind 4.7 · Vspyshka, lo que sugiere que la 3.5 es una versión superada.
- Solo se publican pesos GGUF: no hay safetensors en el repositorio, lo que impide fine-tuning directo o conversión a otros formatos sin herramientas externas.
- La licencia es propia (rusmind-license) y no está estandarizada; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial. El autor ofrece contacto para licencias de organización, lo que indica restricciones para empresas.
- Riesgo de alucinación relevante en dominios sensibles como legislación rusa, donde el modelo declara conocimiento específico pero no se documenta ningún mecanismo de verificación.
- Sesgo geográfico y cultural evidente: el entrenamiento está orientado a historia, leyes y valores de Rusia, lo que puede reducir la neutralidad en temas políticos o sociales.
- Cobertura lingüística limitada a ruso e inglés; no se declara soporte de castellano ni de otras lenguas.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con conversaciones largas o documentos extensos.
- Ausencia de benchmarks publicados para la versión 3.5 y de datos de latencia o throughput.
- El modelo base es un "E4B" de Gemma 4; conviene verificar los términos de la licencia de Google que subyacen al fine-tune, ya que la licencia propia del autor no sustituye necesariamente las condiciones del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.5-Vspyshka
- Demo web: https://rusmind.ru
- Versión posterior recomendada: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Archivos GGUF: https://huggingface.co/DICPlay/RusMind-3.5-Vspyshka/tree/main
- Resto de la familia RusMind: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1, https://huggingface.co/DICPlay/RusMind-Malysh-4.7, https://huggingface.co/DICPlay/RusMind-Momentum, https://huggingface.co/DICPlay/RusMind-Sokol-4.7, https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
