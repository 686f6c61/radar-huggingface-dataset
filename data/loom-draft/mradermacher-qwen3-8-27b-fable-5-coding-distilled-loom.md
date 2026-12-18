# loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.8-27B-Fable-5-Coding-Distilled.Q4_K_M.gguf` de `mradermacher`. El objetivo es ejecutar ese GGUF sin modificar sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, con un preset de memoria fijo y espera activa de finalizaciones de GPU. El autor del paquete es `loom-draft`, y la licencia declarada es MIT.

El valor practico del paquete es el rendimiento medido frente a llama.cpp ROCm en un AMD Strix Halo a 85 W: la decodificacion queda practicamente empatada (+2 % en prompt corto, -4 % a 32k de contexto) mientras que el prefill mejora entre un +21 % y un +45 % segun el tamano del documento. Es un artefacto experimental (el propio autor lo etiqueta como "draft runtime") pensado para validar la pila Loom en hardware AMD, no un modelo listo para produccion.

El modelo subyacente es un Qwen de 27B afinado para codigo y destilado, cuantizado en Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida en el preset. No hay informacion publicada en este repositorio sobre arquitectura interna, datos de entrenamiento ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen de 27B; arquitectura interna no detallada) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

Datos adicionales del paquete: concurrencia de 1 peticion simultanea, `max_tokens` de 4.096, API compatible con `/v1/chat/completions` de OpenAI, tamano del repositorio 0,0 GB (los pesos se descargan aparte con `loom-fetch`).

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre del checkpoint (`Qwen3.8-27B-Fable-5-Coding-Distilled`) indica que deriva de la familia Qwen, con 27B de parametros, y que ha pasado por un proceso de destilacion orientado a codigo ("Coding-Distilled"), pero no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si documenta el repositorio es la capa de ejecucion: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime. El preset usa `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y codigo mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta en el preset incluido.
- Tool calling: no determinado en la documentacion del paquete.
- Modo de razonamiento ("thinking") y esfuerzo de razonamiento: no determinados.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplica.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Evaluacion de la pila Loom en AMD Strix Halo: el paquete sirve para medir el rendimiento real de `loom-serve` frente a llama.cpp ROCm con el mismo GGUF y las mismas condiciones de energia (85 W), tal como documenta la tabla de benchmarks del autor.
- Procesamiento de documentos largos en local: el prefill de 500,6 tok/s en documentos de 2k y 503,5 tok/s en 8k permite indexar o resumir contratos, informes o codebases completos en una maquina con GPU integrada AMD, con un coste de prefill entre un 21 % y un 45 % menor que llama.cpp.
- Asistencia de codigo en estaciones de trabajo sin NVIDIA: el modelo esta afinado para codigo y el paquete se ejecuta sobre ROCm, lo que habilita autocompletado y generacion de fragmentos en portatiles o mini-PCs con Strix Halo.
- Prototipado de agentes conversacionales con contexto largo: los 40.960 tokens permiten mantener historiales extensos o inyectar documentacion de referencia en un unico prompt, aunque la concurrencia de 1 peticion limita el uso a un usuario por instancia.
- Integracion en pipelines internos mediante la API OpenAI-compatible: basta apuntar un cliente existente a `http://127.0.0.1:8080/v1/chat/completions` para sustituir un endpoint remoto por inferencia local sin reescribir el codigo.
- Validacion de presets de memoria: el uso de `--pool_backing=fixed` y la espera activa de GPU permiten estudiar el compromiso entre latencia, consumo de CPU y memoria reservada antes de fijar una configuracion de produccion.
- Banco de pruebas de cuantizacion Q4_K_M: al servir exactamente el mismo GGUF que llama.cpp, el paquete sirve para comparar fidelidad de salida (gates `golden` y `compare`) entre motores.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411`, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 480,6 | +43 % |
| Prefill tok/s, documento 2k | 500,6 | +45 % |
| Prefill tok/s, documento 8k | 503,5 | +44 % |
| Prefill tok/s, documento 16k | 445,1 | +32 % |
| Prefill tok/s, documento 32k | 377,0 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. Medido el 2026-12-18 en el runner X2-LA03-S04-D02, con `loom-serve` del commit `c78994a957` de loom-port sobre `hrx-system 4804a02`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 27B en Q4_K_M ocupa del orden de 16-17 GB de pesos, por lo que se necesita una GPU con al menos ~18-20 GB para cargarlo completo con margen para KV cache.
- GPU objetivo documentada: AMD Strix Halo (GPU integrada con memoria unificada), en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: el paquete esta construido contra ROCm/hrx-system y apunta a `--device=amdgpu://`; no se documenta soporte para RTX 4090 ni otras GPUs NVIDIA.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, o compilado desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, segun advierte el autor.
- Throughput medido: 13,4 tok/s de decodificacion en prompt corto, 11,0 tok/s a 32k de contexto y entre 377 y 503 tok/s de prefill segun el tamano del documento, en Strix Halo a 85 W.
- Latencia: no disponible.
- Nota: la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo en la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B-Fable-5-Coding-Distilled Q4_K_M en Loom) | 27B | 40.960 tokens | 13,4 tok/s decode, hasta 503 tok/s prefill en Strix Halo | MIT | Hugging Face (paquete `.loom`) |
| Mismo GGUF en llama.cpp ROCm b1411 | 27B | 65.536 tokens configurados (`-c 65536`) | Referencia: ~2 % mejor en decode corto, hasta 45 % peor en prefill | MIT (hereda del GGUF) | llama.cpp |
| Modelos Qwen de 27B de la familia original | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio motor llama.cpp; los modelos comparables de la familia Qwen no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de loom-port (`c78994a957`) con backports; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia, y hay que compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: los gates `kernel_tests`, `golden` y `compare` figuran como "no evidence" en la documentacion, por lo que no hay garantia publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset, lo que restringe escenarios de alto trafico o respuestas muy largas.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo, de modo que no se puede acelerar la decodificacion por esa via.
- Entrada de imagen no soportada por Loom aunque el modelo original la soporte.
- Tool calling, modo de razonamiento y estrategia de muestreo figuran como "not determined": no se debe asumir su funcionamiento en produccion sin validacion previa.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Benchmark realizado en un unico tipo de hardware (AMD Strix Halo a 85 W) con runners que varian entre sesiones; los margenes dentro de ±3 % se consideran empate.
- El roofline no se calculo, por lo que no hay techo teorico de rendimiento publicado.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del checkpoint GGUF original y del modelo base antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50207542075): https://github.com/loom-fun/loom-port/actions/runs/50207542075
