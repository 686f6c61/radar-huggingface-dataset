# AdaptiveChunking/tok26s1_moe_ident_ratio_s1

## Resumen

tok26s1_moe_ident_ratio_s1 es un modelo de investigación publicado por el colectivo AdaptiveChunking dentro de su línea de experimentos sobre tokenización dinámica a nivel de byte. No es un modelo de lenguaje conversacional al uso, sino un artefacto de entrenamiento que implementa una arquitectura H-Net con enrutador MoE (variante `hnet_moe_router`) construida sobre el framework beetle-hnet. El objetivo del experimento es estudiar cómo un modelo puede aprender a segmentar dinámicamente secuencias de bytes en lugar de depender de un tokenizador BPE fijo.

El modelo tiene 22.516.992 parámetros y se entrenó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino. La tarea interna es un objetivo de tipo `ratio` con decodificación de chunking basada en media móvil exponencial (EMA), y la semilla del experimento es la 1. El repositorio ocupa 6,8 GB porque incluye checkpoints intermedios completos con estado reanudable del entrenador, no solo los pesos finales.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para investigadores que trabajan en tokenización libre de vocabulario, modelos byte-level y arquitecturas con chunking adaptativo. No está pensado para despliegue en producción ni para tareas generativas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con enrutador MoE (`hnet_moe_router`), procesamiento byte-level |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 bytes por secuencia (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin versiones cuantizadas publicadas) |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas del corpus de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez y mapeados vía `tied_weights` en `config.json`), más `checkpoint.pt` de PyTorch para estado del entrenador |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (variante de red jerárquica con mecanismos de chunking dinámico) equipada con un enrutador de mezcla de expertos. El modelo opera directamente sobre bytes, sin tokenizador externo, y aprende a agrupar bytes en chunks mediante un mecanismo de decodificación EMA (`dechunk=ema`). El objetivo de entrenamiento es de tipo `ratio` sobre un esquema de fases con checkpoints guardados en una programación logarítmica en base 2 (pasos 0, 1, 2, 4, 6, 8, 16, ... hasta 2^k desde el inicio de cada fase, más el paso final).

El entrenamiento consistió en 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). No se documenta el número total de tokens vistos ni la composición exacta del dataset más allá de la lista de idiomas. No hay información sobre RLHF, DPO ni ajuste por preferencias: es un experimento de preentrenamiento puro orientado a estudiar el comportamiento del chunking. El repositorio incluye sondas de frontera FLORES+ (`probe/`) generadas al finalizar el entrenamiento, lo que sugiere que el interés del autor es evaluar la calidad de la segmentación en límites lingüísticos.

## Capacidades

- Procesamiento byte-level sin vocabulario fijo: acepta entrada como secuencia de bytes en bruto.
- Chunking dinámico adaptativo mediante decodificación EMA, orientado a descubrir fronteras de segmentación.
- Enrutamiento MoE sobre la representación jerárquica de la H-Net.
- Cobertura multilingüe limitada a los seis idiomas del corpus de entrenamiento (en, tr, ru, hi, th, zh).
- Reproducibilidad de experimentos: checkpoints intermedios reanudables con estado completo del entrenador.
- Sondas de evaluación de fronteras sobre FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en tokenización libre de vocabulario: el modelo sirve como banco de pruebas para comparar estrategias de chunking dinámico frente a tokenizadores BPE o SentencePiece en los seis idiomas entrenados.
- Estudio de modelos byte-level multilingües: permite analizar cómo se comporta una H-Net sobre escrituras con densidades de bytes muy distintas (chino frente a inglés, por ejemplo) sin la intermediación de un vocabulario.
- Reproducción de experimentos académicos: los checkpoints intermedios en programación log2 y el estado reanudable del entrenador permiten retomar el entrenamiento y estudiar la evolución del chunking fase a fase.
- Evaluación de fronteras lingüísticas: las sondas FLORES+ incluidas permiten medir la calidad de la segmentación en límites de palabra y morfema en múltiples idiomas.
- Análisis de enrutamiento MoE: al ser un modelo pequeño con enrutador, resulta útil para estudiar el equilibrio de carga entre expertos y el colapso de enrutadores en etapas tempranas del entrenamiento.
- Base para ablaciones de objetivos: el esquema `objective=ratio` con `dechunk=ema` puede compararse contra otras variantes del mismo framework beetle-hnet para aislar el efecto de cada componente.
- Docencia y divulgación: su tamaño reducido (22,5 M de parámetros) permite ejecutarlo en CPU y explicar arquitecturas H-Net y MoE sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (22,5 M de parámetros, ~90 MB), aunque el repositorio completo ocupa 6,8 GB por los checkpoints intermedios.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: PyTorch nativo (carga vía `torch.load` o `safetensors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un artefacto de investigación de nicho (H-Net byte-level con chunking dinámico) sin equivalentes públicos claros identificados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no se documenta pipeline de generación de texto, y la model card no describe capacidades conversacionales.
- Contexto limitado a 1024 bytes por secuencia, insuficiente para la mayoría de aplicaciones prácticas.
- Cobertura lingüística restringida a seis idiomas; el rendimiento fuera de ellos es desconocido.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de investigación sin ajuste por preferencias, no se han documentado mitigaciones.
- Sin cuantizaciones publicadas ni integración con frameworks de serving, lo que dificulta su uso en producción.
- El repositorio incluye estado completo del entrenador (`checkpoint.pt`), lo que infla el tamaño a 6,8 GB y requiere gestión cuidadosa del almacenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad y de documentación de sesgos desaconseja cualquier despliegue en producción sin validación adicional.
- El modelo fue creado en diciembre de 2026 según los metadatos, con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_ident_ratio_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
