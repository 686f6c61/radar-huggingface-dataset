# drmhse/compressed-kokoro

## Resumen

Compressed Kokoro es una familia de decodificadores de forma de onda (vocoders) comprimidos para Kokoro-82M, un modelo de síntesis de voz (text-to-speech) en inglés desarrollado originalmente por hexgrad. El autor de esta ficha es drmhse, que publica cuatro variantes de decodificador obtenidas mediante poda (pruning) y destilación de conocimiento a partir del decodificador original de Kokoro. La propuesta es un reemplazo directo ("drop-in") del decoder: la parte de texto (ALBERT, codificador de texto y predictor de prosodia) y las 28 voces inglesas se mantienen intactas, de modo que la pronunciación, el timing y la prosodia son idénticos a los de Kokoro.

La relevancia de este trabajo radica en que el decodificador concentra el 65% de los parámetros de Kokoro. Reducirlo permite obtener modelos de 44,0M a 59,3M de parámetros (frente a los 81,8M del original), con aceleraciones del decodificador de hasta 2,65× y sin pérdida de inteligibilidad medida por WER. La variante `H512_G512` es indistinguible de Kokoro en pruebas de escucha ciega (18 de 20 pares valorados como "iguales"), mientras que `H512_G256_S128-96` ofrece el mejor equilibrio entre velocidad y calidad.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors (f32) y una integración pensada para la librería `kokoro` 0.9.4. Es un modelo especializado en inglés, orientado a despliegues donde el coste computacional del vocoder y el tamaño en disco importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (ALBERT + codificador de texto + predictor de prosodia + decodificador iSTFTNet con bloques AdaIN residuales); solo se sustituye el decodificador |
| Parametros totales | 81,8M (Kokoro original); variantes: 59,3M (`H512_G512`), 45,2M (`H512_G256_S128-96`), 46,8M (`H512_G256_S128-128`), 44,0M (`H512_G256`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud viene limitada por el texto de entrada, no se documenta un límite explícito) |
| Tipos de cuantizacion | no disponible (pesos publicados en f32) |
| Idiomas soportados | inglés (US English con `lang_code='a'`, UK English con `lang_code='b'`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`decoder.safetensors`, f32, weight norm plegada en pesos planos) + `config.json` |

## Arquitectura y entrenamiento

Kokoro-82M combina una torre de texto basada en ALBERT, un codificador de texto y un predictor de prosodia que producen fonemas, duraciones y prosodia, y un decodificador que genera la forma de onda. El decodificador consta de dos partes: una pila de bloques residuales AdaIN (anchura 1024 en el original) y un generador de forma de onda iSTFTNet con dos etapas de sobremuestreo (256 y 128 canales) seguido de una STFT inversa. En esta ficha solo se reemplaza ese decodificador; el resto del modelo y las 28 voces inglesas permanecen sin cambios.

El proceso de compresión tiene dos fases. Primero, una inicialización por poda: los canales se ordenan por importancia de pesos y se mantienen de forma consistente en todos los tensores que los leen o escriben, de modo que cada estudiante parte de los canales más fuertes del propio Kokoro. Segundo, una destilación con excitación compartida: el generador se alimenta con una excitación aleatoria de seno y ruido, y el estudiante se destila desde el decodificador original. Los nombres de variante indican las anchuras: `H` es la anchura AdaIN, `G` la entrada del generador y `S` las anchuras por etapa del generador cuando difieren del valor por defecto `G/2, G/4`. Los pasos de entrenamiento varían entre 5k y 30k según la variante.

## Capacidades

- Síntesis de voz en inglés (US y UK) a partir de texto, con 28 voces predefinidas.
- Pronunciación, timing y prosodia idénticos a Kokoro-82M, ya que la torre de texto y el predictor de prosodia no se modifican.
- Control de velocidad mediante el parámetro `speed=` de `KPipeline`.
- Integración directa con la librería `kokoro` 0.9.4: `slim.load` construye el `KModel` oficial y sustituye el decodificador, por lo que el resto de la API funciona sin cambios.
- Salida de audio a 24 kHz en formato compatible con `soundfile`.
- Cuatro variantes con distintos compromisos de tamaño, velocidad y calidad de audio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Síntesis de voz en producción con requisitos de latencia ajustados: la variante `H512_G256` acelera el decodificador 2,65× respecto a Kokoro, adecuada para generación de audio en tiempo casi real en servidores con CPU o GPU modesta.
- Lectura de artículos y documentos largos: al mantener intacta la torre de texto y la prosodia, se puede usar para narrar contenido extenso con la misma calidad de pronunciación que Kokoro, reduciendo el coste del decodificador.
- Audiolibros y contenido editorial: la variante `H512_G512` es indistinguible de Kokoro en escucha ciega (18 de 20 pares "iguales"), por lo que es la opción para producción donde la fidelidad al timbre original es prioritaria.
- Asistentes de voz embebidos o en el borde: las variantes de 44,0M a 46,8M parámetros reducen el tamaño del modelo entre un 43% y un 46% respecto a Kokoro, lo que facilita su despliegue en dispositivos con almacenamiento y memoria limitados.
- Prototipado y evaluación de pipelines TTS: el modo de escucha comparativa publicado por el autor permite cambiar de versión a mitad de frase y comparar en ciego, útil para validar decisiones de calidad antes de desplegar.
- Generación de voces para vídeos, pódcast y demos: la integración con `KPipeline` y la selección de voz por identificador (`af_heart`, etc.) permiten generar lotes de audio con distintas voces sin reentrenar nada.
- Investigación en compresión de modelos: el paper asociado documenta el método, los resultados completos, las pruebas de escucha y los resultados negativos, lo que lo convierte en una referencia para estudiar poda y destilación en vocoders.

## Benchmarks y rendimiento

Resultados publicados por el autor. El conjunto de prueba son 112 frases de tres libros de dominio público no usados en entrenamiento, 4 por voz para las 28 voces (13,9 minutos). Cada decodificador se compara con el de Kokoro sobre entradas idénticas (mismos fonemas, duraciones, prosodia y excitación).

| Metrica | Kokoro | `H512_G512` | `H512_G256_S128-96` | `H512_G256_S128-128` | `H512_G256` |
|---|---:|---:|---:|---:|---:|
| Whisper small.en WER | 2,51% | 2,43% | 2,31% | 2,39% | 2,43% |
| log-mel L1 vs Kokoro (menor mejor) | — | 0,157 | 0,269 | 0,222 | 0,274 |
| SNR de forma de onda vs Kokoro (mayor mejor) | — | 9,5 dB | 7,0 dB | 7,7 dB | 6,2 dB |
| Coseno espectral a largo plazo (media / peor) | — | 0,9987 / 0,994 | 0,9964 / 0,984 | 0,9975 / 0,988 | 0,9954 / 0,982 |
| Tasa de artefacto en tramas sonoras | — | 4,9% | 8,1% | 6,7% | 20,7% |
| Pasos de entrenamiento | — | 15k | 5k | 15k | 30k |

Velocidad del decodificador relativa al de Kokoro (Apple M4 GPU, PyTorch MPS, batch 1, mediana sobre ejecuciones intercaladas):

| Variante | Modelo completo | Velocidad del decodificador | Tasa de artefacto (validación) |
|---|---:|---:|---:|
| Kokoro-82M | 81,8M (100%) | 1,00× | — |
| `H512_G512` | 59,3M (73%) | 1,02× | 3,9% |
| `H512_G256_S128-96` | 45,2M (55%) | 1,74× | 6,1% |
| `H512_G256_S128-128` | 46,8M (57%) | 1,39× | 5,4% |
| `H512_G256` | 44,0M (54%) | 2,65× | 18,2% |

Prueba de escucha ciega (pares aleatorizados, volumen igualado, con pares de control Kokoro contra sí mismo):

| Comparación | Prefiere Kokoro | "Iguales" | Prefiere el decodificador comprimido |
|---|---:|---:|---:|
| Kokoro vs `H512_G512` (20 pares) | 1 | 18 | 1 |
| Kokoro vs `H512_G256_S128-128` (12 pares) | 7 | 5 | 0 |
| `H512_G512` vs `H512_G256_S128-128` (8 pares) | — | 8 | — |

Ninguna variante pierde inteligibilidad: las diferencias de WER (57-62 errores) están dentro del ruido de una prueba de este tamaño. El autor señala que la tasa de artefacto viene fijada por la anchura de la etapa final del generador y no mejora con más entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al tratarse de modelos de 44,0M a 59,3M parámetros en f32, la huella de pesos es de aproximadamente 176-237 MB, más el resto de la torre de texto de Kokoro y los buffers de inferencia.
- GPU recomendadas: no se documentan requisitos mínimos. Las mediciones de velocidad se hicieron en una GPU Apple M4 con PyTorch MPS, batch 1.
- GPU de consumo: por tamaño, el modelo cabe holgadamente en cualquier GPU de consumo moderna; el autor no publica cifras específicas por modelo de GPU.
- Opciones de despliegue: PyTorch con la librería `kokoro` 0.9.4 y `slim.load`; requiere `soundfile` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM, no a este pipeline TTS).
- Latencia y throughput: solo se publica la velocidad relativa del decodificador respecto a Kokoro (de 1,02× a 2,65× según variante) en M4 GPU, batch 1. No hay cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Compressed Kokoro `H512_G512` | 59,3M | no disponible | inglés | Apache 2.0 | Indistinguible de Kokoro en escucha ciega; decodificador 1,02× |
| Compressed Kokoro `H512_G256_S128-96` | 45,2M | no disponible | inglés | Apache 2.0 | Mejor equilibrio velocidad/calidad; decodificador 1,74× |
| Kokoro-82M (base) | 81,8M | no disponible | inglés | Apache 2.0 | Referencia de calidad y prosodia |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos TTS en la información disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- La variante `H512_G256` introduce un silbido ronco tenue en algunos sonidos sonoros, con una tasa de artefacto del 18,2% en validación; no es recomendable para producción sensible a la calidad.
- `H512_G256_S128-96` no ha sido evaluada en prueba de escucha ciega, según indica el propio autor.
- `H512_G256_S128-128` fue audiblemente inferior a Kokoro en la prueba ciega (perdió 7 de 12 pares y no ganó ninguno).
- Las pruebas de escucha se hicieron con checkpoints de 5.000 pasos, mientras que los pesos publicados están entrenados a 15.000 pasos; las métricas objetivas publicadas corresponden a estos últimos.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgos para este modelo; al heredar la torre de texto y las voces de Kokoro, cualquier sesgo de pronunciación o cobertura léxica del modelo base se mantiene.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Kokoro-82M y de las voces utilizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026; es un artefacto reciente con poca validación externa.
- La integración depende de la versión `kokoro==0.9.4`; cambios de API en versiones posteriores pueden romper `slim.load`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/compressed-kokoro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Paper: [Where a Vocoder Can Be Compressed: Shared-Excitation Distillation of Kokoro-82M's Decoder](paper.pdf)
- Demo de escucha comparativa: https://drmhse.github.io/compressed-kokoro-listen/
- Repositorio de la demo: https://github.com/drmhse/compressed-kokoro-listen
