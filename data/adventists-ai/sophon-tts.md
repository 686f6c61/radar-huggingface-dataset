# adventists-ai/Sophon-TTS

## Resumen

Sophon-TTS es un modelo de síntesis de voz (text-to-speech) de tipo streaming desarrollado por adventists-ai, publicado el 28 de diciembre de 2026 bajo licencia Apache-2.0. Está construido como componente de habla del proyecto Sophon-Realtime (modelo de voz full-duplex) y se distribuye como TTS independiente. Su rasgo diferencial es que "interpreta" etiquetas de sonido y prosodia incrustadas en el texto —`[laughter]`, `[cough]`, `[sigh]`, `[breath]` y `<strong>word</strong>`— en lugar de omitirlas o leerlas en voz alta, además de realizar normalización de texto integrada para números, códigos, fechas, precios y unidades.

El modelo parte de Qwen/Qwen3-TTS-12Hz-1.7B-Base y se compone de un "talker" de 350M parámetros más un renderizador autorregresivo de 1.7B, con 6.8 GB de pesos publicados (7.2 GB de tamaño total del repositorio). Ofrece clonación de voz zero-shot con un clip de 3-12 s y su transcripción, funciona en 10 idiomas y arranca la generación de audio aproximadamente 0,2 s después de recibir el primer fragmento de texto en una H100. No emplea difusión.

Su relevancia práctica es doble: por un lado, permite alimentar texto de forma incremental (por ejemplo, la respuesta de un LLM mientras se está escribiendo) con salida de audio en streaming; por otro, cubre una carencia típica de los TTS conversacionales, que tienden a ignorar marcas paralingüísticas o a pronunciarlas literalmente, con tasas de acierto reportadas del 70 % en inglés y el 71 % en chino frente a valores cercanos a 0 en modelos sin soporte de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos componentes: talker de 350M + renderizador autorregresivo de 1.7B; sin difusión |
| Parametros totales | 1.7B (renderizador) + 350M (talker); 6.8 GB de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 10: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español, italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 7.2 GB |

## Arquitectura y entrenamiento

Sophon-TTS sigue un diseño autorregresivo sin componente de difusión: un módulo "talker" de 350M parámetros junto a un renderizador autorregresivo de 1.7B parámetros que produce el audio. El modelo deriva por ajuste fino de Qwen/Qwen3-TTS-12Hz-1.7B-Base, según los campos `base_model` y `base_model:finetune` del repositorio. La arquitectura está orientada a la operación en streaming: el texto se puede entregar por fragmentos y la salida de audio comienza aproximadamente 0,2 s después del primer fragmento de texto en una GPU H100.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones concretas más allá de las capacidades declaradas (ejecución de etiquetas de sonido, normalización de texto integrada y clonación zero-shot). Tampoco se especifica si el habla se genera en el espacio de códigos de 12 Hz implícito en el modelo base.

## Capacidades

- Generación de voz a partir de texto en streaming bidireccional: entrada por fragmentos y salida de audio incremental.
- Ejecución de etiquetas de sonido y paralingüísticas: `[laughter]`, `[cough]`, `[sigh]`, `[breath]` y énfasis mediante `<strong>word</strong>`, en lugar de omitirlas o leerlas.
- Varias etiquetas combinadas en una misma frase (por ejemplo, risa y suspiro en el mismo enunciado).
- Normalización de texto escrita: teléfonos, códigos de verificación, números de vuelo y de versión, fechas, importes monetarios y unidades; el autor reporta un 95 % de tramos clave leídos correctamente en inglés y chino.
- Clonación de voz zero-shot a partir de un clip de referencia de 3-12 s y su transcripción, con soporte de clonación entre idiomas.
- Multilingüe en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- No disponible: soporte de tool calling, capacidades de agente, visión o audio de entrada más allá del clip de referencia.

## Casos de uso

- Asistentes de voz conversacionales: el modelo acepta el texto de un LLM por fragmentos y empieza a sonar unos 0,2 s después del primer fragmento, lo que permite respuestas habladas de baja latencia sin esperar a que se complete la generación textual.
- Atención al cliente automatizada con prosodia natural: las etiquetas `[sigh]`, `[cough]` o `<strong>` permiten marcar disculpas, dudas o énfasis en guiones de conversación, acercando el resultado a una locución humana y no a una lectura plana.
- Lectura correcta de datos sensibles en interfaces telefónicas: la normalización integrada cubre números de teléfono, códigos de verificación, fechas e importes, lo que reduce errores en avisos de pago, confirmaciones de reserva o mensajes de doble factor.
- Agente de voz full-duplex: al ser el módulo de habla de Sophon-Realtime, encaja como salida de voz de un bucle de conversación donde la entrada se transcribe y la respuesta se sintetiza de forma continua.
- Doblaje y localización de contenidos: la clonación zero-shot entre idiomas permitiría mantener el timbre de un locutor en las diez lenguas soportadas a partir de un clip de referencia de 3-12 s.
- Videojuegos y narrativa interactiva: la combinación de etiquetas de sonido y énfasis permite marcar emociones y reacciones directamente en el guion sin grabar locuciones alternativas.
- Audiolibros y contenidos formativos multilingües: la ventana de streaming y la normalización de unidades son útiles para textos con cifras, versiones y fechas que de otro modo se leerían de forma incorrecta.

## Benchmarks y rendimiento

| Metrica | Sophon-TTS | Qwen3-TTS | FireRedTTS3 |
|---|---|---|---|
| Acierto de etiquetas de sonido (inglés) | 70 % | No disponible | No disponible |
| Acierto de etiquetas de sonido (chino) | 71 % | No disponible | No disponible |
| Precisión en formas escritas (inglés y chino) | 95 % | No disponible | No disponible |
| Latencia hasta primer audio | ~0,2 s (un H100) | No disponible | No disponible |

El autor indica que los modelos sin soporte de etiquetas obtienen valores cercanos a 0 en la métrica de acierto de sonidos etiquetados. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni métricas objetivas de calidad de voz (MOS, WER, similitud de hablante).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 6.8 GB de pesos en safetensors, la inferencia en precisión nativa requiere del orden de 8 GB o más de VRAM, con margen para el estado de decodificación autorregresiva.
- GPU recomendadas: el autor reporta unos 0,2 s hasta el primer audio en una NVIDIA H100.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; no hay datos publicados sobre RTX 4090, 3090 u otras.
- Opciones de despliegue: no se documentan en la información disponible; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: únicamente se reporta la latencia de primer audio (~0,2 s en H100); no hay cifras de factor de tiempo real ni de rendimiento por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sophon-TTS | 1.7B + 350M | No disponible | 10 | Apache-2.0 | Streaming, etiquetas de sonido, clonación zero-shot |
| Qwen3-TTS-12Hz-1.7B-Base | 1.7B | No disponible | No disponible | No disponible | Modelo base; sin soporte declarado de etiquetas |
| FireRedTTS3 | No disponible | No disponible | No disponible | No disponible | Comparado en las gráficas del autor; sin datos en la ficha |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento de los modelos alternativos en esta ficha.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo por género, acento, edad o idioma; el comportamiento en variedades del español (por ejemplo, español peninsular frente a latinoamericano) no está descrito.
- Alucinación y artefactos: no hay métricas publicadas de errores de pronunciación, saltos de audio o inestabilidad en textos largos; las cifras de acierto de etiquetas (70-71 %) implican que en torno a un tercio de las marcas no se perciben correctamente.
- Cobertura lingüística desigual: chino, inglés y japonés se destacan como principales; el resto de los ocho idiomas aparece sin evaluación cuantitativa en la información disponible, incluido el español.
- Licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base (Qwen/Qwen3-TTS-12Hz-1.7B-Base) no figura en la información disponible y conviene verificarla antes de producción.
- Clonación de voz: la capacidad de clonación zero-shot implica riesgos de suplantación; no se mencionan mecanismos de marca de agua, detección de voz sintética ni salvaguardas en la ficha.
- Despliegue: al no documentarse soporte de motores habituales (vLLM, llama.cpp, Ollama, TGI) ni cuantizaciones, la integración en producción exige trabajo adicional de ingeniería.
- Proyecto reciente y poco contrastado: 0 descargas y 0 likes en el momento de la consulta, con primera versión 1.0.0 publicada el mismo día de la creación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-TTS
- Modelo en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-TTS
- Página de demostración: https://adventists-ai.github.io/sophon-tts/
- Repositorio Sophon-Realtime: https://github.com/adventists-ai/sophon-realtime
- Repositorio y licencia: https://github.com/adventists-ai/sophon-tts/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Ejemplos de audio: https://huggingface.co/adventists-ai/Sophon-TTS/resolve/main/samples/tag_en_laugh.mp3
- README en chino: https://huggingface.co/adventists-ai/Sophon-TTS/blob/main/README_CN.md
