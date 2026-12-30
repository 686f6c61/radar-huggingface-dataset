# AXERA-TECH/MiniCPM-o-5.5-AX8860-llama.cpp

## Resumen

MiniCPM-o 5.5 en formato GGUF para placas AXERA AX8860/AX8860P es una distribucion optimizada del modelo multimodal omni de OpenBMB, empaquetada por AXERA-TECH para ejecutarse con llama.cpp y el backend generico de NPU `ggml-axera`. El modelo combina un tronco MoE disperso de 34.659.988.096 parametros (40 capas, 256 expertos, top-8), un codificador visual SigLIP-400M de 27 capas, un codificador de audio Whisper-Medium de 24 capas y componentes TTS/Token2Wav, todo ejecutandose al 100 % en NPU sin retorno a CPU.

El repositorio proporciona pesos GGUF cuantizados en `Q4_K_M` (19,71 GiB) junto con los modulos multimodales estandar, pesos de borrador DSpark para decodificacion especulativa, binarios ARM64 y scripts de arranque y benchmark. Su relevancia esta en que permite desplegar un modelo omni (texto, imagen y audio) de 35B en una unica placa AX8860P de 48 GiB CMM con una via de despliegue estandar llama.cpp.

La licencia es Apache 2.0 y los idiomas declarados son chino e ingles. El modelo base es `openbmb/MiniCPM-o-5_5` y la tarea declarada en el Hub es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso top-8 con atencion hibrida lineal/global (40 capas, 256 expertos); vision SigLIP-400M (27 capas); audio Whisper-Medium (24 capas); TTS/Token2Wav |
| Parametros totales | 34.659.988.096 |
| Parametros activos | No disponible (el autor indica "35B-A3B", que sugiere ~3.000 millones activos; cifra exacta no publicada en la informacion disponible) |
| Longitud de contexto | 32.768 tokens configurados en los ejemplos de servidor (`-c 32768`); 16.384 por defecto en el script de arranque |
| Tipos de cuantizacion | `Q4_K_M` (19,71 GiB), `F16` para vision/audio, `BF16`, `Q4_K_M` para borradores DSpark; NVFP4 4-bit de hardware en la placa |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas binarios ARM64 y scripts |

## Arquitectura y entrenamiento

El tronco es una mezcla de expertos dispersa con 40 capas, 256 expertos y enrutamiento top-8, con atencion hibrida que alterna atencion lineal y global. Sobre el tronco se injertan un codificador visual SigLIP-400M de 27 capas, un codificador de audio Whisper-Medium de 24 capas y los componentes de sintesis de voz TTS y Token2Wav. La ejecucion utiliza decodificacion especulativa mediante pesos de borrador DSpark (14 pasos de borrador en 5,8 ms en NPU) y el backend `ggml-axera` de llama.cpp para la compilacion de grafos en NPU, con cache persistente en `AXERA_CACHE_DIR`.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF, DPO u otras tecnicas de alineacion) del modelo base `openbmb/MiniCPM-o-5_5`. Tampoco se detalla la innovacion de atencion lineal mas alla de su descripcion en la model card.

## Capacidades

- Generacion de texto y conversacion multirresolucion en chino e ingles.
- Comprension de imagen mediante codificador SigLIP-400M, con OCR en escenas reales (el autor reporta lectura correcta de rotulos como `EMT MADRID / M19 SEVILLA`).
- Comprension y transcripcion de audio en chino e ingles con codificador Whisper-Medium (el autor reporta 5/5 transcripciones exactas en muestras de 4 a 30 segundos y 7/7 frases exactas en una muestra de 30 s).
- Componentes TTS y Token2Wav incluidos en el repositorio como pesos GGUF.
- Decodificacion especulativa con borradores DSpark, con incremento de throughput en tareas de matematicas y codigo.
- Ejecucion 100 % en NPU sobre AX8860P mediante llama.cpp y el backend generico `ggml-axera`.
- Soporte de servidor compatible con OpenAI (`llama-server`), con concurrencia hasta 8 vias.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Servicio multimodal compatible con OpenAI en placas edge: `sh run.sh -s 8080` expone llama-server con mmproj visual y 16K de contexto, permitiendo integrar el modelo como endpoint conversacional en un dispositivo embebido sin GPU.
- Reconocimiento y transcripcion de audio en dispositivo: con `AUDIO=1` y el codificador Whisper-Medium, el modelo transcribe y resume voz en chino e ingles con RTF de 0,037 a 0,077 en el codificador; adecuado para asistentes de voz embebidos.
- Comprension de escenas y OCR en automatizacion industrial: el autor reporta codificacion de 6 tiles en torno a 3,5 s y lectura precisa de texto en imagenes; util para inspeccion de etiquetas, matriculas o rotulos en camaras de borde.
- Atencion al cliente multiusuario en edge: con `-np 8 -c 32768`, el servidor mantiene 272,4 tok/s totales al decodificar con 8 vias concurrentes, suficiente para atender varias sesiones simultaneas en una unica placa.
- Generacion de matematicas y codigo acelerada por decodificacion especulativa: con DSpark BF16 el autor reporta 130,9 tok/s en matematicas (1,77x) y 86,5 tok/s en codigo (1,18x), apto para tareas interactivas de resolucion de problemas en el dispositivo.
- Resumen y analisis de documentos con 32K de contexto: el servidor admite `-c 32768`, de modo que permite resumir transacciones largas o actas extensas sin trocear en exceso el contexto.
- Prototipado de front-ends TTS de doble sentido: los pesos `tts/` y `token2wav-gguf/` estan completos en el repositorio para que el ecosistema los acople sin reconvertir.
- Evaluacion de despliegue NPU en entornos industriales o automocion: los binarios ARM64 y `bench.sh` permiten reproducir las cifras de prefill y decode antes de llevar el modelo a produccion.

## Benchmarks y rendimiento

El autor publica mediciones sobre AX8860P (4 nucleos NPU a 1,0 GHz, 48 GiB CMM) con `MiniCPM-o-5_5-Q4_K_M.gguf` (19,71 GiB), estado termico estable y ejecucion 100 % en NPU:

| Prueba | Resultado |
|---|---|
| Prefill `pp512` | 2.341 tok/s |
| Prefill `pp2048` | 4.090 tok/s |
| Prefill `pp4096` | 3.742 tok/s |
| Decode `tg128` | 77,95 tok/s |
| `llama-server` single-stream | 74,9 tok/s |
| Paso NPU aislado | 11,13 ms (89,8 tok/s) |
| Calidad WikiText-2 (4 chunks) | PPL 5,83; top-1 90,29 % (CPU ref. 5,60) |
| Decode `B=4` (8 vias, 32K) | 171,9 tok/s (42,6 tok/s por via) |
| Decode `B=8` | 272,4 tok/s (33,8 tok/s por via) |
| Prefill `8 x 512` alineado | 2.781,9 tok/s |
| Prefill `4 x 2048` alineado | 2.873,8 tok/s |
| Prefill `8 x 732` no alineado | 3.058,5 tok/s |
| CMM pico texto | ~21,5 GiB |
| CMM pico texto + vision | 23,86 GiB |
| CMM pico texto + audio | 22,34 GiB |
| Codificacion ViT (6 tiles + prefill) | 3,46-3,49 s (~176 ms por tile) |
| Decode con imagen | 72,2-73,6 tok/s |
| Transcripcion audio 30 s | 1.107,2 ms codificador, RTF 0,037, 71,5 tok/s decode |
| DSpark BF16 `n_max=7` (math) | 130,9 tok/s (1,77x), aceptacion 57,1 %, `mean_len` 5,33 |
| DSpark BF16 `n_max=7` (code) | 86,5 tok/s (1,18x) |
| DSpark Q4_K_M `n_max=7` (math) | 123,0 tok/s (1,66x) |
| DSpark Q4_K_M `n_max=7` (code) | 86,0 tok/s (1,17x) |

No se han publicado en la informacion disponible resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) frente a modelos de referencia.

## Requisitos de hardware

- Placa objetivo: AXERA AX8860P con 48 GiB de CMM recomendados; el autor indica compatibilidad con 64 GiB y 112 GiB de CMM.
- Consumo de memoria: CMM pico de ~21,5 GiB en texto puro y 22,34-23,63 GiB con audio o DSpark; RAM del sistema entre 1,18 y 1,76 GiB.
- Almacenamiento: el paquete completo `Q4_K_M` con vision, audio, TTS, Token2Wav y DSpark ocupa ~23,93 GiB; se recomiendan 30 GiB libres incluyendo cache `AXERA_CACHE_DIR` en almacenamiento rapido.
- GPU de consumo: no aplica; el despliegue esta orientado al acelerador NPU de AXERA, no a GPU NVIDIA o AMD.
- Opciones de despliegue: binarios ARM64 del repositorio sobre llama.cpp con backend `ggml-axera`; scripts `run.sh` y `bench.sh`; llama-server compatible con OpenAI en el puerto 8080.
- Latencia y throughput: 74,9 tok/s en streaming unico, 272,4 tok/s con 8 vias, 4.090 tok/s de prefill a 2K y latencia por paso de 11,13 ms; la primera ejecucion compila el grafo NPU y es mas lenta que el estado termico estable.
- Dependencias: bibliotecas estandar del sistema en `/opt/lib` y `/soc/lib`; no requiere variables de entorno adicionales fuera de `AXERA_CACHE_DIR`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Despliegue |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 AX8860-llama.cpp | 34.659.988.096 (MoE) | Hasta 32.768 en servidor | Texto, imagen, audio, TTS/Token2Wav | Apache 2.0 | NPU AX8860P via llama.cpp |
| openbmb/MiniCPM-o-5_5 (base) | No disponible en la informacion proporcionada | No disponible | Texto, imagen, audio | No disponible | Pesos originales; destino de cuantizacion y despliegue no detallado |
| Otros modelos omni GGUF de llama.cpp en NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de pagina comunitaria, throughput en GPU o resultados de benchmarks frente a terceros; los unicos datos numericos disponibles son las mediciones del autor sobre AX8860P.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles segun los metadatos; el comportamiento en castellano no esta documentado y probablemente sea inferior.
- Arquitectura MoE de gran tamano: el despliegue depende de 48 GiB de CMM en la placa, por lo que no cabe en hardware de consumo convencional ni en placas con CMM inferior.
- El repositorio esta orientado a AX8860/AX8860P; los binarios ARM64 y las optimizaciones `ggml-axera` no son directamente reutilizables en GPU x86.
- Riesgo de alucinacion no evaluado en la informacion disponible; los datos de game benchmark del autor se refieren a PPL y a tareas de transcripcion, no a tasas de alucinacion.
- Riesgo de sesgo linguistico y cultural por el foco en chino y en Blockchain? no disponible en la model card; no se detalla composicion del dataset.
- Los resultados de DSpark dependen del modo `temp=0` y de los pesos de borrador; su tasa de aceptacion (57,1 % en matematicas) hara variar el rendimiento segun la tarea.
- La primera ejecucion requiere compilar el grafo en NPU y cachearlo; sin cache, la latencia inicial es mayor.
- El soporte de tool calling y agentes no esta documentado; no debe asumirse en disenos de produccion sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse con lo dispuesto en el modelo base `openbmb/MiniCPM-o-5_5` y comprobar si su licencia y terminos imponen condiciones adicionales al redistribuir los pesos cuantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM-o-5.5-AX8860-llama.cpp
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
