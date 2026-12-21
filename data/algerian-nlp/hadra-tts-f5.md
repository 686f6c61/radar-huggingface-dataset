# algerian-nlp/Hadra-TTS-f5

## Resumen

Hadra-TTS-f5 (publicado en el repositorio como EL-HARRACHI) es un modelo de síntesis de voz (text-to-speech) y clonación de voz zero-shot para dariya argelina (`arq`), desarrollado por Kamel Touati y el colectivo Algerian NLP. Está construido sobre la arquitectura F5-TTS, un Diffusion Transformer (DiT) con flow-matching y vocoder Vocos, y se ha afinado a partir del checkpoint árabe `IbrahimSalah/Arabic-F5-TTS-v2` durante 48.574 pasos sobre 69.066 enunciados argelinos filtrados (aproximadamente 399 horas) procedentes de pódcast conversacionales, historias expresivas y folclore oral.

El modelo cubre un hueco poco atendido: la síntesis de voz en un dialecto árabe con fuerte code-switching al francés, un escenario habitual en el norte de África y prácticamente ausente en los sistemas TTS comerciales. Su relevancia radica en que ofrece clonación de voz zero-shot con audio de referencia corto (5-12 s) y salida a 24 kHz, todo con pesos abiertos y una licencia comunitaria propia.

No obstante, conviene señalar que el propio autor indica que la evaluación formal de calidad (MOS, inteligibilidad por ASR round-trip y similitud de hablante) aún no se ha medido, por lo que el modelo debe considerarse una base experimental o punto de partida para fine-tuning más que un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS: Diffusion Transformer (DiT) con flow-matching + vocoder Vocos |
| Parametros totales | no disponible (DiT con dim 1.024, depth 22, 18 cabezas, `ff_mult=2`, 8 capas convolucionales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por texto de referencia + texto a generar; entrenamiento con enunciados de 2,0-12,0 s) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | dariya argelina (`arq`), con code-switching al francés |
| Licencia | `algerian-nlp-community-model-1.0` (licencia comunitaria propia; aplican términos upstream) |
| Formato de pesos | PyTorch (`model_last.pt`) + `vocab.txt` (2.580 tokens de carácter) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS: un Diffusion Transformer con objetivo de flow-matching que condiciona la generación de mel-espectrogramas en el texto (con `text_dim=512`, `text_mask_padding=False`) y en un audio de referencia para la clonación zero-shot. La configuración del backbone es `dim=1024`, `depth=22`, `heads=18`, `ff_mult=2` y 8 capas convolucionales, con `pe_attn_head=1`. La parte acústica usa `n_fft=1024`, `hop_length=256`, `win_length=1024`, 100 canales mel y el vocoder Vocos a 24.000 Hz mono. El vocabulario es de 2.580 tokens de carácter no vacíos, incluido en el repositorio como `vocab.txt`.

El entrenamiento parte de `IbrahimSalah/Arabic-F5-TTS-v2` (checkpoint árabe de 547.500 pasos), cuyo contador de pasos y estado del optimizador se reiniciaron antes del fine-tuning. Se realizaron 48.574 pasos de fine-tuning completo (todos los parámetros entrenables) sobre 69.066 enunciados argelinos filtrados a 2,0-12,0 s (unas 399 horas), procedentes de tres colecciones de OddAdmix: pódcast conversacionales (`algerian-kahwa-postcast`), historias expresivas (`algerian-loubna-stories`) y folclore oral (`algerian-rawi`). Los datos se re-muestrearon al vuelo a 24.000 Hz mono float32. Para ajustar el entrenamiento en 16 GB de VRAM se activó gradient checkpointing. La pérdida de entrenamiento registrada en un único batch fue de 0,4950, cifra que el autor aclara explícitamente que no constituye una métrica de evaluación.

## Capacidades

- Síntesis de voz (TTS) en dariya argelina a 24 kHz mono WAV.
- Clonación de voz zero-shot a partir de un clip de referencia limpio de 5-12 s con transcripción precisa.
- Manejo de code-switching con francés: los préstamos franceses funcionan mejor mantenidos en alfabeto latino que transliterados al árabe.
- Normalización de texto incluida en la model card (`normalize_darja`) para eliminar etiquetas, corchetes, caracteres de ruido y unificar variantes alif/ya.
- Generación de habla expresiva y narración, entrenada con pódcast, historias y folclore oral.
- Punto de partida para fine-tuning de voces argelinas personalizadas.
- No soporta reconocimiento de voz, traducción ni otros dialectos o idiomas fuera de la dariya argelina.

## Casos de uso

- Narración y audiolibros en dariya argelina: el modelo sintetiza texto normalizado con prosodia entrenada en historias expresivas y folclore oral, adecuado para contenido cultural o educativo en dialecto.
- Doblaje y locución para vídeo o pódcast: permite generar pistas de voz a partir de guiones en dariya, manteniendo los préstamos franceses en alfabeto latino para una pronunciación correcta.
- Salida de voz para asistentes y chatbots en dariya: el modelo puede servir como capa TTS de un asistente conversacional argelino, aunque requiere validación previa de inteligibilidad al no existir evaluación formal.
- Accesibilidad y lectura en voz alta: conversión de texto en dariya a audio para usuarios con discapacidad visual o de lectura, con la ventaja de operar en el dialecto local frente a TTS de árabe estándar.
- Clonación de voz con consentimiento para proyectos creativos: generación de una voz sintética a partir de 5-12 s de referencia para personajes o demos, siempre con autorización explícita del hablante.
- Base para fine-tuning de voces argelinas específicas: el checkpoint y el vocabulario incluidos en el repositorio permiten adaptar el modelo a un hablante o dominio concreto con datos propios.
- Prototipado de investigación en TTS dialectal: útil como línea base para comparar técnicas de síntesis en árabe dialectal del norte de África, dado que los recursos abiertos en `arq` son escasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación formal de TTS (pruebas MOS, inteligibilidad por ASR round-trip y similitud de hablante) está sin medir, que no existe partición de test reservada ni comparación con líneas base, y que la cifra de 0,4950 corresponde a la pérdida de un único batch de entrenamiento, no a una métrica de evaluación. También aclara que `DziriEval` y `MADAR` son suites solo de texto y no evalúan síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento se ajustó en 16 GB de VRAM con gradient checkpointing, lo que sugiere que la inferencia cabe holgadamente en GPUs de 16 GB o menos.
- GPU recomendadas: no especificadas por el autor; por el tamaño del repo (3,5 GB) y la arquitectura DiT de 22 capas, una GPU consumer de gama alta (RTX 4090, RTX 3090) o profesional (A100, H100) es suficiente y sobrada.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 16 GB o más; no se han publicado requisitos mínimos exactos.
- Opciones de despliegue: librería `f5-tts` (carga en Python con `CFM` y `DiT`) y CLI `f5-tts_infer-cli`; demo interactiva en Streamlit. No constan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadra-TTS-f5 (EL-HARRACHI) | no disponible (DiT dim 1.024, depth 22) | 24 kHz, enunciados 2-12 s | `arq` (dariya argelina) | `algerian-nlp-community-model-1.0` | HF, pesos abiertos |
| IbrahimSalah/Arabic-F5-TTS-v2 | no disponible | 24 kHz (F5-TTS) | árabe | no disponible | HF, pesos abiertos |
| F5-TTS (original) | no disponible | 24 kHz (F5-TTS) | inglés, chino | no disponible | HF / GitHub, pesos abiertos |
| TTS comerciales de árabe | no disponible | variable | árabe estándar | propietaria | API |

Comparativa limitada por la ausencia de datos públicos de evaluación en todos los casos. La diferencia principal de Hadra-TTS-f5 frente a sus alternativas es el dominio dialectal: se especializa en dariya argelina con code-switching francés, mientras que el checkpoint base y la mayoría de TTS comerciales cubren árabe estándar. No se dispone de comparación cuantitativa de calidad entre ellos.

## Limitaciones y advertencias

- Evaluación formal inexistente: no hay MOS, inteligibilidad ni similitud de hablante medidas; no debe asumirse calidad de producción sin validación propia.
- Riesgo de alucinación acústica y errores de pronunciación: al no existir test held-out ni comparación con líneas base, el comportamiento fuera de la distribución de entrenamiento es desconocido.
- Sesgos no evaluados: el autor declara que el modelo no se ha evaluado para sesgo, toxicidad o factualidad.
- Cobertura lingüística restringida: solo dariya argelina; otros dialectos o el árabe estándar quedan fuera de alcance.
- Code-switching francés: el rendimiento empeora si los préstamos franceses se transliteran al árabe en lugar de mantenerse en alfabeto latino.
- Restricciones de licencia: la licencia comunitaria `algerian-nlp-community-model-1.0` y los términos upstream aplican; es necesario revisar el texto completo antes de uso comercial.
- Uso ético de la clonación: prohibido clonar o suplantar voces sin consentimiento explícito del hablante, y no debe usarse para decisiones automatizadas sobre personas.
- Preparación de audio obligatoria: la referencia debe ser mono a 24.000 Hz float32, limpia y de 5-12 s con transcripción precisa; el texto debe pasar por `normalize_darja` antes de la síntesis.
- Formato de pesos: solo PyTorch (`.pt`), sin cuantizaciones ni exportaciones GGUF/ONNX publicadas, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/algerian-nlp/Hadra-TTS-f5
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-HARRACHI/resolve/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/IbrahimSalah/Arabic-F5-TTS-v2
- Demo interactiva: https://f5tts-algerian-darja-demo.streamlit.app/
- Dataset pódcast argelino: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset historias argelinas: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset folclore argelino: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
