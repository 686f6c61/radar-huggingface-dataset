# loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf` de bartowski, que a su vez es una cuantizacion del modelo Qwen2.5-Coder-7B-Instruct de Alibaba. No es un modelo nuevo ni un fine-tune: los pesos subyacentes son los del Qwen2.5-Coder-7B-Instruct original, sin modificar, empaquetados para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), con foco en el acelerador Strix Halo.

El valor del paquete es de infraestructura: permite servir el modelo con `loom-serve` o con Lemonade mediante una API compatible con OpenAI (`/v1/chat/completions`), con un preset de ejecucion ajustado para Strix Halo (ventana de 32 768 tokens, `max_tokens` de 4096 y una unica peticion concurrente). La model card publica mediciones de rendimiento frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con ventajas de entre el 2 % y el 30 % segun la metrica.

Es relevante ahora porque documenta una alternativa de runtime para inferencia local en GPUs AMD de memoria unificada, un nicho donde las opciones maduras son escasas. El paquete se publica como borrador: requiere una revision concreta de `hrx-loom` que todavia no esta en la release 0.3.0, y las pruebas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct es un transformer decoder-only; el paquete es un artefacto de despliegue Loom sobre GGUF) |
| Parametros totales | 7B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens por peticion (preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | bartowski/Qwen2.5-Coder-7B-Instruct-GGUF |
| Salida maxima | 4096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom / loom-serve (revision de loom-port `85a695125d`, hrx-system `cffb8e5e85`) |
| Hardware objetivo | AMD Strix Halo (ROCm) |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento ni cambios en los pesos: toma el GGUF `Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf` de bartowski y lo traduce a programas `.loom` mediante `loom-port` (commit `85a695125d`), un generador que, segun la model card, opera sin LLM en el bucle. El artefacto resultante se ejecuta sobre ROCm/hrx-system con backports de runtime de loom-port. No se documentan en la informacion disponible datos de entrenamiento, composicion del dataset, numero de tokens ni si el modelo base recibio RLHF o DPO; esos detalles corresponden a la model card original de Qwen2.5-Coder-7B-Instruct, no a este repositorio.

La innovacion tecnica del paquete es el preset de ejecucion para Strix Halo: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecimiento elastico). Las mediciones publicadas usan esa configuracion. La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-7B-Instruct (capacidades de razonamiento, matematicas y codigo segun el modelo original; no se detallan en la informacion disponible).
- Servidor con API compatible con OpenAI en `/v1/chat/completions`.
- Ventana de contexto de 32 768 tokens por peticion y hasta 4096 tokens de salida.
- Tool calling: estado "not determined" en la model card; no confirmado.
- Muestreo: estado "not determined"; no confirmado.
- Razonamiento o modo thinking: no aplica.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre GPUs AMD: servir el modelo con `loom-serve` o Lemonade y exponer `/v1/chat/completions` para que editores y plugins compatibles con OpenAI completen, expliquen y refactoricen codigo sin salir de la maquina, aprovechando la ventana de 32 768 tokens para ficheros y contextos de repositorio medianos.
- Procesamiento de documentos largos en un solo paso: los 32 768 tokens de contexto permiten pasar ficheros tecnicos completos (contratos, documentacion, logs) y pedir extraccion o resumen; el prefill medido de 1170 tok/s a 32k indica que el coste de entrada es manejable en Strix Halo.
- Evaluacion de runtimes de inferencia en AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, util para equipos que comparan motores de ejecucion en hardware AMD antes de fijar una plataforma.
- Prototipado de pipelines de agentes y tool calling: aunque el soporte de tool calling figura como no determinado, la API OpenAI permite integrar el modelo en frameworks que hablan ese protocolo; conviene validar el comportamiento de llamadas a herramientas antes de llevarlo a produccion.
- Entornos de desarrollo con memoria unificada: Strix Halo comparte memoria entre CPU y GPU, de modo que el Q4_K_M (unos 4-5 GB de pesos) deja margen para el sistema y otros procesos; el preset de pool fijo evita picos de reserva durante la ejecucion.
- Banco de pruebas de cuantizacion y calidad: al ser un empaquetado del GGUF sin modificar, sirve para comparar la salida de Loom frente a llama.cpp con el mismo checkpoint y detectar divergencias numericas en kernels generados.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (Loom con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`). Valores medianos de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 47,9 | +2 % |
| Decode, contexto 2k | 45,9 | +4 % |
| Decode, contexto 32k | 28,5 | +30 % |
| Prefill, documento 1k | 1743,3 | +22 % |
| Prefill, documento 2k | 1752,9 | +23 % |
| Prefill, documento 8k | 1564,6 | +19 % |
| Prefill, documento 16k | 1413,0 | +21 % |
| Prefill, documento 32k | 1170,4 | +24 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". El techo roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-5 GB para los pesos Q4_K_M, mas memoria para el contexto (32 768 tokens) y el pool fijo del preset; cifra exacta no disponible.
- GPU objetivo: AMD Strix Halo (memoria unificada). Las mediciones se tomaron en runners AMD DevLab Dispatch a 85 W.
- Otras GPUs: no disponible; el paquete esta construido contra ROCm/hrx-system y no se documenta compatibilidad con NVIDIA.
- GPU de consumo: el modelo cabe en GPUs de consumo con 8 GB o mas en teoria, pero no hay datos de ejecucion del paquete Loom fuera de Strix Halo.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0` o compilacion desde el commit de loom-port) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom`). La release publicada hrx-loom 0.3.0 y Lemonade no sirven estos programas todavia; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 47,9 tok/s en decode con prompt corto, 28,5 tok/s a 32k de contexto y 1170-1753 tok/s en prefill segun longitud del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwen2.5-Coder-7B-Instruct-loom | 7B | 32 768 | `.loom` / loom-serve, Lemonade | MIT | Paquete de despliegue para AMD Strix Halo; requisitos de revision de runtime |
| bartowski/Qwen2.5-Coder-7B-Instruct-GGUF | 7B | segun runtime | GGUF / llama.cpp, Ollama | MIT | Mismo checkpoint base, ecosistema mas maduro |
| Qwen2.5-Coder-7B-Instruct (original) | 7B | 32 768 (modelo base) | safetensors / vLLM, TGI | no disponible en esta informacion | Modelo de referencia de Alibaba |

La comparativa se limita a variantes del mismo modelo base: la informacion disponible no incluye metricas de calidad que permitan comparar con otros modelos de 7B de codigo.

## Limitaciones y advertencias

- Paquete en estado de borrador: requiere una revision concreta de hrx-loom (`85a695125d`) que no esta en la release 0.3.0; la release publicada y Lemonade no pueden servir estos programas sin compilar.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen sin evidencia; no hay garantia publicada de que la salida coincida con la de llama.cpp token a token.
- Tool calling y muestreo sin determinar: no se ha confirmado su funcionamiento en el runtime.
- Concurrencia limitada a 1 peticion; el benchmark de 4 streams no se midio.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo.
- Rendimiento medido solo en Strix Halo a 85 W y con espera activa en GPU, que consume CPU mientras hay trabajo en vuelo; en otros entornos las cifras pueden diferir.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los del modelo base Qwen2.5-Coder-7B-Instruct.
- Licencia MIT en el paquete; las condiciones del modelo base deben verificarse en su repositorio original.
- Idiomas soportados no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF
- Loom ecosystem website: https://loom-fun.github.io/loom-dev/
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50536853658): https://github.com/loom-fun/loom-port/actions/runs/50536853658
