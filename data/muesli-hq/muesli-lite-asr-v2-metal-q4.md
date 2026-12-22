# Muesli-HQ/muesli-lite-asr-v2-metal-q4

## Resumen

Muesli Lite ASR v2 (Metal 4 q4_g64) es un paquete de pesos cuantizados en formato nativo Metal 4 para el modelo de reconocimiento automatico del habla Muesli Lite v2, un fine-tune decoder-only de LFM3-Audio-2B orientado a dictado en ingles de una sola pasada y limpieza de texto. Lo publica Muesli-HQ en Hugging Face y esta optimizado para macOS 26 o superior sobre Apple Silicon, con ejecucion GPU mediante mmap sin copia.

El paquete contiene unicamente los pesos del decodificador cuantizados en 4 bits con agrupacion de 64 (q4_g64, 4,5 bits por peso) en un `weights.bin` de 0,97 GB alineado a pagina, con un pico de RAM fisica de aproximadamente 582 MB. Se empareja con el codificador de audio ya publicado `AudioEncoder-fp16.mlmodelc` de `FluidInference/lfm3-audio-2b-coreml`, que permanece congelado junto con el proyector de audio.

Su relevancia radica en que permite ejecutar ASR de calidad competitiva en equipos Apple Silicon con muy poca memoria, y en que la version v2 mejora de forma notable al v1 en los benchmarks publicados por el autor: el WER en `dev_noisy_150` baja de 10,84 % a 7,54 %, y el iWER en `Fresh 40` de 1,30 % a 1,15 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (fine-tune de LFM3-Audio-2B) con codificador de audio separado congelado |
| Parametros totales | No disponible (la nomenclatura indica 2B para el modelo base LFM3-Audio-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afin con grupo de 64 (q4_g64, 4,5 bits por peso); codificador de audio en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Bundle Metal 4 nativo (`weights.bin` alineado a pagina, 0,97 GB) + `AudioEncoder-fp16.mlmodelc` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura decoder-only derivada de LFM3-Audio-2B, con un codificador de audio separado (`AudioEncoder-fp16.mlmodelc`, variante n96) y un proyector de audio, ambos congelados en este paquete. El decodificador es el unico componente cuantizado y se distribuye como pesos en formato Metal 4 para ejecucion directa en GPU de Apple Silicon mediante mmap sin copia, lo que reduce el pico de memoria fisica a unos 582 MB.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor describe el modelo como un fine-tune orientado a dictado rapido en ingles de una sola pasada y limpieza de texto, lo que sugiere un entrenamiento especifico para transcripcion con puntuacion y normalizacion de formato. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en ingles con dictado de una sola pasada.
- Limpieza de texto y normalizacion de la transcripcion (puntuacion y formato) integradas en el mismo paso de decodificacion.
- Ejecucion nativa en GPU Metal 4 sobre Apple Silicon con bajo consumo de memoria (pico de aproximadamente 582 MB de RAM fisica).
- Compatibilidad directa con el codificador de audio `AudioEncoder-fp16.mlmodelc` ya publicado, sin necesidad de reconvertir ni reentrenar el frontend de audio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Dictado en macOS: integracion en aplicaciones de escritorio para Apple Silicon que transcriben voz a texto en tiempo real, aprovechando el bajo pico de memoria y la ejecucion GPU nativa en Metal 4.
- Notas de reunion en local: transcripcion de grabaciones en ingles sin enviar audio a la nube, con limpieza de puntuacion incluida en la misma pasada.
- Subtitulado y transcripcion de contenido en ingles: procesamiento por lotes de audio con el codificador fp16 y el decodificador q4_g64 para generar transcripciones con formato.
- Asistentes de voz en dispositivos: transcripcion de comandos de voz en aplicaciones nativas de macOS donde el presupuesto de memoria es reducido (menos de 600 MB de pico).
- Procesamiento de audio ruidoso: el autor reporta un WER de 7,54 % en `dev_noisy_150`, lo que lo hace adecuado para grabaciones con ruido de fondo moderado en ingles.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en herramientas de escritorio, con ejecucion completamente local.
- Evaluacion y prototipado de ASR en Apple Silicon: banco de pruebas para comparar cuantizacion q4_g64 frente a q8 en tareas de dictado, dado que el autor publica metricas comparativas entre v1 y v2.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple Silicon con Metal 4 y el `AudioEncoder-fp16.mlmodelc` sin modificar:

| Modelo | `dev_noisy_150` WER (real / nTTS, ZER) | `Fresh 40` iWER / wWER | `Voice Arena 151` iWER / wWER (mediana) |
|---|---|---|---|
| v1 (`v16.1 q8`) | 10,84 % (12,88 % / 9,31 %, 46,7 %) | 1,30 % / 2,34 % | 4,38 % / 9,57 % (0,591 s) |
| v2 (`q4_g64`) | 7,54 % (8,98 % / 6,47 %, 56,7 %) | 1,15 % / 2,05 % | 4,57 % / 9,99 % (0,570 s) |

La v2 mejora el WER en `dev_noisy_150` en 3,3 puntos porcentuales y el iWER en `Fresh 40` en 0,15 puntos, mientras que en `Voice Arena 151` el iWER empeora ligeramente (4,57 % frente a 4,38 %) y el wWER tambien (9,99 % frente a 9,57 %), con una latencia mediana ligeramente menor (0,570 s frente a 0,591 s). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: pico de memoria fisica de aproximadamente 582 MB con los pesos q4_g64 de 0,97 GB mediante mmap sin copia; el codificador de audio fp16 anade su propio consumo no cuantificado en la informacion disponible.
- GPU recomendadas: Apple Silicon con soporte de Metal 4 y macOS 26 o superior; no se especifican modelos concretos de chip (M1, M2, M3, M4).
- GPU consumer: el modelo esta disenado especificamente para GPU integradas de Apple Silicon, por lo que cabe en equipos consumer de Apple; no hay soporte documentado para GPU NVIDIA o AMD.
- Opciones de despliegue: ejecucion nativa con Metal 4 y `AudioEncoder-fp16.mlmodelc`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 0,570 s en `Voice Arena 151` segun el autor; no se publica throughput (tokens/s ni factor de tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muesli Lite ASR v2 (q4_g64) | 2B (base LFM3-Audio-2B) | No disponible | WER 7,54 % en `dev_noisy_150`; iWER 1,15 % en `Fresh 40` | LFM Open License v1.0 | Hugging Face, bundle Metal 4 |
| Muesli Lite ASR v1 (v16.1 q8) | 2B (base LFM3-Audio-2B) | No disponible | WER 10,84 % en `dev_noisy_150`; iWER 1,30 % en `Fresh 40` | LFM Open License v1.0 | Version anterior del mismo autor |
| Whisper (variantes de tamano similar) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | MIT (segun conocimiento general, no verificado en esta busqueda) | No disponible en la informacion proporcionada |

No se dispone de datos verificados en la informacion proporcionada para comparar con alternativas de otros autores; la unica comparativa solida es frente a la version v1 del mismo modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere macOS 26 o superior y Apple Silicon con Metal 4; no es portable a otras plataformas ni a GPU NVIDIA/AMD.
- Depende de un codificador de audio externo (`AudioEncoder-fp16.mlmodelc` de `FluidInference/lfm3-audio-2b-coreml`) que no forma parte de este repositorio y debe obtenerse por separado.
- La licencia LFM Open License v1.0 es una licencia propia etiquetada como `other`; deben revisarse sus terminos antes de cualquier uso comercial.
- En `Voice Arena 151` la v2 empeora ligeramente frente a la v1 en iWER y wWER, por lo que la mejora no es uniforme en todos los conjuntos de evaluacion.
- No se documentan sesgos conocidos, tasas de alucinacion ni limites de longitud de contexto; al ser un modelo de ASR, el riesgo principal es la transcripcion erronea en audio ruidoso o con acentos no representados en el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- No se documenta soporte para tool calling, agentes ni otras capacidades mas alla de la transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v2-metal-q4
- Codificador de audio emparejado: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Licencia LFM Open License v1.0: incluida en el archivo `LICENSE` del repositorio de Hugging Face
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la busqueda web proporcionada; los resultados de busqueda sobre "muesli" corresponden al alimento y no al modelo.
