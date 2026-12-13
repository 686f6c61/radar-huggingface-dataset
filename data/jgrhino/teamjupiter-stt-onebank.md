# JGrhino/teamjupiter-stt-onebank

## Resumen

teamJupiter STT OneBank es un paquete de reconocimiento automatico del habla (ASR) publicado por el usuario JGrhino en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada que combina dos motores de transcripcion bajo una arquitectura de despliegue peculiar: un unico banco de pesos compartido (denominado "one bank") y varios "lentes" o binarios nativos compilados en Zig para Windows, macOS (Apple Silicon e Intel) y Android. Los dos motores incluidos son EG2 en su decimocuarta version (con U2++ y diarizacion Nemotron) y Whisper large-v3-turbo en una variante cuantizada denominada WHSPQ001.

El objetivo declarado es eliminar dependencias de Python, PyTorch o Homebrew en tiempo de inferencia: cada lente es un binario Zig autonomo que lee directamente el banco de pesos comun, de modo que no existen copias de pesos por sistema operativo. El repositorio ocupa 1,2 GB y contiene 48 archivos sellados mediante hashes SHA256 en un manifest.json.

Por su naturaleza, la ficha describe un artefacto de despliegue mas que un modelo con benchmarks publicos propios: los datos disponibles son mediciones de latencia y fidelidad de transcripcion realizadas por el autor sobre hardware concreto (RTX 4080 y un Apple M6), no resultados de benchmarks academicos estandar. La licencia figura como "other" y los idiomas declarados son coreano, ingles y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos motores ASR empaquetados: EG2 v14 (U2++ con diarizacion Nemotron) y Whisper large-v3-turbo (variante WHSPQ001, enc_ffn4_attn8) |
| Parametros totales | no disponible (el paquete incluye banco EG2 de 579,86 MB y banco Whisper de 582,07 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio; en las pruebas se usan clips de 3,20 s, 4,48 s y 19,56 s) |
| Tipos de cuantizacion | Whisper WHSPQ001 con FWHT-256 GPTQ INT4/INT8; EG2 sin detallar |
| Idiomas soportados | coreano, ingles, multilingue |
| Licencia | other |
| Formato de pesos | banco de pesos propietario leido por binarios Zig; no se indica safetensors ni GGUF |
| Tamano del repositorio | 1,2 GB (48 archivos) |
| Plataformas soportadas | Windows x64 (CUDA/CPU), macOS arm64, macOS x64, Android arm64 |
| Dependencias en tiempo de ejecucion | ninguna externa (solo libSystem en macOS, segun otool -L) |

## Arquitectura y entrenamiento

El paquete no documenta un proceso de entrenamiento propio. Los dos motores subyacentes son arquitecturas conocidas: EG2 se presenta como un sistema ASR con decodificacion U2++ y diarizacion de hablantes basada en Nemotron; Whisper large-v3-turbo es el modelo encoder-decoder transformer de OpenAI, aqui distribuido en una variante cuantizada WHSPQ001 que aplica GPTQ con transformada FWHT-256 en precision mixta INT4/INT8 sobre las capas encoder FFN y atencion (enc_ffn4_attn8).

La innovacion tecnica del paquete es el patron "one bank, many lenses": un unico conjunto de pesos almacenado una sola vez y leido por binarios nativos independientes escritos en Zig, sin capa de Python ni de PyTorch. Esto reduce el peso total del despliegue y elimina divergencias de entorno entre plataformas. El manifest.json sella con SHA256 los 48 archivos para verificar integridad.

## Capacidades

- Transcripcion de audio a texto en coreano, ingles y otros idiomas multilingues.
- Diarizacion de hablantes mediante el motor EG2 (componente Nemotron).
- Decodificacion U2++ en el motor EG2.
- Inferencia acelerada por CUDA en Windows (modo PTX) y por CPU en Windows, macOS arm64, macOS x64 y Android arm64.
- Modo `--fast` en Whisper para reducir latencia.
- Seleccion de idioma explicita mediante el parametro `--lang`.
- Ejecucion sin dependencias externas de Python, PyTorch o Homebrew.
- Verificacion de integridad de pesos mediante hashes SHA256.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en tiempo real por streaming.

## Casos de uso

- Transcripcion por lotes en macOS Apple Silicon: el binario `whisper_onebank_macos_arm64` procesa clips cortos con RTF en torno a 0,47-0,77 segun la prueba del autor, adecuado para pipelines de subtitulado que corren en portatiles o Mac mini sin GPU dedicada.
- Despliegue en Windows con GPU consumer: el lente `whisper_onebank_win_x64.exe` en modo CUDA `--fast` permite transcripcion acelerada en equipos con RTX 4080 sin instalar Python ni CUDA toolkit completo mas alla del driver.
- Diarizacion de reuniones en coreano: el motor EG2 con Nemotron separa hablantes en grabaciones de hasta ~20 segundos en las pruebas publicadas, util para actas automaticas de reuniones cortas.
- Transcripcion en Android: el paquete incluye `libstt_eg2.so` y `whisper_onebank_android_arm64` para arm64, lo que permite integrar ASR en aplicaciones moviles sin backend remoto.
- Entornos air-gapped o de alta seguridad: al no requerir dependencias de red ni gestores de paquetes, el binario y el banco pueden copiarse a maquinas aisladas y ejecutarse directamente.
- Verificacion de integridad en produccion: el manifest.json con SHA256 permite auditar que los pesos desplegados no han sido alterados, util en pipelines regulados.
- Prototipado rapido en macOS Intel: el lente `macos_x64` cubre equipos antiguos sin necesidad de recompilar.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor, no benchmarks academicos. Se reproducen a continuacion.

| Prueba | Plataforma | Modo | Tiempo total | RTF | Fidelidad |
|---|---|---|---:|---:|---|
| EG2, demo_stt_tr.wav (19,56 s) | Windows RTX 4080 | CUDA PTX | 4.346 ms | 0,222 | referencia |
| EG2, demo_stt_tr.wav (19,56 s) | Windows CPU | CPU | 123.927 ms | 6,336 | 100% igual |
| EG2, demo_stt_tr.wav (19,56 s) | Apple M6 | arm64 CPU | 10.712 ms | 0,548 | 100% igual |
| Whisper, ref_1.wav (4,48 s) | Windows RTX 4080 | CUDA `--fast` | 2.676,1 ms | 0,597 | 100% |
| Whisper, ref_1.wav (4,48 s) | Windows CPU | CPU `--fast` | 3.582,1 ms | 0,800 | 100% |
| Whisper, ref_1.wav (4,48 s) | Apple M6 | arm64 `--fast` | 3.459,9 ms | 0,772 | 100% |
| Whisper, ref_2.wav (3,20 s) | Windows RTX 4080 | CUDA `--fast` | 2.501,7 ms | 0,782 | 100% |
| Whisper, ref_2.wav (3,20 s) | Apple M6 | arm64 `--fast` | 1.591,4 ms | 0,497 | 100% |
| Whisper, demo_stt_tr.wav (19,56 s) | Windows RTX 4080 | CUDA `--fast` | 11.477,5 ms | 0,587 | referencia |
| Whisper, demo_stt_tr.wav (19,56 s) | Apple M6 | arm64 `--fast` | 9.206,6 ms | 0,471 | 100% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks ASR estandar (WER sobre LibriSpeech, Common Voice, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el banco Whisper cuantizado ocupa 582,07 MB y el de EG2 579,86 MB, por lo que la huella de pesos es inferior a 1,2 GB en total.
- GPU probadas por el autor: RTX 4080 (Windows, CUDA PTX).
- CPU probadas: Windows x64, Apple M6 arm64, macOS x64.
- Cabe en GPU consumer: si, segun el tamano de los bancos; no se especifican requisitos minimos de VRAM.
- Opciones de despliegue: binarios Zig propios (`eg2_onebank_*`, `whisper_onebank_*`), scripts `run_eg2.sh/.cmd` y `run_whisper.sh/.cmd`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el RTF medido va de 0,222 (RTX 4080 con EG2) a 6,336 (Windows CPU con EG2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| teamJupiter STT OneBank | no disponible | clips de hasta ~20 s en pruebas | ko, en, multilingue | other | Hugging Face, binarios Zig |
| Whisper large-v3-turbo (original OpenAI) | ~809 M | audio de hasta 30 s por ventana | multilingue | MIT | Hugging Face, multiples runtimes |
| EG2 (referencia del autor) | no disponible | no disponible | no disponible | no disponible | empaquetado en este repo |

La comparativa con alternativas equivalentes empaquetadas en binario nativo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus terminos: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- No hay benchmarks academicos publicados (WER, MMLU u otros); las unicas metricas son mediciones internas del autor sobre hardware y clips concretos.
- Las pruebas de fidelidad usan un conjunto muy reducido de audios (ref_1.wav, ref_2.wav, demo_stt_tr.wav), insuficiente para extrapolar calidad general.
- El paquete no documenta sesgos conocidos, riesgo de alucinacion ni comportamiento en dominios ruidosos.
- La cobertura de idiomas declarada (ko, en, multilingue) no se detalla por motor; no se especifica que idiomas cubre cada uno.
- El modelo no documenta soporte de streaming ni de audio de larga duracion; los clips probados son cortos.
- El despliegue depende de binarios precompilados por el autor; no se indica como recompilarlos ni se ofrece el codigo fuente de los lentes Zig en la informacion disponible.
- En macOS es necesario desactivar Gatekeeper (`xattr -dr com.apple.quarantine`) y dar permisos de ejecucion, lo que puede chocar con politicas de seguridad corporativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JGrhino/teamjupiter-stt-onebank
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
