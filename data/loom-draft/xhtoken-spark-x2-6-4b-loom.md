# loom-draft/XHToken-Spark-X2.6-4B-loom

## Resumen

XHToken-Spark-X2.6-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `XHToken/Spark-X2.6-4B-GGUF`, concretamente la cuantizacion `Spark-X2.6-4B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo sobre GPUs AMD mediante el runtime Loom, integrado en el ecosistema ROCm/hrx-system. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad y rendimiento que empaqueta el mismo GGUF para el motor Loom.

El paquete se genero con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle, y se compila contra ROCm/hrx-system `cffb8e5e85`. Su interes practico es que incluye mediciones reproducibles frente a llama.cpp ROCm en hardware AMD Strix Halo a 85 W: mejoras de entre el 46 % y el 58 % en prefill y de hasta el 14 % en decode con contexto largo, lo que lo convierte en una alternativa a considerar para inferencia local en APUs AMD.

El modelo subyacente es un modelo de 4B parametros en cuantizacion Q4_K_M con una ventana de contexto de 40.960 tokens por peticion, API compatible con OpenAI (`/v1/chat/completions`) y concurrencia de una sola peticion. La licencia declarada es MIT. Se trata de un runtime en estado de borrador: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF; no se detalla en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base, Spark-X2.6-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Spark-X2.6-4B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF o DPO) en la informacion proporcionada. El paquete Loom no modifica los pesos: genera kernels y programas de ejecucion a partir del GGUF original mediante `loom-port`, una herramienta que traduce el grafo del modelo a codigo ejecutable sobre el runtime hrx-system sin usar un LLM en el proceso.

La innovacion tecnica destacable de este artefacto no esta en el modelo sino en el runtime: el paquete incluye un preset de memoria con `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y la opcion `completion_spin_ns=4294967295`, que activa espera activa en las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo. Las mediciones publicadas se hicieron con esa configuracion. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con prefill medido hasta documentos de 32k tokens.
- Limite de salida de 4.096 tokens configurado en el preset (`max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling / function calling: no determinado en la informacion proporcionada.
- Modo de razonamiento o thinking: no determinado.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta medido especificamente en runners DevLab Dispatch Strix Halo a 85 W, con 59,3 tok/s en decode corto y 44,5 tok/s con 32k de contexto, lo que lo hace adecuado para asistentes locales en equipos con esa GPU integrada.
- Procesamiento de documentos largos: el prefill de 2.003 tok/s con prompts de 32k tokens y la ventana de 40.960 tokens permiten resumir o extraer informacion de documentos extensos en una sola peticion sin troceado.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales, con un maximo de 4.096 tokens de salida por respuesta.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia, cifras y enlaces al run de DevLab, por lo que sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF y las mismas prompts.
- Prototipado de pipelines de generacion de texto en un solo hilo: con concurrencia de 1 peticion y 4.096 tokens de salida, encaja en tareas batch secuenciales donde la latencia de prefill domina, como clasificacion o extraccion sobre lotes de documentos.
- Integracion en Lemonade: el comando `lemonade pull loom-draft/XHToken-Spark-X2.6-4B-loom` permite desplegarlo desde el gestor de Lemonade, aunque con la caveat de que la version publicada de hrx-loom 0.3.0 todavia no sirve estos programas y hay que compilar `loom-serve` desde el commit de loom-port.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF, mismo runner y mismas prompts (AMD DevLab Dispatch Strix Halo, limite de 85 W, medido el 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,3 | -2 % |
| Decode tok/s, contexto 2k | 57,5 | +13 % |
| Decode tok/s, contexto 32k | 44,5 | +14 % |
| Prefill tok/s, documento 1k | 2591,0 | +58 % |
| Prefill tok/s, documento 2k | 2609,0 | +52 % |
| Prefill tok/s, documento 8k | 2651,8 | +51 % |
| Prefill tok/s, documento 16k | 2357,5 | +47 % |
| Prefill tok/s, documento 32k | 2003,2 | +46 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: valores medianos de 3 sesiones (mediana de las muestras de cada sesion; 4 muestras para decode_2k, una muestra para el resto). Loom se sirve con el preset del paquete y espera activa; llama.cpp con sus valores por defecto mas `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Roofline no calculada.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de 4B parametros, lo que en la practica ronda los 2,5-3 GB de pesos, aunque la informacion proporcionada no da una cifra de VRAM.
- GPU objetivo: AMD Strix Halo (APU con GPU integrada), unica plataforma medida en la model card.
- GPU recomendadas: no se listan A100, H100 ni RTX; el runtime Loom se compila contra ROCm/hrx-system y el dispositivo usado en las pruebas es `amdgpu://`.
- Cabe en GPU de consumo: no disponible (no se reportan pruebas en GPUs de escritorio).
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade con `lemonade pull`. Para estos programas concretos hace falta compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 publicado no los sirve.
- Latencia y throughput: 59,3 tok/s en decode corto, 57,5 tok/s a 2k, 44,5 tok/s a 32k; prefill entre 2.003 y 2.651 tok/s segun longitud del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

| Aspecto | XHToken-Spark-X2.6-4B-loom | XHToken/Spark-X2.6-4B-GGUF | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Tipo | Paquete Loom (`.loom` + `model.json`) | Checkpoint GGUF Q4_K_M | Motor de inferencia |
| Parametros | 4B | 4B | 4B |
| Contexto | 40.960 tokens por peticion | no disponible | 65.536 configurado en la comparativa (`-c 65536`) |
| Decode corto (Strix Halo) | 59,3 tok/s | no disponible | 60,5 tok/s aprox. (-2 % frente a Loom) |
| Prefill 8k (Strix Halo) | 2651,8 tok/s | no disponible | ~1.756 tok/s (+51 % para Loom) |
| Licencia | MIT | MIT (heredada) | no aplica |
| Disponibilidad | Hugging Face, runtime en estado de borrador | Hugging Face | ampliamente disponible |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la model card, por lo que no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Una sola peticion concurrente: la concurrencia esta limitada a 1, lo que descarta cargas con varios usuarios simultaneos.
- Salida maxima de 4.096 tokens en el preset, inferior a la ventana de contexto de 40.960 tokens.
- Sin decodificacion especulativa: no hay MTP head en el GGUF ni drafter publicado para este modelo.
- Tool calling, razonamiento y muestreo: no determinados en la informacion proporcionada; no deben asumirse en produccion.
- Idiomas soportados: no disponibles; no hay informacion sobre cobertura multilingue.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada. Al tratarse de un modelo de 4B en cuantizacion Q4_K_M, la cuantizacion introduce perdida adicional de precision respecto al modelo original, aunque no se cuantifica.
- Plataforma: solo hay mediciones en AMD Strix Halo; el comportamiento en otras GPUs AMD o en NVIDIA no esta documentado.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar por separado.

## Enlaces

- [loom-draft/XHToken-Spark-X2.6-4B-loom en Hugging Face](https://huggingface.co/loom-draft/XHToken-Spark-X2.6-4B-loom)
- [XHToken/Spark-X2.6-4B-GGUF (modelo base)](https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF)
- [ROCm/hrx-system](https://github.com/ROCm/hrx-system)
- [loom-port](https://github.com/loom-fun/loom-port)
- [Commit de loom-port usado para generar el paquete](https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f)
- [Web del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
- [Lemonade](https://lemonade-server.ai/docs/guide/install/)
- [Run de DevLab Dispatch con las mediciones](https://github.com/loom-fun/loom-port/actions/runs/50683308035)
