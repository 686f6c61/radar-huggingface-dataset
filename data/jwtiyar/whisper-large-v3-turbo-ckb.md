# jwtiyar/whisper-large-v3-turbo-ckb

## Resumen

Whisper Large v3 Turbo — Central Kurdish (Sorani, `ckb`) es un ajuste fino mediante LoRA del modelo `openai/whisper-large-v3-turbo` de OpenAI, publicado por el usuario jwtiyar y orientado al reconocimiento automático de voz (ASR) en kurdo central (sorani). El modelo parte de la arquitectura encoder-decoder de Whisper (familia large-v3-turbo) y se entrena sobre Mozilla Common Voice 28.0 en kurdo central, con unos 113 000 clips de entrenamiento limpios y una división estricta 95/5 sin solapamiento de hablantes.

El problema que resuelve es la ausencia de soporte nativo de kurdo central en Whisper: el tokenizador de idiomas no incluye `ckb`, por lo que el autor propone decodificar con `language="fa"` y `task="transcribe"` tras el ajuste fino. Con 2 épocas de entrenamiento obtiene un WER normalizado del 19,83 % y un CER del 4,56 % sobre 500 clips de desarrollo de Common Voice 28, una mejora sustancial frente al modelo small ajustado por el mismo autor (20,15 % WER / 7,59 % CER).

Es relevante ahora porque distribuye el modelo en tres formatos listos para producción (safetensors FP16 en la raíz, CTranslate2 int8 en `ct2/` y GGUF v3 F16 en `gguf/`) y porque habilita ASR offline en kurdo central dentro de aplicaciones de escritorio como Deng y Deng-Blood. El repositorio se actualiza in place, de modo que las métricas pueden variar con el tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptador LoRA fusionado en los pesos base |
| Parametros totales | No disponible (el repositorio ocupa 4,1 GB; el checkpoint FP16 `model.safetensors` pesa ~1,54 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s por defecto; no se especifica en la model card) |
| Tipos de cuantizacion | FP16 (safetensors y GGUF v3 F16); CTranslate2 int8 |
| Idiomas soportados | Kurdo central / sorani (`ckb`), decodificando con el token de idioma persa (`fa`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (raíz, FP16), CTranslate2 int8 (`ct2/`), GGUF v3 F16 (`gguf/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder de audio basado en Transformer que procesa espectrogramas mel y un decoder autoregresivo que genera tokens de texto, con 128 bandas mel (el `preprocessor_config.json` de `ct2/` está configurado para 128 mel). Sobre esta base se aplicó un ajuste fino LoRA para kurdo central que después se fusionó en los pesos finales, de modo que el despliegue no requiere cargar adaptadores por separado.

El entrenamiento se realizó durante 2 épocas sobre Mozilla Common Voice 28.0 Central Kurdish, con aproximadamente 113 000 clips limpios y una división estricta 95/5 sin solapamiento de hablantes (`SEED = 42`). Las etiquetas se normalizaron a Unicode formal de sorani: `ھ` (U+06BE) para la consonante /h/, `ە` (U+06D5) para la vocal /æ/, sustitución de `ي` (U+064A) por `ی` (U+06CC) y de `ك` (U+0643) por `ک` (U+06A9), eliminación de tatweel y diacríticos árabes, y filtrado de filas corrompidas con `ه` en lugar de `ە` en los datos de entrenamiento. La división de desarrollo se mantuvo sin procesar para una comparación justa. No se documenta uso de RLHF ni DPO, ni el número total de tokens de audio procesados.

## Capacidades

- Reconocimiento automático de voz (ASR) en kurdo central (sorani) con salida en Unicode formal de sorani.
- Transcripción offline en tres runtimes distintos: `transformers`, `faster-whisper` (CTranslate2 int8) y `transcribe.cpp` / `deng-blood` (GGUF v3).
- Ejecución en CPU con cuantización int8 mediante `faster-whisper`.
- Integración en aplicaciones de dictado de escritorio: Deng (Qt 6, CTranslate2 int8) y Deng-Blood (Linux nativo, CTranslate2 int8 y GGUF v3).
- Decodificación con haz (`beam_size=5` en los ejemplos de la model card).
- No se documentan capacidades de traducción, diarización, detección de idioma, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado de escritorio en kurdo central: usar el bundle `ct2/` con `faster-whisper` en CPU int8 dentro de Deng para transcripción offline en tiempo casi real; el autor reporta 6,7 s por clip de audio cotidiano en CPU int8 con 12,82 % de WER.
- Subtitulado de vídeo y audio en kurdo central: el CER del 4,56 % sobre Common Voice 28 facilita generar subtítulos con precisión a nivel de carácter razonable, aunque conviene revisión humana por el WER del 19,83 %.
- Archivado y búsqueda de grabaciones en kurdo: transcripción por lotes con `transformers` en FP16 o con `ct2/` en int8 para indexar audio histórico y hacerlo buscable por texto.
- Integración en aplicaciones Linux nativas: usar `gguf/` con `transcribe-cli` o Deng-Blood para añadir dictado sin dependencias de Python ni servicios en la nube.
- Evaluación comparativa de ASR en lenguas de bajos recursos: el repositorio expone la partición de desarrollo sin procesar y las métricas de referencia, lo que permite reproducir la comparación con `whisper-small-ckb` y otros modelos.
- Prototipado en investigación: cargar el checkpoint FP16 en `transformers` con `language="fa"` y `task="transcribe"` para experimentar con normalización de texto, ajuste adicional o decodificación con haz.
- Transcripción de voz en entornos sin conectividad: los tres formatos (safetensors, CT2, GGUF) permiten despliegue completamente local, útil en contextos con restricciones de red o de privacidad.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Epocas | WER dev (menor es mejor) | CER dev (menor es mejor) |
|---|---:|---:|---:|
| `razhan/whisper-small-ckb` | CV15 | 62,90 % | No disponible |
| `jwtiyar/whisper-small-ckb` | 3 (CV28) | 20,15 % | 7,59 % |
| `jwtiyar/whisper-large-v3-turbo-ckb` | 2 (CV28) | 19,83 % (20,05 % en eval del Trainer) | 4,56 % (4,70 % en eval del Trainer) |

Evaluación sobre 500 clips de desarrollo de Common Voice 28 en kurdo central, sin solapamiento de hablantes (`SEED = 42`, `DEV_SPEAKER_FRACTION = 0.05`), con plegado `ھ`→`ه` solo durante la puntuación y evaluación en FP16.

Prueba adicional del autor sobre 8 clips nuevos de dictado cotidiano en kurdo, en CPU int8:

| Modelo | WER | WER sin puntuación | CER | Tiempo por clip |
|---|---:|---:|---:|---:|
| `whisper-small-ckb` (LoRA-83 personal) | 25,64 % | 15,38 % | 9,18 % | 1,9 s |
| `jwtiyar/whisper-large-v3-turbo-ckb` | 12,82 % | 7,69 % | 3,57 % | 6,7 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint FP16 pesa ~1,54 GB, el int8 CT2 ~782 MB y el GGUF F16 ~1,55 GB. El autor no publica cifras de VRAM, y no deben inferirse del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles en la información proporcionada.
- Ejecución en CPU: confirmada por el autor con `faster-whisper` en int8 (6,7 s por clip en sus pruebas) y con `transcribe-cli` sobre GGUF v3.
- Opciones de despliegue: `transformers` (safetensors FP16), `faster-whisper` / CTranslate2 int8 (`ct2/`), `transcribe.cpp` y la app Deng-Blood (GGUF v3), y la app Deng (Qt 6, CTranslate2 int8).
- Latencia y throughput: solo se reporta el dato de 6,7 s por clip en CPU int8 para el modelo grande y 1,9 s para `whisper-small-ckb`; no hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER / CER en kurdo central | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwtiyar/whisper-large-v3-turbo-ckb` | No disponible | No disponible (ventana Whisper de 30 s) | 19,83 % / 4,56 % | MIT | Hugging Face, formatos safetensors, CT2 int8 y GGUF v3 |
| `jwtiyar/whisper-small-ckb` | No disponible | No disponible | 20,15 % / 7,59 % | No disponible | Hugging Face |
| `razhan/whisper-small-ckb` | No disponible | No disponible | 62,90 % / No disponible | No disponible | Hugging Face |

Los tres modelos comparables son ajustes de Whisper sobre el mismo idioma; no se han encontrado en la información disponible alternativas fuera de la familia Whisper para kurdo central.

## Limitaciones y advertencias

- El modelo no tiene token de idioma nativo para kurdo central: es obligatorio decodificar con `language="fa"` y `task="transcribe"`; usar otro valor produce resultados incorrectos.
- El habla rápida y conectada coloquial y los términos técnicos en inglés mezclados siguen siendo puntos débiles conocidos según el autor.
- El WER del 19,83 % implica errores frecuentes a nivel de palabra; para producción conviene revisión humana o una capa de normalización posterior.
- El entrenamiento se basa exclusivamente en habla leída de Common Voice 28, por lo que el dominio de generalización es limitado.
- El repositorio se actualiza in place: las métricas y el rendimiento pueden cambiar con el tiempo, y no hay versiones fijadas por etiqueta.
- El checkpoint de la raíz está en FP16 y el `ct2/` en int8; no se documentan cuantizaciones más agresivas (q4, q5, etc.) ni su impacto en el WER.
- La licencia MIT del modelo hereda la del base model `openai/whisper-large-v3-turbo`; el dataset de entrenamiento es Common Voice 28.0 Central Kurdish (CC0), sin audio personal o privado.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jwtiyar/whisper-large-v3-turbo-ckb
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo relacionado (`whisper-small-ckb`): https://huggingface.co/jwtiyar/whisper-small-ckb
- App de escritorio Deng: https://github.com/jwtiyar/deng
- App de escritorio Deng-Blood: https://github.com/jwtiyar/deng-blood
