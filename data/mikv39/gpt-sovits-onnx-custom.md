# mikv39/gpt-sovits-onnx-custom

## Resumen

`mikv39/gpt-sovits-onnx-custom` es una conversion a ONNX de los pesos v2Pro de GPT-SoVITS, un sistema de sintesis de voz (TTS) con clonacion por referencia cero-shot: basta un audio de 3 a 10 segundos en WAV PCM16 mono y su transcripcion exacta para sintetizar voz nueva a 32 kHz mono. El autor, mikv39, publica dos paquetes optimizados para CPU: uno de calidad para escritorio y otro movil para Android arm64, ambos ejecutables con GPT-SoVITS ONNX RS, una biblioteca de inferencia en Rust sobre ONNX Runtime.

La relevancia del modelo reside en que elimina la dependencia de GPU para un TTS de clonacion de voz de ultima generacion. El paquete Quality ocupa 1.246 MiB y el Mobile 1.187 MiB, con cuantizacion INT8/INT4 en las proyecciones del decodificador y FP16 donde la conversion a FP32 es exacta. En un Mac M4 Pro el preset Quality alcanza un tiempo hasta el primer PCM de 195 ms y un RTF agregado de 0,122; en un Galaxy S25 Ultra, el preset Mobile logra 371 ms y RTF de 0,266, lo que habilita inferencia en tiempo real en movil.

El modelo deriva de los pesos oficiales `s1v3.ckpt` y `v2Pro/s2Gv2Pro.pth` de lj1995/GPT-SoVITS, con licencia Apache-2.0 para los paquetes de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (autoregresivo para tokens semanticos) + SoVITS/VITS (decodificador de voz), exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la referencia de voz es de 3 a 10 s) |
| Tipos de cuantizacion | FP32 (preset Quality), INT8 e INT4 combinados con FP16 (preset Mobile y BERT/G2PW en ambos) |
| Idiomas soportados | zh (mandarin) y en; japones con diccionario opcional |
| Licencia | Apache-2.0 (paquetes de conversion); pesos originales declarados MIT |
| Formato de pesos | ONNX con datos externos (`vits_shared.data`, `t2s_shared.data`) |

## Arquitectura y entrenamiento

El sistema combina dos componentes: un GPT autoregresivo que genera tokens semanticos a partir del texto y de las caracteristicas de la grabacion de referencia, y un decodificador SoVITS/VITS que convierte esos tokens en audio a 32 kHz. La exportacion a ONNX separa el grafo en piezas especializadas: `vits.onnx` (decodificador adaptativo en streaming), `vits_condition.onnx` (caracteristicas por frase para streaming), `vits_ref.onnx` (caracteristicas de referencia reutilizables) y `vits_non_streaming.onnx` (decodificador de frase completa). Los pesos compartidos se almacenan una sola vez en `vits_shared.data` y `t2s_shared.data`.

Las optimizaciones aplicadas incluyen INT8 en BERT y G2PW, reutilizacion de la cache KV del GPT, calculo unico por frase de las caracteristicas de texto y de locutor de SoVITS, y pesos FP32 seleccionados guardados en FP16 cuando la conversion de vuelta a FP32 reproduce el valor original de forma exacta. El preset Mobile anade INT8 en el prefill, INT4 en las proyecciones del paso y 54 convoluciones INT8 en SoVITS. Respecto a la version anterior, el autor declara reducciones del 47% (Quality) y del 36% (Mobile) en tamano de descarga. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre uso de RLHF/DPO.

## Capacidades

- Sintesis de voz a 32 kHz mono con clonacion por referencia zero-shot (3-10 s de audio y transcripcion).
- Generacion en streaming por bloques de tokens (`--stream --block-tokens 8`) o de frase completa.
- Ejecucion en CPU sin GPU, incluido Android arm64 mediante el pool de ONNX Runtime.
- Soporte de mandarin (zh) e ingles (en); japones mediante diccionario opcional instalado con `scripts/prepare_japanese_dictionary.sh`.
- Reutilizacion de caracteristicas de referencia acustica y de la cache KV para reducir latencia.
- Interfaz de linea de comandos (`cargo run --release --example gpt_sovits_demo`) y demo para Android.
- No es un modelo de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Narracion de contenido en streaming en escritorio: con el preset Quality en un Mac M4 Pro, el modelo entrega el primer PCM en 195 ms y un RTF de 0,122, lo que permite locucion en tiempo real sin GPU.
- Aplicaciones de accesibilidad en Android: el preset Mobile cabe con 2.218 MiB de RSS pico en un Galaxy S25 Ultra y produce el primer audio 380 ms antes que Quality, adecuado para lectores de pantalla o avisos hablados.
- Generacion de audiolibros y podcast: la sintesis de frase completa con `vits_non_streaming.onnx` y la reutilizacion de la referencia acustica simplifican la produccion de voces consistentes en lotes offline.
- Prototipado de clonacion de voz con 3-10 s de grabacion: ideal para pruebas rapidas en entornos con CPU, sin aprovisionar GPU.
- Doblaje en chino e ingles para aplicaciones de comunicacion: el soporte bilingue zh/en y la exportacion ONNX facilitan integraciones en aplicaciones moviles y de escritorio.
- Investigacion de TTS: los grafos ONNX separados y los pesos compartidos permiten analizar y modificar etapas (BERT, G2PW, prefill, decodificador) por separado.

## Benchmarks y rendimiento

Rendimiento medido por el autor con 25 prompts en mandarin repetidos dos veces por preset tras el calentamiento, grabacion de referencia incluida, semilla 42, temperatura 0,6 y bloque inicial de 8 tokens semanticos. El Mac usa dos hilos en el decodificador GPT; el S25 Ultra, un pool compartido de cuatro hilos en ONNX Runtime.

| Dispositivo | Preset | Tiempo hasta el primer PCM (media) | RTF agregado | RSS pico |
|---|---|---:|---:|---:|
| Mac M4 Pro | Quality | 195 ms | 0,122 | 3.549 MiB |
| Mac M4 Pro | Mobile | 153 ms | 0,083 | 3.081 MiB |
| Galaxy S25 Ultra | Quality | 750 ms | 0,518 | 2.649 MiB |
| Galaxy S25 Ultra | Mobile | 371 ms | 0,266 | 2.218 MiB |

El autor indica que las 200 peticiones se completaron con cero subruns de reproduccion simulados. El RTF divide el tiempo total de sintesis entre la duracion total del audio. No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas con otros TTS en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con ONNX Runtime.
- Memoria RAM: pico de proceso de 3.549 MiB (Mac M4 Pro, Quality), 3.081 MiB (Mac M4 Pro, Mobile), 2.649 MiB (S25 Ultra Quality) y 2.218 MiB (S25 Ultra Mobile).
- GPU recomendadas: ninguna. El autor no publica rutas GPU; la libreria ONNX RS esta orientada a CPU y Android arm64.
- Almacenamiento: 1.246 MiB el preset Quality y 1.187 MiB el Mobile.
- Opciones de despliegue: GPT-SoVITS ONNX RS (Rust + ONNX Runtime), CLI `gpt_sovits_demo` y demo de Android descrita en `README.en.md` del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: primer PCM de 153-195 ms en Mac M4 Pro y 371-750 ms en S25 Ultra; RTF de 0,083 a 0,518 segun preset y dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Ejecucion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mikv39/gpt-sovits-onnx-custom` | TTS GPT+SoVITS exportado a ONNX | CPU y Android arm64 | zh, en (jp opcional) | Apache-2.0 | Hugging Face, pesos ONNX |
| lj1995/GPT-SoVITS (origen) | TTS GPT+SoVITS en PyTorch | GPU recomendada, CPU posible | zh, en, jp, ko, yue | MIT declarado | Hugging Face, codigo en GitHub |
| otros TTS zero-shot (no evaluados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas cuantitativas con otros modelos TTS, por lo que no se incluiran cifras de terceros.

## Limitaciones y advertencias

- La clonacion de voz exige permisos explicitos de la persona cuya voz se imita; el autor no documenta controles de uso indebido ni marcas de agua en el audio generado.
- El modelo requiere la transcripcion exacta de la grabacion de referencia; errores en el texto degradan la fidelidad de la voz generada.
- El soporte de japones depende de un diccionario opcional; otros idiomas no estan cubiertos, por lo que no se deben asumir capacidades multilingues fuera de zh, en y jp.
- Al ser una conversion de pesos, hereda las limitaciones acusticas del modelo original GPT-SoVITS v2Pro; no se aportan datos de MOS ni evaluaciones de naturalidad.
- Calidad de licencia mixta: los paquetes de conversion son Apache-2.0, pero los pesos originales declaran MIT y los modelos auxiliares mantienen sus terminos propios; es necesario revisar cada componente antes de uso comercial.
- La ejecucion en CPU consume entre 2,2 y 3,5 GiB de RSS pico; dispositivos con memoria limitada deberan usar el preset Mobile.
- El repositorio apenas tiene adopcion (0 descargas registradas en la consulta), por lo que el soporte de la comunidad y la cadencia de actualizaciones son reducidos.
- La instalacion en Android y el diccionario de JP dependen de documentacion y scripts externos del proyecto Rust en una revision concreta de commit.

## Enlaces

- Hugging Face: https://huggingface.co/mikv39/gpt-sovits-onnx-custom
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS
- GPT-SoVITS upstream (GitHub): https://github.com/RVC-Boss/GPT-SoVITS
- GPT-SoVITS ONNX RS, codigo fuente en el commit `9da44c5`: https://api.github.com/repositories/1135780033/zipball/9da44c538adbd1df01a9d0ae4b64d6efb88f3b0c
- Commit de referencia: https://api.github.com/repositories/1135780033/commits/9da44c538adbd1df01a9d0ae4b64d6efb88f3b0c
- Documentacion de rendimiento del proyecto Rust: `doc/perf_record.md` (incluida en el ZIP del proyecto)
- Instrucciones para Android: `README.en.md` del proyecto Rust
