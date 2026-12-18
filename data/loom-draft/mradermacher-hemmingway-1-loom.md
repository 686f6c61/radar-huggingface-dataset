# loom-draft/mradermacher-Hemmingway-1-loom

## Resumen

`loom-draft/mradermacher-Hemmingway-1-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `mradermacher/Hemmingway-1-GGUF`, concretamente de la cuantizacion `Hemmingway-1.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (commit `c78994a957`), sin ningun LLM en el bucle de generacion, contra `ROCm/hrx-system` en la revision `4804a0259e`.

El objetivo no es entrenar un modelo nuevo, sino empaquetar un GGUF ya existente para el runtime Loom sobre GPUs AMD, con foco declarado en Strix Halo. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con 40.960 tokens de contexto por peticion, una sola peticion concurrente y un limite de 4.096 tokens de salida definido en el preset.

Es relevante ahora porque documenta una comparativa medida frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre el mismo GGUF y el mismo runner: mejoras de prefill de entre el 21 % y el 46 % segun el tamano del documento, y decode practicamente empatado (entre -4 % y +2 %). No obstante, es un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del GGUF base `mradermacher/Hemmingway-1-GGUF`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp comparado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo subyacente en la documentacion disponible: el paquete no describe capas, atencion, tipo de transformer ni regimen de entrenamiento. Lo unico verificable es que se parte de un checkpoint GGUF ya cuantizado en Q4_K_M y que el paquete Loom no modifica los pesos ("unmodified GGUF checkpoint").

El trabajo tecnico anadido es el de compilacion y empaquetado: `loom-port` genera kernels y programas Loom a partir del GGUF, con backports de runtime sobre `hrx-system` `4804a0259e`. El preset de servicio fija el spin activo de finalizacion de GPU (`completion_spin_ns=4294967295`) y el pool de memoria con `--pool_backing=fixed`, que reserva el pool completo por adelantado en lugar de crecer de forma elastica. No consta decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con el identificador de modelo `HemmingwayAI/Hemmingway-1`.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos de hasta 32k tokens, que es el maximo medido en los benchmarks.
- Limite de 4.096 tokens de salida por defecto segun el preset (`max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del autor.
- Razonamiento / modo thinking y esfuerzo de razonamiento: estado "no determinado".
- Decodificacion especulativa: no aplica.
- Entrada de imagen y entrada/salida de audio: no aplica.
- Muestreo: estado "no determinado".
- Capacidades multilingues: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no determinadas.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se instala con `lemonade pull` o con `loom-fetch` y se sirve con `loom-serve`, exponiendo un endpoint compatible con OpenAI que cualquier cliente HTTP puede consumir sin adaptadores.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 382,5 tok/s en documentos de 32k, el modelo es adecuado para resumir o extraer informacion de informes extensos en una unica pasada, sin trocear el texto.
- Asistentes conversacionales de un solo usuario: la concurrencia de 1 peticion encaja en escenarios de escritorio o de estacion de trabajo individual, donde el coste de cola es irrelevante y prima la simplicidad del despliegue.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) y sirve como banco de pruebas para medir el impacto de cambios en kernels o en el planificador.
- Prototipado de aplicaciones sobre API OpenAI: al mantener el esquema `/v1/chat/completions`, se puede conectar un cliente existente apuntando a `http://127.0.0.1:8080` y validar flujos antes de moverlos a un backend en produccion.
- Integracion en pipelines de inferencia con Lemonade: el paquete esta pensado para el gestor de modelos de Lemonade, de modo que puede incorporarse al catalogo local de un entorno de desarrollo sin compilar nada manualmente una vez que la version de `hrx-loom` incluya la revision necesaria.
- Base para pruebas de regresion numerica: las puertas de correccion descritas (`kernel_tests`, `golden`, `compare`, `kl`) permiten usar el paquete como caso de prueba de fidelidad frente a llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

Mediciones del autor sobre runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts. Loom se sirve con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 13,4 | +2 % | no calculado |
| Decode, contexto 2k | 13,2 | +2 % | no calculado |
| Decode, contexto 32k | 11,0 | -4 % | no calculado |
| Prefill, documento 1k | 493,4 | +45 % | no calculado |
| Prefill, documento 2k | 513,6 | +46 % | no calculado |
| Prefill, documento 8k | 513,0 | +44 % | no calculado |
| Prefill, documento 16k | 453,3 | +32 % | no calculado |
| Prefill, documento 32k | 382,5 | +21 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Notas de metodologia relevantes: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de +-3 % se considera empate. El roofline no se calculo. El resto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figura como "no evidence" en la documentacion disponible. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete no publica el tamano del peso Q4_K_M ni el consumo de memoria del preset; el repo en Hugging Face aparece con 0,0 GB, dato que no refleja el tamano real del artefacto.
- GPU objetivo: AMD Strix Halo, con el dispositivo declarado como `amdgpu://` en `loom-serve`. Las mediciones se realizaron en runners AMD DevLab Dispatch (X2-LA03-S04-D04).
- Compatibilidad con NVIDIA o GPUs de consumo discreta: no disponible; el paquete esta etiquetado `strix-halo` y construido contra ROCm.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete, o Lemonade mediante `lemonade pull`. Requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` mientras no exista una release de `hrx-loom` con esa revision.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): el GGUF base `mradermacher/Hemmingway-1-GGUF` puede servirse con llama.cpp ROCm, que es precisamente la referencia de la comparativa; el paquete `.loom` en si solo lo sirve Loom.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto y 493,4 tok/s de prefill en documento de 1k sobre Strix Halo a 85 W; 11,0 tok/s de decode con 32k de contexto y 382,5 tok/s de prefill en 32k.
- Ajustes de rendimiento: `completion_spin_ns=4294967295` activa espera activa en finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria completo por adelantado.

## Comparativa con modelos similares

| Aspecto | Hemmingway-1 via Loom (Q4_K_M) | Hemmingway-1 via llama.cpp ROCm | Hemmingway-1 via llama.cpp Vulkan |
|---|---|---|---|
| Formato | Paquete `.loom` + `model.json` | GGUF directo | GGUF directo |
| Hardware objetivo | AMD Strix Halo (ROCm) | AMD (ROCm) | AMD (Vulkan) |
| Decode, prompt corto | 13,4 tok/s | referencia (-2 % respecto a Loom) | no disponible |
| Prefill, documento 1k | 493,4 tok/s | referencia (-45 % respecto a Loom) | no disponible |
| Contexto configurado | 40.960 tokens por peticion | 65.536 tokens (`-c 65536`) | no disponible |
| Concurrencia | 1 peticion | `-np 1` | no disponible |
| Licencia | MIT | MIT (heredada) | MIT (heredada) |
| Madurez del runtime | Borrador, requiere compilacion manual | Estable (build b1411) | Estable |

No se dispone de datos sobre otros modelos comparables de la misma categoria, ya que la informacion proporcionada no incluye parametros, contexto ni benchmarks del modelo base.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra `hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Usar Lemonade o `hrx-loom` 0.3.0 sin compilar `loom-serve` desde ese commit dara un fallo de carga.
- Concurrencia limitada a una peticion: no es apto para despliegues con varios usuarios concurrentes sin escalado horizontal.
- Limite de salida de 4.096 tokens por peticion segun el preset, inferior al contexto total de 40.960.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la documentacion, por lo que no hay garantia publicada de equivalencia numerica con llama.cpp ni de correccion de los kernels generados.
- Capacidades de tool calling, razonamiento y muestreo sin determinar: no deben asumirse en produccion sin pruebas propias.
- Rendimiento de decode ligeramente inferior a llama.cpp en contexto de 32k (-4 %, dentro del ruido de +-3 % declarado por el autor, pero sin ganancia).
- Sin decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado, de modo que no se puede acelerar el decode por esta via.
- Roofline no calculado: no hay techo teorico publicado contra el que juzgar la eficiencia.
- Hardware restringido: etiquetado para Strix Halo; no hay evidencia de funcionamiento en otras GPUs AMD ni en NVIDIA.
- Sin informacion de sesgos, alucinacion, idiomas soportados ni datos de entrenamiento del modelo base: no se pueden evaluar riesgos de sesgo ni cobertura linguistica con la documentacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base `mradermacher/Hemmingway-1-GGUF` y del modelo original del que deriva.
- Repo de Hugging Face con 80 descargas y 0 likes, creado y actualizado en diciembre de 2026: ecosistema muy incipiente, sin comunidad ni soporte contrastado.
- El repo aparece con tamano 0,0 GB, lo que sugiere que los artefactos pueden no estar completos o que el dato no es fiable; conviene verificar los archivos antes de desplegar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Hemmingway-1-loom
- GGUF base: https://huggingface.co/mradermacher/Hemmingway-1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50191578140
- `info.json` con throughput y fuentes de medida: https://huggingface.co/loom-draft/mradermacher-Hemmingway-1-loom/blob/main/info.json
