# F1nderr2/Qwen4-35B-A3B-UNCENSORED-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-UNCENSORED-Radiance-IQ8R es una conversion al formato nativo `.rad` del motor de inferencia Radiance del modelo Qwen4-35B-A3B, en su variante sin censura publicada por DealignAI. El autor de la ficha en Hugging Face es F1nderr2. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con capacidad de vision, pensado para entrada imagen-texto (`image-text-to-text`), que empaqueta en un unico fichero de 54,4 GiB el tronco cuantizado, la torre de vision (mmproj) y una cabeza MTP de decodificacion especulativa.

El modelo resuelve el problema de desplegar un MoE de 35B parametros totales con 3B activos y contexto de 256K tokens en hardware de consumo, mediante reparto por niveles (`expert_tiered`) entre VRAM, RAM del sistema y disco. Su relevancia reciente radica en que demuestra inferencia de un modelo de esta escala en una GPU consumer de 16 GB (AMD Radeon RX 9070 XT), con velocidades declaradas de 90-135 tok/s en sesiones agenticas y TTFT de 0,9 s con la cache de prefijo caliente.

La licencia es la DealignAI Community Model License v0.3, que se aplica a las modificaciones de DealignAI sobre el modelo base de Qwen (Apache 2.0). los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con cabezas MTP (multi-token prediction) y torre de vision |
| Parametros totales | 35B (denominacion del modelo; numero exacto de parametros no disponible) |
| Parametros activos | 3B (denominacion A3B; numero exacto no disponible) |
| Longitud de contexto | 262.144 tokens (256K), longitud integrada en el checkpoint |
| Tipos de cuantizacion | IQ8R (expertos enrutados y lineales en int8, error relativo ~6e-3; hyper-connections y tensores pequenos en fp8 E4M3, ~2.5e-2; normas y embeddings en bf16) |
| Idiomas soportados | no disponible |
| Licencia | DealignAI Community Model License v0.3 (`dealignai-community-v0.3`); modelo base Qwen bajo Apache 2.0 |
| Formato de pesos | `.rad` (formato nativo de Radiance); los GGUF de origen (tronco Q8_0, MTP Q8_0, mmproj BF16) se fusionaron en un unico checkpoint |

## Arquitectura y entrenamiento

La arquitectura es un MoE con 35B parametros totales y 3B activos por token, identificado en las etiquetas como `qwen4-moe`. El checkpoint integra tres componentes en un solo fichero `.rad`: el tronco de texto cuantizado en Q8_0 antes de la reconversion a IQ8R, la torre de vision (mmproj) en BF16 y la cabeza MTP de decodificacion especulativa, declarada con `qwen4exp.mtp_num_hidden_layers=1`. Segun la model card, la cuantizacion IQ8R aplica int8 a los expertos enrutados y a las capas lineales, fp8 E4M3 a las hyper-connections y a tensores pequenos, y mantiene en bf16 las normas y los embeddings.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Las modificaciones de DealignAI sobre el modelo base de Qwen incluyen calibracion con imatrix, cabezas MTP/Engram y ediciones para eliminar la censura, segun los creditos recogidos en la model card. La decodificacion especulativa mediante la cabeza MTP reporta una tasa de aceptacion de borradores del 30-80% segun el contenido.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento (etiquetas think), segun las etiquetas `reasoning` y `uncensored` de la model card.
- Entrada multimodal imagen-texto: soporte de imagenes y OCR; el pipeline de vision del servidor acepta tambien fotogramas de video, aunque esa ruta no se probo en la conversion.
- Tool calling y function calling, verificado con sesiones de mas de 300 turnos y 11 herramientas.
- Uso agentico con razonamiento multi-paso sobre contexto largo: verificado con prompts de 239K tokens.
- Contexto de 256K tokens con cache de prefijo en memoria del host.
- Decodificacion especulativa con cabeza MTP declarada (2 tokens borrador por paso en la configuracion de ejemplo).
- Capacidades multilingues: no disponible.
- Variante sin censura: el autor la presenta como `uncensored`, con modificaciones de DealignAI que eliminan los mecanismos de rechazo.

## Casos de uso

- Agentes de programacion con sesiones largas: el modelo admite sesiones de mas de 300 turnos con 11 herramientas y, sobre la configuracion probada, mantiene 90-135 tok/s en decodificacion; adecuado para asistentes de codigo que llaman a herramientas en bucle con contexto acumulado.
- Analisis de documentos extensos: con 256K tokens de contexto y TTFT de 0,9 s sobre cache de prefijo de 204.800 tokens, se puede procesar un libro, expediente o base de codigo completa en una sola peticion tras una primera fase de preprimera larga (~91 s para un prompt de 205K tokens en frio).
- OCR y extraccion de datos de imagenes: la torre de vision integrada permite pasar capturas, facturas o formularios como imagen y obtener texto estructurado; el autor verifico entrada de imagen con OCR a las velocidades declaradas.
- Atencion al cliente multi-turno: conversaciones largas en las que la cache de prefijo evita recomputar el historial; se recomienda ajustar `prefix-cache-mib` a ~2944 MiB para conservar una conversacion completa de 256K tokens.
- Inferencia en puesto de trabajo con GPU consumer: con ~7,5 GiB de VRAM reclamados (2,3 GiB de pesos estaticos, 3 GiB de cache KV en i8 y arena de activaciones) cabe en tarjetas de 16 GB, pero requiere ~34 GiB de RAM fijada en el host para los expertos enrutados; apto para entornos de desarrollo con 64 GB de DDR5.
- Razonamiento sin restricciones tematicas: la variante sin censura permite escenarios de investigacion en los que los filtros de rechazo del modelo base interfieren, como analisis de seguridad ofensiva o generacion de contenido sensible, sujeto a la licencia aplicable.
- Servicio local con API compatible con OpenAI: Radiance expone un endpoint OpenAI-compatible y permite integrar el modelo en pipelines internos con `max-num-seqs: 1` y colocacion `expert_tiered`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Los unicos datos medidos disponibles son de velocidad e inferencia, obtenidos en un escritorio de consumo:

| Metrica | Valor |
|---|---|
| GPU | AMD Radeon RX 9070 XT 16 GB (RDNA 4) |
| CPU | AMD Ryzen 7 7800X3D |
| RAM | 64 GB DDR5 |
| Decodificacion, sesiones agenticas con tool calling | ~90-135 tok/s |
| Decodificacion, prompts cortos | ~75-100 tok/s |
| Decodificacion, contextos de 200K+ tokens | ~75-100 tok/s |
| Prefill en frio (prompt de 4K tokens) | ~3.700 tok/s |
| TTFT con prompt de 205K tokens en frio | ~91 s |
| TTFT con acierto de cache de prefijo (204.800 tokens) | ~0,9 s |
| Aceptacion de borradores MTP | ~30-80% (segun contenido) |
| Carga del modelo desde disco | ~15 s |

Las cifras corresponden a un unico usuario, tamano de lote 1, MTP activado, Radiance 2.13.0 sobre Arch Linux, con los ajustes de `settings.yaml`.

## Requisitos de hardware

- VRAM estimada: ~7,5 GiB reclamados en la configuracion probada (2,3 GiB de pesos estaticos, 3 GiB de cache KV en i8 y arena de activaciones). El modelo completo ocupa 54,4 GiB y no cabe en VRAM por si solo.
- RAM del sistema: ~34 GiB de pool de host fijado para los expertos enrutados (`host-pool-mib: 32768`) mas la cache de prefijo y las ranuras de checkpoint; se recomiendan 64 GB para la configuracion de ejemplo.
- Disco: conviene NVMe, porque la tabla n-gram (Engram) de 19 GiB se mapea en memoria desde el `.rad` y se lee a traves de la cache de paginas; el equipo de referencia reporta ~3,8 GB/s de lectura.
- GPUs recomendadas: el autor probo una AMD Radeon RX 9070 XT de 16 GB; por VRAM reclamada en teoria cabe en cualquier GPU de >=16 GB, pero no hay pruebas publicadas con NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue: Radiance (unico motor verificado, con configuracion `settings.yaml`, colocacion `expert_tiered` y API compatible con OpenAI). No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI para el formato `.rad`; los GGUF de origen de DealignAI existen, pero esta conversion no se ha probado en otros motores.
- Latencia y throughput: segun la tabla de la seccion anterior (90-135 tok/s de decodificacion, ~3.700 tok/s de prefill en frio, ~0,9 s de TTFT con cache caliente).
- Ajustes de produccion recomendados por el autor: `LimitMEMLOCK=infinity` (systemd) o `--ulimit memlock=-1` (Docker) para evitar el aviso `mlock2: Cannot allocate memory` con el limite por defecto de 8 MiB; gobernador de CPU en `performance`; `prefix-cache-mib` elevado (~2944 MiB) para sesiones agenticas largas; `max-model-len` hasta 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-Radiance-IQ8R (esta ficha) | 35B totales / 3B activos | 256K | 90-135 tok/s en RX 9070 XT 16 GB | DealignAI Community v0.3 | Radiance (`.rad`) |
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF (origen) | 35B totales / 3B activos | no disponible en la informacion | no disponible | DealignAI Community v0.3 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

Las comparativas de rendimiento con modelos de terceros de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: la calidad del modelo no se puede evaluar con datos estandar (MMLU, HumanEval, GSM8K) a partir de esta ficha.
- La variante esta marcada como `uncensored`: las ediciones de DealignAI eliminan mecanismos de rechazo, lo que aumenta el riesgo de contenido inapropiado o inseguro en produccion y exige filtros propios.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con etiquetas think no garantiza veracidad en contextos largos.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento en castellano ni en otros idiomas.
- El modelo no cabe en VRAM solo: depende de 34 GiB de RAM fijada y de una tabla Engram de 19 GiB mapeada desde NVMe; en maquinas con menos RAM los expertos pasan a niveles mas lentos y el prefill se degrada.
- Con `prefix-cache-mib: 512` solo se retienen ~44,5K tokens; en sesiones agenticas largas se evicta contexto y se recomputa.
- Licencia restrictiva: la DealignAI Community Model License v0.3 se aplica a las contribuciones de DealignAI; deben revisarse las clausulas sobre uso comercial y alojamiento de inferencia antes de desplegar en produccion.
- Riesgo de deriva por cuantizacion: IQ8R introduce error relativo de ~6e-3 en expertos y lineales y ~2.5e-2 en hiperconexiones, que puede afectar tareas sensibles a precision.
- La ruta de entrada de video no fue probada en esta conversion, aunque el pipeline de vision la acepte.
- Velocidad y despliegue reportados por un unico autor en hardware AMD y el motor Radiance 2.13.0; no hay validacion independiente.
- Esta conversion no esta afiliada ni respaldada por DealignAI ni por el equipo de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/F1nderr2/Qwen4-35B-A3B-UNCENSORED-Radiance-IQ8R
- Modelo de origen (GGUF): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia DealignAI v0.3: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
