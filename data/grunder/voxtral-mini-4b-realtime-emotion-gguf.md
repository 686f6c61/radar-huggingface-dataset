# Grunder/voxtral-mini-4b-realtime-emotion-GGUF

## Resumen

Voxtral Mini 4B Realtime Emotion (GGUF) es una cuantización publicada por Grunder Labs del modelo `Grunder/voxtral-mini-4b-realtime-emotion`, derivado a su vez de `mistralai/Voxtral-Mini-4B-Realtime-2602` de Mistral AI. El modelo combina reconocimiento automático del habla en streaming (ASR en tiempo real vía WebSocket `/v1/realtime` compatible con OpenAI) con clasificación de emociones vocales calibradas y detección de 15 clases de reacciones no verbales (por ejemplo `[groan]`, `[yawn]`, `[other_vocal]`). El número de parámetros de los pesos completos registrado en los metadatos del Hub es de 3.434.118.144, y el repositorio ocupa 10,7 GB en total.

La propuesta técnica relevante es que la cuantización afecta únicamente al LLM, mientras que el proyector de audio (`mmproj`) se mantiene sin cuantizar en BF16 para preservar la fidelidad acústica, y las cabezas causales de afecto se distribuyen en FP32 (33 MB) separadas del resto de pesos. El despliegue puede hacerse con `llama-server` estándar (≥ b13548) sin necesidad de un fork de `llama.cpp`, lo que reduce la fricción de integración para pipelines de voz en producción e investigación.

Es relevante ahora porque cubre una combinación poco habitual en modelos de voz open source: ASR multilingüe en streaming con marcas temporales de emoción y reacciones vocales en la misma sesión, con requisitos de VRAM modestos (del orden de 6-8 GB en una única GPU de consumo). La licencia, sin embargo, restringe el uso a investigación no comercial, lo que condiciona su aplicabilidad directa en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM Voxtral + proyector de audio `audio_tower`), con cabezas causales de afecto en FP32 añadidas para emoción y reacciones vocales |
| Parametros totales | 3.434.118.144 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens configurados en `llama-server` (`-c 8192`, equivalente a ~10 min 55 s de stream continuo a 80 ms/token) |
| Tipos de cuantizacion | `Q8_0` (recomendado), `Q6_K`, `Q4_K_M` para el LLM; proyector de audio en `BF16` sin cuantizar; cabezas de afecto en FP32 |
| Idiomas soportados | Inglés, alemán, francés, español, portugués, japonés, ruso, chino, italiano, neerlandés, árabe, hindi y coreano (13 idiomas) |
| Licencia | `other` (`voxtral-emotion-component-licenses`); liberación pública de investigación no comercial con restricciones en las fuentes de datos (`docs/DATA.md`) |
| Formato de pesos | GGUF (`llama.cpp`), más `affect/reaction_head.safetensors` y `emotion_head.safetensors` en FP32 |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Voxtral-Mini-4B-Realtime-2602` de Mistral AI: un LLM Voxtral acoplado a un proyector de audio (`audio_tower`) que convierte flujos de audio en representaciones compatibles con el tokenizador del LLM. Sobre este esqueleto, Grunder añade dos cabezas causales en FP32 (`emotion_head` y `reaction_head`, 33 MB en total) que operan sobre el `audio_tower` congelado y producen predicciones de emoción y reacciones vocales en ventanas deslizantes de 2,4 s. La versión de cabezas distribuidas es la `v2.4`, con umbrales calibrados.

La cuantización se ha aplicado directamente desde BF16 a `Q8_0`, `Q6_K` y `Q4_K_M`, según el autor, con paridad de salida verificada en pruebas de humo: las tres cuantizaciones producen salidas idénticas en FLEURS, LibriSpeech, EmoDB y en 10 s de silencio (salida vacía en silencio). El servidor `llama-server` debe ejecutarse con `--temp 0.0` (decodificación greedy de Mistral, orientada a evitar alucinaciones en silencio), modo GPU única (`--split-mode none`), caché KV en `f16`, `--load-mode none` y `-ngl 99`. Los clientes de ejemplo soportan gating de micrófono con histéresis de 560 ms (`--mic-gate 0.0015`), gating de silencio para la detección de afecto (`--rms-gate 0.0003`) y suavizado de emociones en vivo mediante una EMA de 2 ventanas con confirmación de 2 ventanas.

Los detalles sobre volumetría y composición de los datos de entrenamiento (número de tokens, datasets concretos, uso de RLHF/DPO) no están disponibles en la información proporcionada. Sí se explicita que las fuentes de datos del componente de emoción están restringidas y se documentan en `docs/DATA.md`.

## Capacidades

- Reconocimiento automático del habla en streaming (ASR) en tiempo real, con endpoint WebSocket `/v1/realtime` compatible con la API de OpenAI en `llama-server`.
- Soporte multilingüe en 13 idiomas declarados (en, de, fr, es, pt, ja, ru, zh, it, nl, ar, hi, ko).
- Clasificación de emoción vocal en ventanas causales de 2,4 s con umbrales calibrados, cubriendo 8 idiomas evaluados (de, ja, fr, en y otros).
- Detección de 15 clases de reacciones no verbales, con etiquetas como `[groan]`, `[yawn]` y una clase comodín `[other_vocal]` oculta por defecto.
- Despliegue con `llama-server` estándar: no requiere fork de `llama.cpp` ni PyTorch para el modo ASR puro.
- Clientes de streaming incluidos: `examples/test_streaming.py` (micrófono o `--file`) y `examples/test_streaming_affect.py` (ASR más emociones y reacciones en vivo).
- Controles de robustez en producción: gating de micrófono, gating de silencio, suavizado temporal y filtro de etiqueta comodín.
- No consta soporte explícito de tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción en directo de reuniones o entrevistas: el modelo consume audio por WebSocket con un contexto de 8192 tokens (aproximadamente 10 min 55 s de stream continuo a 80 ms/token), suficiente para sesiones largas en una única GPU, manteniendo la decodificación greedy para evitar alucinaciones en silencios.
- Análisis de satisfacción en llamadas de atención al cliente (fase de investigación): las cabezas de afecto emiten marca de emoción por ventana de 2,4 s, lo que permite construir series temporales de estado emocional por llamada y correlacionarlas con eventos del diálogo.
- Monitorización de calidad de locución o doblaje: detecta reacciones vocales no verbales (`[groan]`, `[yawn]`) y cambios emocionales, útil para detectar tomas con suspiros, bostezos o ruidos no deseados antes de publicar.
- Investigación sociolingüística comparada en 13 idiomas: la evaluación del autor sobre 5.475 clips de hablantes no vistos reporta 82,3% de precisión emitida con 64,2% de cobertura (71,0% de precisión completa), con valores por idioma de 99,0% en alemán, 100% en japonés, 97,8% en francés y 80,6% en inglés.
- Sistemas de accesibilidad para transcripción y anotación de audio de forma local: el pack completo cabe en torno a 6 GB de VRAM en el modo ASR puro y 8 GB con afecto, por lo que puede desplegarse en equipos con una RTX 3090 sin dependencia de servicios en la nube.
- Prototipado de interfaces conversacionales sensibles al estado de ánimo: los ejemplos incluidos permiten conectar micrófono, ASR y señal de emoción en una sola tubería con suavizado EMA y confirmación de ventana, adecuado para demostraciones o validaciones de concepto.
- Filtrado previo de conjuntos de datos de voz: ejecutar el modo batch sobre archivos WAV (`--file` con `--no-pace`) para etiquetar emociones y reacciones no verbales en corpus de entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones internas del componente de afecto y a pruebas de humo de cuantización:

| Evaluación | Resultado | Ámbito |
|---|---|---|
| Paridad de salida entre cuantizaciones (`Q8_0` / `Q6_K` / `Q4_K_M`) | 100% de salidas idénticas; cadena vacía en 10 s de silencio | FLEURS (DE), LibriSpeech (EN), EmoDB (DE), silencio de 10 s |
| Falsos positivos de reacciones no verbales en habla limpia | 0,2% FP (1 de 520 clips) | 40 clips no vistos × 13 idiomas |
| Estabilidad de emoción en habla leída neutra | 518/520 `neutral` (99,6%), 0 falsos no neutrales | Mismos 520 clips limpios en 13 idiomas |
| Emoción vocal multilingüe (8 idiomas) | 82,3% precisión emitida con 64,2% cobertura; 71,0% precisión completa | 5.475 clips de hablantes no vistos (`de` 99,0%, `ja` 100%, `fr` 97,8%, `en` 80,6%) |
| Separación `groan` vs `yawn` (v2.4) | 5,6% de falsos `[yawn]` sobre gruñidos (n=395); 5,0% de falsos `[groan]` sobre bostezos (n=179) | `groan` P 92,3% / R 66,6%; `yawn` P 95,6% / R 84,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER de ASR) en la información disponible. La model card también menciona una prueba en vivo de silencio, ruido de fondo de micrófono y ruido de sala, pero el texto aparece truncado y no se detallan cifras.

## Requisitos de hardware

- VRAM estimada para ASR puro con `Q8_0`: ~6,0 GB con `-c 8192` y caché KV en `f16`.
- VRAM estimada con emociones y reacciones en vivo: ~8,0 GB totales, de los cuales ~2,0 GB corresponden al proyector de audio en BF16.
- GPU recomendadas: RTX 3090 (el autor valida el modo completo en una sola unidad); en general, cualquier GPU de consumo con ≥ 8 GB funcionales para el modo con afecto y ≥ 6 GB para ASR puro. No se publican cifras de rendimiento para A100 o H100.
- Cabida en GPU de consumo: sí, en tarjetas con 8-12 GB o más; en 6-8 GB hay que vigilar el contexto y el número de clientes porque el KV en `f16` y un contexto de 8192 consumen espacio adicional.
- Opciones de despliegue: `llama-server` ≥ b13548 (modo `/v1/realtime` WebSocket y cliente Python); el repositorio no requiere fork de `llama.cpp` ni PyTorch para el modo ASR. No se documentan instrucciones para vLLM, Ollama o TGI.
- Latencia y throughput: el pipeline consume audio a 80 ms/token según la especificación de Voxtral Realtime; no se publican medidas de latencia extremo a extremo ni de RTF ni valores de throughput numéricos en la información disponible.
- Recomendaciones operativas del autor: `--temp 0.0`, `--split-mode none`, `-ctk f16 -ctv f16 -fa on`, `-np 1`, `-b 512 -ub 256`, `--load-mode none`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime Emotion (GGUF) | 3.434.118.144 | 8192 tokens (configurado) | Audio streaming + emoción + reacciones | `other` (investigación no comercial) | Hugging Face, GGUF |
| `Grunder/voxtral-mini-4b-realtime-emotion` (formato Transformers) | 3.434.118.144 | No disponible | Audio streaming + emoción + reacciones | `other` | Hugging Face |
| `mistralai/Voxtral-Mini-4B-Realtime-2602` | No disponible en la información | No disponible | ASR en streaming | No indicada en la información | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con herramientas de ASR alternativas (por ejemplo Whisper, Canary o modelos locales de ASR en `llama.cpp`) ni con modelos dedicados a clasificación emocional vocal. Los tres modelos de la tabla comparten linaje: la versión GGUF añade cuantizaciones para `llama.cpp` y cabezas de afecto calibradas.

## Limitaciones y advertencias

- Licencia `other` con nombre `voxtral-emotion-component-licenses`: publicación de investigación no comercial, con restricciones adicionales en las fuentes de datos documentadas en `docs/DATA.md`. Antes de cualquier uso comercial hay que revisar `LICENSE.md` y los componentes heredados de Mistral AI.
- La emoción solo se emite con cobertura parcial (64,2% en la evaluación multilingüe): el 35,8% de los fragmentos no recibe etiqueta por quedarse por debajo del umbral calibrado.
- La precisión por idioma es desigual: 80,6% en inglés frente a 97,8%-100% en francés, alemán y japonés. El español no aparece en el desglose publicado.
- Riesgo de alucinación en silencio si no se usa `--temp 0.0`: el autor advierte explícitamente de este comportamiento y recomienda decodificación greedy.
- En entornos con ruido de micrófono o ruido de sala es necesario ajustar `--mic-gate` (por defecto 0,0015, con 560 ms de histéresis) y `--rms-gate` (por defecto 0,0003); la prueba específica de silencio y ruido aparece truncada en la model card y no se detallan umbrales recomendados para salas ruidosas.
- La clase comodín `[other_vocal]` está oculta por defecto; activarla con `--show-other-vocal` puede introducir ruido en la salida si no se filtra aguas abajo.
- La separación `groan` vs `yawn` aún tiene tasas de confusión del 5-6%, y la sensibilidad de `groan` (recall 66,6%) es claramente inferior a su precisión (92,3%).
- La model card indica que el proyecto es de investigación y usa código personalizado (`custom-code`); no se documentan procesos de RLHF/DPO ni auditorías de sesgo. No hay información sobre sesgos demográficos, de género o de acento.
- El modo con afecto depende de cargar por separado las cabezas FP32 (`affect/*`) y del proyector BF16 (`mmproj*.gguf`), lo que incrementa la complejidad de empaquetado y despliegue respecto a un GGUF estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF
- Modelo base en formato Transformers: https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion
- Colección del proyecto: https://huggingface.co/collections/Grunder/voxtral-mini-4b-realtime-emotion-6b284cd17bdec01078daad42
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Licencia y licencias de componente: `LICENSE.md` en el repositorio del modelo
- Procedencia de datos: `docs/DATA.md` en el repositorio del modelo
