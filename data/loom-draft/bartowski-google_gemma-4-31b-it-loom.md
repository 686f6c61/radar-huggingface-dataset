# loom-draft/bartowski-google_gemma-4-31B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-31B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `google_gemma-4-31B-it-Q4_K_M.gguf` de bartowski, que a su vez deriva del modelo instructivo Gemma 4 de 31.000 millones de parametros de Google. El paquete lo genera la herramienta `loom-port` a partir del GGUF sin modificar, sin intervencion de ningun LLM en el proceso de generacion, y esta orientado a la aceleracion de inferencia sobre GPUs AMD mediante el runtime ROCm `hrx-system`.

El interes practico del artefacto no reside en el modelo en si (que es el Gemma 4 31B-it publicado por Google y reempaquetado por bartowski), sino en el motor de ejecucion: Loom reporta mejoras de entre el 5 % y el 37 % en throughput frente a llama.cpp ROCm sobre hardware AMD Strix Halo con el mismo GGUF y los mismos prompts. Se trata, no obstante, de un paquete de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve` desde un commit concreto de `loom-port`.

El repositorio ocupa 0,1 GB, tiene 139 descargas y ninguna valoracion, y se distribuye bajo licencia MIT segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de Google; el paquete Loom no documenta la arquitectura interna) |
| Parametros totales | 31B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom compila kernels especificos para ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base `google_gemma-4-31B-it-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,1 GB |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API expuesta | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente: la model card se limita a describir el proceso de empaquetado, no el diseno de red, los datos de entrenamiento ni el pipeline de alineacion de Gemma 4 31B-it. Lo que si se detalla es la arquitectura del runtime: `loom-port` (commit `85a695125d`) genera programas `.loom` y kernels compilados contra `ROCm/hrx-system` (commit `cffb8e5e85`) a partir del GGUF sin modificar, y `loom-serve` los ejecuta sobre `amdgpu://` con dos opciones relevantes de rendimiento: `completion_spin_ns=4294967295`, que activa espera activa en CPU mientras hay trabajo en la GPU, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.

No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo base en la documentacion proporcionada. Tampoco se documenta decodificacion especulativa: la model card indica explicitamente que no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que las mediciones de decodificacion de un solo flujo se hicieron sin drafting en ambos motores.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "no determinado" en la model card; no hay evidencia publicada de que el runtime Loom lo exponga.
- Razonamiento / modo pensamiento: estado "no determinado"; el campo `reasoning effort` figura como "no aplicable".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Muestreo: estado "no determinado".
- Concurrencia: limitada a 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la documentacion del paquete.

## Casos de uso

- Evaluacion de motores de inferencia en AMD: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner Strix Halo, con margenes medidos de +5 % a +37 % en prefill y +5 % a +9 % en decode.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 207,2 tok/s a 32k, es viable resumir o extraer informacion de documentos de decenas de miles de tokens en una estacion de trabajo con GPU AMD integrada.
- Asistente conversacional de un solo usuario: la limitacion a 1 peticion concurrente y 4.096 tokens de salida encaja con un uso interactivo personal o de prototipado, no con un servicio multiusuario.
- Integracion en Lemonade: el paquete se instala con `lemonade pull` y se sirve por HTTP en `127.0.0.1:8080`, lo que permite conectarlo a clientes que hablen la API de OpenAI sin escribir adaptadores propios.
- Desarrollo de kernels y portabilidad de modelos: al generar kernels especificos por checkpoint, el flujo `loom-port` sirve para estudiar como se compila un GGUF cuantizado Q4_K_M a un runtime ROCm y que ganancias de prefill se obtienen.
- Validacion de calidad frente a referencia: los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) descritos en la model card permiten montar un pipeline de verificacion numerica frente a llama.cpp antes de adoptar el motor en produccion.
- Prototipado de agentes con contexto largo: si se confirma el soporte de tool calling (hoy "no determinado"), el contexto de 40k y la API OpenAI-compatible permiten probar flujos de agente de un solo hilo.

## Benchmarks y rendimiento

Mediciones del autor sobre runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores en tokens por segundo; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100`.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 11,0 | +5 % |
| Decode, contexto 2k | 10,5 | +9 % |
| Decode, contexto 32k | 8,9 | +7 % |
| Prefill, documento 1k | 352,4 | +37 % |
| Prefill, documento 2k | 363,0 | +31 % |
| Prefill, documento 8k | 324,2 | +20 % |
| Prefill, documento 16k | 272,8 | +13 % |
| Prefill, documento 32k | 207,2 | +5 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia declarada: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para `decode_2k`, una muestra para el resto), sin barrido de ajuste en ninguno de los dos motores, Loom con el preset del paquete y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion realizada el 2026-12-19 en un runner X2-LA05-S01-D08. El techo roofline no se calculo ("Roofline: not computed").

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los gates de correctitud del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 31B, y el preset Loom admite hasta 40.960 tokens de contexto, lo que exige reservar cache KV adicional.
- GPU objetivo: AMD Strix Halo (las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo con limite de 85 W).
- Compatibilidad con GPU consumer: no disponible; el paquete esta construido contra ROCm/hrx-system y no se documenta soporte para GPUs NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). Para este paquete de borrador es necesario recompilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque ni hrx-loom 0.3.0 ni Lemonade sirven todavia esta revision.
- Throughput estimado: 11,0 tok/s en decode con prompt corto, 10,5 tok/s a 2k de contexto, 8,9 tok/s a 32k; prefill entre 363,0 tok/s (documento de 2k) y 207,2 tok/s (documento de 32k).
- Latencia: no disponible.
- Concurrencia: 1 peticion simultanea; las mediciones de 4 flujos agregados no se registraron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-google_gemma-4-31B-it-loom` | 31B | 40.960 tokens (preset Loom) | `.loom` + `model.json`, runtime Loom sobre ROCm | MIT | Paquete de borrador; 139 descargas; sin gates de correctitud con evidencia |
| `bartowski/google_gemma-4-31B-it-GGUF` | 31B | no disponible en esta ficha | GGUF, ejecutable con llama.cpp | no disponible en esta ficha | Checkpoint de origen del paquete Loom; cuantizacion Q4_K_M |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | 31B | 65.536 tokens configurados en el benchmark (`-c 65536`) | GGUF, motor llama.cpp | no disponible en esta ficha | Referencia de rendimiento: entre 5 % y 37 % por debajo de Loom segun la metrica |

No se dispone de datos de otros modelos comparables (por ejemplo, alternativas de 30B de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete de borrador: las instrucciones de la model card advierten de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correctitud: los cuatro gates (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp ni de la fidelidad de las probabilidades frente a la matematica exacta del modelo.
- Capacidades multimodales desactivadas: el modelo upstream soporta imagen y audio, pero Loom no; cualquier caso de uso que dependa de vision o audio no es viable con este paquete.
- Tool calling y modo de razonamiento sin determinar: no hay confirmacion de que el runtime exponga function calling ni etiquetas think, lo que bloquea disenos de agente que dependan de ello.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens: no apto para servicios multiusuario ni para generaciones muy largas sin trocear.
- Hardware restringido: solo se documenta ejecucion sobre AMD Strix Halo con ROCm; no hay soporte declarado para NVIDIA, Apple Silicon ni GPUs AMD de escritorio.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de un reempaquetado del modelo base, los sesgos y la tasa de alucinacion del Gemma 4 31B-it aplican sin cambios.
- Idiomas: no se especifica la lista de idiomas soportados en el paquete.
- Licencia: el paquete declara MIT, pero la licencia del modelo base y del GGUF de origen no se detalla en la informacion proporcionada; conviene verificar los terminos de Gemma 4 antes de un uso comercial.
- Los resultados de rendimiento provienen de un unico tipo de hardware (Strix Halo a 85 W) y de sesiones en runners distintos, por lo que la variabilidad entre ejecuciones puede superar el margen de +-3 % que el autor considera empate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-31B-it-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor y guia de instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50526167688
