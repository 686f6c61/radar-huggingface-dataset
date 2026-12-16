# gileshall/lipservice

## Resumen

Lip Service es un conjunto de modelos de síntesis de voz (text-to-speech) y canto a partir de partitura desarrollado por Giles Hall. A diferencia de los TTS basados en transformers que requieren GPU, estos modelos están diseñados para ejecutarse íntegramente en CPU mediante un motor propio escrito en Rust, sin dependencias externas, con pesos cuantizados a int8 en un formato propietario `.lsw`. El repositorio ocupa 98 MB distribuidos en 60 archivos y ofrece dieciséis voces en inglés con pronunciación General American, capaces de hablar y cantar, en solitario o formando un coro.

El modelo resuelve un problema concreto: la síntesis de voz de calidad en dispositivos sin GPU y sin depender de servicios en la nube. La arquitectura combina un modelo de habla compartido (`base.lsw`, 15,1 MB) entrenado sobre LibriTTS-R, rutas de conversión a audio en dos calidades (`hifi` y `fast`), un modelo de pausas (`breaks.lsw`) destilado en parte de BERT, y un sistema G2P basado en el diccionario CMU para palabras fuera del léxico. La salida es audio mono a 24 kHz para una voz y estéreo para coro.

Es relevante porque demuestra que un pipeline TTS completo —fonemización, prosodia, pausas, vocoder y control de canto— puede empaquetarse en menos de 100 MB y ejecutarse en CPU con cuantización int8, con licencia AGPL-3.0 y opción de licencia comercial para productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS propio del motor Lip Service (Rust): modelo de habla base, rutas acústicas `hifi`/`fast`, modelo de pausas, G2P y vocoder Vocos |
| Parametros totales | no disponible (pesos int8, 98 MB en 60 archivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frase; modelo de pausas para oraciones largas) |
| Tipos de cuantizacion | int8 con escalas y sesgos en float |
| Idiomas soportados | inglés (pronunciación General American) |
| Licencia | AGPL-3.0-only (Vocos MIT, respiraciones VocalSet CC BY 4.0) |
| Formato de pesos | `.lsw` (formato propio del motor; no compatible con PyTorch/Transformers) |

## Arquitectura y entrenamiento

Lip Service no es un transformer monolítico sino un pipeline modular ejecutado por un motor en Rust sin dependencias. El componente central es `base.lsw` (15,1 MB), un modelo de habla compartido contra el que se escriben todas las voces; cada voz aporta 1,5 KB en `voices/NAME.lsw` y 0,4 MB adicionales por calidad (`hifi/voices/` y `fast/voices/`). La ruta `hifi` (`hifi/vox.lsw`, 30,5 MB) convierte la representación del habla en sonido, mientras que la ruta `fast` usa `fast/melvoc.lsw` (22,2 MB, con los pesos de Vocos almacenados en int8) para habla y `fast/vocoder.lsw` (3,6 MB) para canto. El modelo de pausas `breaks.lsw` (3,5 MB) decide dónde pausar en oraciones largas y fue enseñado en parte por BERT (bert-base-uncased como profesor; no se distribuye nada de BERT). El G2P (`g2p.lsw`, 5,9 MB) y el léxico (`lexicon.lsw`, 0,8 MB) se derivan del CMU Pronouncing Dictionary.

Los datos de entrenamiento son LibriTTS-R (CC BY 4.0, Google LLC) para el modelo de habla, las voces, las rutas a sonido y el modelo de pausas; LJ Speech (dominio público) como punto de partida del modelo de habla y del vocoder; VocalSet 1.2 (CC BY 4.0) para el movimiento de tono de los cantantes, el canto de la ruta `hifi` y las 76 respiraciones de `page/`; y el CMU Pronouncing Dictionary (BSD-style) para léxico y G2P. No se distribuye ninguna grabación original salvo las respiraciones de `page/`. La información disponible no detalla número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés con pronunciación General American, salida a 24 kHz.
- Dieciséis voces inventadas que hablan y cantan, en solitario o como coro (salida estéreo para coro).
- Canto a partir de una partitura escrita, con modelos de movimiento entre notas (`motion/straight.lsw`, `vibrato.lsw`, `wide.lsw`) entrenados sobre VocalSet.
- Dos calidades de síntesis: `hifi` y `fast`, con rutas acústicas separadas.
- Gestión de pausas en oraciones largas mediante el modelo `breaks.lsw`.
- Fonemización de palabras fuera del léxico mediante G2P entrenado sobre CMUdict.
- Respiraciones entre frases para coro, extraídas de grabaciones de VocalSet.
- Ejecución en CPU sin GPU y sin servicio externo, en CLI, paquete Python o navegador.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Síntesis de voz en dispositivos sin GPU: el motor en Rust con pesos int8 permite generar audio a 24 kHz en CPU, adecuado para Raspberry Pi, portátiles antiguos o entornos embebidos donde no hay acelerador.
- Música y demos vocales: las dieciséis voces y el modo coro con respiraciones permiten generar coros y líneas vocales a partir de partituras sin contratar cantantes ni usar servicios de pago.
- Videojuegos y aplicaciones de escritorio: al no requerir red ni servicio, la síntesis se integra en el binario o en el paquete Python y funciona sin conexión, con latencia determinista y sin coste por petición.
- Accesibilidad y lectura en voz alta: el modelo de pausas (`breaks.lsw`) y el G2P para palabras fuera de léxico permiten narrar texto arbitrario en inglés con pausas naturales, útil en lectores de pantalla o documentación.
- Prototipado de productos de voz: la licencia AGPL permite usar los archivos en investigación, enseñanza y productos propios; el paquete `pip install lipservice` descarga y verifica por SHA-256 los archivos automáticamente.
- Educación y análisis de voz: al ser software libre con atribuciones completas (LibriTTS-R, LJ Speech, VocalSet, CMUdict, Vocos, BERT), es adecuado para estudiar pipelines TTS y vocoders en cursos y trabajos académicos.
- Generación de contenido en navegador: el motor puede ejecutarse en el navegador, lo que permite demos interactivas de habla y canto sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el motor está diseñado para CPU sin GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en GPU consumer: sí, pero no es necesario; el diseño es CPU-first.
- Opciones de despliegue: motor Lip Service en Rust (CLI `lipservice`), paquete Python `lipservice`, o navegador. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque los pesos están en formato `.lsw` propio y no en safetensors ni GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada. El tamaño total de 98 MB y la cuantización int8 sugieren un consumo de memoria bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Lip Service | TTS + canto, pipeline propio | 98 MB (60 archivos, int8) | no disponible | AGPL-3.0-only | CPU, Rust, Python, navegador |
| Piper | TTS neuronal | no disponible | no disponible | no disponible | CPU, ONNX |
| Coqui TTS | TTS neuronal | no disponible | no disponible | no disponible | GPU/CPU, PyTorch |
| Vocos (vocoder) | Vocoder | no disponible | no disponible | MIT | GPU/CPU, PyTorch |

La comparación se limita a categorías generales: Lip Service se distingue por incluir canto desde partitura, coro con respiraciones y un motor propio sin dependencias, frente a soluciones TTS centradas solo en habla. Los datos de parámetros y contexto de los alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés con pronunciación General American; no hay soporte multilingüe.
- Las voces son dieciséis personajes inventados; no clonan voces reales y no deben usarse para suplantar a personas.
- Riesgo de alucinación no aplica en el sentido de LLM, pero la calidad de pronunciación depende del léxico y del G2P para palabras fuera de él.
- Licencia AGPL-3.0-only: si se distribuyen los archivos o se ofrece una versión modificada por red, hay que ofrecer el código fuente bajo la misma licencia. Para uso comercial en productos cerrados se requiere licencia comercial (licensing@lipservice.dev).
- Los pesos de Vocos dentro de `fast/melvoc.lsw` mantienen su licencia MIT; las respiraciones de `page/` mantienen CC BY 4.0 de VocalSet.
- No es compatible con PyTorch ni Transformers; solo funciona en el motor Lip Service, lo que limita su integración en pipelines estándar.
- No hay benchmarks publicados que permitan comparar calidad objetiva frente a otros TTS.
- El repositorio es un espejo de `https://models.lipservice.dev`; la versión del conjunto de modelos es `9ac740204f18` (Lip Service 0.2.1).

## Enlaces

- Hugging Face: https://huggingface.co/gileshall/lipservice
- Repositorio del motor: https://github.com/gileshall/lipservice
- Servidor de modelos: https://models.lipservice.dev
- LibriTTS-R: https://www.openslr.org/141/
- LJ Speech: https://keithito.com/LJ-Speech-Dataset/
- VocalSet: https://doi.org/10.5281/zenodo.1442513
- CMU Pronouncing Dictionary: http://www.speech.cs.cmu.edu/cgi-bin/cmudict
- Vocos: https://github.com/gemelo-ai/vocos
- BERT base uncased: https://huggingface.co/google-bert/bert-base-uncased
- Licencia comercial: licensing@lipservice.dev
