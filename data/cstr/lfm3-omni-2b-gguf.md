# cstr/lfm3-omni-2b-GGUF

## Resumen

LFM3-Omni-2B es un modelo multimodal de Liquid AI (2.000 millones de parametros) orientado a reconocimiento automatico del habla y otras modalidades. Esta ficha documenta la conversion a GGUF realizada por el usuario cstr para el runtime CrispASR (backend `lfm3-audio`), que permite ejecutar la parte de voz-a-texto del modelo en entornos CPU/GPU sin depender de PyTorch.

La conversion conserva el codificador de voz, el proyector de audio y el modelo de lenguaje LFM3, pero elimina la torre de vision y no implementa la salida de voz (TTS). Por tanto, solo funciona como ASR en 18 idiomas, con dos cuantizaciones publicadas (F16 y Q8_0) y sin Q4_K por divergencias detectadas en coreano. Es relevante porque ofrece una via ligera y verificada (paridad con el modelo original en tres clips de prueba) para integrar ASR multilingue en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni: codificador de voz (17 capas) + proyector de audio + backbone de lenguaje LFM3 (24 capas), con decodificador de profundidad para salida de voz (no usado en esta conversion) |
| Parametros totales | 2B (según denominacion del modelo base; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (3,96 GB) y Q8_0 (2,12 GB); Q4_K no publicado |
| Idiomas soportados | ar, da, de, el, en, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh (18 idiomas) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | GGUF (GGML), compatible con el backend `lfm3-audio` de CrispASR |

## Arquitectura y entrenamiento

La model card de esta conversion no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la arquitectura de la conversion: el codificador de voz mantiene sus 17 capas, seguido de un proyector de audio y un backbone de lenguaje de 24 capas, con un decodificador de profundidad para codigos de voz que aqui se incluye pero no se utiliza. En todos los ficheros GGUF, las normalizaciones, sesgos, kernels de convolucion, el downsampler convolucional, las puertas de atencion por cabeza y el proyector de audio permanecen en F16/F32.

La conversion elimina la torre de vision y no implementa la salida de voz, de modo que el modelo resultante solo realiza transcripcion de voz a texto. Los ficheros estan disenados para el runtime de CrispASR y no son intercambiables con los GGUF de llama.cpp publicados por Liquid. La cuantizacion Q4_K no se publica porque provocaba una divergencia en un particulo coreano (token 108033 en lugar de 13362) en el clip `ko-369`, aunque ingles y aleman eran identicos.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) en 18 idiomas.
- Uso de la plantilla de prompt `Perform ASR in <language>.` mediante el parametro `-l` de CrispASR.
- Compatibilidad con el layout de prompt especifico de Omni, con el audio envuelto en etiquetas de vision y respuesta iniciada con etiquetas think vacias.
- Decodificacion codiciosa (greedy) con `max_new_tokens=1024` y `generation_mode="text"` en el modelo original.
- Companion opcional `lfm3-liquid-codec-f16.gguf` para decodificar codigos de voz a audio de 24 kHz (TTS), aunque la salida de voz en CrispASR esta en desarrollo.
- No soporta entrada de imagen ni video (torre de vision eliminada) ni salida de voz en esta conversion.

## Casos de uso

- Transcripcion de reuniones multilingues: el modelo procesa audio en cualquiera de los 18 idiomas soportados y genera transcripcion con un prompt explicito de idioma, adecuado para entornos locales sin conexion.
- Subtitulado y actas de audio en produccion: integrable via CLI de CrispASR (`crispasr --backend lfm3-audio`) en pipelines de procesamiento por lotes.
- Asistentes de voz locales: al ejecutarse en GGUF con Q8_0 (2,12 GB), puede desplegarse en equipos modestos como paso ASR previo a un LLM de texto.
- Analisis de grabaciones de atencion al cliente: transcripcion de llamadas en varios idiomas con un unico modelo de 2B y huella de memoria reducida.
- Accesibilidad: generacion de subtitulos en tiempo cuasi real para contenido hablado en europeo (es, de, fr, it, pt, nl, sv, da, fi, el) y otros idiomas.
- Investigacion en ASR comparativo: util como baseline reproducible frente al modelo original, con verificacion de paridad documentada (F16 y Q8_0 identicos en tres clips).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta una verificacion de paridad (`crispasr-diff`) contra el modelo original ejecutado con el codigo de transformers de Liquid: transcripciones identicas en los clips `jfk.wav` (en), `ko-369.wav` (ko) y un clip FLEURS en aleman, con F16 y Q8_0. Se trata de una comprobacion de equivalencia, no de una evaluacion de precision.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para Q8_0 y 4 GB para F16 en inferencia, mas overhead del runtime (no confirmado en la informacion disponible).
- GPU recomendadas: no disponible; al ser un modelo de 2B en GGUF, cabe con holgura en GPUs consumer de 6-8 GB o superiores.
- Compatible con CPU mediante el runtime CrispASR.
- Despliegue: backend `lfm3-audio` de CrispASR (CLI `crispasr`); no es compatible con los GGUF de llama.cpp de Liquid. Soporte vLLM, Ollama o TGI no disponible para esta conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B (GGUF CrispASR) | 2B | no disponible | 18 | LFM Open License v1.0 | Solo ASR; vision y TTS removidos |
| LFM3-Audio-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Variante de audio de la misma familia; prompt `Perform ASR.` |
| LFM3-Omni-2B original (Liquid AI) | 2B | no disponible | 18 | LFM Open License v1.0 | Incluye vision y salida de voz |
| Otros modelos ASR open source | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la informacion disponible |

## Limitaciones y advertencias

- La conversion no incluye la torre de vision: imagen y video no funcionan.
- La salida de voz (TTS, speech-to-speech) no esta implementada en el runtime; el codec companion esta en desarrollo y puede cambiar.
- No es compatible con los GGUF de llama.cpp de Liquid; el formato esta ligado al runtime CrispASR.
- La cuantizacion Q4_K no se publica por divergencias observadas en coreano.
- Es obligatorio pasar `-l` con el idioma; sin el, CrispASR envia un prompt documentado para LFM3-Audio-2B, no para LFM3-Omni-2B.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se remite a la model card original.
- Restricciones de licencia: LFM Open License v1.0 permite uso no comercial y de investigacion; el uso comercial solo se licencia a entidades con ingresos anuales inferiores a 10 millones de USD (organizaciones sin animo de lucro exentas para uso no comercial).
- Los pesos son versiones modificadas (convertidas, sin vision, cuantizadas) de los originales de Liquid AI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/lfm3-omni-2b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
