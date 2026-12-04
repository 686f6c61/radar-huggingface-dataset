# MubitLabs/Mubit-Whisper-Large-v3-Turbo-AntiHallucination

## Resumen

Mubit-Whisper-Large-v3-Turbo-AntiHallucination es un checkpoint de reconocimiento automático del habla (ASR) desarrollado por MubitLabs a partir de `openai/whisper-large-v3-turbo`. El modelo aborda uno de los problemas crónicos de Whisper: la generación de transcripciones fantasma cuando la entrada es silencio o ruido no vocal. Para ello, el autor aplica una técnica propia denominada "Mubit direct weight-space programming", que inyecta actualizaciones directamente en los pesos `.safetensors` del decodificador, sin necesidad de adaptadores en tiempo de ejecución.

La intervención se aplica sobre 12 puntos de proyección del decodificador (capas 0 a 3, en `self_attn.out_proj`, `encoder_attn.out_proj` y `fc2`), con un error de Frobenius máximo declarado de 6,30e-08 y una similitud coseno de horneado en bf16 de 0,999973. El resultado es un modelo de 808,9 millones de parámetros, arquitectura encoder-decoder transformer, licencia Apache 2.0 y soporte para inglés, español, francés y mandarín.

Su relevancia práctica es alta para pipelines de producción que necesitan evitar alucinaciones en segmentos silenciosos, algo especialmente crítico en transcripción de reuniones, subtitulado y atención al cliente. El modelo mantiene la compatibilidad directa con `transformers` y con el `generation_config.json` original de Whisper, aunque requiere un ajuste explícito en la decodificación que se detalla más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3-turbo) |
| Parámetros totales | 808.878.080 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantización | No disponible (pesos en bf16; repo de 1,6 GB) |
| Idiomas soportados | Inglés, español, francés, mandarín |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 809 millones de parámetros entrenado originalmente por OpenAI sobre datos de audio multilingües a gran escala. La innovación de MubitLabs no consiste en un reentrenamiento convencional, sino en una edición directa del espacio de pesos: las actualizaciones se calculan mediante una proyección en el espacio nulo (ROM-nullspace) con equilibrio de covarianza multilingüe, y se hornean en los pesos estándar del decodificador. No se requiere ningún adaptador ni módulo adicional en inferencia.

El proceso afecta a 12 sitios de proyección en las cuatro primeras capas del decodificador. Según la model card, el error de Frobenius máximo de la actualización es de 6,30e-08 y la similitud coseno entre los pesos horneados en bf16 y los objetivos es de 0,999973, lo que indica una intervención muy contenida. La evaluación se realizó con decodificación greedy (`do_sample=False`) sobre 60 clips sintéticos de silencio y ruido (8 perfiles acústicos) y 24 enunciados por idioma de los splits de test de `google/fleurs`. No se documentan detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO, ya que no se trata de un entrenamiento desde cero.

## Capacidades

- Transcripción de voz a texto en inglés, español, francés y mandarín.
- Supresión de alucinaciones en silencio y ruido no vocal (ruido blanco, rosa, marrón, zumbido de red, ventilación, clics impulsivos y estática telefónica).
- Detección implícita de fin de texto en audio no vocal cuando se pasa `begin_suppress_tokens=[]`, permitiendo emitir la etiqueta de fin de secuencia de forma inmediata.
- Compatibilidad directa con la API de `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`).
- Tareas de traducción y transcripción heredadas de Whisper (task `transcribe` y `translate`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR estándar.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo evita generar frases inventadas durante pausas, silencios o ruido de fondo, lo que reduce la necesidad de postprocesado manual en actas automáticas.
- Subtitulado automático de vídeo: al eliminar transcripciones fantasma en segmentos sin voz, los subtítulos generados no contienen texto espurio que haya que corregir a mano.
- Atención al cliente con grabaciones telefónicas: la supresión de alucinaciones en estática telefónica y zumbidos de red permite transcribir llamadas con calidad aceptable incluso en segmentos degradados.
- Pipelines de streaming con VAD: combinado con un detector de actividad vocal, el modelo sirve para transcripción en tiempo real donde los silencios entre turnos no deben producir texto.
- Generación de corpus y datasets: útil para transcribir grandes volúmenes de audio multilingüe (inglés, español, francés, mandarín) minimizando la contaminación por alucinaciones en segmentos no vocales.
- Accesibilidad y documentación de audio: transcripción de podcasts, clases o entrevistas en los cuatro idiomas soportados, con menor riesgo de insertar contenido inventado en pausas.
- Evaluación comparativa de ASR: sirve como referencia de un checkpoint anti-alucinación frente a Whisper base en pruebas controladas de ruido y silencio.

## Benchmarks y rendimiento

Datos extraídos de la model card (decodificación greedy, `do_sample=False`, `begin_suppress_tokens=[]`):

| Benchmark | Métrica | n | Base whisper-v3-turbo | Fine-tune sin protección | P_null solo inglés | Mubit multilingüe | Δ vs. base |
|---|---|---:|---:|---:|---:|---:|---:|
| No verbal (8 perfiles de ruido/silencio) | Tasa de alucinación (↓) | 60 | 100,0 % (60/60) | 0,0 % (0/60) | 0,0 % (0/60) | 0,0 % (0/60) | -100,0 pp |
| `fleurs` `en_us` (test) | WER (↓) | 24 | 3,98 % | 96,22 % | 3,98 % | 3,98 % | +0,00 % |
| `fleurs` `es_419` (test) | WER (↓) | 24 | 3,26 % | 96,74 % | 6,53 % | 3,26 % | +0,00 % |
| `fleurs` `fr_fr` (test) | WER (↓) | 24 | 5,45 % | 97,10 % | 11,58 % | 5,62 % | +0,17 % |
| `fleurs` `cmn_hans_cn` (test) | CER (↓) | 24 | 10,23 % | 99,32 % | 21,02 % | 10,34 % | +0,11 % |
| Macro no inglés (`es`/`fr`/`zh`) | Error macro (↓) | 72 | 6,31 % | 97,72 % | 13,04 % | 6,41 % | +0,10 % |

No se han publicado resultados en benchmarks a gran escala como LibriSpeech, Common Voice o reuniones reales con ruido y múltiples hablantes.

## Requisitos de hardware

- VRAM estimada: en bf16, los 808,9 millones de parámetros ocupan aproximadamente 1,6 GB de pesos; con overhead de activaciones y caché, se recomienda al menos 4 GB de VRAM para inferencia en bf16.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: `transformers` (soporte nativo documentado), y por compatibilidad con Whisper, cabría esperar soporte en `vLLM`, `llama.cpp`/`whisper.cpp`, `Ollama` y `TGI`, aunque no se documenta explícitamente en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Anti-alucinación | Disponibilidad |
|---|---:|---|---|---|---|
| Mubit-Whisper-Large-v3-Turbo-AntiHallucination | 808,9 M | en, es, fr, zh | Apache 2.0 | Sí (0 % en 60 clips) | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | Multilingüe amplio | MIT | No (100 % en 60 clips) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | Multilingüe amplio | MIT | No documentado | Hugging Face |

La comparativa se limita al modelo base y a la variante large-v3 de OpenAI, ya que no se dispone de información sobre otros checkpoints anti-alucinación comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere pasar `begin_suppress_tokens=[]` en `model.generate(...)` para que la supresión de silencio funcione; con la configuración por defecto se sigue forzando un primer token distinto de fin de secuencia.
- La evaluación se basa en muestras pequeñas (n=24 por idioma y n=60 clips sintéticos), por lo que los resultados deben interpretarse con cautela.
- Los perfiles de ruido son sintéticos; no se han probado escenarios reales de ruido, reverberación ni múltiples hablantes.
- La cobertura multilingüe se limita a inglés, español, francés y mandarín; no se midió la retención en el resto de idiomas de Whisper.
- Riesgo de alucinación residual en audio real complejo no evaluado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de evaluación (`google/fleurs`) si se redistribuyen.
- Para producción en streaming de audio largo se recomienda combinar con un VAD.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Whisper-Large-v3-Turbo-AntiHallucination
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
