# agibeliver/GigaChat4-37B-Abliterated-MLX-4bit

## Resumen

GigaChat4-37B-Abliterated-MLX-4bit es una cuantizacion en 4 bits (MLX affine) del checkpoint BF16 GigaChat4-37B-Abliterated, un modelo de lenguaje de 37.471.467.328 parametros derivado de la familia GigaChat4 y modificado mediante la tecnica de "abliteration" para eliminar los mecanismos de rechazo alineados. El autor del artefacto es el usuario de Hugging Face `agibeliver`, que publica tanto el checkpoint completo en BF16 como esta version optimizada para Apple Silicon.

El modelo esta empaquetado especificamente para el runtime MLX (Apple Silicon), con 33 shards de pesos que ocupan 21,64 GB en el repositorio, y se distribuye bajo licencia MIT. Esta pensado para ejecucion local en Macs con memoria unificada suficiente, con instrucciones concretas para LM Studio y `mlx-lm`, incluyendo un modulo de arquitectura propio (`gigachat4.py`) que debe copiarse al runtime activo.

Su relevancia es doble: por un lado, permite ejecutar un modelo de casi 37.500 millones de parametros en hardware de consumo Apple Silicon a 4 bits; por otro, la variante "abliterated" elimina las capas de rechazo, lo que tiene implicaciones importantes de seguridad y cumplimiento que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GigaChat4; detalles exactos no disponibles) |
| Parametros totales | 37.471.467.328 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens verificados en la prueba del autor; maximo nativo no disponible |
| Tipos de cuantizacion | MLX affine 4-bit (checkpoint BF16 disponible en el repo base) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 33 shards, 21,64 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia GigaChat4 y su naturaleza de transformer de 37.471 millones de parametros. No se especifican el numero de capas, dimensiones ocultas, tipo de atencion ni si incorpora componentes MoE. El checkpoint original se distribuye en BF16 y esta version es una conversion a MLX affine 4-bit realizada a partir del checkpoint "Trial9 v2 NF4" del autor, lo que sugiere un proceso de cuantizacion en varias etapas (NF4 intermedio y posterior conversion a MLX).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. La unica modificacion documentada es la "abliteration", que elimina o atenua las direcciones de rechazo en el espacio de activaciones; el autor no publica la metodologia exacta ni los parametros empleados. El modulo `gigachat4.py` incluido en el repositorio implementa la arquitectura para el runtime MLX y es necesario para cargar el modelo.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento y respuesta a preguntas, con soporte de plantilla de chat y opcion de modo razonamiento (`reasoning: true/false` en la configuracion de plantilla).
- Generacion de codigo y matematicas basicas: la model card incluye un ejemplo de aritmetica (`17 × 24`).
- Conversaciones multi-turno gracias a la ventana de contexto de 8192 tokens verificada.
- Capacidad multilingue limitada a ruso e ingles segun los metadatos.
- Sin rechazo alineado (abliterated): el modelo no aplica las capas de negativa tipicas de los modelos alineados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otras modalidades.

## Casos de uso

- Asistencia conversacional en ruso: el modelo puede mantener dialogos multi-turno en ruso con contexto de hasta 8192 tokens, adecuado para chatbots de atencion al usuario en ese idioma sobre Apple Silicon.
- Traduccion ru-en y en-ru: al estar entrenado en ambos idiomas, sirve para tareas de traduccion y parafraseo en local sin depender de APIs externas.
- Generacion de codigo en local: util para autocompletado y explicacion de fragmentos en entornos de desarrollo sobre macOS, con la ventaja de no enviar codigo a servidores externos.
- Procesamiento de documentos largos: la ventana de 8192 tokens permite resumir articulos, informes o contratos en ruso o ingles dentro de un Mac con 48 GiB o mas de memoria unificada.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas frente al modelo original y analizar sesgos.
- Prototipado de aplicaciones MLX: sirve como banco de pruebas para desarrolladores que quieran validar pipelines `mlx-lm` o LM Studio con un modelo de gran tamano en hardware Apple.
- Educacion y experimentacion: permite a estudiantes e investigadores ejecutar un modelo de 37B en un portatil o Mac Studio sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- Memoria: el autor verifico la generacion en un Mac Apple Silicon con 48 GiB de memoria unificada a 8192 tokens de contexto. El repositorio ocupa 21,64 GB en disco, por lo que se recomienda un minimo de 32 GiB de memoria unificada y 48 GiB para contextos largos.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPUs NVIDIA.
- Consumer GPU: no aplica en el sentido tradicional; el equivalente es un Mac con memoria unificada suficiente. En GPUs NVIDIA no se puede ejecutar este checkpoint MLX.
- Despliegue: LM Studio (runtime MLX 1.15.2, directorio `@45`; runtime 1.14.0 usa `@42`) y `mlx-lm` 0.32.2 con `mlx` 0.32.5 y `transformers` 5.24.1. Requiere copiar manualmente `gigachat4.py` al directorio de modelos de `mlx_lm`.
- Configuracion critica: en LM Studio debe fijarse `Max Concurrent Predictions` a 1; con el valor por defecto, el runtime 1.15.2 puede fallar con `No module named 'mlx_vlm.speculative.drafters.gigachat4'`.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| GigaChat4-37B-Abliterated-MLX-4bit | 37,47 B | 8192 verificado | MLX 4-bit | MIT | Apple Silicon |
| GigaChat4-37B-Abliterated (BF16) | 37,47 B | no disponible | BF16 | MIT | Multiples |
| Modelos GigaChat oficiales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria, por lo que la comparacion se limita a parametros, formato y licencia. Cualquier comparacion de calidad requeriria benchmarks que no se han publicado.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado las capas de rechazo, por lo que puede generar contenido que los modelos alineados bloquearian. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o codigo; no se documentan evaluaciones de fidelidad.
- Idiomas limitados a ruso e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto maximo nativo no documentado; el valor de 8192 tokens es el verificado en la prueba del autor, no necesariamente el limite del modelo.
- Requiere copiar manualmente el modulo `gigachat4.py` al runtime MLX; sin este paso el modelo no carga. La instalacion es fragil ante actualizaciones del runtime.
- Solo funciona en Apple Silicon; no hay soporte para CUDA, ROCm ni CPU generica.
- La licencia MIT permite uso comercial, pero el uso de un modelo sin alineacion puede incumplir politicas de plataformas o normativas sectoriales; se recomienda revision legal.
- El repositorio tiene 0 descargas y solo 2 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria amplia.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente en ruso e ingles, es probable que presente sesgos culturales y linguisticos de esos corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated-MLX-4bit
- Checkpoint BF16 y model card completa: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- LM Studio: https://lmstudio.ai
