# loom-draft/LiquidAI-LFM2.5-350M-loom

## Resumen

LiquidAI-LFM2.5-350M-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-350M-GGUF`, concretamente el fichero `LFM2.5-350M-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es una conversión de formato orientada a ejecutar el modelo base de LiquidAI sobre GPUs AMD mediante el runtime `hrx-system` / `loom-serve`.

El modelo subyacente pertenece a la familia LFM2.5 de LiquidAI, con 350 millones de parámetros en una única cuantización Q4_K_M. El paquete está pensado para hardware AMD Strix Halo (APUs con memoria unificada) y expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es acotada pero concreta: demuestra la viabilidad de servir modelos pequeños en GPUs AMD con un runtime alternativo a llama.cpp, con velocidades de decodificación comparables (+2 % en contexto corto y 2k, -1 % en 32k) aunque con un prefill notablemente más lento (-34 % a -94 % según longitud del documento). Es un artefacto en estado de borrador ("draft runtime"), no una versión estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; el paquete es un contenedor Loom de un GGUF) |
| Parametros totales | 350M (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LFM2.5-350M en la documentación proporcionada. El paquete Loom no modifica el checkpoint GGUF: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF original sin intervención de un LLM en el bucle de generación. No hay datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del paquete no está en el modelo sino en el runtime: se compila contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports propios de `loom-port`, y requiere compilar `loom-serve` desde ese mismo commit porque la versión publicada `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo. El rendimiento medido usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no aplica.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición.
- Máximo de 4.096 tokens de salida (valor `max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la documentación.
- Razonamiento / modo thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Chat local en APU AMD Strix Halo: el paquete está optimizado para ejecutarse en GPUs AMD con memoria unificada mediante `loom-serve`, con 538,8 tok/s de decodificación en contexto corto, lo que permite asistentes conversacionales interactivos sin GPU dedicada.
- Procesamiento de documentos de hasta 32k tokens: la ventana de 40.960 tokens admite resúmenes o preguntas sobre documentos largos, aunque el prefill cae a 738 tok/s en 32k, por lo que conviene reservarlo a tareas de una sola pasada.
- Evaluación de runtimes alternativos: útil para comparar `hrx-loom` frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con métricas de decodificación y prefill documentadas.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes (SDKs de OpenAI, frameworks de agentes) cambiando solo la URL base.
- Inferencia de bajo consumo en el límite de 85 W: las mediciones se hicieron con límite de potencia de 85 W en runners DevLab Dispatch, escenario típico de equipos compactos.
- Tareas de generación corta y alta velocidad: con 4.096 tokens de salida máxima y 538 tok/s de decodificación, es adecuado para autocompletado, clasificación o respuestas breves en local.

## Benchmarks y rendimiento

Mediciones del paquete frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner (AMD DevLab Dispatch Strix Halo, límite 85 W) y mismos prompts. Mediana de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 538,8 | +2 % |
| Decode tok/s, contexto 2k | 494,2 | +2 % |
| Decode tok/s, contexto 32k | 241,7 | -1 % |
| Prefill tok/s, documento 1k | 15.152,7 | -34 % |
| Prefill tok/s, documento 2k | 10.681,3 | -54 % |
| Prefill tok/s, documento 8k | 3.592,7 | -84 % |
| Prefill tok/s, documento 16k | 1.687,0 | -91 % |
| Prefill tok/s, documento 32k | 738,0 | -94 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 350M parámetros en Q4_K_M el peso ronda el orden de unos pocos cientos de MB, pero la model card no da la cifra.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (equipo X2-LA03-S03-D06).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system.
- Cabe en GPU de consumo: sí, en APUs AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`) o Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-350M-loom`), con la salvedad de que la versión publicada `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo.
- Latencia y throughput: ver tabla de benchmarks; 538,8 tok/s de decode en contexto corto y 15.152,7 tok/s de prefill en documento de 1k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-350M-loom (este) | 350M | 40.960 | Decode 538,8 tok/s (Strix Halo, Q4_K_M) | MIT | Paquete Loom en HF; runtime en borrador |
| LiquidAI/LFM2.5-350M-GGUF | 350M | no disponible | Referencia de comparación en las mediciones | MIT (según este paquete) | GGUF en HF |
| llama.cpp ROCm (b1412) sobre el mismo GGUF | 350M | 65.536 (`-c 65536`) | Base de comparación; Loom +2 % en decode corto, -34 % a -94 % en prefill | MIT (llama.cpp) | Runtime estable |

No se dispone de datos de otros modelos de 350M comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port 85a695125d` contra `ROCm/hrx-system cffb8e5e85`; `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantía publicada de equivalencia numérica con llama.cpp.
- Prefill muy inferior a llama.cpp en documentos largos (-34 % a -94 %), lo que penaliza cargas con prompts extensos.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling y muestreo no determinados; no apto para pipelines que dependan de function calling sin validación previa.
- Sin soporte de imagen, audio, razonamiento ni decodificación especulativa.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia MIT según la model card, pero el modelo base es de LiquidAI y conviene verificar los términos del repositorio original antes de uso comercial.
- Riesgo de alucinación no evaluado en la documentación; con 350M parámetros es esperable una fiabilidad limitada en tareas de razonamiento.
- Las mediciones se hicieron con espera activa de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en GPU; sin ese ajuste el rendimiento puede variar.
- Los runners DevLab cambian entre sesiones, por lo que los márgenes dentro de ±3 % se consideran empate.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-350M-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50576629543
