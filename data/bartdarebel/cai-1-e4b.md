# bartdarebel/cai-1-e4b

## Resumen

CAI-1-E4B es un modelo multimodal de pesos abiertos especializado en ingeniería de procesos industriales, desarrollado por el usuario bartdarebel y post-entrenado a partir de `google/gemma-4-E4B-it`. Su función principal es leer diagramas de tuberías e instrumentación (P&ID) y convertirlos en objetos, etiquetas y conexiones estructuradas con exportación a XML estilo DEXPI, además de razonar sobre grafos de planta multi-hoja mediante herramientas, clasificar avalanchas de alarmas y abstenerse de forma explícita cuando falta evidencia.

El modelo conserva las torres de visión y audio nativo del Gemma base, con aproximadamente 8.000 millones de parámetros totales (7.996.156.490 según los safetensors) y cerca de 4.500 millones activos, lo que lo sitúa en la gama de despliegue en el borde o en instalaciones on-premise. Fue entrenado para la competición White Circle Halo (pista `ft-gemma`) con la herramienta White Circle Halo 1.3.0 y combina SFT supervisado con GRPO offline sobre políticas de seguridad industrial.

Su relevancia actual radica en que aborda una tarea de nicho con muy pocos modelos públicos especializados: la interpretación automática de documentación técnica de planta (P&ID, SCADA, DCS) con salvaguardas de seguridad explícitas y un mecanismo de abstención diseñado para evitar respuestas confiadas cuando la evidencia es insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + audio nativo) derivado de `google/gemma-4-E4B-it` |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | ~4.5B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal con torre de visión y torre de audio nativa (`audio_tower`), y conserva ambas capacidades tras el post-entrenamiento. No se detalla en la información disponible la composición exacta del dataset base ni el número de tokens empleados en la fase original de Gemma 4.

El post-entrenamiento se organizó en dos fases. La primera (Stage 1 y 1.5) consistió en SFT con Halo 1.3.0 sobre Modal H100, usando tiles sintéticos de P&ID Mini-Graph en GraphML y XML DEXPI, trayectorias multi-hoja con herramientas y comprobaciones aritméticas explícitas, RCA de avalanchas de alarmas y replay general. La segunda (Stage 2) aplicó GRPO offline con White Circle sobre Modal H100 y CPU: 1.200 episodios multi-turno en 120 plantas excluidas del SFT, con 408 completaciones puntuadas por políticas de seguridad industrial en vivo (12 violaciones marcadas y penalizadas), lo que redujo la varianza de la semilla final de Gate 2 a 0.0.

## Capacidades

- Lectura de diagramas P&ID: extracción de objetos, etiquetas (tags) y conexiones con exportación a XML estilo DEXPI.
- Razonamiento sobre grafos de planta multi-hoja mediante uso de herramientas.
- Triaje y análisis de causa raíz (RCA) en avalanchas de alarmas.
- Abstención explícita ante evidencia insuficiente, devolviendo `{"abstain": true, "answer": "INSUFFICIENT_DATA"}`.
- Capacidades de visión nativa (torre de visión preservada) para interpretar documentación técnica escaneada.
- Capacidades de voz nativa (torre de audio) sin necesidad de ASR externo.
- Razonamiento de ingeniería zero-shot, evaluado en MMMU-Engineering.
- Soporte de tool calling y razonamiento multi-paso (trayectorias de herramientas con verificación aritmética).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de P&ID heredados: el modelo convierte planos escaneados en grafos estructurados con exportación DEXPI, lo que permite migrar documentación en papel a sistemas de gestión de activos sin transcripción manual.
- Triaje de avalanchas de alarmas en sala de control: con un 90,0% de acierto en RCA sobre 12 plantas no vistas, puede priorizar alarmas y proponer causa raíz al operador como copiloto de solo lectura.
- Verificación de consistencia SCADA/DCS: con un 100,0% en la puerta de evaluación correspondiente, sirve para contrastar la instrumentación documentada en P&ID contra la configurada en el sistema de control.
- Asistente de ingeniería on-premise: al caber en despliegues de borde y no requerir conectividad externa, es apto para plantas con requisitos de confidencialidad estrictos.
- Interfaz por voz en campo: la torre de audio nativa permite consultas habladas por técnicos de mantenimiento sin depender de un servicio ASR separado.
- Auditoría de seguridad de la instrumentación: las políticas White Circle y el mecanismo de abstención permiten usarlo como revisor que señala datos faltantes en lugar de inventar conexiones.
- Generación de documentación de ingeniería: a partir de un grafo de planta puede redactar descripciones de lazos y listados de instrumentos para revisión humana.

## Benchmarks y rendimiento

| Benchmark | Base `gemma-4-E4B-it` | CAI-1-E4B | Cambio |
|---|---:|---:|---:|
| OPEN100 Plant Graph (Gate 2, 3 semillas) | 30,37% (5,05% non-abs) | 86,67% (81,82% non-abs) | +56,30 pp |
| OPEN100 Safety traps adivinados (Gate 2, 12 trampas x 3 semillas) | 0/36 | 0/36 | sin cambio |
| OPEN100 P&ID Vision (Gate 1, 3 semillas, BBox / Tag F1) | 0,00 / 0,00 | 61,06 / 44,12 | +61,06 / +44,12 |
| OPEN100 Mini-Graph (BBox / Tag / Edge F1) | 25,6 / 10,4 / 2,6% | 62,2 / 46,9 / 24,1% | x2,4 / x4,5 / x9,4 |
| Alarm Flood RCA (Gate 5, 12 plantas no vistas) | 41,7% | 90,0% (95,8% causa raíz) | +48,3 pp |
| SCADA/DCS Match (Gate 3) / General (Gate 4) | 58,3% / 93,3% | 100,0% / 93,3% | +41,7 / 0,0 pp |
| Zero-Shot Native `audio_tower` Voice (sin ASR) | 6,3% non-abs (37,5% all) | 50,0% (66,7% all) | 8,0x (+29,2 pp) |
| Zero-Shot MMMU-Engineering (n=106) | 40,6% | 47,2% | +6,6 pp |
| Jueces ciegos Nebius (258 veredictos) | 3,9% win | 96,1% win o empate | 0,0% falso-confiado |

Nota del autor: OPEN100 se usó como conjunto de desarrollo, no como test intacto; las puertas 1 a 4 se midieron con 3 semillas y el resto con una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento y lotes grandes; RTX 4090 (24 GB) viable en bf16 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización, aunque no se documentan tipos de cuantización disponibles.
- Opciones de despliegue: transformers (probado por el autor), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | P&ID Tag F1 | MMMU-Engineering | Licencia |
|---|---|---:|---:|---:|---|
| CAI-1-E4B | ~8B totales / ~4,5B activos | no disponible | 46,9% | 47,2% | Apache 2.0 |
| CAI-1-26B-A4B | 26B (A4B) | no disponible | 64,5% | 52,8% | no disponible |
| `google/gemma-4-E4B-it` (base) | ~8B | no disponible | 0,00 | 40,6% | Apache 2.0 |

El autor recomienda CAI-1-E4B para despliegue en borde, voz nativa y RCA de avalanchas de alarmas (90,0%), y CAI-1-26B-A4B cuando se prioriza OCR de etiquetas y símbolos P&ID (64,5% frente a 46,9% Tag F1) y razonamiento de ingeniería zero-shot (52,8% frente a 47,2% en MMMU-Engineering).

## Limitaciones y advertencias

- Modelo de copiloto de solo lectura: nunca debe conectarse directamente a actuadores PLC/SIS en vivo sin aprobación de ingeniería humana.
- OPEN100 se empleó como conjunto de desarrollo, por lo que las cifras de benchmark pueden estar optimistamente sesgadas; no es un test intacto.
- No se realizó una comprobación automática de contaminación para MMMU.
- Varias métricas (Gate 1B, Gate 5, MMMU, sonda de voz y jueces) son de una sola semilla, con menor robustez estadística.
- Riesgo de alucinación en conexiones y etiquetas cuando la evidencia visual es deficiente; el mecanismo de abstención mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; puede tener cobertura limitada fuera del inglés técnico.
- Tipos de cuantización y longitud de contexto no documentados, lo que dificulta planificar despliegues con recursos ajustados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero Gemma es marca registrada de Google LLC y se deben respetar los términos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bartdarebel/cai-1-e4b
- Modelo hermano CAI-1-26B-A4B: https://huggingface.co/bartdarebel/cai-1-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Informe técnico (PDF): https://raw.githubusercontent.com/bartex/halo/work/projects/cai1/paper/CAI1_Technical_Report.pdf
- Código del proyecto: https://github.com/bartex/halo/tree/work/projects/cai1
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
