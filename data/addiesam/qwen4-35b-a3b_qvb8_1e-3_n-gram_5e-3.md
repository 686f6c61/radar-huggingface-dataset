# addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3

## Resumen

Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3 es un paquete de pesos comprimidos del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Lo publica el usuario addiesam bajo licencia Apache 2.0 como parte del ecosistema QVB8, un motor de inferencia propio que decodifica los pesos comprimidos directamente en la GPU mediante kernels CUDA. El paquete no es cargable con `transformers`: requiere el motor QVB8 v1.5.1 o superior.

El modelo base combina atención dispersa con indexador (cada token lee como máximo 2.048 tokens previos), cuatro flujos de residuo con compuertas (gated residual streams), una tabla n-gram con hashing de 20.000 millones de pesos y un borrador MTP (multi-token prediction) integrado para decodificación especulativa. La compresión QVB8 aplica una cota L∞ certificada: cada peso restaurado difiere del original en menos de tau (0,001 para todos los pesos salvo la tabla n-gram, a 0,005), con el error máximo real almacenado en `manifest.json`.

La relevancia práctica está en el tamaño: el checkpoint bf16 original ocupa 113,6 GB, mientras que este paquete ocupa 55,7 GB en disco y se ejecuta con aproximadamente 31 GiB de VRAM si la tabla n-gram reside en RAM del host. Eso permite servir un MoE de 35B en hardware de una sola GPU de gama alta, con una fidelidad medida de KL 0,077 y un 90,7 % de coincidencia top-1 frente a la referencia bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa indexada, gated residual streams, tabla n-gram con hashing y borrador MTP |
| Parametros totales | 35B (modelo base); 828.760.723 tensores reportados en safetensors del repo |
| Parametros activos | A3B (aproximadamente 3B activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible (la atención dispersa limita la lectura a 2.048 tokens previos por token) |
| Tipos de cuantizacion | QVB8 con cota L∞ certificada; tau 0,001 general y 0,005 para la tabla n-gram; media de 7,71 bits por peso (8,5 en la tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QVB8 (543 archivos; `model.safetensors` con tensores exactos en bf16 y bundles de expertos); no compatible con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa en 40 capas más el módulo MTP. Incorpora atención dispersa con indexador que restringe cada token a un máximo de 2.048 tokens de contexto previo, cuatro flujos de residuo con compuertas y una tabla n-gram con hashing de 20.000 millones de pesos que actúa como memoria de secuencias. El checkpoint incluye un borrador MTP propio para decodificación especulativa, que el motor combina con extensión por copia de texto previo (drafter `n-gram_with_mtp`).

La compresión QVB8 no es un esquema de cuantización por bloques al uso: garantiza que el error máximo absoluto de cada peso restaurado quede por debajo de tau, verificado tensor a tensor tras el empaquetado. Se mantienen exactos en bf16 los routers MoE, los pesos de gated residual, las proyecciones `in_proj_a`/`in_proj_b` de atención lineal, normas, compuertas y la torre de visión. Los 21.435 tensores comprimidos incluyen las 20.992 matrices de expertos y los 128 fragmentos de la tabla n-gram. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y prosa libre.
- Generación y reescritura de código, con throughput superior en ese dominio (33 tok/s frente a 21 tok/s en prosa).
- Entrada de imagen mediante la torre de visión, almacenada exacta en bf16 y activable con `--vision on` en el motor.
- Decodificación especulativa con borrador MTP y extensión n-gram para acelerar la generación.
- Razonamiento multi-paso implícito en la arquitectura MoE, aunque no se documenta un modo de pensamiento explícito.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en una sola GPU: el paquete ocupa unos 31 GiB de VRAM con la tabla n-gram en RAM del host, de modo que un MoE de 35B puede atender conversaciones multi-turno en una estación de trabajo con GPU de 48 GB o superior.
- Reescritura y generación de código en pipelines internos: el motor alcanza 33 tok/s en tareas de código, adecuado para autocompletado o transformación de fragmentos en herramientas de desarrollo.
- Procesamiento de documentos con imagen: la torre de visión exacta permite extraer información de capturas o diagramas combinándola con generación de texto.
- Despliegue en hardware tipo DGX Spark (GB10): el autor reporta 21 tok/s en prosa y 1.570 tok/s de prefill en ese equipo, un escenario realista para prototipos y demos.
- Investigación sobre compresión certificada: el paquete sirve para reproducir los experimentos de cota L∞ y comparar fidelidad (KL, top-1) frente al checkpoint bf16.
- Atención a dos peticiones concurrentes: el motor sostiene 15–20 tok/s por petición con dos solicitudes simultáneas, suficiente para un servicio de baja concurrencia.
- Evaluación de decodificación especulativa: el borrador MTP incluido permite medir el impacto del drafter `n-gram_with_mtp` en latencia y calidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fidelidad vs bf16 (texto de 3.232 tokens) | KL 0,077; coincidencia top-1 90,7 % |
| Referencia CPU vs GPU en bf16 (solo redondeo) | KL 0,070; top-1 91,6 % |
| Throughput, una petición, prosa | ~21 tok/s |
| Throughput, una petición, reescritura de código | ~33 tok/s |
| Throughput, dos peticiones concurrentes | 15–20 tok/s cada una |
| Prefill | ~1.570 tok/s |
| VRAM en tarjeta (tabla n-gram en RAM) | ~30,7 GiB |
| VRAM en tarjeta (tabla n-gram en GPU) | ~51,5 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~31 GiB con la tabla n-gram en RAM del host (configuración por defecto, `NGRAM_DEVICE=cpu`); ~51,5 GiB con la tabla en la GPU (`NGRAM_DEVICE=cuda`), misma velocidad según el autor.
- GPU recomendadas: DGX Spark (GB10) validada por el autor; se requieren al menos 32 GB de VRAM para la configuración por defecto y 52 GB o más para la variante con tabla en GPU (A100 80 GB, H100, RTX 6000 Ada, etc.).
- GPU de consumo: una RTX 4090 de 24 GB no cabe en la configuración por defecto; se necesitaría hardware con 32 GB o más.
- Despliegue: exclusivamente mediante el motor QVB8 v1.5.1 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~21 tok/s en prosa y ~33 tok/s en código con una petición; 15–20 tok/s con dos concurrentes; prefill ~1.570 tok/s en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16) | 35B MoE | no disponible | safetensors bf16 | Apache 2.0 | transformers, vLLM, etc. |
| Qwen4-35B-A3B_qvb8 (este) | 35B MoE | no disponible | QVB8 | Apache 2.0 | solo motor QVB8 |
| Alternativas de 30–40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

El checkpoint bf16 original ocupa 113,6 GB y requiere hardware de mayor capacidad; este paquete reduce el espacio a 55,7 GB en disco y unos 31 GiB en tarjeta, a cambio de depender de un motor propietario. No se dispone de datos de benchmarks para comparar rendimiento de tarea con otros modelos.

## Limitaciones y advertencias

- Dependencia total del motor QVB8 v1.5.1 o superior: no carga en `transformers` ni en otros motores, lo que limita la portabilidad y crea dependencia de un proyecto de un solo autor.
- La cota L∞ certifica el error de los pesos almacenados, no la corrección ni la equivalencia de las respuestas con el modelo original.
- Sensibilidad al redondeo bf16: dos ejecuciones bf16 correctas ya difieren en KL 0,070, y el paquete añade menos de 0,01 adicional.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La tabla n-gram de 20.000 millones de pesos añade complejidad operativa (`NGRAM_DEVICE`) y consumo de RAM del host en la configuración por defecto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor deben verificarse por separado.
- El repositorio usa bundles de expertos (`experts_gate_up_proj.bundle`) que requieren el motor para su lectura; no son inspeccionables con herramientas estándar.
- No hay benchmarks de tareas publicados, solo métricas de fidelidad y throughput.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QVB8: https://github.com/addiesam/qvb8
- Release del motor: https://github.com/addiesam/qvb8/releases/
