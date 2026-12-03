# Kryzern/Ember-2-Mini-GGUF

## Resumen

Ember-2-Mini (GGUF) es una cuantización y fusión de pesos publicada por Kryzern a partir de dos modelos base con licencia Apache-2.0: `thinkingmachines/Inkling-2-Mini` y `Ex0bit/Inkblot-2-mini`. El resultado es un modelo de arquitectura Mixture of Experts (MoE) de aproximadamente 26.400 millones de parámetros totales y 3.400 millones activos, con capacidades multimodales (entrada de imagen y texto) y orientado a generación de código y contenido 3D (Three.js). El objetivo declarado es ofrecer un GGUF de 14 GB que quepa cómodamente en una GPU de 16 GB manteniendo contexto largo.

La relevancia de esta publicación reside en dos decisiones técnicas concretas. Primero, la mezcla de pesos: los pesos base se decodifican sin pérdida a BF16 desde el checkpoint oficial de Inkling-2-Mini y se combinan con un 40 % de Inkblot-2-mini antes de aplicar la cuantización con matrices de importancia (imatrix). Segundo, el autor reporta que esa mezcla mejora el rendimiento en LiveCodeBench v6 respecto al modelo oficial sin modificar, a costa de un pequeño aumento de la divergencia KL frente a la cuantización Q8_0.

El repositorio incluye además un codificador visual opcional (mmproj) en Q8_0 y está pensado para ejecutarse tanto en `llama.cpp` como en un motor propietario del autor («Ember engine») que promete mayor throughput y decodificación especulativa con un drafter aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parámetros totales | 26.070.385.152 (~26,4 B) |
| Parámetros activos | 3,4 B |
| Longitud de contexto | 128K estático en Ember engine; 32.768 tokens en el ejemplo de `llama.cpp` (no disponible el máximo oficial del modelo base) |
| Tipos de cuantización | GGUF mixta: expertos `IQ3_S` / `IQ4_NL`, atención `Q8_0`, capa de salida `Q6_K`; mmproj `Q8_0`; drafter `IQ4_NL` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en los modelos base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE: 26,4 B de parámetros totales con 3,4 B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamaño. La variante publicada aquí no es un entrenamiento nuevo, sino una reconstrucción de pesos: decodificación sin pérdida a BF16 desde el checkpoint oficial de `thinkingmachines/Inkling-2-Mini`, fusión con un 40 % de `Ex0bit/Inkblot-2-mini` y posterior cuantización GGUF guiada por matrices de importancia (imatrix). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si los modelos base usaron RLHF o DPO.

La innovación destacable es la mezcla de pesos entre dos modelos Apache-2.0 y su efecto medido: según el autor, la mezcla aporta +8 problemas resueltos en LiveCodeBench v6 (10 ganados, 2 perdidos, test de signos p = 0,04) frente a la cuantización pura, a cambio de subir la divergencia KL de 0,0129 a 0,0221. El repositorio separa además el codificador visual en un `mmproj` independiente, de modo que la visión es opcional y no consume VRAM permanente en el motor Ember. El motor Ember soporta decodificación especulativa mediante un drafter DFlash2 alojado en otro repositorio.

## Capacidades

- Generación de texto conversacional multi-turno.
- Generación de código, con énfasis declarado en Python y en escenas Three.js/HTML autocontenidas.
- Razonamiento con presupuesto de «thinking» (el benchmark usa 10K tokens de presupuesto y respuesta forzada).
- Entrada multimodal imagen-texto mediante el `mmproj` Q8_0 opcional (~0,3 s por imagen según el autor).
- Salida de código ejecutable verificada en el propio banco de pruebas del autor (tests unitarios de Python en local).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo).
- Soporte de plantilla de chat Jinja en `llama.cpp` (`--jinja`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Generación de prototipos 3D en web: el modelo produce escenas Three.js en un único archivo HTML sin iteración visual, lo que permite generar demos interactivas a partir de una descripción textual y renderizarlas en Chromium sin errores de consola.
- Asistencia de código en local: con 14 GB de pesos y 3,4 B activos, se puede desplegar en una estación de trabajo con GPU de 16 GB para autocompletado, refactorización y generación de tests sin depender de APIs externas.
- Revisión de capturas de pantalla o diagramas: usando el `mmproj` Q8_0, el modelo puede recibir una imagen junto a una pregunta de texto, útil para describir interfaces, extraer información de diagramas o convertir un mockup en código.
- Documentación técnica a partir de imágenes: combinar entrada visual y contexto largo (hasta 128K en Ember engine) para procesar capturas de paneles de error, logs embebidos en imágenes y manuales, y generar explicaciones o parches.
- Entornos con requisitos de privacidad: al ser Apache-2.0 y ejecutable en `llama.cpp`, permite procesar código propietario y datos internos sin salir de la infraestructura propia.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de fidelidad (KLD y acuerdo top-1) frente a Q8_0, lo que lo convierte en un caso de estudio útil para equipos que calibran sus propios pipelines de cuantización con imatrix.
- Servicio de inferencia de bajo coste: con 3,4 B activos y decodificación especulativa, es apto para despliegues donde el throughput por GPU importa más que la calidad absoluta de un modelo denso grande.

## Benchmarks y rendimiento

Datos publicados por el autor, con los mismos prompts, ajustes y harness en todos los casos (LiveCodeBench v6, enero-abril 2025, 68 problemas de dificultad media/alta, presupuesto de 10K tokens de thinking, decodificación greedy, tests unitarios de Python ejecutados en local):

| LiveCodeBench v6 holdout (68 med/hard) | Aciertos |
|---|---|
| `Inkling-2-Mini` oficial (API NVFP4 sin modificar) | 35 / 68 (51,5 %) |
| Ember-2-Mini (este GGUF de 14,0 GB) | 43 / 68 (63,2 %) |

| Fidelidad de cuantización frente a Q8_0 original (12K de texto y código mixtos) | KLD | Acuerdo top-1 |
|---|---|---|
| Cuantización v6 simple (sin mezcla, error puro de cuantización) | 0,0129 | 96,4 % |
| Ember-2-Mini (con mezcla del 40 % de Inkblot) | 0,0221 | 95,5 % |
| ISTA GSQ-RCO (`IQ3_S`, 11,4 GB) | 0,0249 | 95,1 % |

Throughput declarado en una RTX 5070 Ti: 113-197 tok/s con Ember engine frente a 68 tok/s en `llama.cpp` en la misma tarjeta. Visión nativa en 0,3 s con 0 MiB de VRAM permanente en Ember engine. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,0 GB para los pesos principales; ~330 MiB adicionales si se carga el `mmproj` de visión. El autor indica que encaja en 16 GB.
- GPU recomendadas: RTX 5070 Ti (mediciones del autor); cualquier GPU con 16 GB o más para el modelo completo con contexto moderado; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 5070 Ti, RTX 4080/5080, etc.). En 12 GB requeriría reducir capas offloaded o contexto.
- Opciones de despliegue: `llama.cpp` (probado en build b12681, con `llama-server`), Ember engine (binario `ember-serve.exe` para Windows/NVIDIA con drafter DFlash2), y cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: 68 tok/s en `llama.cpp` y 113-197 tok/s en Ember engine sobre RTX 5070 Ti; 0,3 s por imagen en visión con Ember engine.
- Contexto: 128K estático en Ember engine sobre 16 GB en Windows; el ejemplo de `llama.cpp` usa 32.768 tokens con `-fa on`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ember-2-Mini (este) | ~26,4 B | 3,4 B | 128K (Ember engine) | Apache-2.0 | GGUF | 43/68 en LiveCodeBench v6 según el autor |
| Inkling-2-Mini oficial | ~26,4 B | 3,4 B | no disponible | Apache-2.0 | safetensors (NVFP4 en API) | 35/68 en LiveCodeBench v6 según el autor |
| ISTA GSQ-RCO (`IQ3_S`) | no disponible | no disponible | no disponible | no disponible | GGUF (11,4 GB) | KLD 0,0249, top-1 95,1 % |
| Inkblot-2-mini | no disponible | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base usado al 40 % en la mezcla |

No se dispone de datos de benchmarks de Inkblot-2-mini ni de ISTA GSQ-RCO más allá de las métricas de fidelidad de cuantización recogidas arriba.

## Limitaciones y advertencias

- Los benchmarks publicados son del propio autor de la cuantización, con un conjunto de 68 problemas y un harness propio; no son comparables directamente con cifras oficiales de terceros.
- La mezcla del 40 % de Inkblot incrementa la divergencia KL (0,0221 frente a 0,0129 de la cuantización simple), por lo que la fidelidad respecto al modelo original es menor a cambio de mejor rendimiento en código.
- El rendimiento máximo (113-197 tok/s, contexto 128K, visión en 0,3 s) requiere el motor Ember, binario propietario del autor para Windows/NVIDIA; en `llama.cpp` el throughput cae a 68 tok/s.
- El drafter necesario para la decodificación especulativa se aloja en un repositorio separado (`Kryzern/ember-engine`), lo que añade una dependencia externa.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá de lo observado en los modelos base.
- No hay información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad en la documentación disponible.
- El contexto máximo real del modelo base no se especifica; el valor de 128K es una configuración del motor, no una especificación verificada del modelo.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los modelos base y del motor Ember antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base de la mezcla: https://huggingface.co/Ex0bit/Inkblot-2-mini
- Motor Ember (pesos y binarios): https://huggingface.co/Kryzern/ember-engine
- Código fuente del motor Ember: https://github.com/Kryzern/ember-engine
