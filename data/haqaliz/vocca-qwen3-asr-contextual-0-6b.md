# haqaliz/vocca-qwen3-asr-contextual-0.6b

## Resumen

Vocca Qwen3-ASR Contextual 0.6B es un checkpoint experimental de reconocimiento automatico del habla (ASR) con soporte de contexto, desarrollado por haqaliz para el proyecto Vocca. Se obtiene mediante una adaptacion LoRA solo del decodificador sobre Qwen/Qwen3-ASR-0.6B, cuyos pesos se fusionan despues en bf16. El modelo resuelve un problema concreto: incorporar terminos de contexto (por ejemplo, nombres propios o vocabulario esperado) en la transcripcion sin degradar el rendimiento en habla abierta.

Es relevante ahora porque demuestra un mecanismo de ASR contextual con datos publicos (LibriSpeech `train.clean.100`, 25,0 horas y 63 hablantes) y publica tanto mejoras como regresiones, lo que permite evaluar con honestidad la viabilidad de esta tecnica. No es el motor por defecto de Vocca: Parakeet TDT 0.6B v3 sigue siendo la opcion principal y este checkpoint solo se ofrece en el nivel experimental con respaldo a Parakeet. El modelo tiene 782.426.112 parametros, un tamano de repositorio de 3,1 GB y esta entrenado exclusivamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptacion LoRA (r=8, alpha=16, dropout 0.05) fusionada en bf16 |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8 archivos en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un modelo de ASR basado en un transformer decoder-only, y aplica una adaptacion LoRA unicamente en el decodificador: r=8, alpha=16, dropout 0.05, con 5.046.272 parametros entrenables (0,64 % del total). El adaptador se guardo antes de la fusion y el repositorio contiene el checkpoint fusionado en bf16. El entrenamiento se realizo durante 1 epoca en bf16, con batch 2 y acumulacion de gradiente 2, tasa de aprendizaje 5e-5 y 5.235 pasos de optimizador (30 minutos y 56 segundos en una NVIDIA H100 de 80 GB).

Los datos proceden de LibriSpeech `train.clean.100` (subconjunto de OpenSLR 12, licencia CC BY 4.0): 6.980 clips, 25,0 horas y 63 hablantes. No se usaron audio TTS sintetico ni datos de dictado de usuarios. Se construyeron 20.940 filas de SFT contextual: cada clip aparece dos veces sin contexto y una vez con un termino oracle extraido de su transcripcion mas tres distractores. Las transcripciones se pasaron a minusculas, restaurando despues la mayuscula inicial y la puntuacion final.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- ASR contextual: admite prompts opcionales con terminos esperados y distractores, lo que permite sesgar la decodificacion hacia vocabulario especifico.
- Funcionamiento con y sin contexto: el modelo puede usarse como ASR estandar o con prompt contextual.
- Inferencia en modo batch o final-only dentro de Vocca; no ofrece parciales en streaming.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision, tool calling ni agentes; el uso previsto es exclusivamente ASR.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Transcripcion de reuniones con vocabulario controlado: el modelo puede recibir como contexto los nombres de los participantes y los terminos tecnicos de la agenda para reducir errores en entidades; es adecuado porque la evaluacion held-out muestra una recall de entidades de 0,9800 con contexto oracle y distractores.
- Dictado de notas con glosario: en aplicaciones de notas de voz se puede pasar una lista de terminos del dominio del usuario; el modelo mantiene un WER de 0,0190 en test-clean con contexto, sin falsos cambios observados.
- Post-procesado de transcripciones en pipelines academicos: para corpus de lectura en ingles, el checkpoint mejora ligeramente el WER base (de 0,0208 a 0,0192 sin contexto) y puede integrarse en un pipeline batch de evaluacion.
- Prototipos de investigacion sobre ASR contextual: su publicacion de resultados positivos y negativos (regresion en el seed sintetico de 13 clips) lo hace util para reproducir y comparar tecnicas de prompt contextual.
- Transcripcion en aplicaciones de escritorio con runtime MLX: Vocca lo expone como nivel experimental opt-in; sirve para desarrolladores que ya provisionan el runtime local y quieren probar el mecanismo con fallback a Parakeet.
- Generacion de subtitulos offline en ingles: al ser batch/final-only, encaja en flujos donde el audio ya esta completo y no se requiere streaming parcial.
- Evaluacion de robustez de entidades: util para medir recall de nombres y numeros bajo prompts crecientes, con la advertencia de que pueden aparecer alucinaciones de terminos a mayor tamano de prompt.

## Benchmarks y rendimiento

Resultados publicados por el autor en LibriSpeech `test-clean` held-out (300 clips, hablantes disjuntos del entrenamiento, 6.156 tokens de referencia) y en el corpus seed sintetico de 13 clips de Vocca:

| Condicion | WER base | WER SFT | Recall de entidades base | Recall de entidades SFT | Falsos cambios base | Falsos cambios SFT |
|---|---:|---:|---:|---:|---:|---:|
| test-clean held-out, sin contexto | 0,0208 | 0,0192 | — | — | — | — |
| test-clean held-out, contexto oracle + distractores | 0,0206 | 0,0190 | 0,9833 | 0,9800 | 0,0 | 0,0 |
| M0 seed sintetico (13 clips), sin contexto | 0,0635 | 0,0794 | 0,8182 | 0,7576 | 0,0 | 0,0 |
| M0 seed sintetico (13 clips), contexto completo | 0,0238 | 0,0397 | 0,9394 | 0,8788 | 0,0 | 0,0 |

La mejora en test-clean es pequena (0,0016 absolutos de WER, 10 ediciones sobre 6.156 tokens) y con cero falsos cambios. En el seed sintetico de 13 clips (126 tokens) el modelo SFT empeora respecto a la base, tanto sin contexto como con contexto; el autor lo reporta como resultado negativo real.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 782 millones de parametros, un checkpoint en bf16 ocupa aproximadamente 1,6 GB de pesos, por lo que la inferencia requiere espacio adicional para activaciones y buffers de audio.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA H100 de 80 GB durante 30 minutos y 56 segundos, pero no se documentan requisitos de inferencia.
- GPU de consumo: no disponible; por el tamano (0,6B) es plausible que quepa en GPU de consumo, pero la informacion proporcionada no lo confirma.
- Opciones de despliegue: Vocca mediante su runtime MLX local (nivel experimental opt-in con fallback a Parakeet); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| haqaliz/vocca-qwen3-asr-contextual-0.6b | 782.426.112 | no disponible | WER 0,0192/0,0190 en test-clean held-out | Apache-2.0 | Hugging Face, experimental |
| Qwen/Qwen3-ASR-0.6B | no disponible | no disponible | WER 0,0208/0,0206 en test-clean held-out | Apache-2.0 | Hugging Face |
| Parakeet TDT 0.6B v3 | no disponible | no disponible | no disponible | no disponible | Motor por defecto de Vocca |
| Otros modelos ASR de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion disponible es contra su modelo base Qwen3-ASR-0.6B: el checkpoint contextual mejora el WER de 0,0208 a 0,0192 sin contexto y de 0,0206 a 0,0190 con contexto, con recall de entidades de 0,9800 frente a 0,9833 del base y cero falsos cambios en ambos.

## Limitaciones y advertencias

- Entrenado solo con habla leida en ingles; no evaluado en dictado real de usuarios, acentos, ruido, audio de campo lejano ni dominios como programacion.
- Las ganancias held-out son muy pequenas (unos 0,0016 de WER absoluto; 10 ediciones sobre 6.156 tokens) y el seed sintetico muestra una regresion real.
- Solo modo batch/final-only en Vocca; no hay parciales en streaming.
- Los prompts contextuales son opcionales; a mayor tamano de prompt el modelo puede alucinar terminos. No debe confiarse en los resultados para nombres, numeros o texto critico de seguridad.
- La aplicacion publica de Vocca aun no incluye el runtime MLX local; el nivel experimental es opt-in y puede requerir compilacion de desarrollo o runtime provisionado.
- Las transcripciones de entrenamiento estaban en minusculas (con mayuscula inicial y puntuacion final restauradas), por lo que los nombres propios pueden salir en minusculas (`maya`, `friday`) salvo limpieza posterior.
- Riesgo de sesgo: el corpus esta limitado a 63 hablantes de LibriSpeech, sin cobertura explicita de variedades dialectales.
- Licencia Apache-2.0 heredada de Qwen3-ASR-0.6B; el corpus de entrenamiento es CC BY 4.0, con obligacion de atribucion a LibriSpeech y sin redistribucion de audio ni transcripciones en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/haqaliz/vocca-qwen3-asr-contextual-0.6b
- Repositorio Vocca: https://github.com/haqaliz/vocca
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- LibriSpeech (OpenSLR 12): https://www.openslr.org/12/
