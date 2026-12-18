# cudabenchmarktest/Phosphor-Prism

## Resumen

Phosphor Prism es un snapshot de pesos publicado por el usuario cudabenchmarktest (8 de diciembre de 2026, última actualización el 17 de diciembre de 2026) que ensambla un sistema multimodal de audio, voz, visión y vídeo sobre un backplane MoE nativo de Qwen4. Según la model card, el paquete combina el backplane nativo Qwen4 MoE, el donante acústico Qwen3-Omni, un conector de audio Phosphor entrenado, dos adaptadores de atención y el Talker en streaming original de Sophon con su voz incluida. El repositorio ocupa 125,6 GB y se distribuye como snapshot de pesos para un runtime nativo propietario (Prism native runtime), no como modelo autónomo.

El modelo base declarado es OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, con Qwen/Qwen3-Omni-30B-A3B-Instruct y adventists-ai/Sophon-Realtime-32B-E2E como componentes donantes. El perfil por defecto (`profile.json`) carga un adaptador DPO con normalización de longitud sobre pares de preferencia de alcance de herramientas; el perfil padre (`profile-expression.json`) usa un adaptador de expresión de 1,6 MB que actualiza las proyecciones de salida de atención de las capas 36 a 39. La relevancia de esta ficha es limitada: se trata de un experimento local con métricas parciales, sin benchmarks públicos, sin descargas ni valoraciones, y con una licencia "component-specific" que obliga a revisar los avisos de terceros antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backplane MoE nativo Qwen4 con conector de audio Phosphor, dos adaptadores de atención y Talker en streaming Sophon; componentes multimodales de audio, voz, visión y vídeo |
| Parametros totales | 35B en el backplane base (Qwen4-35B-A3B); total del ensamblaje no disponible |
| Parametros activos | 3B (denominación A3B del backplane) |
| Longitud de contexto | No disponible (presupuesto de razonamiento nativo de 512 tokens, con cierre a los 192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | component-specific (otra); avisos en THIRD_PARTY_NOTICES.md |
| Formato de pesos | safetensors y ONNX; snapshot para runtime nativo con `profile.json`, `manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El sistema se articula en varias piezas. El backplane es un transformer MoE nativo de Qwen4 con 35B parámetros totales y 3B activos, al que se añade un conector de audio Phosphor entrenado y dos adaptadores de atención sobre las capas 36 a 39 (actualización de 1,6 MB en las proyecciones de salida de atención). La parte acústica y de voz procede de Qwen3-Omni como donante y del Talker en streaming de Sophon-Realtime-32B-E2E, con una voz clonada incluida y pesos opcionales de "punctuation advance" que controlan la salida de puntuación final en el Talker.

El entrenamiento documentado es local y de alcance reducido. El adaptador de expresión se ajustó durante 144 actualizaciones, incluidas 23 actualizaciones de preferencia revisadas por un operador, y redujo la pérdida de validación mixta de 0,887 a 0,532. El adaptador DPO por defecto continuó ese ajuste con 32 actualizaciones DPO con normalización de longitud sobre pares de preferencia de alcance de herramientas (peticiones que requieren herramienta frente a peticiones que solo la mencionan). La decodificación en vivo usa temperatura 0,6, top-p 0,95, top-k 20 y penalización de repetición 1,05, y cierra el razonamiento nativo a los 192 tokens de un presupuesto de 512; la decodificación voraz provocó repeticiones en conversación en vivo y un bloque de razonamiento sin cerrar. El checkpoint de voz del 16 de diciembre añade 18 controles de afecto aprendidos de dos intensidades y una proyección decodificadora E2 con protección de unión HiFT.

## Capacidades

- Generación de texto y razonamiento nativo con presupuesto de tokens configurable (cierre a 192 de 512 tokens en los perfiles publicados).
- Llamada a herramientas (tool calling) con rondas nativas ilimitadas a través de Phosphor Harness 0.4.20 o posterior.
- Discriminación de alcance de herramientas: distinguir peticiones que necesitan una herramienta de las que solo la mencionan, mediante el adaptador DPO.
- Audio y voz: entrada acústica nativa a través del conector Phosphor y salida de voz en streaming mediante el Talker de Sophon con voz clonada incluida.
- Visión a 256 píxeles con la visión nativa de Qwen4.
- Vídeo y multimodalidad declarados en las etiquetas del repositorio, sin detalle de implementación en la model card.
- Control de expresión y afecto en la voz mediante pesos opcionales (checkpoint del 16 de diciembre con 18 controles de dos intensidades).
- Ajuste de puntuación final del habla mediante pesos opcionales de punctuation advance.

## Casos de uso

- Asistente de voz en tiempo real: el Talker en streaming de Sophon y el conector de audio Phosphor permiten conversación hablada de baja latencia con voz clonada; el operador evaluó 32 respuestas en vivo a prompts emocionales y difíciles de pronunciar y las consideró excelentes, aunque sin puntuación formal.
- Enrutado de peticiones a herramientas: el adaptador DPO por defecto está entrenado para separar peticiones que requieren una herramienta de las que solo la mencionan, lo que sirve para decidir si un turno debe invocar una función o responder en texto.
- Agentes multiturno con herramientas: Phosphor Harness deja las rondas nativas de herramientas sin límite, adecuado para flujos de agente de varios pasos con contexto conversacional.
- Atención al cliente con voz y visión: la combinación de audio, voz y visión a 256 píxeles permite atender consultas habladas con soporte de imagen en un mismo pipeline.
- Evaluación de expresión emocional en TTS: los controles de afecto del checkpoint del 16 de diciembre (18 controles de dos intensidades) permiten modular la prosodia en síntesis de voz.
- Control de prosodia y puntuación en síntesis hablada: los pesos de punctuation advance acortaron cuatro tomas entre 2,12 y 3,08 segundos sin aumentar ediciones de palabras según el reconocedor.
- Investigación en adaptadores de atención de bajo rango: el adaptador de expresión (1,6 MB sobre capas 36-39) es un caso reproducible de ajuste eficiente en parámetros de un MoE grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la información disponible. Las únicas métricas son locales y experimentales, declaradas como tales por el autor:

| Prueba | Resultado | Referencia |
|---|---|---|
| Pérdida de validación mixta (adaptador de expresión) | 0,532 | 0,887 antes del ajuste |
| Casos de tool calling tipados retenidos (24) | 22 aprobados | 19 del padre congelado (4 ganancias, 1 pérdida) |
| Objetivos de expresión con audio nativo y palabras fijas (27) | 8 con palabras y colocación de cue correctas | 7 del padre |
| Pares de preferencia tipados retenidos (24) | 14/24 | 14/24 del padre |
| Comparación de decodificador con excitación fija | Modulación de pulso mediana -1,261 dB a intensidad completa; -0,652 dB a media intensidad; pico cerca de uniones HiFT -0,082 dB; 1 edición CTC añadida | Línea base sin checkpoint |
| Comparación de afecto retenida | 23 de 34 pasos de intensidad requeridos ordenados | Umbral de 26 (no superado) |
| Punctuation advance (68 condiciones de habla) | Fuerza cero reproduce las 68 tomas originales; fuerza completa reproduce las 27 tomas con cue de cierre; 4 tomas acortadas 2,12-3,08 s | Tomas originales del Talker |

## Requisitos de hardware

- El autor indica que la estación de trabajo usó dispositivos A100 80 GB PCIe separados para el backplane nativo y para el Talker, lo que implica al menos dos GPU de 80 GB para el despliegue de referencia.
- El repositorio ocupa 125,6 GB, por lo que el almacenamiento local debe cubrir ese tamaño más el runtime.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del snapshot y la configuración de dos A100 80 GB, no cabe en GPU de consumo.
- GPU recomendadas: A100 80 GB PCIe (configuración declarada por el autor); H100 no mencionada.
- Cabe en GPU de consumo: no disponible; el despliegue documentado no lo contempla.
- Opciones de despliegue: Prism native runtime con `profile.json`, servidor acústico nativo, Portal y Talker locales (direcciones configurables, token de Portal en un perfil privado), variable `SOPHON_MODEL_DIR` apuntando al directorio `speech/`, y cliente Phosphor Harness 0.4.20 o posterior. Requiere una implementación compatible de Transformers y la Fine-Tuning Suite en el commit `15c765f` o posterior para los ajustes de muestreo y presupuesto de razonamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phosphor Prism | 35B totales / 3B activos (backplane) | No disponible | Solo métricas locales experimentales | component-specific | Snapshot en HF, 0 descargas, 0 likes |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B totales / 3B activos | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo público de Qwen, donante acústico de este ensamblaje |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo base declarado de este ensamblaje |
| adventists-ai/Sophon-Realtime-32B-E2E | 32B (según nombre) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Donante del Talker en streaming |

## Limitaciones y advertencias

- Las métricas publicadas son mediciones locales experimentales del autor, no benchmarks completos; la comparación hablada de cuatro brazos del adaptador DPO seguía en ejecución y sin puntuar cuando se publicó.
- La evaluación de voz se basa en la impresión auditiva del operador sobre 32 prompts, no en una prueba puntuada.
- La comparación de afecto del checkpoint del 16 de diciembre no alcanzó su umbral (23 de 34 pasos frente a un umbral de 26).
- La decodificación voraz produjo repeticiones de respuestas cortas y acciones de herramienta en conversación en vivo, y en una ocasión agotó el presupuesto dentro de un bloque de razonamiento sin cerrar; los ajustes de muestreo son necesarios.
- El paquete es un snapshot de pesos para un runtime nativo concreto; requiere Transformers compatible, procesos Portal y Talker locales y la Fine-Tuning Suite en el commit `15c765f` o posterior.
- La licencia es component-specific y remite a THIRD_PARTY_NOTICES.md y manifest.json; no se detallan aquí las restricciones de uso comercial de cada componente upstream.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del ensamblaje.
- El repositorio no tiene descargas ni valoraciones, y la model card contiene enlaces a dominios de terceros (incluido un túnel trycloudflare.com) que conviene verificar antes de seguirlos.
- El adaptador de expresión se ajustó con solo 144 actualizaciones y 23 actualizaciones de preferencia revisadas por un operador, lo que limita la generalización esperada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor-Prism
- Avisos de terceros: https://huggingface.co/cudabenchmarktest/Phosphor-Prism/blob/main/THIRD_PARTY_NOTICES.md
- Prism native runtime (Fine-Tuning Suite, rama phosphor-prism): https://github.com/robit-man/fine_tuning_suite/tree/phosphor-prism/experiments/phosphor-prism
- Phosphor Harness: https://github.com/robit-man/phosphor-harness
- Ejemplos y resultados de punctuation advance: https://students-criteria-directory-territory.trycloudflare.com/reports/native-punctuation-advance/index.html
- Código y reproducción de Sophon voice: https://github.com/robit-man/fine_tuning_suite/tree/afee72d/experiments/sophon-voice
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Donante acústico: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Donante del Talker: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
