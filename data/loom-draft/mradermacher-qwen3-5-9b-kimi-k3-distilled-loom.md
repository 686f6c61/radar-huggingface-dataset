# loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `Qwen3.5-9B-Kimi-k3-Distilled.Q4_K_M.gguf`, publicado por el usuario `loom-draft` y derivado del repositorio de cuantizaciones de `mradermacher`. El modelo subyacente es un Qwen3.5 de 9B destilado a partir de Kimi-k3, empaquetado para su ejecucion en GPUs AMD mediante el runtime Loom, generado con la herramienta `loom-port` sin intervencion de un LLM en el proceso.

El paquete no aporta pesos nuevos: traduce el GGUF original a un formato de programas y presets que el runtime `hrx-loom` puede servir con una API compatible con OpenAI. Su relevancia es de infraestructura mas que de modelado: demuestra la ejecucion de un modelo de 9B cuantizado en Q4_K_M sobre AMD Strix Halo con mejoras de prefill de hasta el 55 % frente a llama.cpp ROCm, aunque con un runtime en estado de borrador que todavia no esta integrado en las versiones publicadas de `hrx-loom` ni en Lemonade.

La ficha se limita a los datos disponibles en la model card y en la informacion del repositorio; la mayoria de las especificaciones del modelo base (arquitectura, parametros activos, idiomas, benchmarks) no estan documentadas en esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5; no se detalla en la model card) |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre del checkpoint se trata de un Qwen3.5 de 9.000 millones de parametros destilado a partir de Kimi-k3, pero no se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos ni que tipo de destilacion se aplico. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Lo que si describe la model card es la capa de despliegue: los programas `.loom` se generan con `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime propios, y se ejecutan con `loom-serve` sobre `amdgpu://`. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado). El GGUF no incluye cabeza MTP ni existe un drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado no determinado en la model card.
- Razonamiento y modo thinking: estado no determinado en la model card.
- Esfuerzo de razonamiento: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la admite.
- Entrada y salida de audio: no aplica.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: no aplica (sin cabeza MTP en el GGUF ni drafter publicado).

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete permite servir un chat con contexto de 40.960 tokens en Strix Halo usando `loom-serve` o Lemonade, con una API compatible con OpenAI que simplifica la integracion en clientes existentes.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.270 a 1.665 tokens/s segun el tamano del documento, es adecuado para resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens en una estacion de trabajo equipada con Strix Halo.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye mediciones comparativas frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para medir el rendimiento de Loom en hardware AMD.
- Prototipado de aplicaciones de IA offline: al ejecutarse en una APU Strix Halo sin GPU dedicada, permite desarrollar y probar flujos de chat y generacion de texto en entornos sin acceso a la nube.
- Generacion de codigo asistida en local: el modelo base Qwen3.5 de 9B es de proposito general y puede usarse para autocompletado y explicacion de codigo, aunque el estado de tool calling y de modo razonamiento no esta confirmado y habria que validarlo antes de integrarlo en un pipeline de CI/CD.
- Experimentacion con destilaciones de Kimi-k3: para investigadores que quieran comparar el comportamiento de una destilacion de 9B frente al modelo original sin depender de infraestructura de servidor.
- Validacion de cuantizacion Q4_K_M: util para medir la perdida de calidad de la cuantizacion Q4_K_M frente a versiones de mayor precision del mismo checkpoint en tareas de generacion de texto.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,4 | +0 % |
| Decode tok/s, contexto de 2k | 38,6 | +0 % |
| Decode tok/s, contexto de 32k | 32,6 | +2 % |
| Prefill tok/s, documento de 1k | 1.625,5 | +55 % |
| Prefill tok/s, documento de 2k | 1.665,9 | +52 % |
| Prefill tok/s, documento de 8k | 1.598,0 | +45 % |
| Prefill tok/s, documento de 16k | 1.493,1 | +40 % |
| Prefill tok/s, documento de 32k | 1.270,7 | +30 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 2 muestras para decode_2k y una para el resto), mismo GGUF, mismo runner y mismos prompts en ambos motores, sin barrido de ajuste en ninguno. llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`. Mediciones del 18 de diciembre de 2026 en un runner X2-LA03-S04-D01. Un margen dentro de +-3 % se considera empate. El techo roofline no se calculo. Los datos brutos estan en `info.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 9B ocupa aproximadamente entre 5 y 6 GB de pesos, a los que hay que sumar la cache KV para un contexto de hasta 40.960 tokens; el preset reserva el pool de memoria de forma fija.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware validado en las mediciones publicadas. No hay datos para NVIDIA ni para GPUs dedicadas AMD.
- Cabe en GPU de consumo: si, en APUs Strix Halo; no hay datos para tarjetas graficas de consumo convencionales.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, aunque las versiones publicadas 0.3.0 y Lemonade no pueden servir estos programas todavia y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`), y Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom`).
- Latencia y throughput: decode de 32,6 a 39,4 tokens/s y prefill de 1.270 a 1.665 tokens/s segun el caso, medidos en Strix Halo a 85 W con espera activa de GPU.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.5-9B-Kimi-k3-Distilled, Loom) | 9B | 40.960 tokens | Decode 32,6-39,4 tok/s; prefill 1.270-1.665 tok/s en Strix Halo | MIT | Paquete `.loom` en HF; runtime en borrador |
| mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF | 9B | No disponible | Medido como referencia frente a Loom en el mismo runner | MIT (heredada) | GGUF publico en HF |
| llama.cpp ROCm con el mismo GGUF | 9B | 65.536 configurados en la comparativa | Decode similar a Loom; prefill entre un 30 % y un 55 % inferior | MIT | Runtime estable y ampliamente soportado |

No se dispone de datos de benchmarks de calidad para comparar el modelo con alternativas de la misma categoria (otros Qwen de 9B o destilaciones de modelos grandes), por lo que la comparativa se limita a la capa de despliegue.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`, lo que anula el uso en produccion sin trabajo adicional.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la admite.
- Tool calling, razonamiento y muestreo sin determinar; no se deben asumir en produccion.
- Concurrencia limitada a una peticion, lo que impide servir varios usuarios simultaneos.
- Sin datos de sesgos, alucinacion, idiomas ni calidad del modelo base en la documentacion proporcionada.
- La licencia MIT se declara en el paquete, pero no se detallan restricciones adicionales del modelo base; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo, 85 W) y con runners que varian entre sesiones; los margenes dentro de +-3 % son ruido.
- El campo de idiomas figura como no disponible, por lo que no hay confirmacion documentada de soporte multilingue.
- La busqueda web no devolvio informacion relevante sobre este modelo: los resultados corresponden a la aplicacion de grabacion de pantalla y a la marca textil Loom, no al runtime de AMD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50204548516
