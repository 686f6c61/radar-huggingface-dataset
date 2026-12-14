# jsbeaudry/pocket-tts-kreyol-onnx

## Resumen

Pocket TTS Kreyòl ONNX es un modelo de síntesis de voz (text-to-speech) especializado en criollo haitiano (kreyòl), desarrollado por jsbeaudry como fine-tune de Pocket TTS a partir del checkpoint `french_24l` y exportado a ONNX para su ejecución en dispositivos móviles con ONNX Runtime. El modelo está pensado para funcionar en CPU de teléfonos Android, sin necesidad de GPU, y es el que carga la aplicación Klara (Expo / React Native) en su arranque.

La arquitectura sigue el esquema de Pocket TTS: un backbone de lenguaje de 24 capas con KV cache append-only, una cabeza de flujo (flow head) que genera latentes de 32 dimensiones y un decodificador Mimi que convierte esos latentes en audio a 24 kHz. El repositorio ocupa 0,5 GB e incluye pesos cuantizados en INT8 y 4 bits, tokenizer Unigram propio del fine-tune, embeddings de voces precalculados y scripts de exportación.

Su relevancia radica en que demuestra que un TTS neuronal de calidad razonable para una lengua de bajos recursos puede ejecutarse en un teléfono de gama baja (Galaxy A16, Exynos 1330) con un RTF de 1,3–1,45 y un tiempo hasta el primer sonido de 1,2–2 s, lo que habilita aplicaciones de accesibilidad, educación o asistencia conversacional en criollo haitiano sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS: backbone LM de 24 capas con KV cache append-only + flow head + decodificador Mimi |
| Parametros totales | no disponible (el repositorio ocupa 0,5 GB; el LM en Q4 pesa 190 MB y en INT8 304 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (KV cache append-only por frames; el stock usaba una cache fija de 100 MB) |
| Tipos de cuantizacion | INT8 dinamica (text conditioner, flow head, Mimi decoder y LM alternativo) y 4 bits MatMulNBits con bloque 32 (LM principal) |
| Idiomas soportados | criollo haitiano (ht) |
| Licencia | no disponible |
| Formato de pesos | ONNX (onnxruntime); embeddings de voz en float32 (.f32) y metadatos en JSON |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Pocket TTS sobre el checkpoint `french_24l`, adaptado al criollo haitiano. La arquitectura se compone de cuatro piezas exportadas por separado a ONNX: un `text_conditioner` que convierte ids de token en embeddings de texto (16 MB, INT8), un backbone LM de 24 capas (`flow_lm_main_kv`) con KV cache append-only (190 MB en Q4, 304 MB en INT8 alternativo), una `flow head` que transforma condicionamiento más ruido en un latente de 32 dimensiones mediante un paso LSD (10 MB, INT8) y un decodificador Mimi que produce audio a 24 kHz con estado de streaming (23 MB, INT8).

La innovación técnica principal es el diseño de KV cache append-only: en lugar de pasar una cache fija de 100 MB dentro y fuera del grafo en cada frame (como hace la exportación estándar), esta exportación recibe las claves y valores pasados a su longitud usada (`past_k_i` / `past_v_i` de forma `[1, P, 16, 64]`) y devuelve solo las posiciones nuevas (`new_k_i` / `new_v_i`). El llamante concatena esos nuevos tensores en sus propios buffers; la app Klara usa un buffer time-major por capa con vistas de prefijo sin copia. El script `export/export_flow_lm_kv.py` valida la exportación contra la ruta de streaming original: coincidencia exacta en PyTorch y diferencia inferior a 2e-6 en el grafo ONNX.

El flujo de inferencia es: (1) ejecutar una vez con `text_embeddings = [bos_before_voice, voice frames]` y pasado vacío para obtener el prefijo de la voz; (2) para cada chunk de texto, reiniciar la cache al prefijo de la voz y ejecutar los embeddings de texto; (3) para cada frame, ejecutar `sequence` con el latente anterior (NaN para el primero), pasar por la flow head con `s=0`, `t=1`, `x ~ N(0, 0.7)` y `x += flow` para obtener el latente; (4) detener la generación unos frames después de que `eos_logit > -4`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en criollo haitiano a 24 kHz.
- Nueve voces precalculadas incluidas en `voices/*.f32` (entre ellas la voz `man3` usada en las evaluaciones).
- Ejecución en dispositivo (on-device) sobre CPU con ONNX Runtime, sin GPU.
- Streaming de audio con estado: el decodificador Mimi mantiene estado entre frames.
- Procesamiento por chunks de texto con reinicio de cache al prefijo de la voz, lo que permite textos largos.
- Tokenizer Unigram propio del fine-tune (no el sentencepiece francés).
- Control de fin de generación mediante `eos_logit`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Aplicaciones móviles de accesibilidad en criollo haitiano: el modelo cabe en un teléfono de gama baja (RTF 1,3–1,45 en un Exynos 1330) y permite leer en voz alta textos de la interfaz sin conexión a la nube.
- Asistentes conversacionales en dispositivos: la app Klara lo usa para que el personaje Makandal responda hablando; el flujo por chunks con prefijo de voz fijo permite respuestas multi-frase con latencia de primer sonido de 1,2–2 s.
- Educación y alfabetización: lectura de cuentos, materiales didácticos o ejercicios en criollo haitiano con varias voces seleccionables entre las nueve disponibles.
- Contenido de audio para comunidades haitianas: generación de avisos, noticias breves o mensajes comunitarios en criollo sin depender de servicios TTS comerciales que no cubren la lengua.
- Integración en apps React Native / Expo: el repositorio está diseñado explícitamente para cargarse con ONNX Runtime en Android, con archivos separados por etapa (conditioner, LM, flow, decoder) que permiten descargar solo lo necesario.
- Investigación en TTS para lenguas de bajos recursos: el fine-tune desde `french_24l` y la comparación de CER entre cuantizaciones Q4 e INT8 sirven como referencia reproducible para adaptar Pocket TTS a otras lenguas.
- Evaluación de cuantización en móvil: la inclusión de dos variantes del LM (Q4 de 190 MB e INT8 de 304 MB) permite medir el compromiso entre tamaño y calidad (CER 10,7 % frente a 9,8 %).

## Benchmarks y rendimiento

Calidad medida con CER de Qwen3-ASR Kreyòl sobre 20 frases reservadas, voz `man3`, promediado sobre 2 semillas de muestreo:

| LM | CER |
|---|---|
| Exportación INT8 estándar (referencia) | 10,2 % (una semilla) |
| `alt/flow_lm_main_kv_int8.onnx` | 9,8 % |
| `flow_lm_main_kv_q4.onnx` | 10,7 % (dentro del ruido entre semillas) |

Velocidad en un Galaxy A16 (Exynos 1330, ORT con 2 hilos):

| Metrica | Valor |
|---|---|
| Frame del LM | 43 ms (la exportación estándar tardaba 311 ms) |
| RTF del bucle completo | 1,3–1,45 (limitado térmicamente) |
| Tiempo hasta el primer sonido | 1,2–2 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el conjunto completo de archivos ocupa 0,5 GB; el LM Q4 pesa 190 MB y el INT8 alternativo 304 MB. En CPU móvil se ejecuta con 2 hilos de ONNX Runtime.
- GPU recomendadas: no se requieren GPU; el modelo está diseñado para CPU. No se documentan requisitos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, por tamaño, aunque no es el objetivo del export; cualquier GPU con unos pocos GB de VRAM podría ejecutarlo vía ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (onnxruntime), con los archivos `text_conditioner_int8.onnx`, `flow_lm_main_kv_q4.onnx` (o `alt/flow_lm_main_kv_int8.onnx`), `flow_lm_flow_int8.onnx` y `mimi_decoder_int8.onnx`, más `bundle.json`, `tokenizer.json`, `bos_before_voice.f32` y `voices/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: frame del LM en 43 ms, RTF 1,3–1,45 y primer sonido en 1,2–2 s en un Galaxy A16 con Exynos 1330 y ORT a 2 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pocket TTS Kreyòl ONNX (este) | TTS ONNX on-device, criollo haitiano | no disponible (repo 0,5 GB) | no disponible | CER 9,8–10,7 % (Qwen3-ASR Kreyòl, 20 frases); RTF 1,3–1,45 en Exynos 1330 | no disponible | Hugging Face, 0 descargas, 1 like |
| Pocket TTS `french_24l` (base) | TTS, francés | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Exportación INT8 estándar de Pocket TTS | TTS ONNX, referencia | no disponible | cache fija de 100 MB | CER 10,2 % (una semilla); frame LM 311 ms | no disponible | no disponible en la información proporcionada |

No se dispone de datos de otros modelos TTS comparables (por ejemplo, de criollo haitiano) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero al tratarse de un fine-tune sobre un checkpoint francés con un corpus no descrito, puede heredar sesgos del modelo base y del dataset de adaptación.
- Riesgo de alucinación: en TTS se manifiesta como pronunciaciones incorrectas o artefactos; el CER de referencia es del 9,8–10,7 % sobre 20 frases, lo que implica errores de transcripción en torno a una décima parte de los casos evaluados.
- Limitaciones de idioma: solo soporta criollo haitiano (ht); no se documenta soporte multilingüe ni cambio de idioma.
- Limitaciones de contexto: la longitud máxima de texto por chunk no está documentada; el KV cache es append-only y crece con los frames, por lo que textos muy largos exigirán gestión de memoria por parte de la app.
- Calidad dependiente de la cuantización: el LM Q4 (190 MB) tiene un CER ligeramente superior (10,7 %) al INT8 (9,8 %), aunque dentro del ruido entre semillas; en producción conviene validar con el corpus propio.
- Rendimiento térmicamente limitado: el RTF de 1,3–1,45 se midió con limitación térmica en un Exynos 1330; en dispositivos más lentos o con más carga el RTF podría superar 1,5.
- Repositorio con 0 descargas y 1 like: es un proyecto reciente (creado el 2026-10-04) con poca validación externa; el autor indica que se publicó para que la app Klara descargue los archivos en el primer arranque.
- No se documentan ni el dataset de entrenamiento ni el proceso de fine-tune, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/jsbeaudry/pocket-tts-kreyol-onnx
- Space de demostración (The Trio Serie): https://huggingface.co/spaces/jsbeaudry/The-Trio-Serie
- Página Fatiman: https://www.thetrio.space/fatiman/
- Sitio del proyecto: https://www.thetrio.space
