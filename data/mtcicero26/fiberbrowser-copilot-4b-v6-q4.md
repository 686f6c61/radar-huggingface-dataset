# mtcicero26/fiberbrowser-copilot-4b-v6-q4

## Resumen

FiberBrowser Copilot 4B v6 q4 es un modelo de lenguaje especializado en asistencia dentro de un navegador genómico local. Lo desarrolla el usuario mtcicero26 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, al que se ha aplicado un ajuste fino mediante LoRA, fusión de pesos y cuantización de 4 bits en formato MLX. El modelo resuelve la necesidad de un copilot privado y ejecutado en dispositivo para FiberBrowser 3.2+, una aplicación de escritorio para genómica de molécula única.

El modelo opera en dos modos: "Guide me" (`teach`), que ofrece instrucciones paso a paso sobre la interfaz, y "Run actions" (`act`), que genera planes de acción estructurados en JSON. Está pensado para Macs con Apple Silicon, con un requisito recomendado de 12 GB de memoria unificada y un mínimo de 6 GB. Su relevancia radica en combinar function calling y salida estructurada con un dominio muy específico (fiber-seq, daf-seq, navegación genómica), todo ello con licencia Apache 2.0 y ejecución local sin envío de datos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste LoRA fusionado y cuantizado a 4 bits |
| Parametros totales | 4.0B (tier `light`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX `q4`, ~2.2 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.0B parametros. Sobre esa base se realizo un ajuste fino supervisado mediante LoRA en Apple Silicon usando MLX, seguido de la fusion de los pesos LoRA en el modelo base y una cuantizacion posterior a 4 bits. La perdida de validacion reportada tras el entrenamiento es `val_loss = 0.698`.

El corpus de entrenamiento es el conjunto dual-mode de FiberBrowser 3.2 (`teach` + `act`), que cubre navegacion, escaneo de picos, agrupamiento ordinal de picos y TSS en multiples pasos, pop-outs, checkpoints, modos de rendimiento, flujos del Feature hub, solapamientos de motivos, cuantificacion y guia de interfaz. Cada plan de accion generado se valida en FiberBrowser antes de ejecutarse: se rechazan coordenadas mal formadas, rutas de API no seguras y nombres de genes desconocidos.

## Capacidades

- Generacion de texto conversacional orientada a asistencia dentro de la interfaz de FiberBrowser.
- Modo `teach` ("Guide me"): instrucciones paso a paso sobre la UI.
- Modo `act` ("Run actions"): generacion de planes de accion en JSON estructurado.
- Function calling y salida estructurada (structured output).
- Razonamiento multi-paso para tareas de navegacion y analisis genomico (escaneo de picos, agrupamiento de TSS, solapamientos de motivos).
- Soporte de flujos de trabajo especificos: pop-outs, checkpoints, modos de rendimiento, Feature hub, cuantificacion.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente de navegacion genomica en escritorio: el modelo guia al usuario paso a paso por la interfaz de FiberBrowser en modo `teach`, reduciendo la curva de aprendizaje de herramientas de genomica de molecula unica.
- Automatizacion de planes de accion en el navegador: en modo `act` genera JSON estructurado que FiberBrowser valida y ejecuta, permitiendo tareas como escaneo de picos o agrupamiento de TSS sin intervencion manual.
- Analisis de fiber-seq y daf-seq: el ajuste sobre el corpus especifico permite interpretar y operar sobre datos de fibra de ADN con terminologia y flujos propios del dominio.
- Flujos de cuantificacion y solapamiento de motivos: el modelo puede proponer secuencias de acciones para cuantificar senales o detectar solapamientos de motivos dentro del Feature hub.
- Entorno privado con datos sensibles: al ejecutarse localmente en Apple Silicon con MLX, evita enviar datos genomicos a servicios en la nube, lo que resulta adecuado para investigacion con datos restringidos.
- Integracion como servidor local: mediante `mlx_lm server` se puede exponer el modelo en un puerto local (por ejemplo 8080) para integrarlo en scripts o pipelines internos de analisis.
- Gestion de checkpoints y modos de rendimiento: el modelo puede asistir en la configuracion de checkpoints y en la seleccion de modos de rendimiento segun la carga de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion tras el ajuste: `val_loss = 0.698`.

## Requisitos de hardware

- VRAM/memoria estimada: ~2.2 GB de pesos en cuantizacion 4-bit MLX; el autor recomienda 12+ GB de memoria unificada y un minimo de 6 GB.
- GPU recomendadas: Apple Silicon (Macs con memoria unificada); no se documenta soporte para GPU NVIDIA.
- Cabe en hardware consumer: si, en Macs con Apple Silicon y al menos 6 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (servidor local con `python -m mlx_lm server`), integracion automatica en FiberBrowser 3.2+ (`fiberbrowser --copilot mlx`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiberBrowser Copilot 4B v6 q4 | 4.0B | No disponible | Copilot de genomica (dual-mode) | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.0B | No disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Otros copilots de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo se diferencia del base Qwen3-4B-Instruct-2507 por el ajuste especifico en el corpus de FiberBrowser y la cuantizacion 4-bit MLX; no se dispone de datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier LLM; mitigado parcialmente por la validacion de planes de accion en FiberBrowser (rechazo de coordenadas mal formadas, rutas de API no seguras y genes desconocidos).
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; coincide con la licencia del modelo base.
- Caveats para produccion: disenado especificamente para FiberBrowser 3.2+ en Apple Silicon; fuera de ese entorno su utilidad es limitada. El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el. Con 0 descargas y 0 likes, no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mtcicero26/fiberbrowser-copilot-4b-v6-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio FiberBrowser: https://github.com/fiberseq/FiberBrowser
- Preprint citado (bioRxiv): https://doi.org/10.64898/2026.10.29.762797
