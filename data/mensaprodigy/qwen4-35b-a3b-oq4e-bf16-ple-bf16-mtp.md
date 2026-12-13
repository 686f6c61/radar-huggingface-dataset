# mensaprodigy/Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP

## Resumen

MensaProdigy Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario mensaprodigy y publicada bajo licencia Apache-2.0. Se trata de un derivado orientado a oMLX (la implementación de MLX optimizada para Apple Silicon) que aplica cuantización de 4 bits al núcleo de pesos mientras mantiene en BF16 los tensores PLE (probablemente embedding posicional o de capa), el predictor MTP (multi-token prediction) y los tensores de visión.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parámetros nominales y aproximadamente 3B parámetros activos por token, según indica el sufijo A3B. El repositorio declara 56.823.261.843 parámetros totales en safetensors, lo que sugiere que el recuento real incluye tensores auxiliares y cabezas adicionales más allá de los 35B del nombre comercial. El pipeline es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantizaciones comunitarias para modelos MoE multimodales: reduce el peso a unos 64,6 GB indexados, incorpora una actualización del cabezal MTP del 7 de diciembre de 2026 orientada a decodificación especulativa y requiere oMLX 0.8.5 o superior. No incluye benchmarks de inferencia en la release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), variante qwen4_moe |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | ~3B (según sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e 4-bit (group size 64, calibración mejorada) en núcleo; BF16 en PLE, MTP y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (indexado, ~64,6 GB de payload) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (procesa imagen y texto). Esta release no entrena el modelo desde cero: es una cuantización del checkpoint upstream en la revisión 849378c8db0d4537b7c6731738147378729d8920. La arquitectura concreta (número de capas, dimensión oculta, número de expertos, mecanismo de atención) no se detalla en la model card proporcionada.

La innovación técnica de esta ficha es la disposición de precisión mixta: el núcleo de pesos se cuantiza a 4 bits con oQe (group size 64 y calibración mejorada), mientras que los tensores PLE, el predictor MTP y los tensores de visión se conservan en BF16 en sidecars separados. La actualización del 7 de diciembre de 2026 sustituye el cabezal MTP BF16 por la revisión upstream de esa fecha (31 tensores modificados, todos en MTP), con el objetivo declarado de acelerar la decodificación especulativa. No se especifican datos de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imágenes junto con texto.
- Procesamiento de imágenes: los tensores de visión se conservan en BF16, lo que preserva la calidad del codificador visual.
- Decodificación especulativa: el cabezal MTP en BF16 permite multi-token prediction para acelerar la generación.
- Cuantización compatible con oMLX: pensado para ejecutarse en Apple Silicon mediante la librería oMLX 0.8.5 o superior.
- Compatibilidad con transformers: la librería declarada es transformers y el repositorio incluye configuración, tokenizer y processor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato oQ4e con sidecars BF16 está diseñado para oMLX, de modo que un Mac con memoria unificada suficiente puede ejecutar el modelo sin GPU dedicada, aprovechando la cuantización de 4 bits para reducir el peso a ~64,6 GB.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinando el codificador visual en BF16 con el núcleo cuantizado.
- Prototipado de asistentes multimodales: desarrolladores que quieran validar flujos de conversación con imagen y texto en local antes de desplegar el modelo completo en servidor.
- Investigación sobre cuantización mixta: sirve como referencia para estudiar el impacto de mantener PLE, MTP y visión en BF16 mientras el núcleo va a 4 bits, comparando calidad frente al modelo base.
- Generación asistida con decodificación especulativa: el cabezal MTP actualizado permite experimentar con multi-token prediction en entornos MLX para medir aceleración de latencia.
- Evaluación de derivados comunitarios: útil para investigadores que necesitan reproducir o auditar una cuantización concreta antes de adoptarla en producción, dado que incluye BUILD-MANIFEST.txt con detalles de build y validación de tensores.
- Despliegue en estaciones de trabajo con memoria unificada: escenarios de oficina o laboratorio donde no hay GPU NVIDIA pero sí un equipo Apple de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta release no incluye benchmark de inferencia.

## Requisitos de hardware

- VRAM/memoria estimada: el payload indexado es de ~64,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de activaciones y contexto.
- GPU recomendadas: no aplica de forma directa; el formato está orientado a oMLX y Apple Silicon. Para GPUs NVIDIA no se documenta compatibilidad en esta release.
- Consumer GPU: no cabe en GPUs de consumo típicas (8-24 GB) en esta cuantización; requiere equipos Apple con memoria unificada alta (por ejemplo, configuraciones de 64 GB o más) o GPUs profesionales con VRAM suficiente.
- Opciones de despliegue: oMLX 0.8.5 o superior (recomendado por el autor); la librería declarada es transformers, aunque el formato oQe/oMLX es específico.
- Latencia y throughput: no disponibles; no se incluyen métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MensaProdigy Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP | 56,8B totales (~3B activos) | no disponible | Apache-2.0 | Hugging Face, 254 descargas | Cuantización oQ4e para oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (~3B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo original sin cuantizar |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | variable | no disponible | según autor | Hugging Face | No verificadas en la información disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- No se han publicado benchmarks de inferencia: no hay evidencia cuantitativa de la pérdida de calidad frente al modelo base por la cuantización a 4 bits.
- Idiomas soportados no documentados: la model card no especifica cobertura lingüística.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Dependencia de oMLX: el formato oQe está pensado para oMLX 0.8.5 o superior; su uso en otros runtimes (vLLM, llama.cpp, TGI) no está garantizado.
- Requisito de memoria elevado: ~64,6 GB de payload limita el despliegue a equipos con memoria unificada o VRAM amplia.
- Riesgo de alucinación: inherente a los modelos generativos; no se documenta mitigación específica en esta release.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el derivado; conviene revisar el BUILD-MANIFEST.txt y la model card upstream.
- Fecha de creación futura (2026-12-04): la ficha refleja los metadatos tal como aparecen en Hugging Face.
- Sin likes ni comunidad amplia (0 likes, 254 descargas): menor validación externa que el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mensaprodigy/Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream del 7 de diciembre (MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio del autor en Hugging Face: https://huggingface.co/mensaprodigy
