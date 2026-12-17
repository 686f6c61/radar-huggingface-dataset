# FlagRelease/Innata-0-BF16-nvidia-FlagOS

## Resumen

Innata-0 es un sistema nativo de mundo encarnado (embodied world system) publicado por BAAI (Beijing Academy of Artificial Intelligence) y redistribuido en este repositorio por FlagRelease como adaptación multi-chip para NVIDIA mediante el stack FlagOS. El sistema se compone de dos piezas: Innata-0-WAM, un modelo de arquitectura Mixture-of-Transformers con tres torres que modela de forma conjunta la comprensión del mundo, la predicción visual condicionada por acciones y la generación de acciones y señales táctiles; e Innata-0-Agent, una capa de agentes encargada de la planificación de tareas, la validación de la ejecución, la recuperación de errores y la acumulación de experiencia reutilizable.

El interés inmediato de esta release es la adaptación Day0 a seis plataformas de cómputo (NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head) sobre una pila de software unificada, junto con una validación de consistencia numérica frente a la ejecución original en una misma H100. En el benchmark de simulación oficial RoboCasa365, añadir el stack completo de agentes sobre el WAM base eleva la tasa de éxito global del 60,2 % al 65,4 %, y en tareas composicionales no vistas del 32,4 % al 43,6 %.

El repositorio pesa 113,8 GB en formato safetensors, con soporte de idiomas chino e inglés y licencia dual apache-2.0-and-openmdw-1.1. No es un modelo de chat generalista: está orientado a robótica, comprensión visual y generación de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers de tres torres (Innata-0-WAM) más capa de agentes (Innata-0-Agent) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | apache-2.0-and-openmdw-1.1 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 113,8 GB |
| Plataformas de ejecución | NVIDIA, MetaX, Hygon, Ascend, Moore Threads, T-Head |
| Hardware validado | NVIDIA H100 80 GB HBM3, una GPU por contenedor |
| Backends de inferencia | vLLM con worker FlagOS; vLLM-Omni con OmniPlatformFL |
| Dependencia externa | VAE de Wan2.2 TI2V (Wan2.2_VAE.pth, SHA-256 20eb789667fa5e60e7516bf509512f6cb61f01b0aa0695eadaea930c13892b36) |

## Arquitectura y entrenamiento

Innata-0-WAM emplea un diseño de tres torres basado en Mixture-of-Transformers que modela simultáneamente tres modalidades de salida: comprensión del mundo (entendimiento visual), predicción de mundo condicionada por acciones (ACWM) y generación de acciones robóticas junto con señales táctiles. Sobre ese núcleo se sitúa Innata-0-Agent, que aporta planificación, validación de la ejecución, recuperación ante errores y acumulación de experiencia reutilizable; la documentación describe el conjunto como un diseño de co-diseño entre modelo y agente, articulado en torno a tres capacidades: planificación, recuperación y evolución.

El repositorio distribuye cuatro checkpoints diferenciados: Innata-0-Understanding, Innata-0-ACWM, Innata-0-WAM-RoboDojo e Innata-0-WAM-RoboCasa365, lo que sugiere especializaciones por tarea o por entorno de simulación. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacada en esta release no es de arquitectura sino de portabilidad: la adaptación Day0 de FlagOS permite ejecutar el mismo modelo sobre seis plataformas de chips distintas, con el plugin vllm-plugin-fl y Torch-FL, y con el fallback de operadores en CPU desactivado durante las validaciones.

## Capacidades

- Comprensión visual y del entorno (tarea de entendimiento evaluada con BLINK).
- Comprensión multimodal multi-frame (tarea MMSI con nueve frames).
- Predicción de mundo condicionada por acciones (ACWM, con salida de vídeo MP4).
- Generación de acciones robóticas y acciones normalizadas (RoboDojo, RoboCasa365).
- Generación de señales táctiles junto con las acciones.
- Planificación de tareas de largo horizonte mediante la capa Innata-0-Agent.
- Validación de la ejecución y recuperación de errores durante la tarea.
- Acumulación de experiencia reutilizable entre episodios.
- Soporte multilingüe limitado a chino e inglés.
- Ejecución multi-chip mediante el stack FlagOS (vLLM con worker FlagOS y vLLM-Omni con OmniPlatformFL).
- No se documenta soporte de tool calling genérico, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Manipulación robótica en simulación: el checkpoint Innata-0-WAM-RoboCasa365 se ejecuta con el lanzador `robocasa` sobre vLLM-Omni y produce acciones normalizadas listas para el entorno; es adecuado porque la release incluye validación elemento a elemento frente a la referencia.
- Benchmarking de políticas robóticas en RoboDojo: el lanzador `robodojo` permite reproducir las acciones de referencia con una latencia P50 medida de 3,105 s en H100, lo que facilita comparar variantes de política bajo condiciones idénticas.
- Predicción de mundo condicionada por acciones: el lanzador `acwm` genera un MP4 de vídeo predicho; al coincidir byte a byte con la referencia, sirve para validar modelos de dinámica antes de desplegarlos en bucle cerrado.
- Evaluación de comprensión visual en pipelines de investigación: el lanzador `blink` resuelve tareas BLINK con una latencia P50 de 0,041 s, adecuado para evaluaciones masivas de percepción visual.
- Comprensión de secuencias multi-frame: el lanzador `mmsi` procesa nueve frames por petición, útil para tareas que requieren contexto temporal corto en robótica o vídeo.
- Planificación y recuperación de errores en agentes encarnados: la capa Innata-0-Agent eleva la tasa de éxito en RoboCasa365 del 60,2 % al 65,4 %, por lo que es el componente indicado cuando la política base falla en tareas composicionales.
- Portabilidad entre aceleradores: el stack FlagOS permite desplegar el mismo checkpoint en NVIDIA, MetaX, Hygon, Ascend, Moore Threads o T-Head sin reentrenar, lo que resulta útil para equipos con infraestructura heterogénea.
- Validación de integridad en producción: la release publica SHA256SUMS para el paquete chip-adaptation-v4 y el hash del VAE de Wan2.2, lo que permite verificar artefactos antes de desplegar.

## Benchmarks y rendimiento

Tasa de éxito en el benchmark de simulación RoboCasa365:

| Configuración | Tasa de éxito global | Tasa de éxito en tareas composicionales no vistas |
|---|---:|---:|
| WAM base sin stack de agentes | 60,2 % | 32,4 % |
| WAM + stack completo de agentes | 65,4 % | 43,6 % |

Latencia P50 por petición en una NVIDIA H100 80 GB, con dos calentamientos y siete peticiones medidas en serie, modelo ya cargado:

| Petición V4 | Torch + vLLM original P50 (s) | FlagOS P50 (s) | Aceleración |
|---|---:|---:|---:|
| Understanding BLINK | 0,04446 | 0,04131 | 1,076× |
| Understanding MMSI, nueve frames | 0,96462 | 1,04527 | 0,923× |
| ACWM | 9,60908 | 9,46330 | 1,015× |
| RoboDojo | 3,13860 | 3,10511 | 1,011× |
| RoboCasa365 | 4,45361 | 4,12591 | 1,079× |

La validación de consistencia reporta que las cinco pruebas V4 congeladas pasaron nueve de nueve comparaciones de salida en la misma H100: BLINK y MMSI coincidieron en respuestas y en los token IDs de finalización originales, ACWM coincidió byte a byte con el MP4 de referencia, y RoboDojo y RoboCasa365 coincidieron elemento a elemento en acciones y acciones normalizadas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de 113,8 GB en BF16 y la configuración validada de una H100 de 80 GB por contenedor indican que el despliegue completo requiere una GPU de clase H100.
- GPU recomendadas: NVIDIA H100 80 GB HBM3 es la única configuración validada. La adaptación FlagOS declara soporte para MetaX, Hygon, Ascend, Moore Threads y T-Head, pero sin cifras de rendimiento publicadas.
- GPU de consumo: no se documenta ejecución en GPU consumer; el tamaño del checkpoint y la necesidad de vLLM-Omni con el plugin FlagOS hacen inviable el despliegue en tarjetas de gama alta convencionales con la información disponible.
- Opciones de despliegue: imagen Docker publicada en harbor.baai.ac.cn con Torch-FL 2.10.0+cuda13.3, vLLM 0.20.2+empty, vLLM-Omni 0.20.0 y vllm-plugin-fl 0.2.2+innata.omni.v4.4. El lanzador `innata-v4` expone las tareas blink, mmsi, acwm, robodojo y robocasa. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Entorno validado: Ubuntu 22.04.4 LTS x86_64, Docker Engine 20.10.5, driver NVIDIA 580.126.20, CUDA 13.0, PyTorch 2.10.0+cu130, CPython 3.12.16.
- Latencia y throughput: latencias P50 entre 0,041 s (BLINK) y 9,463 s (ACWM) en H100; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel cualitativo, la categoría del modelo (world models para robótica con generación de acciones) difiere de la de los LLM generalistas, y la release no incluye comparaciones frente a otras políticas robóticas.

| Aspecto | Innata-0 (FlagRelease) | Alternativas |
|---|---|---|
| Tipo | World model encarnado + agente | no disponible |
| Parámetros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | apache-2.0-and-openmdw-1.1 | no disponible |
| Multi-chip | Sí, seis plataformas vía FlagOS | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento fuera de los entornos de simulación evaluados.
- Riesgo de alucinación no cuantificado; el modelo genera predicciones visuales y acciones, por lo que los errores se manifiestan como trayectorias o vídeos plausibles pero incorrectos.
- Idiomas soportados limitados a chino e inglés; no hay evidencia de rendimiento en castellano.
- La licencia es compuesta (apache-2.0-and-openmdw-1.1): es necesario revisar las condiciones de OpenMDW 1.1 antes de un uso comercial, ya que pueden imponer restricciones adicionales a las de Apache 2.0.
- El despliegue validado depende de una imagen Docker concreta, un plugin de vLLM específico y el VAE de Wan2.2 como dependencia externa; cualquier cambio de versión invalida la validación de consistencia reportada.
- La validación se realizó con el fallback de operadores en CPU desactivado y sobre una única H100; no hay datos de escalado multi-GPU ni de otras plataformas.
- El rendimiento en MMSI con nueve frames es ligeramente inferior en FlagOS que en la ejecución original (0,923× de aceleración), por lo que la adaptación no es uniformemente más rápida.
- No se documenta soporte de tool calling genérico ni de modo de razonamiento, lo que limita su uso fuera de pipelines robóticos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Innata-0-BF16-nvidia-FlagOS
- VAE de Wan2.2 TI2V: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/Wan2.2_VAE.pth
- Imagen Docker (Harbor BAAI): harbor.baai.ac.cn/flagrelease-public/innata-0-nvidia003-gems5.4.0-tree0.7.0-cxnone-plugin0.2.2-vllm0.20.2-sglangnone-sglangflnone-cp312-pt210-cu130-x64-580.126.20:202611301009
- Descarga vía ModelScope: `modelscope download --model FlagRelease/Innata-0-BF16-nvidia-FlagOS`
