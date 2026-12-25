# cstr/lfm3-audio-2b-GGUF

## Resumen

`cstr/lfm3-audio-2b-GGUF` es una conversión a formato GGUF del modelo **LiquidAI/LFM3-Audio-2B**, un modelo multimodal de Liquid AI orientado a reconocimiento automático de voz (ASR) y, con el códec complementario, síntesis de voz. La conversión la mantiene el usuario `cstr` y está pensada específicamente para el runtime **CrispASR** (`lfm3-audio` backend), no para la pila de llama.cpp de Liquid.

El paquete incluye el codificador de audio, el proyector audio-texto y el modelo de lenguaje LFM3 (unos 1.977 millones de parámetros en pesos completos), con los tensores del decodificador de profundidad TTS preservados para uso futuro. Se ofrece en tres cuantizaciones (Q4_K, Q8_0 y F16) que permiten ejecutar ASR multilingüe en hardware muy modesto: la variante Q4_K ocupa 1,26 GB.

Su relevancia radica en que habilita un modelo de reconocimiento de voz multilingüe (18 idiomas) con arquitectura Liquid Foundation Model en entornos de inferencia locales, sin depender de librerías Python pesadas, siempre que se use el runtime CrispASR. La validación publicada por el autor muestra coincidencia casi exacta con la implementación de referencia en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de audio + LM LFM3 (familia Liquid Foundation Model); codificador de audio, proyector y LM transformer híbrido según la base |
| Parametros totales | 1.977.574.160 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (backbone Q4_K, embeddings/salida Q6_K, encoder Q8_0), Q8_0, F16 |
| Idiomas soportados | ar, da, de, el, en, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh |
| Licencia | LFM Open License v1.0 (licencia `other`) |
| Formato de pesos | GGUF (compatible con CrispASR; no intercambiable con llama.cpp de Liquid) |
| Tamano del repo | 7,5 GB |
| Ficheros disponibles | `lfm3-audio-2b-q4_k.gguf` (1,26 GB), `lfm3-audio-2b-q8_0.gguf` (2,12 GB), `lfm3-audio-2b-f16.gguf` (3,96 GB), `lfm3-liquid-codec-f16.gguf` (códec TTS) |

## Arquitectura y entrenamiento

La conversión se basa en el checkpoint `LiquidAI/LFM3-Audio-2B` (revisión `58b8831d`). El modelo combina un codificador de audio, un proyector que mapea representaciones de audio al espacio del modelo de lenguaje y un modelo de lenguaje de la familia LFM3 de Liquid AI. Para la tarea de ASR se usa el encoder, el proyector y el LM; los tensores del decodificador de profundidad de TTS se incluyen en los GGUF para uso futuro, aunque el detokenizador LiquidCodec no forma parte de estos ficheros (se distribuye por separado como `lfm3-liquid-codec-f16.gguf`).

En todas las cuantizaciones se mantienen en F16/F32 las normas, sesgos, kernels de convolución, el downsampler convolutional, las gates de atención por cabeza y el proyector de audio, de modo que solo las matrices del backbone se reducen a Q4_K/Q8_0. No se documentan en la model card la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF/DPO. La validación realizada por el autor frente a `transformers` en float32 con la receta ASR de la model card muestra coincidencia de los 158 prompt ids y de los 26 tokens generados (transcripción idéntica en `jfk.wav`) con coseno de los logits finales de 0,9994. El códec LiquidCodec decodifica 12 códigos de habla por trama de 80 ms a audio de 24 kHz.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 18 idiomas: inglés, alemán, francés, italiano, portugués, español, neerlandés, danés, sueco, finés, polaco, griego, turco, árabe, hebreo, japonés, coreano y chino.
- Inferencia automática del idioma cuando no se especifica indicando `-l` en la CLI.
- Gestión de entradas de audio WAV mediante la herramienta `crispasr`.
- Síntesis de voz (TTS) en desarrollo, habilitada por el fichero complementario `lfm3-liquid-codec-f16.gguf` (12 códigos por trama de 80 ms → 24 kHz).
- Uso local y ligero, sin dependencias de librerías Python de alto nivel.
- No se documentan capacidades de tool calling, uso agéntico, vision ni modos thinking en esta ficha.

## Casos de uso

- **Transcripción de reuniones y llamadas en local**: el modelo convierte audio WAV a texto en 18 idiomas, ejecutándose en 1,26 GB (Q4_K) sin inferencia en la nube. Adecuado para equipos con requisitos de privacidad.
- **Subtitulado en tiempo casi real**: con la variante Q4_K y un servicio que alimente ficheros WAV por trozos, se puede integrar en pipelines de generación de subtítulos en múltiples idiomas.
- **Reconocimiento de voz para asistentes de voz offline**: el backend `lfm3-audio` de CrispASR permite incorporar ASR en dispositivos sin GPU dedicada (CPU con GGUF cuantizado).
- **Transcripción de contenido multilingüe para análisis o indexado**: idiomas como árabe, japonés, coreano o hebreo permiten construir índices de texto a partir de archivos de audio en archivos de medios.
- **Prototipado en investigación de ASR**: los pesos F16 y Q8_0 permiten reproducir y comparar contra la implementación de referencia de `transformers` (los tickets de validación reportan coincidencia de tokens y coseno 0,9994 en logits).
- **Punto de partida para TTS experimental**: el fichero `lfm3-liquid-codec-f16.gguf` decodifica los códigos del LM a audio de 24 kHz; útil en proyectos que exploren la salida de voz sin esperar a la integración completa en CrispASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente documenta pruebas de validación de fidelidad frente a la referencia `transformers` (coseno 0,9994 en logits finales, transcripciones idénticas en `jfk.wav`), no métricas de precisión (WER) sobre datasets públicos.

## Requisitos de hardware

- **VRAM/almacenamiento estimados**: Q4_K ≈ 1,26 GB de pesos; Q8_0 ≈ 2,12 GB; F16 ≈ 3,96 GB. Añadir el códec TTS `lfm3-liquid-codec-f16.gguf` solo si se usa síntesis de voz.
- **GPU recomendadas**: no se detallan modelos concretos. Los tamaños permiten ejecución en 4 GB de VRAM para Q4_K y en 8 GB para F16.
- **Cabe en GPU de consumo**: sí, con Q4_K y Q8_0; F16 encaja en 8 GB. Para ejecución en CPU, la Q4_K es la opción natural.
- **Opciones de despliegue**: CrispASR (backend `lfm3-audio`), con la CLI `crispasr --backend lfm3-audio -m lfm3-audio-2b-q4_k.gguf -f audio.wav [-l de]`. No es intercambiable con los GGUF de Liquid para llama.cpp.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cstr/lfm3-audio-2b-GGUF | 1.977.574.160 | No disponible | LFM Open License v1.0 | GGUF para CrispASR (773 descargas, 1 like) |
| LiquidAI/LFM3-Audio-2B (base) | 2B | No disponible | LFM Open License v1.0 | Pesos originales en Hugging Face |
| LiquidAI/LFM3-Omni-2B | No disponible | No disponible | LFM Open License v1.0 | Repo Hugging Face; códec byte-idéntico |

No se dispone de más datos de benchmarks ni de modelos comparables adicionales en la información suministrada.

## Limitaciones y advertencias

- **Licencia restringida**: LFM Open License v1.0 solo permite uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD; las ONG cualificadas quedan exentas únicamente para uso no comercial.
- **Compatibilidad de runtime**: los GGUF están hechos para CrispASR y no son intercambiables con los GGUF de llama.cpp de Liquid. El fichero del códec debe colocarse junto al modelo o indicarse con `CRISPASR_LFM3_CODEC=<ruta>`.
- **TTS en desarrollo**: la salida de voz para LFM3 en CrispASR está en desarrollo; consultar las notas de versión antes de depender de ella. El detokenizador LiquidCodec no está incluido en estos ficheros.
- **Metadatos incompletos**: no se documentan contexto máximo, composición de entrenamiento ni métricas de precisión (WER), lo que dificulta la evaluación de calidad y riesgos de sesgo.
- **Riesgo de alucinación**: no se reportan evaluaciones de ASR sobre audio ruidoso o dominios específicos; en producción conviene validar la transcripción con muestras representativas.
- **Idiomas**: la cobertura listada son 18 idiomas; no se indican niveles de calidad por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/lfm3-audio-2b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
- Script de conversión del códec: `models/convert-liquid-codec-to-gguf.py` (en el repositorio CrispASR)
