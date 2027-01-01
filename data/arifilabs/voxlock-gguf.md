# ArifiLabs/VoxLock-GGUF

## Resumen

VoxLock-GGUF es la conversión a formato GGUF del modelo VoxLock (`TSE_BSRNN`), desarrollado originalmente por arbazsiddiqui y empaquetado por ArifiLabs para su runtime nativo en C++20, `llama-voice.cpp`. Se trata de un modelo de extracción de hablante objetivo (target speaker extraction, TSE) de 23.482.650 parámetros que, dado un audio mezclado y una referencia de voz del hablante que interesa aislar, separa esa voz del resto de fuentes concurrentes (otra persona hablando, televisión, audio de vídeo).

La arquitectura es una red recurrente con separación de bandas (band-split RNN) causal con una ventana de procesamiento de 24 ms, lo que permite uso en tiempo real. El paquete incluye dos cuantizaciones: `Q8_0` (27,0 MiB, recomendada por defecto) y `F16` (47,0 MiB como referencia completa de pesos).

Su relevancia radica en el despliegue: el runtime nativo en C++20 ejecuta la inferencia íntegramente en CPU con 0 MiB de VRAM de GPU, a 3,63-4,13x tiempo real, y se integra mediante `--wake-voxlock auto` en pipelines de reconocimiento de voz para que los turnos de un solo hablante no paguen sobrecoste (0 ms). El autor ha anunciado que estos ficheros quedarán deprecados cuando se publique su motor de audio Vulkan, Sada, que pasará estos modelos pequeños a pesos sin pérdida `F16`/`F32`; el repositorio se mantendrá como archivo histórico para usuarios de `llama-voice.cpp v0.7.3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band-split RNN causal (`TSE_BSRNN`), ventana de 24 ms |
| Parametros totales | 23.482.650 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por ventanas causales de 24 ms de audio) |
| Tipos de cuantizacion | `Q8_0` y `F16` |
| Idiomas soportados | No disponible (modelo independiente del idioma; opera sobre señal de audio) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversión de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF (`voxlock-f16.gguf` 47,0 MiB; `voxlock-q8_0.gguf` 27,0 MiB) |

## Arquitectura y entrenamiento

VoxLock es un modelo de extracción de hablante objetivo basado en una red recurrente con separación de bandas (`TSE_BSRNN`), de naturaleza causal: procesa el audio en ventanas de 24 ms sin acceso a futuro, lo que habilita inferencia en streaming y en tiempo real. El modelo recibe un audio mixto y una referencia del hablante objetivo (un WAV de referencia, según el ejemplo de uso del runtime) y devuelve el audio aislado de esa voz.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables habitualmente a modelos de separación de audio). La información disponible tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal. El único dato de rendimiento de entrenamiento o evaluación publicado en la model card es la mejora en WER con hablante competidor: de 18,3 % a 1,1 %, y un SI-SDR de +10,8 dB para la cuantización `Q8_0`.

## Capacidades

- Extracción de hablante objetivo (target speaker extraction) a partir de una referencia de voz: aísla una voz concreta de una mezcla con múltiples hablantes o audio de fondo.
- Separación de voz frente a audio concurrente de televisión, vídeo o segunda persona.
- Procesamiento causal en ventanas de 24 ms, apto para streaming y tiempo real.
- Modo de activación automática (`--wake-voxlock auto`) para aplicar la extracción solo cuando se detecta solapamiento real de hablantes, con 0 ms de sobrecoste en turnos de un solo hablante.
- Inferencia íntegramente en CPU con 0 MiB de VRAM (runtime C++20 de `llama-voice.cpp`).
- Procesamiento por lotes: 15,5x en modo batch y 20,9x con Pack16 en CPU (datos del autor).
- No es un modelo de generación de texto ni de conversación: no dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de procesamiento de lenguaje.

## Casos de uso

- Limpieza de audio para reconocimiento de voz en entornos con solapamiento: en un sistema ASR, aplicar VoxLock antes del reconocedor reduce el WER por hablante competidor del 18,3 % al 1,1 %, lo que mejora la transcripción de reuniones y llamadas con dos o más personas hablando.
- Asistentes de voz en el hogar con televisión de fondo: el modo `--wake-voxlock auto` dispara la extracción solo cuando detecta solapamiento, de modo que un turno limpio de un solo hablante no añade latencia y la voz del usuario se separa del audio del televisor cuando compiten.
- Aislamiento de voz para grabaciones de podcast o entrevistas: dada una referencia de voz del entrevistado, el modelo extrae su pista limpia de una mezcla con música o con otro interlocutor, útil como paso previo a la edición.
- Procesamiento en dispositivos sin GPU: al ejecutarse en CPU con 0 MiB de VRAM y a 3,63-4,13x tiempo real, es adecuado para portátiles, Raspberry Pi o servidores sin acelerador para tareas de separación en lote.
- Pipelines de captura y archivado de llamadas: con procesamiento batch a 15,5x en CPU y Pack16 a 20,9x, se pueden reprocesar horas de grabaciones mezcladas para obtener pistas por hablante antes de indexarlas o transcribirlas.
- Integración en flujos de voz con detección de palabra de activación: el runtime expone `--wake-voxlock auto` y una CLI sin Python (`llama-voice-cli --download voxlock`), lo que permite incorporar la separación en un pipeline de voz existente con dos comandos.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos por el autor con `llama-voice.cpp v0.7.3`):

| Metrica | Resultado |
|---|---|
| WER con hablante competidor | 18,3 % -> 1,1 % |
| SI-SDR (Q8_0) | +10,8 dB |
| Velocidad CPU (Q8_0) | 3,63x a 4,13x tiempo real |
| Batch CPU | 15,5x |
| Pack16 CPU (causal 24 ms) | 20,9x |
| VRAM GPU | 0 MiB |
| Tamano Q8_0 | 27,0 MiB |

No se han publicado resultados de benchmarks comparativos con otros modelos de separación en la información disponible.

## Requisitos de hardware

- VRAM: 0 MiB de GPU; la inferencia se ejecuta íntegramente en CPU con el runtime C++20 de `llama-voice.cpp`.
- GPU recomendadas: no se requiere GPU. El runtime documentado es CPU-only; no hay datos de aceleración por GPU en la información disponible.
- Cabe en cualquier equipo capaz de ejecutar `llama-voice.cpp`, incluidos equipos de consumo sin GPU dedicada, dado el tamaño de 27,0 MiB (`Q8_0`) o 47,0 MiB (`F16`).
- Opciones de despliegue: `llama-voice.cpp v0.7.3` (runtime C++20 nativo, CLI `llama-voice-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 3,63-4,13x tiempo real en CPU con `Q8_0`; 15,5x en batch; 20,9x con Pack16; 0 ms de sobrecoste en turnos de un solo hablante con `--wake-voxlock auto`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock-GGUF | 23.482.650 | 24 ms causal | Target speaker extraction (band-split RNN) | Apache-2.0 (runtime MITNC-1.0) | GGUF en HF, runtime C++20 |
| arbazsiddiqui/voxlock | No disponible | No disponible | Target speaker extraction (modelo original) | Apache-2.0 | Pesos originales en HF |
| DPDFNet-GGUF | No disponible | No disponible | Reduccion de ruido (no separacion de hablantes) | No disponible | GGUF en la coleccion de ArifiLabs |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. El autor indica que VoxLock debe usarse para solapamiento de hablantes y que el ruido de un solo hablante (reverberación de campo lejano, ventilador) debe dejarse a DPDFNet mediante `--wake-voxlock auto`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la separacion puede introducir artefactos o atenuar la voz objetivo en condiciones adversas; no hay datos publicados sobre este extremo.
- Limitaciones de uso: el autor advierte explicitamente de que no se fuerce el modo `always` en reverberacion de campo lejano o ruido de ventilador con un solo hablante; en esos casos debe usarse `--wake-voxlock auto` junto con DPDFNet-GGUF.
- Restricciones de licencia: los pesos son Apache-2.0; el runtime y los scripts de conversion de Arifi Labs usan MITNC-1.0, que conviene revisar antes de uso comercial.
- Deprecacion anunciada: los ficheros `Q8_0` y `Q5_0` (este ultimo no listado en la tabla de ficheros del repo) quedaran deprecados cuando se publique el motor Sada; el repositorio se mantendra como archivo historico para usuarios de `llama-voice.cpp v0.7.3`.
- Dependencia de runtime: el formato GGUF esta pensado para `llama-voice.cpp`; no se documenta compatibilidad con otros runtimes GGUF como llama.cpp.
- Idiomas: no hay informacion sobre idiomas soportados; el modelo opera sobre senal de audio y su comportamiento por idioma no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/VoxLock-GGUF
- Modelo original: https://huggingface.co/arbazsiddiqui/voxlock
- Runtime llama-voice.cpp (release v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Web del producto: https://arifilabs.com/llama-voice-cpp/
