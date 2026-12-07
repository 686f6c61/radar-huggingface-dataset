# FermionResearch/Phonon-1-Micro

## Resumen

Phonon-1 Micro es un modelo de reconocimiento automático del habla (ASR) para inglés, desarrollado por FermionResearch como la variante más pequena de la familia Phonon-1. Se distribuye como una cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B, con un peso de descarga de 285 MB, y esta empaquetado en formato MLX para ejecucion en Apple Silicon, aunque el autor indica que los mismos pesos funcionan en GPU NVIDIA y en CPU convencional.

El modelo resuelve el problema de la transcripcion de voz en dispositivos locales con recursos limitados: su tamano permite ejecutarlo en un portatil sin depender de servicios en la nube, manteniendo una calidad competitiva frente a alternativas de mayor tamano. Segun la model card, supera a Moonshine base en los ocho benchmarks reportados y se aproxima a sistemas como Whisper large-v3-turbo o Parakeet-0.6B, que ocupan entre dos y cinco veces mas espacio en disco.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, soporte de streaming y una interfaz compatible con la API de OpenAI para transcripciones, lo que facilita su integracion en pipelines existentes sin coste de licencia ni envio de audio a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR-0.6B (no se detalla en la model card) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion del modelo base; el autor no especifica el esquema exacto (peso distribuido de 285 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); repo de 0,3 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. El modelo es una cuantizacion de Qwen/Qwen3-ASR-0.6B, un sistema ASR de 0,6 mil millones de parametros publicado por Qwen con licencia Apache 2.0. FermionResearch no detalla el metodo de cuantizacion aplicado, el numero de bits ni si hubo ajuste fino posterior sobre el modelo base; la relacion declarada es unicamente `quantized`.

Tampoco se especifican los datos de entrenamiento, el volumen de audio utilizado, la composicion del dataset ni si se aplicaron tecnicas de alineacion o destilacion. La unica innovacion tecnica mencionada de forma explicita es la capacidad de streaming y la ejecucion en dispositivo (on-device) sobre Apple Silicon mediante MLX, ademas de la portabilidad de los mismos pesos a NVIDIA y CPU.

## Capacidades

- Transcripcion de voz a texto en ingles con decodificacion greedy y normalizador de texto de Whisper en la evaluacion reportada.
- Reconocimiento automatico del habla en modo streaming, segun las etiquetas del repositorio.
- Ejecucion on-device en Apple Silicon mediante MLX.
- Despliegue como servidor con endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`).
- Ejecucion en Mac, GPU NVIDIA y CPU con los mismos pesos.
- Interfaz de linea de comandos mediante el paquete `fermion-research`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de idioma, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio de reuniones en un portatil Apple Silicon sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad y para cumplir con politicas internas de tratamiento de datos.
- Subtitulado de contenido audiovisual: con 285 MB de pesos y soporte de streaming, puede generar subtitulos en ingles casi en tiempo real en un equipo de sobremesa, integrado en un pipeline de postproduccion.
- Dictado por voz en aplicaciones de escritorio: la licencia Apache 2.0 y el formato MLX permiten incrustar el modelo en una aplicacion nativa de macOS sin coste de licencia ni dependencia de API externa.
- Servicio interno de transcripcion: el endpoint compatible con OpenAI permite sustituir una integracion existente con la API de Whisper cambiando unicamente la URL base, lo que reduce el esfuerzo de migracion en sistemas ya desplegados.
- Analisis de llamadas de atencion al cliente: la transcripcion por lotes de grabaciones telefonicas en ingles permite alimentar sistemas de analitica y control de calidad, con el modelo ejecutandose en CPU si no hay GPU disponible.
- Prototipado e investigacion en ASR: al ser una cuantizacion pequena de un modelo base abierto, sirve como punto de partida para experimentos de ajuste fino o para comparar tecnicas de cuantizacion con un coste de computo bajo.
- Accesibilidad: integracion en herramientas de subtitulado en vivo para personas con discapacidad auditiva, aprovechando la ejecucion local para evitar latencia de red.

## Benchmarks y rendimiento

Tasa de error de palabra (WER), menor es mejor. Celdas sin marca: medidas por el autor sobre los conjuntos de test completos, con normalizador de texto ingles de Whisper y decodificacion greedy. † = cifra publicada. Guion = sin medicion comparable.

| Benchmark | Phonon-1 Micro (285 MB) | Phonon-1 (415 MB) | Parakeet-0.6B 4-bit (637 MB) | Moonshine base (248 MB) | Whisper large-v3-turbo (1.619 MB) | Qwen3-ASR-0.6B base (1.569 MB) |
|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 3,002 | 2,640 | 2,186 | 3,417 | 2,10 | 2,235 |
| LibriSpeech test-other | 6,511 | 5,699 | 3,937 | 8,262 | 4,07 | 4,618 |
| TED-LIUM | 3,878 | 3,421 | 2,829 | 5,272 | — | 2,889 |
| SPGISpeech | 4,858 | 4,163 | 4,104 | 5,731 | 2,79† | 3,074 |
| VoxPopuli | 9,177 | 8,394 | 6,345 | 10,470 | 11,22† | 7,151 |
| GigaSpeech | 11,882 | 11,396 | 9,614 | 12,114 | 8,52† | 9,321 |
| Earnings-22 | 14,771 | 12,571 | 11,190 | 17,872 | 11,07† | 11,188 |
| AMI | 14,094 | 13,084 | 12,723 | 17,790 | 15,16† | 12,560 |
| Macro (ocho benchmarks) | 8,52 | 7,67 | 6,62 | 10,1 | — | 6,63 |

La model card incluye tambien cifras de Whisper small (967 MB) y wav2vec2-large (1.262 MB) en algunas filas, pero no en todas, por lo que se han omitido de esta tabla para mantener la comparabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El peso de los pesos es de 285 MB, por lo que la huella en memoria es del orden de cientos de megabytes, muy por debajo de 1 GB.
- GPU recomendadas: no se especifican modelos concretos. El autor indica ejecucion en Mac (Apple Silicon via MLX), GPU NVIDIA y CPU.
- Cabe en cualquier GPU de consumo actual: con 285 MB de pesos, incluso tarjetas con 4 GB de VRAM o menos son suficientes. Tambien funciona en CPU.
- Opciones de despliegue: paquete `fermion-research` (CLI `fermion transcribe`), servidor `fermion serve` con endpoint compatible con OpenAI, y libreria MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad, RTF ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER macro (8 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon-1 Micro | 0,6 B (cuantizado, 285 MB) | no disponible | 8,52 | Apache 2.0 | Hugging Face, MLX |
| Phonon-1 | 0,6 B (415 MB) | no disponible | 7,67 | Apache 2.0 (segun familia) | Hugging Face |
| Parakeet-0.6B 4-bit | 0,6 B (637 MB) | no disponible | 6,62 | no disponible | no disponible |
| Moonshine base | no disponible (248 MB) | no disponible | 10,1 | no disponible | no disponible |
| Qwen3-ASR-0.6B | 0,6 B (1.569 MB) | no disponible | 6,63 | Apache 2.0 | Hugging Face |

Phonon-1 Micro ocupa el segundo lugar por tamano de la comparativa y mejora a Moonshine base en 1,58 puntos de WER macro, pero queda 1,90 puntos por detras de Parakeet-0.6B 4-bit y 1,89 por detras de su modelo base sin cuantizar. El compromiso es claro: se pierde roughly 1,9 puntos de WER macro respecto al base a cambio de reducir el peso de 1.569 MB a 285 MB.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue ni deteccion automatica de idioma.
- El WER se degrada de forma notable en dominios dificiles: 14,77 en Earnings-22 y 14,09 en AMI, frente a 3,00 en LibriSpeech test-clean. No es adecuado para audio con ruido, solapamiento de hablantes o acentos muy alejados del ingles estadounidense estandar sin una evaluacion previa.
- La cuantizacion introduce una perdida medible de precision: 8,52 de WER macro frente a 6,63 del modelo base Qwen3-ASR-0.6B.
- No se documentan sesgos demograficos, linguisticos ni de acento. Al ser un derivado de Qwen3-ASR, hereda los sesgos del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion en segmentos de silencio o audio de baja calidad: no se documenta ningun mecanismo de deteccion de voz ni de filtrado de alucinaciones.
- No se especifican limitaciones de longitud de audio, segmentacion maxima ni comportamiento en streaming (latencia, tamano de chunk).
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte; el modelo se distribuye tal cual.
- La libreria declarada es MLX, orientada a Apple Silicon; el soporte en NVIDIA y CPU se afirma en la model card pero no se detalla ni se verifican sus requisitos.
- El modelo tiene un volumen de adopcion muy bajo (62 descargas, 3 likes), por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-1-Micro
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion de speech de FermionResearch: https://www.fermionresearch.com/docs/speech/
- Paquete de Python en PyPI: https://pypi.org/project/fermion-research/
