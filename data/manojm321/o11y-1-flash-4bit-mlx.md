# manojm321/o11y-1-flash-4bit-mlx

## Resumen

o11y-1-flash-4bit-mlx es una cuantizacion en 4 bits del modelo `grafanalabs/o11y-1-flash`, un modelo vision-lenguaje de 27B parametros especializado en observabilidad, desarrollado por Grafana Labs y afinado a partir de `Qwen/Qwen3.8-27B`. Esta version concreta la publica el usuario `manojm321` mediante `mlx-vlm` 0.8.4 y esta pensada para ejecutarse en Macs con Apple Silicon, incluidos equipos con 24 GB de memoria unificada. El modelo resuelve tareas de generacion de consultas LogQL, diagnostico de incidentes y agentes de observabilidad integrados con Grafana y Loki.

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, un transformer hibrido que combina capas Gated DeltaNet (atencion lineal) con capas de atencion completa, lo que reduce el coste del contexto largo. La cuantizacion usa un esquema afino de 4 bits con grupo de 64, resultando en 4,695 bits por peso y un repositorio de 14,97 GiB repartido en tres shards. El checkpoint original en BF16 ocupa 55,56 GB, de modo que la cuantizacion reduce el peso aproximadamente a la cuarta parte.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B especializado en observabilidad en hardware de consumo Apple, algo imposible con el checkpoint BF16. Se distribuye bajo licencia Apache 2.0, igual que los modelos base, y cuenta con un drafter MTP companion para decodificacion especulativa. No obstante, el autor advierte que el comportamiento y la precision pueden diferir ligeramente del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (hibrida Gated DeltaNet + atencion completa) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (la model card menciona ventanas modestas de 8k-16k en 24 GB) |
| Tipos de cuantizacion | 4-bit afino, group-size 64 (4,695 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 14,97 GiB |

## Arquitectura y entrenamiento

El modelo base `grafanalabs/o11y-1-flash` es un vision-lenguaje afinado desde `Qwen/Qwen3.8-27B`. La arquitectura `Qwen3_5ForConditionalGeneration` combina capas de atencion lineal Gated DeltaNet con capas de atencion completa; segun la model card, las capas de atencion completa usan 4 cabezas KV, lo que reduce la memoria del cache KV y facilita el contexto largo en hardware limitado. El checkpoint original esta en BF16 y ocupa 55,56 GB.

Esta ficha es solo una conversion y cuantizacion de los pesos BF16 originales a formato MLX 4-bit mediante `mlx-vlm` 0.8.4 con `mlx[cpu]`. Los tensores MTP (multi-token prediction) se extrajeron a un repositorio companion separado (`manojm321/o11y-1-flash-4bit-mlx-mtp`, 246,52 MiB), presumiblemente para decodificacion especulativa, aunque la model card no detalla el metodo de entrenamiento del modelo base. Para la metodologia de entrenamiento, benchmarks `o11y-bench 1.1` e integracion con Grafana MCP, el autor remite a la model card del modelo original.

## Capacidades

- Generacion de texto y razonamiento especializado en observabilidad (consultas LogQL, diagnostico de incidentes).
- Vision-lenguaje: pipeline `image-text-to-text`, admite entradas de imagen y texto.
- Generacion de consultas para Grafana y Loki.
- Integracion con agentes y Grafana MCP (segun la model card del modelo base).
- Capacidades conversacionales multi-turno.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Decodificacion especulativa mediante drafter MTP companion.

## Casos de uso

- Generacion de consultas LogQL: el modelo puede producir consultas para detectar picos de errores por servicio en una ventana temporal, como muestra el ejemplo de la model card ("Write a LogQL query to find error spikes per service over the last 1h").
- Diagnostico de incidentes en produccion: a partir de capturas de dashboards de Grafana o texto de logs, el modelo puede interpretar el estado del sistema y proponer hipotesis de causa raiz, aprovechando su naturaleza vision-lenguaje.
- Agentes de observabilidad: integrado con Grafana MCP, puede encadenar pasos de consulta, analisis y respuesta en flujos multi-step sobre datos de monitorizacion.
- Asistente para SRE en portatil: al caber en Macs de 24 GB, permite a ingenieros de fiabilidad ejecutar localmente un asistente especializado sin enviar datos de telemetria a la nube.
- Analisis de imagenes de paneles: al aceptar entrada image-text, puede revisar capturas de dashboards y explicar anomalias visuales (caidas, picos, umbrales superados).
- Prototipado offline en Apple Silicon: con `mlx-vlm` u `oMLX` (servidor compatible con OpenAI), se puede montar un endpoint local para pruebas de integracion antes de desplegar el modelo BF16 en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `o11y-bench 1.1` en la ficha del modelo base, pero no reproduce cifras en esta ficha.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 14,97 GiB; con contexto de 8k-16k cabe en Macs de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas de memoria unificada. No se mencionan GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: si, en Macs de 24 GB; en el limite, puede requerir `sudo sysctl iogpu.wired_limit_mb=20480` para evitar spilling en Metal.
- Opciones de despliegue: `mlx-vlm` (CLI, >=0.3.12 con `transformers>=5.3.0`) y `oMLX` (servidor compatible con OpenAI en macOS, con `--memory-guard-gb 19` recomendado en equipos de 24 GB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| o11y-1-flash-4bit-mlx (esta ficha) | 27,36B | no disponible | 4-bit MLX (4,695 bpw) | Apache 2.0 | Apple Silicon, mlx-vlm, oMLX |
| grafanalabs/o11y-1-flash (BF16 original) | 27B | no disponible | BF16 (55,56 GB) | Apache 2.0 | Requiere hardware de mayor capacidad |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Servidores GPU |

La comparativa con otras cuantizaciones 4-bit del mismo modelo (por ejemplo, GGUF) no esta disponible en la informacion proporcionada. El modelo base Qwen3.8-27B no esta especializado en observabilidad, por lo que o11y-1-flash anade dominio vertical sobre el mismo tamano.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede alterar el comportamiento y la precision respecto al checkpoint BF16 original; el autor lo advierte explicitamente.
- En Macs de 24 GB el contexto queda limitado a ventanas modestas (8k-16k); contextos mayores pueden provocar spilling en memoria.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de 27B, es esperable en consultas tecnicas, pero no hay datos.
- Idiomas soportados: no disponible; no se confirma soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (`grafanalabs/o11y-1-flash` y `Qwen/Qwen3.8-27B`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la mayoria de referencias; conviene verificar la vigencia del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manojm321/o11y-1-flash-4bit-mlx
- Drafter MTP companion: https://huggingface.co/manojm321/o11y-1-flash-4bit-mlx-mtp
- Modelo base (Grafana Labs): https://huggingface.co/grafanalabs/o11y-1-flash
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
