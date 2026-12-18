# HugMamu/ai-poker-player-lfm3-v1

## Resumen

`ai-poker-player-lfm3-v1` es un ajuste fino (LoRA) de LiquidAI/LFM3-1.7B, desarrollado por el usuario HugMamu, especializado en jugar como oponente en partidas de póker Texas Hold'em heads-up de límite fijo. El modelo recibe una descripción textual de la situación de juego (cartas propias, tablero, bote, historial de movimientos y jugadas legales) y responde con un movimiento legal en la primera línea seguido de una breve justificación.

Su relevancia radica en que demuestra un caso de uso concreto de modelos de lenguaje pequeños (1.7B parámetros) ejecutados completamente en el navegador mediante ONNX Runtime Web y WebGPU, sin necesidad de servidor. El modelo está cuantizado a 4 bits (q4f16) y se distribuye bajo la licencia LFM Open License v1.0, lo que permite su integración en aplicaciones web interactivas con latencias de aproximadamente 0.5 segundos por movimiento en GPU de Apple M-series.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B (no se detalla la arquitectura interna del modelo base) |
| Parámetros totales | 1.7B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX q4f16 (4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de LiquidAI/LFM3-1.7B (revisión `40ebe0a`), entrenado con Unsloth en precisión de 16 bits, con rango 16, alpha 16, tasa de aprendizaje 2e-4, tamaño de lote efectivo 16, una época (600 pasos), pérdida calculada solo sobre las respuestas y semilla 3407. Posteriormente se fusionó a 16 bits y se exportó a ONNX q4f16 con el exportador de Liquid AI (LiquidONNX, commit `26857c2`).

Los datos de entrenamiento provienen de un profesor denominado `league-v2`, el bot de red neuronal más fuerte del proyecto AI Poker Player. Se generaron 9.595 ejemplos de entrenamiento y 2.552 de validación a partir de 3.000 manos heads-up con semilla fija entre el profesor y seis oponentes (datos v1). Las justificaciones se construyeron a partir de la mano formada, la probabilidad de victoria simulada contra una mano aleatoria y las pot odds; cuando los números argumentaban a favor de otro movimiento, se sustituía por el precio y la preferencia del profesor.

## Capacidades

- Generación de texto orientada a la toma de decisiones en póker Texas Hold'em heads-up de límite fijo.
- Respuesta estructurada: primera línea con un movimiento legal, segunda línea con una justificación breve.
- Cumplimiento estricto de legalidad: 100% de respuestas legales en 2.204 decisiones registradas.
- Razonamiento básico sobre probabilidades (equity contra mano aleatoria) y pot odds.
- Modo thinking desactivado (`enable_thinking: false`), con etiquetas think deshabilitadas.
- Capacidad conversacional en inglés únicamente.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU.

## Casos de uso

- **Oponente de póker en navegador**: integrado en la aplicación web AI Poker Player, el modelo actúa como rival controlado por IA en partidas de Texas Hold'em heads-up de límite fijo, ejecutándose localmente con WebGPU sin backend.
- **Demostración de inferencia LLM en cliente**: sirve como ejemplo de despliegue de un modelo de 1.7B cuantizado a 4 bits en el navegador con ONNX Runtime Web, útil para proyectos que necesitan IA sin servidor.
- **Evaluación de agentes de decisión**: el modelo puede emplearse como referencia para comparar estrategias de bots de póker (Thinker, bots de reglas evolucionados, calculadora) en experimentos controlados con manos semilladas.
- **Generación de justificaciones explicables**: dado que cada movimiento va acompañado de una razón breve basada en equity y pot odds, puede usarse para estudiar cómo modelos pequeños verbalizan decisiones numéricas.
- **Prototipos de juegos interactivos**: cualquier desarrollador que quiera añadir un oponente conversacional a un juego web puede reutilizar el formato de prompt (`describeSeat`) y el bucle de decodificación greedy.
- **Investigación sobre ajuste fino con LoRA**: el proceso documentado (Unsloth LoRA, exportación ONNX q4f16) sirve como plantilla reproducible para adaptar modelos pequeños a dominios concretos.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Coincidencia con el profesor en 100 posiciones reservadas (16 bits) | 90/100 (base sin ajustar: 19/100) |
| Decisiones totales en la puerta de evaluación (4 bits, WebGPU) | 2.204 |
| Respuestas legales | 100% |
| Contra Thinker (bot de búsqueda) | 770 decisiones, 83% mismo movimiento, +0.76 fichas/mano (IC 95%: +0.11 a +1.40); profesor: +0.57 |
| Contra bot de reglas evolucionado | 695 decisiones, 83% mismo movimiento, +0.90 fichas/mano (IC 95%: +0.13 a +1.66); profesor: +1.06 |
| Contra Calculator | 739 decisiones, 81% mismo movimiento, +0.68 fichas/mano (IC 95%: -0.07 a +1.42); profesor: +0.28 |
| Modelo base sin ajustar en la misma puerta | -3.44, -1.33 y -1.47 fichas/mano; 27–36% coincidencia con el profesor; 4.8% respuestas ilegales |
| Latencia por movimiento | ~0.5 s en GPU Apple M-series |

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado q4f16 ocupa aproximadamente 1.4 GB en disco (tamaño del repositorio); la memoria en ejecución será del orden de 1–2 GB según el backend.
- GPU recomendadas: cualquier GPU compatible con WebGPU (Apple M-series, GPUs de escritorio con WebGPU habilitado). El entrenamiento se realizó en una NVIDIA RTX 4070 Ti, aunque la inferencia está orientada a navegador.
- Cabe en GPU de consumo: sí, siempre que el navegador soporte WebGPU.
- Opciones de despliegue: ONNX Runtime Web (`onnxruntime-web/webgpu`) con un bucle greedy que alimente todas las entradas declaradas (`input_ids`, `attention_mask`, `position_ids`, `logits_to_keep`, cachés de convolución y atención). Transformers.js no es compatible porque no envía esas entradas.
- Latencia: ~0.5 s por movimiento en Apple M-series.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ai-poker-player-lfm3-v1 | 1.7B (base) | no disponible | LFM Open License v1.0 | Póker heads-up límite fijo, ONNX q4f16, navegador |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | LFM Open License v1.0 | Modelo base generalista de texto |
| league-v2 (bot del proyecto) | no disponible | no disponible | no disponible | Profesor neuronal del proyecto, no es un LLM |

El modelo ajustado supera ampliamente al base en la tarea específica (90% vs. 19% de coincidencia con el profesor en posiciones reservadas; 100% vs. 95.2% de respuestas legales), a costa de perder generalidad fuera del dominio del póker.

## Limitaciones y advertencias

- Solo entrenado para Texas Hold'em heads-up de límite fijo; no ha visto partidas con más jugadores ni otras reglas de apuesta.
- Las justificaciones usan equity contra una mano aleatoria, lo que explica mal los folds y los bluffs; en esos casos se emplea una razón más simple.
- Imita a un único bot (`league-v2`); no razona para jugar mejor que su profesor.
- Solo soporta inglés.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de uso comercial; el modelo no está respaldado por Liquid AI.
- Riesgo de alucinación en las justificaciones: solo la primera línea (el movimiento) es vinculante y debe validarse contra las jugadas legales.
- No es compatible con Transformers.js; requiere ONNX Runtime Web con las entradas específicas del exportador de Liquid AI.
- Solo 12 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del proyecto: https://github.com/GitMamu/ai-poker-player
- Enlace de licencia incluido en el repositorio: LICENSE (LFM Open License v1.0)
