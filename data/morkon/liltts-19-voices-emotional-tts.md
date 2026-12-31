# Morkon/liltts-19-voices-emotional-tts

## Resumen

liltts 19-voice emotional TTS es un modelo de síntesis de voz neuronal para ucraniano derivado de `skypro1111/liltts`, desarrollado por el usuario Morkon. Implementa el denominado "receta v2" de la arquitectura SmallFlow, combinando un módulo de acústica basado en un transformer con bucle y condicionamiento de estilo (`style_film`) y foco prosódico (`prosody_focus`), un decodificador SmallFlow y un vocoder Vocos `384x8` de 24 kHz. El checkpoint de inferencia completo (`inference.pt`) contiene aproximadamente 16,82 millones de parámetros.

La característica diferencial del modelo es su sistema de control emocional fino: soporta 19 voces (2 voces maestras emocionales, `Siren` y `Boyd`, más 17 timbres adicionales obtenidos por transferencia de timbre con OpenVoice V2) y 12 etiquetas emocionales combinables con pesos continuos en el rango `[-1, 1]`, lo que permite mezclar emociones dentro de la misma síntesis. Se publica junto a un grafo ONNX de aproximadamente 74 MB, metadatos, un motor de inferencia listo para usar y una demo estática en navegador (WASM).

Su relevancia actual radica en que cubre un nicho poco atendido —la síntesis de voz ucraniana con control emocional granular y despliegue tanto en PyTorch como en ONNX/CPU/WASM— bajo licencia MIT y con pocos modelos comparables en esta combinación de idioma, emociones, tamaño reducido y disponibilidad de pesos exportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmallFlow + Vocos (`384x8`); acústica Looped Transformer con `style_film` y `prosody_focus`, decodificador `SmallFlowDecoder` y vocoder `Vocos` con entrenamiento GAN |
| Parametros totales | ~16,82 M en `inference.pt` (acústica ~4,81 M + SmallFlow + Vocos); el repositorio pesa 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (metadatos ONNX `max_tokens` y `max_frames` sin valores publicados en la información disponible) |
| Tipos de cuantizacion | no disponible (se publica un grafo ONNX opset 17 de ~74 MB para CPU/WASM; no se documentan variantes cuantizadas) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | `inference.pt` (PyTorch), `model.onnx` (ONNX, opset 17, ~74 MB), `model.json` (metadatos), `config.json` (config de entrenamiento), `acoustic.pt` (contenedor acústico intermedio, no apto para síntesis) |

## Arquitectura y entrenamiento

El modelo sigue la "receta v2" de liltts: un módulo acústico de tipo Looped Transformer con condicionamiento de estilo (`style_film`) y de foco prosódico (`prosody_focus`), que alimenta un `SmallFlowDecoder` y un vocoder Vocos `384x8` entrenado con técnica GAN. El conjunto generador completo presente en `inference.pt` ronda los 16,82 millones de parámetros (`waveform_method: "neural"`, `flow_head: true`, `flow_small: true`). El contenedor acústico intermedio `acoustic.pt` (unos 4,81 M de parámetros) permite donar entrenamiento posterior o ensamblar de nuevo el generador, pero no sirve por sí solo para síntesis.

Las dos voces maestras (`Siren`, femenina, y `Boyd`, masculina) parten de `skypro1111/ukrainian_emotional_dataset` (CC BY 4.0) y de los pesos `skypro1111/liltts` (MIT), y se han refinado sobre mezclas emocionales y énfasis lógico. Los 17 timbres restantes se obtuvieron mediante transferencia de timbre con OpenVoice V2 (MIT, `tau = 0.3`, watermark desactivado) a partir de referencias preparadas con grabaciones de Mozilla Common Voice 27.0 en ucraniano (CC0-1.0, release del 11 de septiembre de 2026), limpiadas con `ffmpeg` y clonadas con HolosTTS a partir de textos del dataset emocional. El audio de HolosTTS se empleó exclusivamente como referencia de timbre y no forma parte de los objetivos de audio de entrenamiento; el detalle completo de la cadena de terceros figura en `THIRD_PARTY_LICENSES.md`. No se publican en la información disponible el número exacto de tokens de entrenamiento ni el uso de fases RLHF o DPO.

## Capacidades

- Generación de voz neuronal en ucraniano a 24 kHz, con 19 voces predefinidas (14 femeninas y 5 masculinas, más voces infantiles y de distinto rango de edad).
- Control emocional con 12 etiquetas: `excited`, `angry`, `happy`, `annoyed`, `sad`, `surprised`, `thoughtful`, `curious`, `whispers`, `shouting`, `sarcastic` y `laughing`, además del estado neutro sin etiqueta.
- Mezcla de emociones con pesos continuos en `[-1, 1]`, donde los valores positivos añaden rasgos de la emoción y los negativos los atenúan; funciona tanto en PyTorch (`style={"happy": 0.7, "whispers": 0.6, "excited": -0.4}`) como en ONNX (`style_weights`).
- Presets de mezcla incluidos en `tts_engine.MIX_PRESETS`: "ira + susurro", "susurro tierno", "tristeza irónica", "alegría serena", "sorpresa alegre", "pensativo con tristeza" y "risa divertida".
- Enfoque de transferencia de timbre y clonación de voz: las 17 voces derivadas parten de transferencia de timbre con OpenVoice V2 sobre los maestros `Siren` y `Boyd`.
- Inferencia paritaria en PyTorch y ONNX mediante la clase `TTSEngine`, y despliegue en navegador mediante compilación a WASM.
- Foco prosódico (`prosody_focus`) y énfasis lógico como mecanismos de control adicional sobre la prosodia.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni capacidad multilingüe más allá del ucraniano.

## Casos de uso

- Audiolibros y narración con voces consistentes: el modelo ofrece 19 timbres fijos y control de mezcla emocional; un narrador puede asignar `mezzo_warm` a la voz principal y usar `tenor_drama` o `bass_deep` para personajes, modulando la emoción escena a escena con etiquetas como `thoughtful`, `sad` o `excited`.
- Doblaje y locución publicitaria en ucraniano: la combinación de 19 voces (incluidas voces infantiles y de distintas edades) con presets como "alegría serena" o "sorpresa alegre" cubre anuncios y piezas cortas sin recurrir a varios modelos.
- Asistentes de voz para aplicaciones ucranianas desplegados en cliente: el ONNX de ~74 MB y la compilación a WASM permiten integrar síntesis en navegador o en dispositivos con CPU, sin backends GPU, con la demo estática del autor como referencia.
- Accesibilidad y lectura de pantalla en ucraniano: con un modelo de ~16,8 M de parámetros y ejecución en CPU vía ONNX, es apto para leer texto largo en dispositivos modestos, ajustando velocidad por símbolo (`speed_per_symbol` en `model.json`).
- Contenido interactivo y videojuegos de bajo presupuesto: las voces infantiles (`girl`, `boy`, `child_young`, `child_older`) y de edades adultas concretas (rangos 20–28, 35–50, 60–75) permiten dar diálogos a varios personajes con un único modelo y 12 emociones combinables.
- Prototipado rápido de TTS con transferencia de timbre: el pipeline documentado (OpenVoice V2 con `tau = 0.3`, referencias de Common Voice 27.0 y limpieza con `ffmpeg`) permite a desarrolladores reproducir la creación de nuevas voces sin entrenar desde cero.
- Investigación en prosodia y emoción: la combinación de `style_film`, `prosody_focus` y mezcla de emociones con pesos continuos la hace útil para estudiar el control prosódico y la evaluación perceptiva de emociones sintetizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~16,82 M de parámetros en FP32 el modelo ocupa aproximadamente 67 MB de pesos (unos 34 MB en FP16), lo que cabe holgadamente en cualquier GPU de consumo actual. El grafo ONNX de ~74 MB apunta a la misma horquilla.
- GPU recomendadas: no se enumeran en la información disponible; por tamaño, cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) debe bastar. Al estar orientado también a CPU y WASM, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio; no se especifican modelos concretos.
- Opciones de despliegue: PyTorch (`inference.pt`), ONNX Runtime (`model.onnx` + `model.json`), WASM en navegador (demo estática provista), y el envoltorio `tts_engine.py` (`TTSEngine`) para síntesis con API común en PyTorch y ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Emociones | Licencia | Formato |
|---|---|---|---|---|---|
| `Morkon/liltts-19-voices-emotional-tts` | ~16,82 M | ucraniano | 12 etiquetas combinables | MIT | PyTorch + ONNX + WASM |
| `skypro1111/liltts` (modelo base) | no disponible | ucraniano | no disponible | MIT | no disponible |
| HolosTTS (usado como referencia de timbre) | no disponible | ucraniano | no disponible | no disponible | no disponible |
| OpenVoice V2 (usado para transferencia de timbre) | no disponible | multilingüe | no disponible | MIT | no disponible |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos de rendimiento ni de parámetros de los modelos alternativos para una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos potenciales derivados de las fuentes de datos: las referencias de timbre provienen de Mozilla Common Voice 27.0 (voces voluntarias en ucraniano) y las voces maestras de un dataset emocional propio; la representación de acentos y variantes regionales no está documentada.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí posible generación ininteligible o deriva prosódica en textos muy largos o con caracteres fuera del inventario de símbolos (`symbols` en `model.json`).
- Limitación idiomática estricta: solo ucraniano; no se ha validado la pronunciación en otros idiomas ni la mezcla de idiomas.
- Restricción de contexto: los metadatos ONNX exponen `max_tokens` y `max_frames`, pero no se publican sus valores; conviene respetar las longitudes del frontend o dividir en fragmentos.
- Licencias de terceros: aunque el modelo se publica bajo MIT, las referencias de timbre combinan Common Voice (CC0-1.0), datos emocionales (CC BY 4.0), OpenVoice V2 (MIT) y pesos base de `skypro1111/liltts` (MIT). Es obligatorio revisar `THIRD_PARTY_LICENSES.md` antes de un uso comercial.
- El repositorio advierte explícitamente de que `acoustic.pt` no es un modelo sintetizable: para inferencia deben usarse `inference.pt` o `model.onnx`, y `model.json` debe mantenerse junto a `model.onnx` porque lo leen `tts_engine.py` y el motor de navegador.
- El grafo ONNX no incluye información de cuantización ni de precisión publicada; el rendimiento real en CPU o WASM no está cuantificado.
- El autor permite su uso comercial bajo MIT, pero no se documentan verificaciones independientes del pipeline ni métricas objetivas de calidad (MOS, WER, CMOS).

## Enlaces

- Hugging Face: https://huggingface.co/Morkon/liltts-19-voices-emotional-tts
- Repositorio GitHub del pipeline: https://github.com/Karnemorkon/liltts
- Release v2.0.0: https://github.com/Karnemorkon/liltts/releases/tag/v2.0.0
- Modelo base: https://huggingface.co/skypro1111/liltts
- Dataset emocional: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
- Demo estática en navegador: https://huggingface.co/spaces/Morkon/liltts-19-voices-emotional-tts-static
- Mozilla Common Voice: https://commonvoice.mozilla.org/
