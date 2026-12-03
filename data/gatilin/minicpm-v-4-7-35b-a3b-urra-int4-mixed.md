# gatilin/MiniCPM-V-4.7-35B-A3B-URRA-int4-mixed

## Resumen

MiniCPM-V-4.7-35B-A3B-URRA-int4-mixed es una cuantización AWQ de precisión mixta del modelo multimodal MiniCPM-V-4.7-35B-A3B, publicada por el usuario gatilin mediante la herramienta URRA (github.com/isLinXu/urra). El modelo base es un transformer híbrido con arquitectura MoE (Mixture of Experts) que combina 30 capas Gated DeltaNet con 10 capas de atención completa, 256 expertos por capa MoE (8 activos) y una torre de visión de 27 capas. El checkpoint cuantizado reduce el peso en disco de 65,59 GiB (BF16) a 20,17 GiB, un 69,2 % menos, manteniendo una perplejidad de 5,436 frente a 5,290 del original (+0,146).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo: el checkpoint int4 cabe en una única GPU de 24 GB o en un Mac con 32 GB de memoria unificada. La cuantización no es uniforme: aplica INT4 AWQ simétrico con grupo de 128 a los tensores de expertos MoE (91,5 % de los parámetros), INT8 W8A16 a las proyecciones lineales de atención lineal, y mantiene en BF16 exacto las capas de atención completa, los routers MoE, las compuertas de decaimiento DeltaNet, la torre de visión, el resampler, los embeddings y las normas.

El modelo está pensado para tareas de image-text-to-text conversacional, con licencia Apache 2.0 y compatibilidad con la librería transformers. Su tamaño real en safetensors es de 19.385.296.944 parámetros (19,39 B), inferior a los 35,213 B del modelo nativo, lo que refleja el empaquetado cuantizado de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 30 capas Gated DeltaNet + 10 capas de atención completa; torre de visión de 27 capas y resampler |
| Parámetros totales | 19.385.296.944 (checkpoint cuantizado); modelo base: 35,213 B |
| Parámetros activos | 8 expertos activos de 256 por capa MoE (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 AWQ simétrico zero-centered (g128) en expertos MoE; INT8 W8A16 en proyecciones de atención lineal; BF16 exacto en atención completa, routers, compuertas DeltaNet, visión, embeddings y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (6 shards), cargable con transformers y con el loader `urra_loader` incluido en el repo |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (una variante de atención lineal con estado recurrente) y capas de atención completa. La componente MoE consta de 256 expertos por capa con 8 activos, más 40 capas de shared_expert siempre activas. La parte multimodal la aporta una torre de visión de 27 capas con resampler, integrada mediante el wrapper `MiniCPMV4_7ForConditionalGeneration`.

La cuantización URRA aplica una asignación de precisión por rol: los 80 tensores fusionados de expertos MoE en 3D (91,5 % de los parámetros) pasan a INT4 AWQ con grupo de 128, reduciéndose de 60,00 a aproximadamente 15,5 GiB; las 90 proyecciones principales de atención lineal pasan a INT8 W8A16 (de 1,88 a 0,94 GiB); y se preservan en BF16 exacto (3,71 GiB) todas las capas de atención completa, los 40 shared_expert, los 80 routers MoE, las 60 compuertas de decaimiento DeltaNet `in_proj_a/b`, la torre de visión con resampler, `embed_tokens`, `lm_head` y las normas. El checkpoint supera una puerta de integridad con verificación `sha256` y `causality=0.0`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento multimodal: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Arquitectura MoE con 8 expertos activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.
- Soporte de atención lineal (Gated DeltaNet) para secuencias largas con coste reducido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en local para desarrolladores: el checkpoint int4 cabe en una GPU de 24 GB o en un Mac de 32 GB, lo que permite desplegar un modelo multimodal de 35 B (base) en estaciones de trabajo sin clúster. Se usaría con el loader `urra_loader` y el pipeline image-text-to-text de transformers.
- Análisis de documentos e imágenes en entornos con requisitos de privacidad: al ejecutarse en hardware local, los datos no salen del equipo; adecuado para procesar capturas, diagramas o documentación técnica sin enviar información a la nube.
- Prototipado rápido de aplicaciones multimodales: la licencia Apache 2.0 y la compatibilidad con transformers permiten integrar el modelo en notebooks y scripts de experimentación sin dependencia del paquete `urra` (el repo incluye un loader autónomo).
- Evaluación de cuantizaciones en producción: el checkpoint sirve como referencia para medir el impacto de la cuantización mixta (Δ PPL +0,146) antes de adoptar INT4 en pipelines reales.
- Investigación sobre arquitecturas híbridas MoE + DeltaNet: el modelo permite estudiar el comportamiento de atención lineal y MoE en tareas visión-lenguaje con un coste de memoria reducido.
- Despliegue en Mac con memoria unificada: verificado en Apple MPS con 20,19 GiB de RAM en vivo, lo que habilita demos locales de image-text-to-text en portátiles de gama alta.
- Generación de descripciones y etiquetado de imágenes a escala moderada: con 20,17 GiB en disco y 6 shards, se puede servir desde una sola máquina para tareas de anotación semiautomática.

## Benchmarks y rendimiento

| Checkpoint | Tamaño en disco | RAM MPS en vivo | WT103 PPL (4×128) | Δ PPL | Puerta de integridad |
|---|---:|---:|---:|---:|---|
| MiniCPM-V-4.7-35B-A3B nativo (BF16) | 65,59 GiB (16 shards) | ~65,6 GiB | 5,290 | 0,000 | — |
| MiniCPM-V-4.7-35B-A3B-URRA-int4-mixed | 20,17 GiB (-69,2 %, 6 shards) | 20,19 GiB | 5,436 | +0,146 | PASS (sha256, causality=0.0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son la perplejidad en WikiText-103 y las métricas de tamaño y memoria en Apple MPS.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,2 GiB en el checkpoint int4 (medido en MPS); en CUDA se espera un consumo similar, no confirmado en la información disponible.
- GPU recomendadas: una GPU con 24 GB de VRAM (por ejemplo, RTX 4090 o A10G) según la model card; también cabe en Apple Silicon con 32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB. No se confirma para GPUs de 16 GB.
- Opciones de despliegue: transformers con el loader `urra_loader` incluido en el repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-URRA-int4-mixed | 19,39 B (cuantizado); base 35,213 B | No disponible | WT103 PPL 5,436 | Apache 2.0 | Hugging Face (171 descargas) |
| MiniCPM-V-4.7-35B-A3B (BF16 nativo) | 35,213 B | No disponible | WT103 PPL 5,290 | No disponible en la información | Referenciado en la model card |
| Otras alternativas multimodales de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos multimodales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: +0,146 de perplejidad en WikiText-103 respecto al BF16, aunque la puerta de integridad se supera.
- El checkpoint cuantizado tiene 19,39 B de parámetros empaquetados frente a 35,213 B del modelo base; no debe confundirse el recuento de safetensors con el tamaño real del modelo original.
- Los idiomas soportados no están documentados; no se puede garantizar cobertura multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base MiniCPM-V-4.7-35B-A3B, no incluida en esta información.
- El despliegue requiere el loader `urra_loader` incluido en el repo o una integración manual con transformers; no se documenta compatibilidad con vLLM, llama.cpp u otros motores.
- El checkpoint fue verificado en Apple MPS; el rendimiento en CUDA no está confirmado en la información disponible.
- El repositorio tiene pocas descargas (171) y un solo like, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/MiniCPM-V-4.7-35B-A3B-URRA-int4-mixed
- Repositorio URRA: https://github.com/isLinXu/urra
