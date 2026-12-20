# 77ethers/bt2i-sdxs-512-dreamshaper

## Resumen

`bt2i-sdxs-512-dreamshaper` es un paquete de pesos cuantizados en formato propietario `.bt2i` para el motor de generacion de imagenes `browser-t2i-cpp`, un runtime en C++20 sin dependencias externas que compila a WebAssembly y ejecuta inferencia text-to-image completamente en CPU, sin GPU ni servidor. Lo publica el usuario 77ethers y deriva de `IDKiro/sdxs-512-dreamshaper`, un modelo de difusion destilado de 512x512 basado en SDXS y DreamShaper.

El repo no contiene un modelo entrenado desde cero, sino una conversion: el codificador de texto CLIP-ViT-L/14, el UNet podado de tres etapas (sin mid-block y con el embedding temporal `t=999` pre-plegado) y el decodificador TAESD se empaquetan en tres ficheros `.bt2i` con cuantizacion W8A7 y una transformada rapida de Walsh-Hadamard (FWHT) por bloques que reduce el error de cuantizacion. El payload total es de 423,74 MB, cacheado en el OPFS del navegador tras la primera descarga.

Su relevancia practica es la ejecucion local en navegador sobre CPU: permite generar imagenes de 512x512 sin backend, con una penalizacion de calidad medible frente al modelo FP32 original (entre 21,43 y 24,35 dB de PSNR en los prompts reportados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SDXS-512-DreamShaper, podado a 3 etapas, sin mid-block) + CLIP-ViT-L/14 + decodificador TAESD |
| Parametros totales | Aprox. 429,37 M (123,06 M CLIP + 305,09 M UNet + 1,22 M TAESD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prompt de texto, limite del tokenizer CLIP-ViT-L/14) |
| Tipos de cuantizacion | W8A7 + FWHT por bloques para CLIP y UNet; FP32 para TAESD |
| Idiomas soportados | No disponible |
| Licencia | CreativeML OpenRAIL++-M (pesos base); TAESD bajo MIT |
| Formato de pesos | `.bt2i` (W8A7_PACKED + FWHT; FP32 + panel empaquetado para TAESD) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por el autor: los pesos base se convierten desde `IDKiro/sdxs-512-dreamshaper` (difusion destilada con arquitectura SDXS, 512x512) y el decodificador desde `madebyollin/taesd`. El pipeline de conversion esta implementado en C++20 puro (`src/convert_sdxs.cpp`).

La innovacion tecnica del empaquetado es el uso de una transformada rapida de Walsh-Hadamard (FWHT) por bloques diagonales antes de la cuantizacion W8A7, que reparte los valores atipicos de activaciones y pesos entre canales sin incrementar el tamano del fichero. Segun la model card, frente a W8A7 sin FWHT la ganancia de PSNR es de +5,96 a +7,03 dB en los tres prompts medidos. El UNet esta podado a tres etapas y el embedding temporal `t=999` va pre-plegado, lo que permite descartar el mid-block y reducir el coste computacional.

## Capacidades

- Generacion text-to-image a 512x512 a partir de prompts en lenguaje natural.
- Inferencia 100% en CPU, sin GPU ni dependencias externas, tanto en nativo C++20 como en WebAssembly.
- Ejecucion en navegador con cache local en OPFS tras la primera descarga.
- Tokenizacion BPE integrada (tokenizer `clip.bpe` embebido en el fichero del CLIP).
- No soporta tool calling, agentes, vision de entrada, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en el navegador sin servidor: el motor `browser-t2i-cpp` carga los tres `.bt2i` desde OPFS y ejecuta el pipeline completo en CPU, util para demos publicas o entornos sin GPU.
- Aplicaciones web con privacidad por diseno: al no enviar prompts a un backend, encaja en herramientas donde el texto del usuario no debe salir del dispositivo.
- Prototipado de interfaces de generacion de imagenes: el estudio web en vivo permite validar prompts y semillas antes de integrar el motor en un producto.
- Despliegue en hardware limitado: el payload de 423,74 MB y la ausencia de requisitos de GPU lo hacen apto para portatiles, equipos de escritorio sin acelerador o entornos embebidos con CPU x86/ARM.
- Educacion y experimentacion con cuantizacion: la comparativa W8A7 frente a W8A7+FWHT sirve como caso de estudio reproducible de cuantizacion con transformadas ortogonales.
- Generacion offline en aplicaciones de escritorio: el runtime C++20 sin dependencias se puede enlazar en herramientas nativas que necesiten crear imagenes sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. La model card solo reporta calidad de reconstruccion frente al modelo FP32 nativo en tres prompts con semilla 42:

| Prompt (seed=42, frente a FP32 nativo) | W8A7 sin FWHT | W8A7+FWHT | Ganancia |
|---|---:|---:|---:|
| `a close-up picture of an old man standing in the rain` | 16,00 dB | 22,71 dB | +6,71 dB |
| `stars in sky bright dark ocean` | 18,39 dB | 24,35 dB | +5,96 dB |
| `a red fox sitting in fresh white snow, photorealistic` | 14,40 dB | 21,43 dB | +7,03 dB |

## Requisitos de hardware

- Inferencia en CPU exclusivamente; no requiere VRAM.
- Payload en disco o cache del navegador: 423,74 MB (121,80 MB CLIP + 292,62 MB UNet + 9,32 MB TAESD).
- GPU recomendadas: no aplica; el motor es CPU-only.
- Cabe en cualquier equipo de consumo, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: runtime `browser-t2i-cpp` en C++20 nativo o compilado a WebAssembly; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `bt2i-sdxs-512-dreamshaper` | Aprox. 429 M | 512x512 | `.bt2i` (W8A7+FWHT) | OpenRAIL++-M | CPU / WebAssembly, 423,74 MB |
| `IDKiro/sdxs-512-dreamshaper` | No disponible | 512x512 | Pesos de difusion originales | OpenRAIL++-M | Modelo base en FP; requiere runtime de difusion |
| `madebyollin/taesd` | 1,22 M (decodificador) | No aplica | Pesos TAESD | MIT | Solo decodificador, usado aqui como componente |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W8A7 introduce perdida de calidad medible: entre 21,43 y 24,35 dB de PSNR frente al FP32 nativo en los prompts reportados, lo que puede traducirse en artefactos visibles.
- El modelo base es un destilado de 512x512; no genera resoluciones superiores sin reescalado posterior.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento con prompts fuera del ingles.
- Riesgo de alucinacion visual y de adherencia parcial al prompt propio de los modelos de difusion; no se documenta ninguna evaluacion al respecto.
- La licencia CreativeML OpenRAIL++-M impone restricciones de uso (uso prohibido para determinadas finalidades y obligacion de propagar las restricciones a obras derivadas); el componente TAESD es MIT.
- El formato `.bt2i` es propietario del runtime `browser-t2i-cpp`; no es directamente cargable por otras herramientas de difusion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/77ethers/bt2i-sdxs-512-dreamshaper
- Repositorio del motor: https://github.com/77ethers/browser-t2i-cpp
- Demo en navegador: https://77ethers.github.io/browser-t2i-cpp/
- Modelo base: https://huggingface.co/IDKiro/sdxs-512-dreamshaper
- Decodificador TAESD: https://github.com/madebyollin/taesd
