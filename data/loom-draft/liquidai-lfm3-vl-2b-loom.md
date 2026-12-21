# loom-draft/LiquidAI-LFM3-VL-2B-loom

## Resumen

LFM3-VL-2B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM3-VL-2B-GGUF`, en su variante cuantizada `LFM3-VL-2B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una conversión de formato producida con la herramienta `loom-port` (sin LLM en el bucle) para el runtime Loom de AMD, orientado a GPUs Strix Halo (APU Ryzen AI Max).

El modelo subyacente es LFM3-VL-2B de LiquidAI, un modelo multimodal de 2.000 millones de parámetros con capacidad de visión en su versión original. La aportación de este repositorio es exclusivamente de infraestructura: permite servir el GGUF con `loom-serve` o con Lemonade mediante una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Es relevante ahora porque documenta una comparativa medida frente a llama.cpp ROCm en hardware Strix Halo a 85 W: Loom alcanza 150,4 tok/s en decodificación con prompt corto (+6 % frente al mejor llama.cpp) y 5.886,7 tok/s en prefill de 1k tokens (+12 %), aunque pierde terreno en prefill de documentos largos (hasta -73 % en 32k). El paquete se publica como runtime en borrador y no está validado por las puertas de corrección del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM3-VL-2B; no se detalla en la informacion proporcionada) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Modelo base | LiquidAI/LFM3-VL-2B-GGUF |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni el proceso de alineacion (RLHF/DPO) del modelo base LFM3-VL-2B en la informacion proporcionada. Lo unico documentado es que el checkpoint GGUF se usa sin modificar y que el paquete Loom se genera con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: Loom compila kernels especificos para la GPU AMD Strix Halo y expone el modelo mediante `loom-serve`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Capacidad de vision: el modelo base la tiene, pero Loom no la soporta (imagen de entrada marcada como no soportada).
- Tool calling / function calling: no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: no determinado.
- Sampling: no determinado.
- Concurrencia limitada a 1 peticion simultanea.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Audio: no aplicable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone una API compatible con OpenAI, por lo que cualquier cliente existente puede conectarse sin cambios de codigo; el limite de 1 peticion concurrente lo hace apto para uso personal o de un unico usuario.
- Procesamiento de documentos largos de hasta 40.960 tokens: el contexto por peticion permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos completos en una sola llamada, aunque el rendimiento de prefill cae de forma notable por encima de 8k tokens (1.061 tok/s en 32k frente a 5.886 tok/s en 1k).
- Evaluacion de rendimiento de runtimes en hardware AMD: el repositorio incluye una metodologia reproducible (mediana de 6 sesiones, mismo runner DevLab, mismos prompts) que sirve para comparar Loom frente a llama.cpp ROCm y Vulkan en condiciones controladas a 85 W.
- Integracion en pipelines de CI/CD para pruebas de inferencia: el paquete se puede descargar con `loom-fetch` y arrancar con `loom-serve` en un paso de job, lo que permite validar regresiones de latencia o de salida en runners con GPU AMD.
- Chat de bajo consumo en portatiles o mini-PC con Strix Halo: el modelo de 2B en Q4_K_M y los 150,4 tok/s de decodificacion en prompt corto permiten respuestas interactivas dentro de un presupuesto de 85 W.
- Base para portar otros GGUF al ecosistema Loom: el flujo `loom-port` documentado aqui (generacion de programas `.loom` y `model.json` a partir de un GGUF) sirve como referencia para empaquetar checkpoints adicionales con la misma licencia MIT.
- Prototipado de aplicaciones con API OpenAI local: al mantener el esquema `/v1/chat/completions`, se puede desarrollar contra el modelo en local y migrar despues a un endpoint remoto cambiando solo la URL base.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D06), Linux, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 150,4 | +6 % |
| Decode tok/s, contexto 2k | 146,8 | +13 % |
| Decode tok/s, contexto 32k | 113,5 | +7 % |
| Prefill tok/s, documento 1k | 5.886,7 | +12 % |
| Prefill tok/s, documento 2k | 5.035,5 | +3 % |
| Prefill tok/s, documento 8k | 3.101,8 | -35 % |
| Prefill tok/s, documento 16k | 1.911,5 | -57 % |
| Prefill tok/s, documento 32k | 1.061,0 | -73 % |
| 4 streams, decode agregado tok/s | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del proyecto (`kernel_tests`, `golden`, `compare`, `kl`) figuran todas como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un modelo de 2B en cuantizacion Q4_K_M, por lo que el peso de los pesos ronda los 1,5-2 GB, a lo que hay que sumar la cache KV para hasta 40.960 tokens de contexto.
- GPU objetivo: AMD Strix Halo (APU Ryzen AI Max), unica plataforma sobre la que se han publicado mediciones.
- GPU recomendadas: no se documentan otras; el runtime Loom se compila contra ROCm/hrx-system y el paquete se sirve con `--device=amdgpu://`.
- Compatibilidad con GPU de consumo: no disponible; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la version publicada 0.3.0 no puede servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/LiquidAI-LFM3-VL-2B-loom`).
- Latencia y throughput: 150,4 tok/s de decodificacion en prompt corto, 113,5 tok/s en contexto de 32k, y prefill entre 5.886,7 tok/s (1k) y 1.061,0 tok/s (32k), medidos a 85 W con espera activa de GPU.
- Requisito de memoria: `--pool_backing=fixed` reserva el pool completo al arrancar, lo que incrementa la memoria comprometida frente al crecimiento elastico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|---|
| LiquidAI-LFM3-VL-2B-loom (este) | 2B | 40.960 | No en Loom (si en el base) | MIT | `.loom` + GGUF Q4_K_M, Loom / Lemonade | 150,4 tok/s decode (Strix Halo, 85 W) |
| LiquidAI/LFM3-VL-2B-GGUF (base) | 2B | no disponible | Si | MIT | GGUF, llama.cpp / otros | no disponible en la informacion proporcionada |
| llama.cpp ROCm b1412 con el mismo GGUF | 2B | 65.536 (argumento `-c 65536`) | no disponible | MIT (del modelo) | GGUF, llama.cpp | Referencia de la comparativa: Loom le supera un 6-13 % en decode y pierde hasta un 73 % en prefill de 32k |

No se dispone de datos de otros modelos de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay validacion publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Capacidad de vision no disponible en Loom: el modelo base es multimodal, pero el runtime no soporta entrada de imagen.
- Concurrencia de 1 peticion: no es adecuado para servir a varios usuarios simultaneos sin escalado horizontal.
- Prefill degradado en contextos largos: frente a llama.cpp, Loom pierde entre un 35 % y un 73 % en documentos de 8k a 32k tokens, lo que penaliza cargas de trabajo con prompts muy largos.
- Tool calling, razonamiento y sampling sin determinar: no se documenta su funcionamiento, por lo que no deben asumirse en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion del modelo base en la informacion proporcionada.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue concreto.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar antes de desplegar.
- Mediciones ligadas a hardware concreto: los datos de rendimiento provienen de runners Strix Halo a 85 W y no son extrapolables a otras GPU.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los artefactos pueden no estar completos o que el tamano se reporta de forma agregada; conviene verificar los ficheros antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM3-VL-2B-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50577735160): https://github.com/loom-fun/loom-port/actions/runs/50577735160
