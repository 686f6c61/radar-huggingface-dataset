# johnlockejrr/Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue para el checkpoint GGUF Qwen4-35B-A3B (cuantización Q4_K_M), publicado por el usuario johnlockejrr. No es un modelo entrenado desde cero, sino una integración de inferencia (formato `.loom` con programas y una tarjeta `model.json`) que permite ejecutar el GGUF original de ggml-org en GPUs AMD concretas: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), mediante el runtime Loom y el servidor `loom-serve`.

El interés del paquete reside en la capa de servicio: expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, visión con el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`, decodificación especulativa MTP con profundidad 3 activada por defecto y un modo de razonamiento conmutable (desactivado por defecto). El contexto servido llega a 262.144 tokens por petición en Strix Halo y a 32.768 en la R9700, frente al contexto nativo del GGUF de 1.048.576 tokens.

Es relevante para quienes despliegan modelos MoE grandes en hardware AMD de consumo o estación de trabajo sin depender de CUDA, y para equipos que necesitan una API estilo OpenAI sobre GGUF en esas GPUs. El proyecto está bajo licencia MIT, con 967 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el tag `qwen4_moe`; detalles internos no disponibles) |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | 3B (según el nombre del modelo, sufijo A3B) |
| Longitud de contexto | 262.144 tokens por petición en Strix Halo; 32.768 en Radeon AI PRO R9700; contexto nativo del GGUF: 1.048.576 |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf) y paquete `.loom`; proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` |
| Libreria | loom (runtime `loom-serve`, `hrx-loom[hf]==0.3.0`) |
| Concurrencia | 4 peticiones concurrentes |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Decodificacion especulativa | MTP, profundidad 3, activada por defecto |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: envuelve el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de ggml-org sin modificar. El modelo base es un MoE de 35B parámetros totales con 3B activos por token, según la nomenclatura del nombre. No se dispone en la información proporcionada de detalles sobre la arquitectura interna (número de capas, cabezas de atención, ratio de expertos), la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica del paquete está en la capa de inferencia: kernels generados para las arquitecturas AMD gfx1151 y gfx1201, decodificación especulativa con Multi-Token Prediction (MTP) a profundidad 3, y una representación intermedia propia (Loom IR) que limita el contexto servido a 262.144 tokens aunque el GGUF nativo admita 1.048.576. El paquete se generó con el flujo de trabajo loom-skills y se distribuye mediante `loom-fetch` y `loom-serve`.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling estilo OpenAI (`tools`/`tool_calls`); las respuestas XML incompletas o con `name=` se suavizan para evitar errores HTTP 500.
- Modo de razonamiento conmutable: desactivado por defecto; se activa con `enable_thinking=true` o `reasoning_effort`.
- Niveles de esfuerzo de razonamiento: `none`, `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`); `enable_thinking=false` equivale a desactivado.
- Decodificación especulativa MTP con profundidad 3, activada por defecto.
- Entrada de imágenes estilo OpenAI (`image_url`) con el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`; el autor reporta una prueba básica correcta (PNG rojo devuelve "Red").
- Concurrencia de hasta 4 peticiones simultáneas.
- Contexto de hasta 262.144 tokens por petición en Strix Halo y 32.768 en la R9700.
- Capacidades de audio y parámetros de muestreo: no determinadas según la model card.

## Casos de uso

- Atención al cliente automatizada: la ventana de 262.144 tokens en Strix Halo permite mantener conversaciones multi-turno con historiales extensos y documentación de producto adjunta sin truncar el contexto.
- Asistentes de código en local: el tool calling estilo OpenAI y la API compatible permiten integrar el modelo en editores y agentes que invocan herramientas (lectura de ficheros, ejecución de tests) sin salir del entorno local.
- Procesamiento de documentos largos: análisis de contratos, informes o expedientes de decenas de miles de tokens en una sola petición, aprovechando el contexto servido de 262.144 tokens.
- Descripción y clasificación de imágenes: con el proyector BF16 y las partes `image_url`, se pueden construir pipelines de etiquetado o extracción de información de capturas y fotografías.
- Razonamiento por pasos con esfuerzo configurable: tareas de análisis o planificación donde se activa `reasoning_effort=high` o `xhigh` solo en las peticiones que lo requieren, manteniendo el modo rápido por defecto para el resto.
- Despliegue en estaciones de trabajo AMD sin CUDA: equipos con Ryzen AI Max+ 395 o Radeon AI PRO R9700 que necesitan servir un MoE de 35B con API OpenAI y decodificación especulativa MTP para reducir latencia.
- Prototipado de agentes multi-paso: la combinación de tool calling, modo thinking conmutable y 4 peticiones concurrentes permite probar flujos de agente en local antes de llevarlos a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo y para la Radeon AI PRO R9700 "no se han vuelto a medir todavía", y que las pruebas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`) tampoco se han vuelto a medir en ambas GPUs.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 35B parámetros, y el preset de la Radeon AI PRO R9700 (32 GB) limita el contexto a 32.768 tokens "por su memoria", lo que indica que el paquete ocupa una fracción sustancial de esos 32 GB.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se indica compatibilidad con GPUs consumer NVIDIA ni con otras AMD; el paquete está orientado a las dos plataformas AMD citadas.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalación vía pipx) y `loom-fetch`; también mediante Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Opciones de ejecución: `--pool_backing=fixed` reserva el pool de memoria por adelantado; `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y es la configuración usada en las mediciones del autor.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp están pendientes de repetir.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría. Como referencia estructural, el paquete envuelve el mismo checkpoint que el GGUF original de ggml-org (`ggml-org/Qwen4-35B-A3B-GGUF`), por lo que la diferencia frente a este no está en los pesos sino en el runtime y las GPUs objetivo:

| Aspecto | Qwen4-35B-A3B-loom | ggml-org/Qwen4-35B-A3B-GGUF |
|---|---|---|
| Pesos | Mismo GGUF Q4_K_M sin modificar | GGUF Q4_K_M original |
| Runtime | Loom (`loom-serve`) | llama.cpp y derivados |
| GPUs objetivo | Strix Halo y Radeon AI PRO R9700 | No especificado en la información disponible |
| Contexto servido | 262.144 (Strix Halo) / 32.768 (R9700) | 1.048.576 nativo |
| API | OpenAI compatible con tool calling y visión | No especificado en la información disponible |
| Licencia | MIT | No especificada en la información disponible |

## Limitaciones y advertencias

- `tool_choice=required` no está forzado por gramática en Loom, por lo que el modelo puede no emitir una llamada a herramienta aunque se solicite.
- El contexto servido (262.144 tokens en Strix Halo, 32.768 en la R9700) es inferior al contexto nativo del GGUF (1.048.576 tokens); en la R9700 la limitación es de memoria.
- El límite de salida del preset es de 4.096 tokens.
- Las pruebas de corrección y rendimiento frente a llama.cpp están pendientes de repetir en ambas GPUs, según la propia model card.
- El soporte de audio y los parámetros de muestreo no están determinados.
- La compatibilidad está restringida a las GPUs AMD indicadas (gfx1151 y gfx1201); no hay información sobre otras plataformas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales indicadas en la información disponible.
- El paquete depende de una versión concreta del runtime (`hrx-loom[hf]==0.3.0`); cambios de versión pueden afectar al comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
