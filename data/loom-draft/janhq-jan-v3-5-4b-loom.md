# loom-draft/janhq-Jan-v3.5-4B-loom

## Resumen

`loom-draft/janhq-Jan-v3.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `janhq/Jan-v3.5-4B-gguf` (fichero `Jan-v3.5-4B-Q4_K_XL.gguf`). Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` en el commit `c78994a957`, sin ningun LLM en el bucle de generacion. No es, por tanto, un modelo nuevo: es una reempaquetado del modelo base de Jan (janhq) para el runtime Loom sobre GPUs AMD, en concreto el APU Strix Halo.

El interes practico del paquete es que permite servir el GGUF original mediante `loom-serve` y la API compatible con OpenAI `/v1/chat/completions`, con un preset de ejecucion ya calibrado para Strix Halo. La model card reporta mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) en runners AMD DevLab Dispatch con limite de 85 W: la decodificacion queda practicamente empatada (+1 % en prompt corto y 2k de contexto, -7 % a 32k), mientras que el prefill es entre un 69 % y un 97 % mas lento que llama.cpp segun la longitud del documento.

Es relevante ahora porque el paquete se publica como borrador de runtime: los programas se generaron contra ROCm/hrx-system `4804a0259e` y la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`. El modelo base es de 4B parametros y el preset fija un contexto de 40.960 tokens por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint GGUF base `janhq/Jan-v3.5-4B-gguf`; la model card de este paquete no la documenta) |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (fichero `Jan-v3.5-4B-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base ni sus datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Lo unico verificable es que el checkpoint subyacente es `janhq/Jan-v3.5-4B-gguf` en cuantizacion Q4_K_XL, y que el paquete Loom no modifica los pesos: es una envoltura de ejecucion generada por `loom-port`.

La innovacion tecnica relevante esta en el runtime, no en el modelo. El paquete incluye programas `.loom` generados con `loom-port` contra ROCm/hrx-system `4804a0259e`, con backports de runtime propios. El preset admite dos opciones de ejecucion destacadas: `completion_spin_ns=4294967295`, que activa espera activa (spin) de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens fijada por el preset (`max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Muestreo (sampling): no determinado en la model card.
- Razonamiento o modo pensamiento: no aplicable segun la model card.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Servicio local de chat sobre APU AMD Strix Halo: el paquete esta calibrado para ese hardware y expone un endpoint `/v1/chat/completions` compatible con OpenAI, por lo que se puede conectar cualquier cliente que hable ese protocolo sin adaptar codigo.
- Asistente de documentos de hasta 40k tokens: el preset admite 40.960 tokens de contexto por peticion, adecuado para resumir o responder preguntas sobre documentos largos en una sola pasada; conviene tener en cuenta que el prefill a 16k-32k cae a 59,1 y 28,9 tok/s respectivamente.
- Evaluacion de runtimes alternativos en GPUs AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm con metodologia detallada (mediana de 3 sesiones, mismo runner y mismos prompts), util para comparar motores de inferencia en Strix Halo.
- Prototipado de despliegues con Lemonade: el flujo `lemonade pull loom-draft/janhq-Jan-v3.5-4B-loom` esta documentado, aunque la model card advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Integracion en pipelines de CI para validacion de kernels: el paquete expone gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) pensados para verificar los kernels generados contra implementaciones de referencia y contra llama.cpp.
- Chat de baja concurrencia en entornos de desarrollo: con 1 peticion concurrente y decodificacion de 68,5 tok/s en prompt corto, encaja en escenarios de un solo usuario o de uso interactivo, no en servicios de alta concurrencia.

## Benchmarks y rendimiento

Mediciones de la model card en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1411` usando el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 68,5 | +1 % | no calculado |
| Decode tok/s, contexto 2k | 61,5 | +1 % | no calculado |
| Decode tok/s, contexto 32k | 26,0 | -7 % | no calculado |
| Prefill tok/s, documento 1k | 665,0 | -69 % | no calculado |
| Prefill tok/s, documento 2k | 401,3 | -81 % | no calculado |
| Prefill tok/s, documento 8k | 121,3 | -93 % | no calculado |
| Prefill tok/s, documento 16k | 59,1 | -96 % | no calculado |
| Prefill tok/s, documento 32k | 28,9 | -97 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no calculado |

Metodologia resumida: mediana de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto); Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margenes dentro de +-3 % se consideran empate. Medicion del 2026-12-17 en runner X2-LA03-S01-D06, Linux, hrx-loom `loom-serve` desde loom-port `c78994a957` (hrx-system `4804a02`). No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un GGUF de 4B en Q4_K_XL y el preset reserva un pool de memoria fijo con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU), unica plataforma medida en la model card; el dispositivo se selecciona con `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; no se mencionan RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/janhq-Jan-v3.5-4B-loom`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 68,5 tok/s de decode en prompt corto, 61,5 tok/s a 2k y 26,0 tok/s a 32k; prefill de 665,0 tok/s en 1k hasta 28,9 tok/s en 32k.
- Latencia: no disponible de forma explicita; la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo de GPU en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/janhq-Jan-v3.5-4B-loom` | 4B (Q4_K_XL) | 40.960 tokens (preset) | 68,5 tok/s decode corto en Strix Halo; prefill hasta 97 % por debajo de llama.cpp | MIT | Hugging Face, runtime Loom en borrador |
| `janhq/Jan-v3.5-4B-gguf` (modelo base) | 4B | no disponible | referencia de calidad para los gates de correccion de Loom | no disponible en esta ficha (el paquete declara MIT) | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF | 4B | 65.536 tokens configurados en el benchmark | mejor prefill que Loom (hasta +97 % en 32k); decode practicamente empatado | no aplica (runtime) | open source, ROCm |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e` y la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde loom-port `c78994a957`.
- Prefill muy penalizado frente a llama.cpp: entre -69 % en documentos de 1k y -97 % en 32k, lo que limita el uso con prompts largos.
- Concurrencia de 1 peticion simultanea: no apto para servicios multiusuario sin escalado horizontal.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card.
- Tool calling y muestreo sin determinar; razonamiento, vision, audio y decodificacion especulativa no aplican.
- Contexto efectivo de 40.960 tokens y salida maxima de 4.096 tokens fijada por el preset.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son los inherentes al modelo base, que no se detalla.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base `janhq/Jan-v3.5-4B-gguf` no se verifica en esta ficha.
- Mediciones realizadas en un unico tipo de runner (AMD DevLab Dispatch Strix Halo, 85 W) y con variacion entre sesiones; los margenes dentro de +-3 % se consideran empate.
- El repositorio ocupa 0,0 GB y no se listan ficheros de pesos en la ficha, por lo que el contenido exacto descargable no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/janhq-Jan-v3.5-4B-loom
- Modelo base: https://huggingface.co/janhq/Jan-v3.5-4B-gguf
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50122780532): https://github.com/loom-fun/loom-port/actions/runs/50122780532
