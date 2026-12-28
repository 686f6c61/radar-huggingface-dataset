# ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro Flare GB10 TP16 es un empaquetado de ejecución ("runtime core") de Flare, distribuido por el usuario ciprianv, que adapta el modelo base moonshotai/Kimi-K3.1-Pro para servir en paralelo de tensores a 16 vías (TP16) sobre una red RoCE en un clúster de 16 nodos NVIDIA DGX Spark con GPU GB10 (arquitectura SM121). No es un modelo entrenado desde cero, sino una conversión de pesos en 8 bits junto con un binario de servicio específico firmado por el publicador, que incorpora personalizaciones de transporte GB10 TP16 sobre RoCE.

El paquete incluye un modelo borrador de decodificación especulativa (Inferact/Kimi-K3.1-Pro-DSpark) y una política de verificación adaptativa con hasta 6 tokens de borrador, lo que eleva el rendimiento de generación a unos 51 tokens/s en tareas de código y 33 tokens/s en prosa, aunque el prefill se mantiene en torno a 1.050 tokens/s por nodo agregado. El contexto máximo por flujo alcanzado es de 500.736 tokens, con una capacidad total de caché KV configurable entre 1,8 y 2,1 millones de tokens, lo que lo sitúa entre las configuraciones de inferencia de código abierto más amplias sobre hardware personal.

La relevancia actual radica en que demuestra una vía reproducible para servir un modelo de frontera (Kimi-K3.1-Pro) sobre hardware de 16 nodos modestos en lugar de GPUs de centro de datos, combinando cuantización de 8 bits, tensor-parallel cross-node y decodificación especulativa; la licencia MIT y la compatibilidad con la API de OpenAI facilitan su integración en pipelines existentes, aunque el alcance es limitado a clústeres GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer de Kimi-K3.1-Pro; el paquete aporta runtime Flare con decodificación especulativa MTP) |
| Parametros totales | No disponible (el conteo de parámetros no se ha verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 500.736 tokens por flujo (máximo por contexto); capacidad total de caché KV configurable a 1.800.000 o hasta 2.100.000 tokens |
| Tipos de cuantizacion | 8 bits (según etiqueta del repo) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Safetensors (servido por el runtime Flare, junto con binario `flare-linux-aarch64`) |

## Arquitectura y entrenamiento

El paquete no modifica la arquitectura del modelo base, sino que lo convierte en un "core" de Flare v5 firmado criptográficamente. El binario de servicio (`flare-linux-aarch64`, linaje Flare v0.7.11, build alpha125) implementa transporte tensorial TP16 sobre cuatro HCA ConnectX-7 con RoCE dual-rail, un proxy RoCE deslizante de ancho 3, planificación PPP P1 corregida y una política de rendimiento adaptativa (alpha 1,25 para batch 1). El chunk de prefill es de 5120 tokens y el catálogo especulativo NST6 admite anchos de 1 a 7 con 86 grafos por rango, usando el borrador Inferact/Kimi-K3.1-Pro-DSpark para decodificación especulativa.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, ni etapas de RLHF/DPO del modelo base en la información proporcionada. El runtime recomienda versiones concretas de software para reproducir los resultados: driver NVIDIA 580.196.07, kernel Linux 7.0.0-1028-nvidia y firmware ConnectX-7 28.50.1002 en las cuatro HCA, sobre Ubuntu 24.04 DGX OS con Secure Boot activado. Las métricas se obtuvieron con relojes GPU limitados a 2300 MHz y `--kv-cache-limit 1800000`.

## Capacidades

- Generación de texto de propósito general y prosa (33 tokens/s en pruebas de prosa de 1.500 tokens).
- Generación de código en producción con mayor rendimiento (51,1 tokens/s en `content-bench code 12000`, sin modo razonamiento).
- Decodificación especulativa adaptativa NST6 (hasta 6 tokens de borrador) y variante fija NST3 mediante flags `--mtp-draft-tokens` y `--mtp-adaptive-verification`.
- Contexto muy largo por flujo: hasta 500.736 tokens por petición y caché KV compartida de hasta 2,1 millones de tokens en el clúster.
- API compatible con OpenAI servida por el rango 0, que permite integrarse con clientes existentes.
- Capacidad de concurrencia de hasta 4 flujos simultáneos en el clúster TP16.
- Firma de publicador y verificación de integridad del core (aceptación de clave la primera vez en cada nodo).

## Casos de uso

- Generación de código a gran escala en entornos con hardware GB10: el modelo se sirve a 51 tokens/s con decodificación especulativa y API compatible con OpenAI, lo que permite integrarlo en IDE de desarrollo, copilotos o pipelines de revisión de código sin salir del clúster local.
- Análisis de repositorios completos o documentación extensa: el contexto de 500.736 tokens por flujo permite cargar monorepos o auditorías de permisos y contratos en una sola petición sin chunking agresivo.
- Procesamiento de libros, expedientes o normativas largas: con 200.000 tokens de prompt el runtime sostiene 1.009 tok/s de prefill y ~29 tok/s de salida, adecuado para resúmenes estructurados y extracción de datos sobre documentos masivos.
- Servicio de chat API privado: expuesto en `:8000` con protocolo OpenAI, el rango 0 puede atender hasta 4 flujos concurrentes en red local, útil en laboratorios o entornos industriales sin salida a internet.
- Benchmarking y experimentación con decodificación especulativa: las flags `--mtp-draft-tokens` (valores 3, 6, etc.) permiten comparar políticas fijas frente a adaptativas, ideal para investigar en sistemas de inferencia sobre hardware aarch64.
- Despliegue distribuido de modelos cuantizados en 8 bits para evaluación interna: permite probar modelos de frontera sobre 16 nodos DGX Spark antes de invertir en GPUs de centro de datos, reduciendo el coste de validación de pipelines.

## Benchmarks y rendimiento

| Prueba | Configuración | Resultado |
|---|---|---:|
| Prefill | Cluster TP16, v5 + alpha125, 32k tokens | 1.041,3 tok/s |
| Generación de código | `content-bench code 12000`, NST6 adaptativo, 2300 MHz | 51,1 tok/s |
| Generación de prosa | Pruebas de la model card | 33 tok/s |
| Prefill a 32.000 tokens | llama-benchy 0.4.0, C=1, sin caché | 1.064,1 tok/s (TTFT 30,08 s) |
| Prefill a 40.000 tokens | llama-benchy 0.4.0, C=1 | 1.052,5 tok/s (TTFT 38,01 s) |
| Prefill a 100.000 tokens | llama-benchy 0.4.0, C=1 | 1.027,5 tok/s (TTFT 97,33 s) |
| Prefill a 200.000 tokens | llama-benchy 0.4.0, C=1 | 1.009,1 tok/s (TTFT 198,19 s) |
| Generación de prosa a 32.000 tokens | llama-benchy 0.4.0 | 32,61 tok/s |
| Generación de prosa a 200.000 tokens | llama-benchy 0.4.0 | 29,48 tok/s |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 16 nodos NVIDIA DGX Spark (GPU GB10 / SM121) en clúster, uno por rango 0..15, con cuatro HCA ConnectX-7 por nodo y RoCE dual-rail.
- VRAM estimada: no determinable a partir de la información proporcionada; el repositorio ocupa 1.584,7 GB en disco y el reparto se hace con cuantización de 8 bits y flags `--memory-limit=-2G` por rango.
- GPU recomendadas: NVIDIA GB10 exclusivamente para este core; no se soporta ni verifica sobre A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime Flare v5 (binario `flare-linux-aarch64` en los 16 nodos), repositorio `github.com/ciprianveg/gb10-hyperflare` rama `k31-gb10-tp16`, etiqueta `v5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia y contexto: hasta 4 flujos simultáneos; caché KV configurable con `--kv-cache-limit 1800000` (ampliable a 2.100.000 tokens según memoria libre).
- Rendimiento observado: prefill ~1.050 tok/s; generación 51 tok/s en código y 33 tok/s en prosa, con relojes GPU a 2300 MHz.
- Entorno probado: driver 580.196.07, kernel 7.0.0-1028-nvidia, firmware ConnectX-7 28.50.1002, Ubuntu 24.04 DGX OS, Secure Boot activado.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16 | No disponible | 500.736 tokens por flujo | MIT | 16x DGX Spark GB10 (TP16 RoCE) |
| moonshotai/Kimi-K3.1-Pro (modelo base) | No disponible | No disponible | No disponible | Según runtime del autor original |
| Inferact/Kimi-K3.1-Pro-DSpark (modelo borrador) | No disponible | No disponible | No disponible | Usado por este core para especulación |
| Alternativas de runtime Flare para otros modelos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes sobre rendimiento, parámetros o contexto de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El binario de servicio incluye personalizaciones de transporte GB10 TP16 sobre RoCE; binarios Flare upstream fallan la verificación de confianza o no establecen la conexión contra este core.
- Requiere aceptar la clave del publicador (`ciprianv`) en cada nodo en la primera carga; el rango 0 exige la IP de rendezvous.
- Solo se ha medido sobre 16 nodos GB10 con ConnectX-7 y versiones concretas de driver, kernel y firmware; desviaciones pueden cambiar el rendimiento o impedir el arranque.
- Límite de 4 flujos concurrentes simultáneos y contexto por flujo de 500.736 tokens; la caché KV consume memoria de host que limita el presupuesto total.
- Repositorio de 1,5 TB en disco: el espacio y el tiempo de descarga son significativos, y la descarga puede requerir NFS o almacenamiento compartido.
- El modelo base tiene licencia MIT declarada por el repo, pero no se han documentado condiciones del modelo base original ni restricciones comerciales adicionales.
- No hay información de idiomas soportados ni de sesgos, alucinación o calidad de cuantización 8 bits; se desconoce el efecto de la cuantización sobre tareas sensibles.
- El conteo de parámetros no está verificado y no debe usarse para estimar VRAM ni tamaño del modelo.
- La firma del core y el binario alpha125 tienen hashes específicos (sha256/md5) que conviene verificar antes de instalar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo borrador: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Código fuente del runtime (rama `k31-gb10-tp16`, etiqueta `v5`): https://github.com/ciprianveg/gb10-hyperflare
- Cuenta del autor en X: https://x.com/ciprianveg
