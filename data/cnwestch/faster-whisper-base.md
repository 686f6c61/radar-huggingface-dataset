# cnwestch/faster-whisper-base

## Resumen

`cnwestch/faster-whisper-base` es la conversión a formato CTranslate2 del modelo `openai/whisper-base`, un sistema de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI. El repositorio lo publica el usuario cnwestch y su propósito es ofrecer los pesos de Whisper base listos para su uso con la librería `faster-whisper` y con el motor de inferencia CTranslate2, lo que reduce el consumo de memoria y acelera la transcripción frente a la implementación original en PyTorch.

El modelo original es un transformer encoder-decoder de unos 74 millones de parámetros, entrenado por OpenAI sobre una gran colección de audio multilingüe. La conversión conserva la arquitectura y los pesos de Whisper base, pero los almacena en FP16 y en el formato de CTranslate2, lo que permite ejecutarlo en CPU y en GPU con requisitos muy modestos.

Su relevancia práctica radica en que Whisper base es una opción ligera para transcripción en tiempo casi real en entornos con recursos limitados, y la variante CTranslate2 es la vía estándar para desplegarlo en producción con `faster-whisper`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una copia comunitaria de bajo perfil frente al repositorio oficial de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | Aproximadamente 74 millones (modelo base de Whisper; no se indica cifra exacta en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | FP16 en los pesos; CTranslate2 permite cambiar el tipo en carga con `compute_type` (por ejemplo int8, int8_float16, float16, float32) |
| Idiomas soportados | 99 idiomas declarados en los metadatos, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (conversión de safetensors de Whisper); incluye `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper base de OpenAI: un transformer encoder-decoder con atención estándar, entrenado para la tarea de reconocimiento automático del habla y traducción de voz. El modelo recibe espectrogramas mel de audio y genera tokens de texto, con tokens especiales para marcar el idioma, la tarea (transcripción o traducción) y las marcas de tiempo. La conversión a CTranslate2 no modifica la arquitectura ni el entrenamiento: únicamente transforma los pesos al formato optimizado del motor, con cuantización FP16 por defecto.

Los detalles de entrenamiento del modelo original (número de horas de audio, composición del dataset, uso de RLHF o ajuste fino) no están documentados en la información proporcionada; la model card remite a la ficha de `openai/whisper-base` para esos datos. La innovación destacable de esta variante es puramente de despliegue: CTranslate2 aplica optimizaciones de inferencia (fusión de operaciones, cuantización y gestión eficiente de memoria) que permiten ejecutar el modelo con menor huella de VRAM y mayor velocidad que la implementación de referencia, y `faster-whisper` añade decodificación por lotes y detección de actividad de voz para acelerar la transcripción de audio largo.

## Capacidades

- Reconocimiento automático del habla en 99 idiomas, con detección automática del idioma de entrada.
- Transcripción con marcas de tiempo por segmento (inicio y fin en segundos).
- Traducción de voz al inglés (tarea de traducción de Whisper) para los idiomas soportados.
- Procesamiento de audio en ventanas de 30 segundos, con segmentación automática de grabaciones más largas.
- Ejecución en CPU y GPU mediante CTranslate2, con selección de tipo de cómputo en la carga del modelo.
- Integración directa con la librería `faster-whisper` mediante la clase `WhisperModel`.
- No dispone de tool calling, modo de razonamiento, capacidades de visión ni generación de texto libre: es un modelo exclusivamente de audio a texto.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte grabaciones de audio en texto con marcas de tiempo, y su bajo consumo de memoria permite ejecutarlo en servidores modestos o incluso en portátiles con CPU.
- Subtitulado automático de vídeo: la salida por segmentos con tiempos de inicio y fin se puede volcar directamente a formatos SRT o VTT para generar subtítulos en múltiples idiomas.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call center para alimentar sistemas de búsqueda, resumen o control de calidad, aprovechando el soporte de 99 idiomas para entornos multilingües.
- Dictado y entrada de voz en aplicaciones: integración en aplicaciones de escritorio o móvil con `faster-whisper` para convertir voz en texto en tiempo casi real en hardware sin GPU dedicada.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos de audio o pódcast para construir índices de texto buscables, con la ventaja de que el modelo base es lo bastante ligero para procesar lotes grandes en CPU.
- Prototipado de pipelines de voz: punto de partida económico para validar un producto de voz antes de escalar a modelos Whisper mayores (small, medium, large) si la precisión del modelo base resulta insuficiente.
- Transcripción de contenido en idiomas minoritarios: la cobertura de 99 idiomas permite transcribir audio en lenguas con menos recursos, aunque con precisión inferior a la de los idiomas principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) ni comparativas con otros modelos; remite a la ficha de `openai/whisper-base` para los datos del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 150-300 MB en FP16 para los pesos del modelo base (74 millones de parámetros); con cuantización int8 el consumo baja a decenas de MB. La memoria adicional depende del tamaño del lote y de la duración del audio.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, pero no necesita hardware de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, y también funciona en CPU sin GPU.
- Opciones de despliegue: `faster-whisper` (recomendada, con CTranslate2), CTranslate2 directamente, y servidores compatibles con CTranslate2. No es un formato GGUF, por lo que no se carga con llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware, del tipo de cómputo y de la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cnwestch/faster-whisper-base | ~74 M | Ventanas de 30 s | 99 | MIT | CTranslate2 |
| openai/whisper-base | ~74 M | Ventanas de 30 s | 99 | MIT | PyTorch (safetensors) |
| openai/whisper-small | ~244 M | Ventanas de 30 s | 99 | MIT | PyTorch (safetensors) |
| faster-whisper-small (conversión CTranslate2) | ~244 M | Ventanas de 30 s | 99 | MIT | CTranslate2 |

La diferencia principal frente a `openai/whisper-base` es el formato y el motor de inferencia: la variante CTranslate2 ofrece menor consumo de memoria y mayor velocidad con `faster-whisper`. Frente a Whisper small, el modelo base es más rápido y ligero pero menos preciso; la elección depende del equilibrio entre recursos y calidad de transcripción. Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: al ser el modelo base de Whisper (74 millones de parámetros), su tasa de error es notablemente mayor que la de Whisper medium o large, especialmente en audio con ruido, acentos marcados o idiomas con menos recursos.
- Riesgo de alucinación: Whisper puede generar texto que no corresponde al audio en segmentos silenciosos o con ruido, un comportamiento conocido del modelo original que se hereda en esta conversión.
- Ventana de audio de 30 segundos: el modelo procesa el audio en ventanas de esa duración; los audios más largos requieren segmentación, que `faster-whisper` gestiona automáticamente pero puede introducir errores en los cortes.
- Idiomas: aunque se declaran 99 idiomas, la calidad varía mucho entre ellos; los idiomas con pocos datos de entrenamiento tienen transcripciones poco fiables.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene conservar el aviso de copyright y la atribución correspondiente.
- Repositorio comunitario: se trata de una conversión publicada por un usuario (cnwestch) con 0 descargas y 0 likes; para producción es preferible verificar la integridad de los pesos o usar la conversión oficial de `faster-whisper` desde el modelo de OpenAI.
- Sin benchmark publicado: no hay métricas de calidad verificadas en la ficha, por lo que cualquier evaluación de precisión debe realizarse con datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cnwestch/faster-whisper-base
- Modelo original: https://huggingface.co/openai/whisper-base
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/guillaumekln/faster-whisper
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
