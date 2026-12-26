# jakeatx/DeepSeek-V4.1-Flash-1214-ATX-AIPlus-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-ATX-AIPlus-GGUF es una cuantización GGUF de precisión mixta del modelo DeepSeek-V4.1-Flash-1214, un Mixture-of-Experts (MoE) de 552.000 millones de parámetros totales (~551,88 mil millones según los metadatos del Hub) publicado por el usuario jakeatx. El paquete está diseñado específicamente para el runtime llamAmpere (v0.9.1 o superior), un fork de llama.cpp, y no carga en llama.cpp estándar. Esta cuantización busca hacer viable la inferencia de un MoE de este tamaño en hardware de consumo o semi-profesional (dos RTX 3090 con 48 GB de VRAM más RAM del sistema y almacenamiento NVMe), mediante una división estática 80/20 de la importancia de los expertos en las 40 capas MoE.

La relevancia de esta publicación radica en su enfoque de compresión agresiva con calidad controlada: los expertos enrutados de mayor importancia (307 por capa, el 80%) se almacenan en formato `AIF25_V3` a 2,5625 bits por peso (bpw), mientras que los de menor importancia (77 por capa, el 20%) usan `AIT2_U` a 2,125 bpw, con mapas de permutación por capa embebidos. Además, incluye una tabla compartida Engram de 103 GiB en `IQ4_NL` de 4 bits, que se adjunta en tiempo de ejecución con `--ple`, y dos drafters especulativos opcionales (DSpark) que el autor desaconseja por defecto en configuraciones con almacenamiento.

El modelo base es un MoE de la familia DeepSeek-V4.1 de deepseek-ai, orientado a generación de texto y tareas conversacionales, con licencia MIT en esta redistribución cuantizada. La cuantización está evaluada frente a la referencia nativa FP4 con una divergencia KL media de 0,022 y una concordancia top-1 del 95,5%, lo que indica una degradación numérica baja para el nivel de compresión aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 40 capas MoE; cuantizacion especifica para llamAmpere (fork de llama.cpp) |
| Parametros totales | 551.880.809.584 (~552B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se miden pruebas con prompts de 100K y 32K; `-np 4` con 524K de contexto agregado) |
| Tipos de cuantizacion | GGUF de precision mixta: `AIF25_V3` (2,5625 bpw), `AIT2_U` (2,125 bpw), `Q8_0` (embeddings y expertos compartidos), `AI8H` (cabeza de salida), `AI65NL`/`Q8_0` (proyecciones de atencion), `F32` (normas, sesgos, hyper-connections), `IQ4_NL` (tabla Engram compartida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 11 shards de tronco (164,35 GiB / 176,47 GB), tabla Engram separada `IQ4_NL` (103,00 GiB) y dos drafters DSpark opcionales (`dspark_aif25.gguf` 4,62 GiB y `dspark_ait2.gguf` 3,93 GiB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 ni los detalles de su entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o refuerzo). Lo que sí se describe es la arquitectura de la cuantización: un MoE con 40 capas MoE donde los expertos enrutados se dividen estáticamente en dos grupos según una clasificación de importancia multi-dominio (frecuencia de enrutamiento y sensibilidad), el 80% superior en `AIF25_V3` a 2,5625 bpw y el 20% inferior en `AIT2_U` a 2,125 bpw con permutaciones por capa incrustadas. Los embeddings de tokens se guardan en `Q8_0` (670,7 MiB, con coseno 0,999985 frente a BF16), la cabeza de salida en `AI8H` de 8 bits, las proyecciones de atención en `AI65NL`/`Q8_0`, los expertos compartidos (siempre activos) en `Q8_0` y las normas, sesgos y hyper-connections en `F32`.

Una innovación destacable de esta publicación es la tabla Engram compartida: un tensor separado de 103,00 GiB cuantizado en 4 bits `IQ4_NL` que se adjunta en runtime con el flag `--ple <ruta>`. El autor recomienda ubicarla en una segunda unidad NVMe para maximizar el rendimiento de streaming. También se incluyen dos drafters especulativos DSpark (uno en `AIF25_V3` y otro en `AIT2_U`) para decodificación especulativa, aunque la propia model card indica que, en configuraciones respaldadas por almacenamiento, ejecutar sin drafter rinde mejor (12,6 tok/s frente a 10,8–11,2 tok/s en pantallas de 12,6K) porque el drafter reduce la huella de caché de expertos en GPU y aumenta los fallos de expertos en frío por paso.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento a través de arquitectura MoE de 552B parámetros totales.
- Programación: la model card cita una prueba funcional de implementación en Python de una caché LRU que pasa las pruebas funcionales.
- Planificación de llamadas a herramientas con salida JSON estructurada (tool-call planning con esquema exacto).
- Recuperación en contexto largo: prueba de multi-needle recall a 32K con 3/3 agujas recuperadas en JSON exacto y un prefill de 190,0 tok/s.
- Procesamiento de prompts de hasta 100K tokens (medido con 99.917 tokens de prompt de media).
- Soporte multijugador concurrente: el ejemplo de la model card ejecuta `-np 4` con 524K de contexto agregado.
- Capacidades de decodificación especulativa opcionales mediante los drafters DSpark incluidos.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con prompts largos (se han medido 100K tokens de profundidad) gracias a su ventana de contexto y a la caché de KV en `Q8_0`, con una tasa de acierto de caché del 99,16% en configuraciones respaldadas por NVMe.
- Generación de código en producción: la model card reporta implementaciones funcionales en Python (caché LRU) y permite integrarse en pipelines con tool calling JSON estructurado, lo que lo hace adecuado para tareas de generación y verificación de código con esquemas estrictos.
- Planificación de agentes y llamadas a herramientas: el modelo produce planes de tool-call en JSON con esquema exacto, útil en orquestadores que requieren salida estructurada verificable.
- Análisis de documentos largos y RAG: con 16K de evaluación en coding/agentic/RAG y recall multi-needle a 32K, puede usarse para recuperación y síntesis sobre corpus extensos.
- Investigación y evaluación de cuantizaciones: la disponibilidad de métricas KL, acuerdo top-1 y perplejidad frente a la referencia FP4 nativa lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en MoE grandes.
- Despliegue en estaciones de trabajo con dos RTX 3090: con 48 GB de VRAM más 64 GiB de RAM y NVMe Gen5, el modelo alcanza 15,4 tok/s de decodificación a 100K de profundidad, viable para asistentes locales de un solo usuario.
- Servicio multiusuario de baja concurrencia: con `-np 4` y 524K de contexto agregado, el rendimiento agregado medido es de 15,6 tok/s, adecuado para equipos pequeños que comparten una estación.
- Reproducción y verificación de integridad: el repositorio incluye `SHA256SUMS.txt` y checksums individuales para auditar la descarga, útil en entornos con requisitos de integridad de artefactos.

## Benchmarks y rendimiento

Evaluación de calidad frente a la referencia nativa FP4 upstream (1.024 tokens puntuados, caché KV en `Q8_0`):

| Metrica | Resultado |
|---|---|
| Divergencia KL media (KLD) | 0,022 (mediana 0,0022) |
| Concordancia top-1 | 95,5% |
| Ratio de perplejidad | 0,9967 |
| `EAR@10` | 95,5% |
| `AGREE@10` | 87,3% |
| Pruebas funcionales automatizadas | 3/4 superadas (Python LRU, planificación JSON de tool-call, recall multi-needle a 32K) |

Rendimiento medido en `2× RTX 3090` (48 GB VRAM + 64 GiB RAM del sistema + NVMe Gen5), media de 6 semillas a 100K de profundidad de prompt (99.917 tokens de prompt de media, respuestas natural-sampled de 5.632 tokens, caché KV en `Q8_0`, omisión de expertos en frío activa, Engram en NVMe Gen4 separada, sin drafter):

| Carga de trabajo | Decodificacion | Prefill | Tasa de acierto de cache |
|---|---:|---:|---:|
| 100K de profundidad, 1 usuario (media de 6 semillas, 64 GiB RAM) | 15,4 tok/s (14,5–16,6) | 110,3 tok/s (95,3–144,9) | 99,16% (86,4% VRAM, 93,8% RAM en fallos) |
| Pantalla de 12,6K, 1 usuario (media de 2 semillas, 56 GiB RAM) | 12,6 tok/s (12,8 con espejo dual-NVMe) | 135,3–137,8 tok/s | no disponible |
| Pantalla de 12,6K, 4 usuarios concurrentes (`-np 4`, 524K ctx) | 15,6 tok/s agregado | 57–109 tok/s | no disponible |

El prefill en régimen estacionario a 100K se sitúa en torno a 95–97 tok/s tras calentar la caché SLC de la unidad Gen5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor ha probado con 48 GB de VRAM (2× RTX 3090) más 64 GiB de RAM del sistema y 56 GiB en la configuración de 12,6K. La huella completa del repositorio es de 296,3 GB, con un tronco de 164,35 GiB (11 shards) y una tabla Engram de 103,00 GiB.
- GPU recomendadas: 2× RTX 3090 (configuración de referencia), con almacenamiento NVMe Gen5 para el tronco y una segunda unidad NVMe (idealmente Gen4/Gen5) para la tabla Engram.
- ¿Cabe en GPU de consumo? Sí, en configuraciones multi-GPU de consumo como 2× RTX 3090 con 48 GB de VRAM y suficientes recursos de RAM y NVMe; no cabe en una única GPU de consumo con los formatos publicados.
- Opciones de despliegue: llamAmpere v0.9.1 o superior (v0.9.2.3+ recomendado), fork de llama.cpp que soporta los formatos `AIF25_V3` y `AIT2_U`. No es compatible con llama.cpp estándar. No se mencionan soportes para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 15,4 tok/s de decodificación y 110,3 tok/s de prefill a 100K de profundidad con un usuario; 12,6 tok/s y 135,3–137,8 tok/s a 12,6K; 15,6 tok/s agregado con 4 usuarios concurrentes y 524K de contexto total.
- Almacenamiento: se recomienda NVMe Gen5 para el tronco y una segunda NVMe para la tabla Engram; el autor reporta que la caché SLC de la Gen5 afecta al prefill estacionario (95–97 tok/s tras calentar).
- Drafters especulativos: `dspark_aif25.gguf` (4,62 GiB) y `dspark_ait2.gguf` (3,93 GiB) son opcionales; el autor recomienda no usarlos por defecto en configuraciones respaldadas por almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Rendimiento en esta configuracion |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-ATX-AIPlus-GGUF (esta cuantizacion) | 551,88B (MoE) | no disponible | MIT | GGUF solo para llamAmpere | 15,4 tok/s decodificacion a 100K en 2× RTX 3090 |
| DeepSeek-V4.1-Flash-1214 (base, nativo FP4) | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) | No comparable en el mismo hardware; se usa como referencia de calidad (KLD 0,022) |
| Modelos MoE de ~550B con cuantizacion 4 bpw estandar (GGUF llama.cpp) | no disponible | no disponible | no disponible | llama.cpp estandar | No disponible en la informacion proporcionada |

No se dispone de información suficiente en la model card para una comparativa cuantitativa con alternativas concretas de la misma categoría; la única referencia es el modelo base nativo FP4 frente al que se evalúa la cuantización.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos GGUF no cargan en llama.cpp estándar; requieren llamAmpere v0.9.1 o superior (v0.9.2.3+ recomendado).
- Tamaño total muy elevado: ~296,3 GB de repositorio, con tronco de 164,35 GiB y tabla Engram de 103,00 GiB; no cabe en una única GPU de consumo ni en sistemas con almacenamiento limitado.
- La cuantización introduce degradación numérica: KLD media de 0,022, concordancia top-1 del 95,5% y una prueba funcional fallida de las cuatro reportadas. Una prueba funcional no superada es una señal de riesgo en producción y no se detalla cuál falla.
- Los drafters especulativos no mejoran el rendimiento en configuraciones respaldadas por almacenamiento (12,6 tok/s sin drafter frente a 10,8–11,2 tok/s con drafter).
- Riesgo de alucinación inherente a modelos de lenguaje grandes; la model card no reporta tasas de alucinación específicas.
- La longitud de contexto oficial del modelo base no está documentada en esta model card; solo se reportan pruebas prácticas hasta 100K de prompt y 524K de contexto agregado en modo multiusuario.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe más allá de lo que se deduce de un modelo DeepSeek.
- Licencia MIT declarada para esta redistribución cuantizada; las condiciones del modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) no se detallan en la model card y deben verificarse antes de uso comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Dependencia de hardware específico (NVMe Gen5, doble NVMe, 64 GiB de RAM) para alcanzar las cifras de rendimiento reportadas; en configuraciones más modestas el rendimiento puede degradarse significativamente.
- Requiere verificar integridad tras la descarga con `sha256sum -c SHA256SUMS.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/jakeatx/DeepSeek-V4.1-Flash-1214-ATX-AIPlus-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del runtime llamAmpere: https://github.com/JakeATX/llamAmpere
