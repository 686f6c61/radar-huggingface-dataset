# Hikarudsfssdfasfesadd/Irodori-TTS-Kyukana

## Resumen

Irodori-TTS-Kyukana es un adaptador LoRA publicado por el usuario Hikarudsfssdfasfesadd sobre el modelo base Aratako/Irodori-TTS-v5-Small, un sistema de síntesis de voz en japonés. El adaptador enseña al modelo base a leer correctamente texto japonés escrito en ortografía kana histórica (旧仮名遣い) y con formas kanji antiguas, sin necesidad de transcribir previamente el texto a japonés moderno. Resuelve un problema concreto: el modelo base malinterpreta palabras como けふ (debe leerse *kyō*) o てふてふ (*chōchō*), y este LoRA corrige esa lectura.

El adaptador se distribuye como pesos PEFT en formato safetensors (0,2 GB) y se integra en el pipeline de inferencia de Irodori-TTS mediante el parámetro `--lora-adapter`. Está entrenado por autodestilación: se tomaron 30.000 frases de ortografía histórica de Aozora Bunko, se convirtieron a lectura moderna con los diccionarios UniDic del NINJAL, se generó audio con el modelo base a partir del texto moderno y se entrenó el LoRA para producir ese mismo audio a partir del texto histórico original. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo TTS (Irodori-TTS v5 Small); r=32, alpha=64, aplicado a las capas de atención del bloque de difusión y del lado de texto, más el predictor de longitud |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no publica recuento en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (r=32, alpha=64) que se aplica sobre las capas de atención del bloque de difusión y del lado de texto del modelo base, además del predictor de longitud. El modelo base Irodori-TTS v5 Small es un sistema de síntesis de voz japonés; la información disponible no detalla su arquitectura interna (transformer, difusión, etc.).

El entrenamiento se realizó por autodestilación, sin uso de grabaciones humanas: se recopilaron 30.000 frases en ortografía histórica de Aozora Bunko (325 autores), se analizaron morfológicamente con los diccionarios 近代文語 UniDic y 旧仮名口語 UniDic del NINJAL para derivar la lectura moderna (けふ→きょう, てふてふ→ちょうちょう, 云ひ→云い, 歸つて→帰って), se generó audio de referencia con el modelo base leyendo el texto moderno (8.000 frases, 12 voces × 7 estilos de lectura, unas 17 horas de audio) y se entrenó el LoRA para reproducir ese audio a partir del texto histórico original. El entrenamiento duró 6.000 pasos, aproximadamente una hora en una A100 de Google Colab.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto escrito en ortografía kana histórica y con kanji antiguos, sin conversión previa.
- Control de voz mediante descripción textual (`--voice-caption`, por ejemplo "落ち着いた中年の男性の声").
- Lectura correcta de palabras escritas solo en kana histórica (さういふ, でせう, 會ひ, やうに): la tasa de lectura literal errónea baja de 45/141 (32 %) a 2/141 (1,4 %) según la evaluación del autor.
- Mantiene el rendimiento sobre texto moderno (CER 6,6 % en el modelo base frente a 5,9 % con el LoRA).
- Integración con el pipeline de Irodori-TTS (CLI `infer.py`, API Python `SamplingRequest(..., lora_adapter=...)` y aplicación Gradio).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Audiolibros de literatura japonesa clásica: leer directamente obras de Aozora Bunko escritas en ortografía histórica sin transcribirlas a japonés moderno, aprovechando la reducción de CER de 11,5 % a 8,7 % en frases de prueba no vistas durante el entrenamiento.
- Producción de contenido histórico o divulgativo: narrar textos de la era Meiji a la preguerra (documentos, artículos, cartas) conservando la forma original del texto.
- Integración editorial: un pipeline que recibe texto de archivos históricos y genera audio con la voz configurada mediante `voice-caption`, usando el LoRA como paso de adaptación sobre el modelo base.
- Prototipado de aplicaciones TTS en local: el ejemplo del autor se ejecuta en CPU de Mac en aproximadamente un minuto, lo que permite probar el adaptador sin GPU dedicada.
- Combinación con el modelo de lenguaje Kindai-LM: leer en voz alta texto en ortografía histórica generado por ese LM, cerrando un flujo de generación y locución coherente en estilo de época.
- Evaluación de calidad de lectura: usar el adaptador como referencia para medir la tasa de lectura literal de kana histórica en un corpus propio, replicando la metodología del autor (transcripción con Whisper y cálculo de CER).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (100 frases de ortografía histórica no usadas en el entrenamiento, transcripción con Whisper y cálculo de CER):

| Metrica | Modelo base | Con el LoRA |
|---|---|---|
| CER leyendo frases en ortografía histórica | 11,5 % | 8,7 % |
| CER leyendo las mismas frases convertidas a japonés moderno | 6,6 % | 5,9 % |
| Lecturas literales erróneas de kana histórica (141 casos) | 45 (32 %) | 2 (1,4 %) |

El autor señala que el CER no llega a 0 % porque incluye errores de transcripción de Whisper con kanji homófonos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; la VRAM necesaria depende del modelo base Irodori-TTS v5 Small, cuyo consumo no está detallado en la información disponible.
- El autor verificó ejecución en CPU de Mac en aproximadamente un minuto por ejemplo de inferencia.
- Entrenamiento del LoRA: una A100 de Google Colab durante aproximadamente una hora (6.000 pasos).
- Opciones de despliegue: el repositorio de código de Irodori-TTS (script `infer.py`, API Python y aplicación Gradio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (solo el dato aproximado de un minuto por ejemplo en CPU de Mac).

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Notas |
|---|---|---|---|---|
| Irodori-TTS-Kyukana (este) | LoRA sobre Irodori-TTS v5 Small | Japonés | MIT | Lectura correcta de ortografía histórica; CER 8,7 % en frases históricas |
| Irodori-TTS v5 Small (base) | TTS | Japonés | MIT | CER 11,5 % en frases históricas; 45/141 lecturas literales erróneas |
| Kindai-LM-150M | LM de 150M parámetros | Japonés histórico | No disponible | Modelo de lenguaje de la misma autora; complementario, no TTS |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- La corrección de lectura depende de la conversión con UniDic y de la lectura del modelo base; kanji poco frecuentes (por ejemplo 怎麼) o errores de OCR pueden seguir leyéndose mal.
- Los kanji en forma antigua se leen como su equivalente moderno dentro del rango entrenado, pero no se verificaron todos los caracteres.
- La voz y el estilo de habla son los del modelo base; el audio generado incluye una marca de agua inaudible (SilentCipher), igual que el modelo base.
- No debe usarse para imitar la voz de personas reales.
- Solo japonés; no hay soporte multilingüe ni de otros idiomas.
- La evaluación se hizo con transcripción automática (Whisper), que introduce errores propios, por lo que las cifras de CER son aproximadas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de origen (Aozora Bunko, CC BY 4.0) si se redistribuye.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hikarudsfssdfasfesadd/Irodori-TTS-Kyukana
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio de código Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Dataset Aozora Bunko: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Proyecto hermano Kindai-LM: https://huggingface.co/Hikarudsfssdfasfesadd/Kindai-LM-150M
- Muestras de audio: https://huggingface.co/Hikarudsfssdfasfesadd/Irodori-TTS-Kyukana/resolve/main/samples/055_before.wav (y archivos `*_after.wav` equivalentes en la misma carpeta)
