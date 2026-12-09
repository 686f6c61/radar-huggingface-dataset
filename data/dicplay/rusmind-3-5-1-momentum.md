# DICPlay/RusMind-3.5.1-Momentum

## Resumen

RusMind 3.5.1 · Momentum es un modelo de lenguaje afinado por DICPlay a partir de google/gemma-4-E2B-it, orientado a inferencia en dispositivo (on-device) y sin conexión. Se distribuye exclusivamente en formato GGUF y está pensado para ejecutarse en portátiles, equipos de sobremesa y teléfonos, con variantes que van desde 2,5 GB (Lite) hasta 9,3 GB (BF16). El modelo se presenta como el eslabón intermedio de la familia RusMind, entre Malysh y Vspyshka.

La propuesta central es un asistente conversacional bilingüe ruso-inglés con conocimiento reforzado de historia, cultura, legislación, regiones y "valores familiares tradicionales" de Rusia, además de capacidades de generación de código y seguimiento de instrucciones. El repositorio acumula 3.761 descargas y no tiene likes, y el autor redirige activamente a versiones posteriores de la familia (4.7 en adelante) como opción recomendada.

El dato de parámetros totales reportado en safetensors es de 4.647.450.147 (aproximadamente 4,6 mil millones), aunque la model card no detalla la arquitectura interna ni el contexto nativo. La licencia es propietaria (rusmind-license) y el acceso a pesos requiere aceptar condiciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parámetros totales | 4.647.450.147 (según safetensors del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Lite (2,5 GB), Q4_K_M (3,4 GB), Q8_0 (5,0 GB), BF16 (9,3 GB) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | rusmind-license (propietaria, license_name: rusmind-license) |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors en este repo |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO). La model card únicamente identifica el modelo base como google/gemma-4-E2B-it, lo que sugiere una arquitectura derivada de la familia Gemma 4, pero no se confirman detalles como atención, normalización o estrategia de contexto.

El ajuste declarado por el autor se centra en tres ejes: mayor solidez en ruso e inglés, ejecución precisa de tareas (incluida la escritura de código y la comprensión de preguntas cortas por patrón) y alineación con "valores familiares tradicionales y legislación de Rusia". No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Finalización y escritura de código en tareas guiadas.
- Comprensión de preguntas cortas y respuestas por patrón de ejemplo.
- Seguimiento de instrucciones de complejidad moderada (según la model card).
- Conocimiento reforzado de historia, cultura, leyes, regiones y pueblos de Rusia.
- Ejecución local sin conexión en dispositivos de consumo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible; la model card no menciona etiquetas think.
- Capacidades multimodales (visión, audio): no disponible.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en portátiles: con la variante Q4_K_M (3,4 GB) el modelo cabe en equipos con 8 GB de RAM y puede responder consultas multi-turno sin conexión, útil en entornos con conectividad limitada o requisitos de privacidad.
- Chat en teléfonos de gama media-alta: la variante Lite (2,5 GB) está pensada explícitamente para móviles; se integraría mediante apps GGUF como PocketPal o a través de la demo web rusmind.ru, que descarga el modelo en el navegador.
- Atención al cliente en ruso: el ajuste declarado en ruso y su conocimiento de legislación y regiones lo hacen adecuado para respuestas sobre trámites, normativa local y preguntas frecuentes, siempre con revisión humana por el riesgo de alucinación.
- Generación asistida de código en entornos sin red: la model card menciona "дописывает код" (completar código); podría usarse en editores con integración llama.cpp para autocompletado o generación de fragmentos en estaciones aisladas.
- Educación y divulgación cultural: consultas sobre historia, cultura y geografía de Rusia en ruso, con la advertencia de que el sesgo ideológico declarado por el autor condiciona las respuestas.
- Prototipado rápido con llama.cpp: al distribuirse solo en GGUF, encaja en pipelines de experimentación local con `llama-cli` o `llama-server` sin necesidad de infraestructura GPU dedicada.
- Despliegue en kioscos o terminales sin internet: la combinación de tamaño reducido y ejecución offline permite empotrar el modelo en dispositivos con recursos limitados para consultas guiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para RusMind 3.5.1 · Momentum. La model card incluye cifras de MERA v2, pero corresponden a otras versiones de la familia (Vspyshka 4.7, Sokol 4.7, 4.7 Momentum) y no deben atribuirse a este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Lite ~2,5 GB; Q4_K_M ~3,4 GB; Q8_0 ~5,0 GB; BF16 ~9,3 GB (más overhead de contexto y del runtime).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar Q4_K_M con offload parcial o total.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) para las variantes Lite, Q4_K_M y Q8_0; BF16 requiere ~10-12 GB.
- Cabe en CPU: sí; las variantes Lite y Q4_K_M están diseñadas para portátiles y teléfonos.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`), LM Studio, Ollama, PocketPal y cualquier runtime compatible con GGUF; también la demo web en rusmind.ru.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos verificables para este modelo concreto. La model card menciona comparaciones de otras versiones de RusMind (Vspyshka 4.7, Sokol 4.7) frente a Qwen3.5-9B, Gemma 4 E4B, RuadaptQwen3-32B, Zero-Mistral y T-lite en MERA v2, pero no aporta cifras de 3.5.1 · Momentum. Se indica "no disponible" para una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 3.5.1 · Momentum | ~4,6 B | no disponible | rusmind-license (propietaria) | GGUF | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Gemma license | safetensors | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el autor declara explícitamente una alineación con "valores familiares tradicionales y legislación de Rusia", lo que introduce un sesgo ideológico y normativo en las respuestas, especialmente en temas sociales, políticos y legales.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; el conocimiento reforzado sobre historia y leyes rusas puede producir afirmaciones incorrectas con aparente seguridad.
- Limitaciones de contexto e idioma: solo ruso e inglés; no hay datos sobre longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Restricciones de licencia: licencia propietaria (rusmind-license) con condiciones no detalladas en la información disponible; el uso comercial requiere contactar con el autor para obtener licencia de organización.
- Modelo desactualizado dentro de su propia familia: el autor recomienda migrar a RusMind 4.7 · Momentum y advierte de que existen versiones posteriores con mejores resultados.
- Ausencia de safetensors en el repo: solo se distribuyen GGUF, lo que limita el reentrenamiento y el ajuste fino a partir de los pesos publicados.
- Sin datos de benchmarks propios: no es posible validar el rendimiento declarado con cifras independientes para esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.5.1-Momentum
- Demo web: https://rusmind.ru
- Repositorio de la familia Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Versión recomendada 4.7 Momentum: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- RusMind Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- RusMind Vspyshka 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- RusMind Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- RusMind Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
