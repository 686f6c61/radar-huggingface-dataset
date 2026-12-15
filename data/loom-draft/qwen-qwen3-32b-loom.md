# loom-draft/Qwen-Qwen3-32B-loom

## Resumen

Qwen-Qwen3-32B-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar Qwen/Qwen3-32B-GGUF, concretamente la cuantización `Qwen3-32B-Q4_K_M.gguf`. Lo publica el usuario loom-draft y ha sido generado con la herramienta loom-port, que produce los programas sin intervención de un LLM en el bucle. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los originales de Qwen3-32B en Q4_K_M, empaquetados para el runtime Loom sobre AMD ROCm (hrx-system).

El propósito del paquete es servir Qwen3-32B en GPUs AMD mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque permite ejecutar un modelo de 32B en hardware AMD de consumo/estación de trabajo (el objetivo declarado es Strix Halo, gfx1151) sin depender de llama.cpp, aunque el propio autor advierte de que es un runtime en borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas y hay que compilar `loom-serve` desde un commit concreto de loom-port.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0.0 GB, y fue creado el 15 de diciembre de 2026. La información disponible sobre el modelo subyacente (Qwen3-32B) es limitada en esta ficha; los datos de arquitectura y entrenamiento de Qwen3-32B no se detallan en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-32B; la card no detalla la arquitectura) |
| Parametros totales | 32B (según el nombre del modelo base Qwen3-32B; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-32B-Q4_K_M.gguf) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: reutiliza el checkpoint GGUF Qwen/Qwen3-32B-GGUF en cuantización Q4_K_M, fijado en el commit `938a743`. Los programas `.loom` se generan con loom-port (commit `40c6eb6cf9`), compilado contra ROCm/hrx-system (commit `4804a0259e`) con backports del runtime de loom-port. La generación es puramente de herramientas: el autor indica explícitamente que no hay un LLM en el bucle.

La model card no describe la arquitectura interna de Qwen3-32B (tipo de transformer, número de capas, atención, datos de entrenamiento, tokens vistos, RLHF/DPO, etc.). Toda esa información queda como "no disponible" en esta ficha. La innovación técnica del paquete es de despliegue, no de modelado: empaquetado de kernels generados para AMD ROCm, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la card.
- Razonamiento / thinking: estado "no determinado" en la card (la card menciona "thinking", pero no confirma soporte).
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat en GPU AMD: desplegar Qwen3-32B en cuantización Q4_K_M con `loom-serve` exponiendo `/v1/chat/completions`, útil para entornos donde no se quiere depender de llama.cpp y se dispone de hardware ROCm (por ejemplo, Strix Halo gfx1151).
- Integración con Lemonade: el paquete está pensado para `lemonade pull loom-draft/Qwen-Qwen3-32B-loom`, de modo que aplicaciones que ya hablan con la API de Lemonade puedan consumir el modelo sin cambios de código.
- Procesado de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede analizar contratos, informes o documentación técnica extensa en una sola pasada, siempre que se respete el límite de 4.096 tokens de salida.
- Evaluación de runtimes alternativos: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF; es útil para ingenieros que validan backends de inferencia.
- Prototipado de asistentes conversacionales en estación de trabajo: al ser un modelo de 32B en Q4_K_M, cabe en GPUs de gama alta con memoria unificada o VRAM suficiente, lo que permite probar asistentes multi-turno localmente sin servicios en la nube.
- Investigación en cuantización y fidelidad numérica: la puerta `kl` compara las probabilidades de siguiente palabra de Loom con la matemática exacta del modelo (ejecución f32 del mismo GGUF), lo que sirve para estudiar el impacto de Q4_K_M en la distribución de salida.
- Despliegue de un solo usuario en hardware de consumo: con concurrencia de 1 petición y pool de memoria fijo, encaja en escenarios de uso personal o de demostración donde no se requiere escalado horizontal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavía" y que todas las puertas de corrección aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de 32B en Q4_K_M, la estimación habitual ronda los 18-20 GB de pesos, más overhead de contexto; la card no confirma cifras.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible. El paquete está orientado a AMD ROCm (hrx-system); no se mencionan NVIDIA ni Apple.
- ¿Cabe en GPU de consumo? El autor apunta a Strix Halo (APU de AMD con memoria unificada), no a GPUs de consumo discretas. No hay confirmación para RTX 4090 u otras.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-32B-loom`). La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).
- Nota de configuración: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU); las mediciones de rendimiento de la card usan ese ajuste. `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos ni datos de rendimiento propios que permitan establecer una comparación cuantitativa. Como referencia estructural, el paquete se posiciona frente a la ejecución del mismo GGUF con llama.cpp (el autor menciona comparaciones de corrección y rendimiento contra llama.cpp), pero no se ofrecen cifras.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `40c6eb6cf9`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Rendimiento no verificado: las mediciones en Strix Halo no se han vuelto a medir; no hay evidencia de throughput ni latencia.
- Puertas de corrección sin evidencia: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".
- Tool calling, razonamiento/thinking y muestreo: estado "no determinado"; no se debe asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea.
- Límite de salida de 4.096 tokens por petición.
- Licencia MIT declarada en la card; el modelo base Qwen3-32B tiene su propia licencia, que no se detalla en la información proporcionada y conviene verificar antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible (no hay evaluación publicada en la información proporcionada).
- Idiomas soportados: no disponible.
- Repositorio con 0 descargas y 0 likes, tamaño de 0.0 GB: paquete recién creado y sin validación comunitaria.
- Dependencia de hardware AMD ROCm; no hay soporte declarado para otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-32B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-32B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
