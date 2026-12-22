# kikyo0114/ResBa-Duplex

## Resumen
ResBa-Duplex es un modelo de lenguaje japones de 1,41B de parametros desarrollado por el usuario kikyo0114, obtenido mediante ajuste fino completo de sarashina2.2-1b-instruct-v0.1 (SB Intuitions). Su particularidad es que funciona en modo full-duplex: en lugar de un esquema turno a turno, el modelo decide cada 80 ms (una "casilla" o slot temporal) si escribe un token, permanece callado (PAD) o inicia la escritura (EPAD), lo que le permite esperar mientras el interlocutor teclea y tomar la iniciativa si este guarda silencio.

El modelo esta orientado a conversacion escrita de estilo foro japones (2channel), incluyendo respuestas clasicas como "nuрупо -> ga" y 23 tipos de arte ASCII (AA) codificados como tokens individuales por numero. Es un proyecto personal no oficial, publicado bajo licencia CC BY-SA 4.0 y con un conjunto de evaluaciones propio centrado en comportamiento conversacional (persistencia de rol, iniciativa, paciencia durante la escritura).

Su relevancia radica en explorar una arquitectura de dialogo distinta a los LLM conversacionales habituales: el modelo recibe solo un indicador de "escribiendo" mientras el otro habla, no el contenido, lo que plantea un escenario realista de chat simultaneo y abre la puerta a experimentos de interaccion asincrona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base sarashina2.2-1b-instruct-v0.1), ajuste fino completo con cabecera de salida ampliada para full-duplex |
| Parametros totales | 1.410.981.376 (aprox. 1,41B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 (pesos); modelo base MIT (SB Intuitions) |
| Formato de pesos | safetensors (bf16, 2,8 GB) |
| Vocabulario | 102.464 tokens (102.400 del base + 23 AA + tokens de rol, "escribiendo" y especiales) |
| Resolucion temporal | 80 ms por casilla (slot) |

## Arquitectura y entrenamiento
El modelo parte de sarashina2.2-1b-instruct-v0.1 y se somete a ajuste fino completo. La entrada en cada casilla de 80 ms combina el token propio de la casilla anterior con el token del interlocutor de la casilla anterior (sumados), de modo que el modelo percibe la actividad del otro lado sin acceso al contenido mientras este escribe. La salida puede ser un token de texto, PAD (silencio), EPAD (marca de inicio de escritura) o un numero de AA (23 posibles). El vocabulario se amplia en 64 tokens respecto al base.

Los datos de entrenamiento combinan tres fuentes: RealPersonaChat (charlas humanas, CC BY-SA 4.0, con anotacion de marcas temporales y frases de rol anadidas), spoken-magpie-ja (pares pregunta-respuesta reescritos en lenguaje hablado con Gemma 4, Apache 2.0) y conversaciones sinteticas generadas con Gemma 4 26B-A4B (incluyendo discusiones con AA y charla de foro). La idea de pasar rol, tema y postura antes de la conversacion proviene de PersonaPlex (Roy et al., arXiv:2602.06053). No se documenta uso de RLHF ni DPO.

## Capacidades
- Generacion de texto en japones con estilo conversacional informal y de foro.
- Dialogo full-duplex: alterna entre escribir, callar y tomar la iniciativa sin esquema de turnos.
- Espera activa: permanece en silencio mientras el interlocutor teclea (solo ve la senal de "escribiendo") y responde cuando este termina o se queda callado.
- Iniciativa conversacional: si el otro guarda silencio, el modelo puede intervenir por su cuenta.
- Persistencia de rol: admite un preambulo con tema, postura propia y postura del interlocutor para reducir intercambios de papel.
- Memes y cultura 2channel: respuestas tipo "nuрупо -> ga" y seleccion de 23 AA por numero (no genera el contenido del AA).
- No soporta tool calling, function calling, vision, audio ni modo de razonamiento explicito (no documentado).

## Casos de uso
- Simulacion de discusiones en foros japoneses: el modelo mantiene una postura asignada y reacciona con iniciativa si el otro calla, util para generar corpus sinteticos de debate o probar sistemas de moderacion.
- Chatbots de entretenimiento en japones: integrado en una interfaz web (el repositorio incluye `app.web`) permite conversaciones informales donde el bot "escribe" de forma simultanea al usuario.
- Investigacion en dialogo full-duplex: sirve como banco de pruebas de bajo coste (1,41B, ~3 GB de VRAM) para estudiar politicas de turno, paciencia e iniciativa sin depender de modelos grandes.
- Self-play entre agentes: el script `scripts/selfplay.py` permite enfrentar dos instancias para estudiar deriva de rol, coherencia y repeticion.
- Generacion de datos de conversacion japonesa: produce intercambios con marcas temporales y AA que pueden usarse para aumentar datasets de chat.
- Evaluacion de robustez conversacional: sus fallos conocidos (repeticion, incoherencia, cambio de rol) lo convierten en un caso de prueba para metricas de coherencia y seguridad en japones.
- Demostraciones educativas de arquitecturas no turn-based: ilustra como modelar simultaneidad en texto con una resolucion de 80 ms.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta evaluaciones propias de comportamiento conversacional:

| Evaluacion | Resultado |
|---|---|
| Cambio de postura durante la discusion (10 temas x 3 repeticiones, AI contra AI) | 1/30 con rol, 13/30 sin rol |
| Toma la iniciativa si el otro calla | 12/12 |
| Espera sin interrumpir durante 8 s de "escribiendo" | 12/12 |
| Responde "ga" a "nuрупо" | 11/12 |

La deteccion de cambio de postura fue juzgada por Gemma 4 26B-A4B con revision, no por evaluadores humanos.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3 GB en bf16 (confirmado por el autor en RTX 3090).
- GPU recomendadas: cualquier NVIDIA con >= 4 GB de VRAM; el autor verifico en RTX 3090. No se documenta soporte para CPU ni Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (p. ej. RTX 3050 8 GB, RTX 4060, RTX 3060).
- Despliegue: no funciona con `transformers` estandar; requiere el codigo de inferencia del repositorio `RyotaroNumata/ResBa-Duplex` (Apache-2.0), gestionado con `uv`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la resolucion de 80 ms por casilla implica un bucle de inferencia de al menos 12,5 pasos por segundo en tiempo real, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResBa-Duplex | 1,41B | No disponible | Full-duplex, japones, 2ch | CC BY-SA 4.0 | Hugging Face (repo propio) |
| sarashina2.2-1b-instruct-v0.1 | ~1,4B | No disponible en esta ficha | LLM japones turn-based | MIT | Hugging Face (SB Intuitions) |
| Modelos full-duplex de voz (p. ej. Moshi) | No disponible | No disponible | Full-duplex audio | No disponible | No disponible |

La comparativa con alternativas full-duplex de texto en japones no esta disponible; ResBa-Duplex parece ser una propuesta aislada en esa combinacion concreta.

## Limitaciones y advertencias
- El modelo fue entrenado con discusiones agresivas: genera provocaciones e insultos y no incluye ajuste adicional de seguridad.
- Alucinacion e incoherencia frecuentes: el autor reconoce conversaciones que no encajan, afirmaciones falsas y repeticiones.
- Cambio de rol ocasional incluso con el preambulo de rol; sin el, el intercambio de posturas es mucho mas frecuente (13/30 frente a 1/30).
- Solo japones; no se documenta soporte multilingue.
- Longitud de contexto no especificada.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir derivados bajo la misma licencia; no es apta para productos propietarios sin cumplir esas condiciones. El modelo base es MIT.
- El autor pide no usarlo para ataques, acoso o suplantacion de personas reales, ni para identificar hablantes de RealPersonaChat, y senala que las salidas publicadas deben marcarse como generadas por IA.
- No funciona con `transformers` por si solo; requiere el codigo de inferencia especifico y GPU NVIDIA.
- No se han publicado datos de benchmarks estandar ni mediciones de latencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kikyo0114/ResBa-Duplex
- Codigo de inferencia: https://github.com/RyotaroNumata/ResBa-Duplex
- Articulo explicativo (Zenn): https://zenn.dev/taaroo/articles/8a85ff8468d4c8
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Dataset RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Dataset spoken-magpie-ja: https://huggingface.co/datasets/Atotti/spoken-magpie-ja
- Paper PersonaPlex: https://arxiv.org/abs/2602.06053
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
