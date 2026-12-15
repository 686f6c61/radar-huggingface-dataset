# loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue del runtime Loom (formato `.loom`) que empaqueta el checkpoint GGUF cuantizado `Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, publicado por el usuario `azukivc`. El paquete lo genera automáticamente la herramienta `loom-port` a partir del GGUF original, sin intervención de ningún LLM en el proceso, y lo publica `loom-draft` bajo licencia MIT.

El objetivo es ejecutar ese checkpoint en GPUs AMD mediante `loom-serve` y el ecosistema ROCm/hrx-system, con una API compatible con OpenAI en `/v1/chat/completions`. El paquete incluye los programas `.loom` generados, los pesos en `weights.loom`, el tokenizador y la configuración `llm_config.json`.

Es relevante ahora porque el autor lo marca explícitamente como **runtime en borrador**: los programas se generaron contra una revisión concreta de ROCm/hrx-system y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. Además, el repositorio ocupa 0.0 GB y no tiene descargas ni likes, lo que sugiere que el artefacto no está verificado ni validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la información; el modelo base es un Qwen3.8 de 27B según la nomenclatura del checkpoint) |
| Parametros totales | 27B (según el nombre del checkpoint `Qwen3.8-27B-Uncensored`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` generado desde ese GGUF |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` (`weights.loom`, `program/*.loom`) |
| Modelo base | azukivc/Qwen3.8-27B-Uncensored-GGUF @ `057fb97` |
| Generador del paquete | loom-port `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del checkpoint base más allá de su nombre (`Qwen3.8-27B-Uncensored`) y de que se distribuye como GGUF cuantizado Q4_K_M. Tampoco hay datos sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento. El sufijo "Uncensored" indica que el checkpoint base ha sido modificado para retirar restricciones de contenido, pero no se documenta el procedimiento.

Lo que sí describe la tarjeta es la capa de ejecución: `loom-port` traduce el GGUF a programas Loom (`.loom`) compilados para el backend ROCm/hrx-system, con kernels generados y verificables mediante las puertas de corrección de `loom-benchmark`. El runtime admite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). No hay decodificación especulativa (marcada como no aplicable) ni se ha determinado el soporte de razonamiento o tool calling.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Concurrencia limitada a una petición simultánea.
- Salida máxima de 4.096 tokens por preset.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado (el gate `agent_think_off` existe pero no tiene mediciones registradas).
- Esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Servicio local de chat en GPU AMD**: desplegar el modelo con `loom-serve` sobre una GPU AMD (por ejemplo, Strix Halo / gfx1151) y exponer un endpoint compatible con OpenAI para aplicaciones internas que ya consumen la API de OpenAI. Adecuado si el entorno es exclusivamente AMD y se acepta el estado de borrador del runtime.
- **Procesamiento de documentos largos**: con 40.960 tokens de contexto por petición, el modelo puede resumir o extraer información de documentos extensos en una sola pasada, sin troceado agresivo.
- **Integración con Lemonade**: el paquete se puede traer con `lemonade pull loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom`, lo que facilita su uso en flujos que ya gestionan modelos locales con Lemonade (sujeto a que la versión de hrx-loom incluya la revisión necesaria).
- **Prototipado e investigación sobre runtimes alternativos**: útil para evaluar el rendimiento y la corrección de Loom frente a llama.cpp sobre el mismo GGUF, con las puertas `golden`, `compare`, `kl` y `consistency` como criterios de validación.
- **Generación de texto sin filtros de contenido**: el checkpoint "Uncensored" está pensado para escenarios donde se requiere menor rechazo de peticiones; debe usarse con controles de seguridad propios en producción.
- **Evaluación de cuantización Q4_K_M en hardware de consumo**: el tamaño de 27B en Q4_K_M permite probar el modelo en equipos con memoria unificada o VRAM moderada, comparando calidad frente a cuantizaciones mayores.
- **Despliegue en entornos air-gapped**: el paquete incluye tokenizador, configuración y pesos en un único repositorio, lo que simplifica la distribución a máquinas sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) **no se han vuelto a medir**, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay evidencia registrada de ninguna puerta.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información. Un modelo de 27B en Q4_K_M requiere aproximadamente 15-17 GB de pesos, pero el repositorio no publica cifras de memoria del runtime.
- **GPU objetivo**: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) es la plataforma mencionada en la tarjeta; el dispositivo se selecciona con `--device=amdgpu://...`.
- **GPU recomendadas**: no disponibles. No se mencionan A100, H100 ni RTX 4090; el backend es ROCm/amdgpu, no CUDA.
- **Consumer GPU**: no se confirma compatibilidad con GPUs de consumo; el único hardware referenciado es un APU AMD de gama alta con memoria unificada.
- **Opciones de despliegue**: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`) y `loom-fetch` para descargar el paquete. Se advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con Bazel.
- **Latencia y throughput**: no disponibles; las mediciones no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom | 27B | 40.960 tokens | `.loom` sobre loom-serve (AMD) | MIT | Borrador, 0 descargas |
| azukivc/Qwen3.8-27B-Uncensored-GGUF | 27B | No disponible | GGUF (llama.cpp y otros) | No disponible en la información | Checkpoint de origen |
| Qwen3.8-27B (upstream, si existe) | 27B | No disponible | No disponible | No disponible | No verificado en la información |

No se dispone de datos de rendimiento para comparar ninguno de los tres, por lo que la comparativa se limita a formato, licencia y estado de publicación.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas se generaron contra una revisión no publicada de ROCm/hrx-system; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit indicado.
- **Sin validación registrada**: ninguna puerta de corrección tiene mediciones; no hay evidencia de que la salida coincida con la de llama.cpp.
- **Sin mediciones de rendimiento**: los datos frente a llama.cpp en Strix Halo no se han vuelto a medir.
- **Repositorio vacío o incompleto**: tamaño de 0.0 GB, 0 descargas y 0 likes; conviene verificar que los archivos `weights.loom` y `program/*.loom` estén realmente presentes antes de usarlo.
- **Concurrencia de 1**: no apto para cargas con múltiples usuarios simultáneos sin replicación.
- **Sin visión en Loom**: el modelo upstream soporta imagen, pero el runtime Loom no.
- **Tool calling y razonamiento sin determinar**: no se debe asumir soporte en producción.
- **Modelo "Uncensored"**: el checkpoint base ha sido modificado para reducir restricciones de contenido; requiere filtros y políticas de uso propias.
- **Sesgos y alucinaciones**: no documentados; al tratarse de un fine-tune sin tarjeta técnica detallada, el riesgo de alucinación y sesgo no está evaluado.
- **Idiomas**: no se especifican idiomas soportados.
- **Licencia MIT**: permite uso comercial, pero la licencia del checkpoint base (`azukivc/Qwen3.8-27B-Uncensored-GGUF`) no se detalla en la información disponible y podría imponer condiciones adicionales.
- **Enlaces de búsqueda no relacionados**: los resultados web devueltos corresponden a Loom (la herramienta de grabación de vídeo) y a la marca textil Loom, no al runtime Loom de este repositorio; no aportan información técnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom
- Checkpoint base: https://huggingface.co/azukivc/Qwen3.8-27B-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Resultados de búsqueda no relacionados (Loom vídeo): https://www.loom.com/ y https://www.atlassian.com/software/loom
- Resultados de búsqueda no relacionados (marca textil Loom): https://www.loom.fr/
