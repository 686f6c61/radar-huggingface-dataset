# giannisan/inkling-duplex

## Resumen

Inkling-Duplex es un conjunto de checkpoints de "plug-in sensorial" para voz full-duplex publicados por Giannisan (Gianni Sanrochman) bajo licencia Apache 2.0. Su propuesta es acoplar entrada de audio en streaming ("oídos") y salida de audio en streaming ("voz" y puentes entre modelos) directamente al residual stream interno de un LLM congelado al 100 % y cuantizado en NVFP4 (`Inkling-2-Mini-Unbound-v3.1`, dimensión oculta d=2304), sin actualizar ningún peso del backbone y sin que cruce texto por ninguna de las dos fronteras sensoriales de inferencia.

El repositorio (~1.5 GB) contiene cinco checkpoints: dos variantes de "ears" a 6,25 Hz causales (44,9 M de parámetros cada una), dos puentes "Rosetta" que traducen el estado latente de Inkling a backbones TTS congelados (`caramel-2` a 48 kHz y `fish-speech-1.5` a 44,1 kHz, ~52 M de parámetros cada uno) y un talker nativo de parches Log-Mel a 64 ms con `Vocos-24kHz` (157,7 M de parámetros).

Es relevante porque demuestra una vía alternativa a los modelos de voz acoplados de extremo a extremo: en lugar de entrenar un modelo de audio grande, se insertan adaptadores ligeros (~45-160 M de parámetros) en capas intermedias de un LLM congelado, con latencias de primera respuesta de audio (TTFA) de 54,5 ms a 81 ms y WER de corpus entre 3,99 % y 9,51 % en los benchmarks declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores ("plug-in") sobre residual stream de un LLM congelado (Inkling-2-Mini-Unbound-v3.1, d=2304); ears causales a 6,25 Hz; puentes Rosetta hacia backbones TTS congelados; talker AR+Flow sobre parches Log-Mel de 64 ms con vocoder Vocos-24 kHz |
| Parametros totales | 44,9 M (cada variante de ears), 52,8 M (Rosetta Caramel), 52,0 M (Rosetta Fish), 157,7 M (talker); ~352 M en total entre los cinco checkpoints |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El backbone se usa en NVFP4 (según la model card); no se documentan cuantizaciones de los checkpoints |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (checkpoints); los modelos base congelados tienen licencias propias (ver advertencias) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El diseño se basa en inyectar y leer información de audio en el residual stream de un LLM congelado en lugar de en su espacio de tokens. Los "ears" son módulos causales que operan a 6,25 Hz y leen de las capas L0 y L5 (con una variante anclada en L2 para nombres propios, dominio y números verbalizados), entrenados sobre 95,8 horas y 59,9k clips con "trailing-slot tone". Los puentes Rosetta toman los estados de las capas L0+L18+L23 de Inkling y los proyectan al espacio de backbones TTS congelados: `naklecha/caramel-2` (48 kHz) y `fishaudio/fish-speech-1.5` (44,1 kHz). El talker es un modelo autorregresivo más flow matching que genera parches Log-Mel de 64 ms y los decodifica con `Vocos-24kHz`.

No se documenta en la información disponible el número de tokens de entrenamiento del backbone ni si hubo RLHF o DPO; el backbone no se entrena en absoluto en este trabajo ("zero backbone weight updates"). Como innovación destacable, el puente Rosetta hacia Caramel usa "soft manifold denoise" con 12 pasos ODE y alcanza un 81 ms de TTFA mediana con un 9,51 % de WER de corpus (8,93 % de media) y un control cross-clip del 111,96 %; el puente hacia Fish Speech alcanza un 3,99 % de WER de corpus, paridad exacta con el oráculo Direct-Text, con un control cross-clip del 109,20 %. Los ears reportan 73,3 % en QA no vista (85,0 % en orden temporal, 54,8 % en tono de 7 vías frente al 60,0 % de Whisper) y la variante `3c_plus` sube a 78,3 % en QA no vista (47/60), 98,0 % en conteo de ráfagas y 82,5 % en orden temporal. El talker reporta 9,43 % de WER crudo y 3,89 % normalizando dígitos en OOD (22/30 exactos) con 54,5 ms de TTFA por parche.

## Capacidades

- Entrada de audio en streaming full-duplex acoplada al estado interno de un LLM congelado, sin transcripción de texto intermedia.
- Salida de audio en streaming mediante dos vías: puentes Rosetta hacia backbones TTS existentes (Caramel-2 a 48 kHz, Fish Speech 1.5 a 44,1 kHz) y un talker nativo Log-Mel + Vocos a 24 kHz.
- Comprensión de audio con capacidades evaluadas de QA sobre audio no visto, orden temporal de eventos, conteo de ráfagas y discriminación de tono de 7 vías.
- Manejo de nombres propios, vocabulario de dominio y números verbalizados mediante la variante `ears_3c_plus` anclada en L2.
- Puentes cross-model ("Rosetta Stone") que permiten reutilizar backbones TTS congelados de terceros sin reentrenarlos.
- Capacidades de razonamiento y generación de texto heredadas del LLM subyacente (Inkling-2-Mini-Unbound-v3.1), aunque no se documentan en la model card.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Agentes de voz full-duplex de baja latencia: el talker nativo ofrece 54,5 ms de TTFA por parche de 64 ms y los ears operan a 6,25 Hz, lo que permite turnos de conversación con solapamiento sin esperar a que termine la transcripción.
- Asistentes telefónicos o de atención al cliente en inglés: el puente Rosetta hacia Fish Speech 1.5 logra un 3,99 % de WER de corpus, paridad con el oráculo de texto directo, adecuado para respuestas habladas fieles al estado del LLM.
- Sustitución de STT+TTS en pipelines existentes: al no cruzar texto por las fronteras sensoriales, se elimina la latencia y la pérdida de información de la transcripción intermedia, útil en sistemas de dictado o conducción manos libres.
- Reutilización de backbones TTS propios: el puente Rosetta es un adaptador de ~52 M de parámetros que se puede entrenar contra cualquier TTS congelado, de modo que un equipo con un vocoder propio puede conectarlo a un LLM congelado sin tocar sus pesos.
- Investigación en representaciones latentes de audio: los checkpoints permiten estudiar cómo se codifica el audio en capas intermedias (L0, L5, L18, L23) de un LLM cuantizado en NVFP4, con benchmarks reproducibles de QA, orden temporal y tono.
- Evaluación de robustez cross-clip: los controles cross-clip publicados (111,96 % y 109,20 %) sirven como referencia para auditar si un puente latente está copiando el clip de entrada o generalizando.
- Prototipado de interfaces de voz en inglés con presupuesto de VRAM reducido: al mantener congelado el backbone y usar adaptadores de 45-160 M de parámetros, el coste de entrenamiento y almacenamiento es mucho menor que el de un modelo de voz de extremo a extremo.

## Benchmarks y rendimiento

| Checkpoint | Metrica | Resultado |
|---|---|---|
| `ears/best_ears_3c.pt` | QA no vista | 73,3 % |
| `ears/best_ears_3c.pt` | Orden temporal | 85,0 % |
| `ears/best_ears_3c.pt` | Tono 7 vías | 54,8 % (Whisper: 60,0 %) |
| `ears/best_ears_3c_plus.pt` | QA no vista | 78,3 % (47/60) |
| `ears/best_ears_3c_plus.pt` | Conteo de ráfagas | 98,0 % |
| `ears/best_ears_3c_plus.pt` | Orden temporal | 82,5 % |
| `rosetta/best_caramel_rosetta_v4.pt` | WER de corpus / media | 9,51 % / 8,93 % |
| `rosetta/best_caramel_rosetta_v4.pt` | TTFA mediana | 81 ms (12 pasos ODE) |
| `rosetta/best_caramel_rosetta_v4.pt` | Control cross-clip | 111,96 % |
| `rosetta/best_fish_rosetta_v2.pt` | WER de corpus | 3,99 % (paridad con oráculo Direct-Text) |
| `rosetta/best_fish_rosetta_v2.pt` | Control cross-clip | 109,20 % |
| `talker/best_p4b_jenny.pt` | WER OOD crudo / normalizado | 9,43 % / 3,89 % (22/30 exactos) |
| `talker/best_p4b_jenny.pt` | TTFA por parche | 54,5 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las declaradas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los checkpoints suman ~1,4 GB en disco; el backbone Inkling-2-Mini-Unbound-v3.1 en NVFP4 y los backbones TTS congelados se descargan aparte, por lo que el consumo real depende de esos modelos.
- GPU recomendadas: no disponible. El uso de NVFP4 sugiere GPUs con soporte de formatos de 4 bits (familia Blackwell de NVIDIA), aunque la model card no lo confirma.
- Cabe en GPU de consumo: no disponible; no se documenta el footprint del backbone ni de los backbones TTS.
- Opciones de despliegue: el repositorio de código incluye un servidor WebSocket en vivo (ver `RECIPE.md`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA mediana de 81 ms en el puente Caramel (12 pasos ODE) y 54,5 ms por parche de 64 ms en el talker nativo; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Duplex | 44,9-157,7 M por checkpoint | No disponible | WER 3,99-9,51 %; TTFA 54,5-81 ms | Apache 2.0 | Hugging Face + GitHub |
| `naklecha/caramel-2` | No disponible | No disponible | Backbone TTS destino del puente Rosetta | Consultar repo upstream | Hugging Face |
| `fishaudio/fish-speech-1.5` | No disponible | No disponible | Backbone TTS destino del puente Rosetta | CC-BY-NC-SA-4.0 | Hugging Face |
| `Inkling-2-Mini-Unbound-v3.1` | No disponible (d=2304) | No disponible | Backbone LLM congelado en NVFP4 | Apache 2.0 | No disponible en la información |

No se dispone de datos suficientes para comparar con modelos full-duplex de extremo a extremo (por ejemplo, familia Moshi o similares) porque la información proporcionada no incluye sus cifras.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- El backbone LLM y los backbones TTS no se incluyen en el repositorio y deben descargarse por separado; sus licencias condicionan el uso: `Fish Speech 1.5` es CC-BY-NC-SA-4.0 (no comercial), `Caramel-2` requiere consultar el repo upstream, `Whisper-large-v3-turbo` y `WavLM` son MIT, `Vocos` es MIT e `Inkling-2-Mini` es Apache 2.0.
- La licencia Apache 2.0 del repositorio no exime de cumplir las licencias de los modelos base congelados; en particular, el puente hacia Fish Speech hereda la restricción no comercial de ese backbone.
- Riesgo de alucinación: no se documenta una evaluación específica; los benchmarks de QA sobre audio no visto (73,3-78,3 %) indican que una fracción significativa de respuestas es incorrecta.
- Los ears operan a 6,25 Hz, lo que limita la resolución temporal fina; el orden temporal (82,5-85,0 %) y el tono de 7 vías (54,8 %, por debajo del 60,0 % de Whisper) son puntos débiles declarados.
- El talker nativo está entrenado con una voz concreta ("Jenny studio"), lo que restringe la variedad de voces sin reentrenamiento.
- Los controles cross-clip superiores al 100 % (111,96 % y 109,20 %) indican que parte del rendimiento puede depender de artefactos del clip; conviene validar en datos propios antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan requisitos de hardware ni opciones de despliegue estándar (vLLM, llama.cpp, Ollama, TGI), lo que dificulta la integración en infraestructuras existentes.

## Enlaces

- Hugging Face: https://huggingface.co/giannisan/inkling-duplex
- Paper (PDF): https://giannisan.com/papers/inkling-duplex.pdf
- Código y recetario: https://github.com/giannisanni/inkling-duplex
- RECIPE.md: https://github.com/giannisanni/inkling-duplex/blob/main/RECIPE.md
- Backbone TTS Caramel-2: https://huggingface.co/naklecha/caramel-2
- Backbone TTS Fish Speech 1.5: https://huggingface.co/fishaudio/fish-speech-1.5
