# AXERA-TECH/VoxCPM2-AX8860-llama.cpp

## Resumen

VoxCPM2 en formato GGUF para AX8860/AX8860P es una adaptacion de AXERA-TECH del modelo de sintesis de voz VoxCPM2 de openbmb, empaquetada para ejecutarse integramente sobre la NPU de los SoC AX8860/AX8860P mediante el backend `ggml-axera` de llama.cpp. El modelo realiza sintesis de voz de 48 kHz en chino e ingles y clonacion de voz zero-shot a partir de un audio de referencia, sin necesidad de ajuste fino. El repositorio incluye los pesos cuantizados en 8 bits (`q8_0`), el proyector acustico y el vocoder AudioVAE de 48 kHz, junto con los binarios ARM64 y scripts de ejecucion y medicion.

El modelo base tiene 1.471.744.128 parametros segun los metadatos del Hub, con una arquitectura compuesta por un tronco de lenguaje de 28 capas mas un Residual LM de 8 capas, un modulo de generacion acustica por flow matching y un vocoder AudioVAE a 48 kHz. La relevancia de esta version radica en que demuestra inferencia TTS completa en dispositivo (100 % NPU, sin retorno a CPU) con un factor de tiempo real (RTF) de 0,171 en modo NVFP4 de 4 nucleos con 10 pasos de flow matching, es decir, unas 5,8 veces mas rapido que el tiempo real.

La ficha se centra en la variante empaquetada por AXERA-TECH para su hardware; no cubre el modelo original de openbmb salvo como referencia comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco tipo transformer de 28 capas + Residual LM de 8 capas, modulo de generacion acustica por flow matching y vocoder AudioVAE a 48 kHz |
| Parametros totales | 1.471.744.128 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS; cada frame genera 160 ms de audio) |
| Tipos de cuantizacion | Q8_0 (GGUF); en ejecucion el backend AXERA soporta NVFP4 y MXFP8 en la NPU |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`VoxCPM2-q8_0.gguf`, 1,46 GiB; `mmproj-VoxCPM2-q8_0.gguf`, 1,16 GiB) |

## Arquitectura y entrenamiento

La arquitectura combina un tronco de lenguaje autorregresivo de 28 capas con un Residual LM de 8 capas, un modulo de flow matching que genera representaciones acusticas a partir de los tokens linguisticos y un vocoder AudioVAE que produce audio a 48 kHz. El flujo de sintesis se controla con el parametro `--tts-flow-steps`, que permite elegir entre 10 pasos (mayor fidelidad) y 6 pasos (mayor velocidad). La clonacion de voz zero-shot se implementa mediante un codificador de hablante que extrae la identidad vocal de un WAV de referencia (`--tts-speaker-file`).

El repo no documenta detalles del entrenamiento del modelo base: no se indican el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe una innovacion de entrenamiento propia de esta variante; el trabajo de AXERA-TECH se centra en la adaptacion a su backend NPU (`ggml-axera`), que ejecuta tronco, generador acustico y vocoder integramente en la NPU. Segun la model card, la salida del vocoder en NPU muestra una similitud coseno de 0,999473 respecto a la ruta de referencia en CPU (MAE de 0,002180 sobre 222.720 muestras), y las 28 pruebas de audio a 48 kHz pasan una verificacion de reconocimiento automatico del habla con un 100 % de acierto.

## Capacidades

- Sintesis de voz de alta fidelidad a 48 kHz en chino e ingles.
- Clonacion de voz zero-shot a partir de un WAV de referencia, sin reentrenamiento.
- Control del numero de pasos del modulo de flow matching (6 o 10) para equilibrar calidad y velocidad.
- Ejecucion completamente en NPU del SoC AX8860/AX8860P, sin retorno a CPU.
- Modos de precision NVFP4 y MXFP8 en la NPU, seleccionables por bandera (`AXERA_NVFP4`, `AXERA_BF16_NV4`).
- Escalado esporadico de nucleos (4, 2 o 1) para coexistir con otros modelos en la misma placa (`AXERA_CORES`).
- Compatibilidad con el ecosistema llama.cpp a traves de la herramienta `llama-tts`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es estrictamente un modelo de texto a voz.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: el modelo genera audio a 48 kHz directamente en la NPU del AX8860 con un RTF de 0,171, lo que permite integracion en sistemas con recursos limitados sin depender de la nube.
- Clonacion de voz para accesibilidad: a partir de un audio de referencia del usuario se puede sintetizar locucion personalizada en chino o ingles, con cero ajuste fino.
- Audiolibros y lectura automatica: las pruebas documentadas con frases largas de 52 caracteres (10-11 s de audio) generan salida continua sin truncamientos, lo cual es adecuado para parrafos extensos.
- Interfaces conversacionales locales: el modo de 6 pasos con 4 nucleos ofrece un RTF de 0,132 (7,6 veces tiempo real), adecuado para interaccion por turnos con latencia baja percibida.
- Sistemas de megafonia y avisos en remoto: el modo de 1 nucleo con RTF de 0,318-0,401 permite mantener la sintesis activa mientras el resto de la NPU atiende otras cargas.
- Prototipado y evaluacion de TTS en hardware AXERA: los scripts `run.sh` y `bench.sh` permiten medir calidad y prestaciones antes de pasar a produccion en el dispositivo.
- Escenarios bilingues china-ingles: el modelo genera locuciones coherentes en ambos idiomas con la misma configuracion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo base (como MMLU o WER) en la informacion disponible. Si se documentan mediciones de rendimiento en AX8860P con los pesos `q8_0` y la build `0e282f7eb`:

| Precision y nucleos | Pasos | Tronco + acustico (ms/frame) | Vocoder 48 kHz (ms/frame) | Total (ms/frame) | RTF | Tiempo real | CMM pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4, 4 nucleos | 10 | 24,97-25,36 | 2,29-2,31 | 27,31-27,66 | 0,171-0,173 | 5,8x | 5,87-6,12 GiB |
| NVFP4, 4 nucleos | 6 | 18,80-19,09 | 2,31 | 21,15-21,50 | 0,132-0,134 | 7,6x | 5,87-6,09 GiB |
| MXFP8, 4 nucleos | 10 | 34,16-34,31 | 2,28 | 36,44-36,73 | 0,228-0,230 | 4,4x | 6,93-7,24 GiB |
| MXFP8, 4 nucleos | 6 | 25,86-26,11 | 2,27 | 28,13-28,50 | 0,176-0,178 | 5,7x | 6,90-7,23 GiB |
| NVFP4, 2 nucleos | 10 / 6 | 34,73 / 26,49 | 3,84 / 3,81 | 38,57 / 30,31 | 0,241 / 0,189 | 4,1x / 5,3x | 5,89-5,90 GiB |
| NVFP4, 1 nucleo | 10 / 6 | 57,19 / 44,07 | 6,94 / 6,86 | 64,13 / 50,93 | 0,401 / 0,318 | 2,5x / 3,1x | 6,55-6,58 GiB |
| MXFP8, 2 nucleos | 10 / 6 | 51,88 / 39,80 | 3,80 / 3,77 | 55,69 / 43,57 | 0,348 / 0,272 | 2,9x / 3,7x | 6,93-6,95 GiB |
| MXFP8, 1 nucleo | 10 / 6 | 89,19 / 69,19 | 6,90 / 6,89 | 96,09 / 76,08 | 0,601 / 0,476 | 1,7x / 2,1x | 8,23-8,25 GiB |

La model card indica ademas una verificacion de calidad por reconocimiento automatico del habla: la transcripcion inversa de las 28 muestras de audio a 48 kHz resulto correcta en un 100 % de los casos.

## Requisitos de hardware

- Plataforma objetivo: placa AX8860 o AX8860P (48 GiB o 112 GiB de CMM), con NPU AXERA y binarios ARM64 incluidos en el repositorio.
- Memoria: el pico de CMM medido es de 5,87 GiB en NVFP4 con 4 nucleos, hasta 8,25 GiB en MXFP8 con 1 nucleo; el uso de memoria del sistema operativo anfitrion es de unos 1,54 GiB.
- Almacenamiento: alrededor de 2,8 GiB para pesos y binarios; se recomienda reservar al menos 4 GiB con la cache de compilacion `axera_cache/`.
- No es ejecutable en GPU de consumo (RTX, A100, H100) mediante este paquete: los binarios y el backend son especificos de AXERA.
- Opciones de despliegue: linea de comandos `llama-tts` con el backend `ggml-axera`, o los scripts `run.sh` y `bench.sh` incluidos; no se documenta compatibilidad con vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput: segun la tabla anterior, el mejor caso es de 27,31-27,66 ms por frame (160 ms de audio) con NVFP4 a 4 nucleos y 10 pasos; con 6 pasos se reduce a 21,15-21,50 ms por frame.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos TTS ejecutados sobre AX8860 o de resultados comparables del VoxCPM2 original de openbmb. La unica referencia disponible es el propio modelo base `openbmb/VoxCPM2`, del que este repositorio es una cuantizacion GGUF adaptada al backend NPU.

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-AX8860-llama.cpp (AXERA-TECH) | 1.471.744.128 (q8_0 en GGUF) | Audio a 48 kHz; RTF 0,171 en NVFP4 4 nucleos | 5,8x tiempo real en 4 nucleos / 10 pasos | Apache-2.0 | Hugging Face, 393 descargas |
| openbmb/VoxCPM2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (repositorio base) |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay informacion sobre otros idiomas.
- No se documentan sesgos linguisticos ni demograficos del modelo base.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; la licencia Apache-2.0 no impone restricciones adicionales, por lo que la responsabilidad de uso recae en el integrador.
- El modelo es especifico del hardware AX8860/AX8860P; no funcionara en GPU x86 convencionales con los binarios incluidos.
- El RTF depende de la configuracion de nucleos y pasos; las mediciones corresponden a la build `0e282f7eb` y pueden variar con otras versiones.
- No se documentan limites de longitud de texto de entrada; los tests solo cubren frases de hasta 52 caracteres.
- La salida depende de la calidad del WAV de referencia para la clonacion; no se especifican requisitos de muestreo, duracion o ruido.
- Al ser una cuantizacion 8-bit, puede existir una ligera degradacion respecto al modelo base en precision, aunque la verificacion de ASR fue del 100 % en las 28 pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/VoxCPM2-AX8860-llama.cpp
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
