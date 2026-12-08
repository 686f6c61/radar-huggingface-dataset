# MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por MubitLabs, derivado del modelo base Qwen/Qwen4-35B-A3B mediante una tecnica de poda de expertos (REAP) que reduce el numero de expertos por capa de 256 a 192, es decir, un recorte del 25 por ciento. El checkpoint resultante contiene 47.906.330.515 parametros reales segun los pesos en safetensors, distribuidos en 40 capas MoE, y conserva la compatibilidad multimodal nativa del modelo original (pipeline image-text-to-text). El modelo esta especializado en generacion de codigo y ciberseguridad.

La propuesta de valor del autor es doble: por un lado, reducir la huella del checkpoint de 113,65 GB a 95,8 GB en BF16 (unos 47,9 GB en FP8, lo que permite servirlo en una unica GPU de 48 GB); por otro, superar al modelo base completo en las pruebas internas de codigo y seguridad, con un 91,67 por ciento frente al 85,42 por ciento en un conjunto de evaluacion de 48 muestras por dominio, manteniendo la retencion de MMLU general al 64,58 por ciento. Es relevante para equipos que necesitan un modelo de codigo y seguridad con requisitos de VRAM contenidos y licencia Apache 2.0.

El modelo se distribuye como checkpoint estandar de transformers, sin adaptadores ni ficheros de modelado personalizados, y requiere transformers 5.27 o superior. La licencia Apache 2.0 coincide con la del modelo base Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas MoE con 192 expertos por capa |
| Parametros totales | 47.906.330.515 (47,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (95,8 GB), FP8 estimado (~47,9 GB); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo es una variante del Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos. El proceso de compactacion REAP reduce el numero de expertos por capa de 256 a 192 (un 25 por ciento menos), lo que rebaja el tamano del checkpoint en 17,8 GB en BF16. Segun la model card, el ajuste posterior se orienta a dominios de codigo y ciberseguridad y se apoya en un conjunto de evaluacion disjunto de 48 muestras por dominio (ciencias de la computacion, ciberseguridad e inteligencia de amenazas, GPQA STEM y MMLU general). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La model card menciona que se conserva la compatibilidad multimodal nativa del modelo base (image-text-to-text), aunque no detalla la innovacion tecnica concreta de atencion ni mecanismos de decodificacion especulativa. El checkpoint no requiere trust_remote_code ni hooks de ejecucion, y se evaluo en BF16 sobre una NVIDIA H200.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Generacion y asistencia en codigo, con especializacion declarada en dominios de programacion.
- Razonamiento y conocimiento en ciberseguridad e inteligencia de amenazas (CTI).
- Compatibilidad multimodal imagen-texto heredada del modelo base (tag image-text-to-text).
- Capacidades generales de conocimiento STEM y MMLU, con retencion declarada del 100 por ciento respecto al base.
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso.
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y parches en busca de patrones inseguros, dada su especializacion en codigo y seguridad y su ventana de contexto (no documentada, a validar antes de produccion).
- Deteccion de vulnerabilidades en auditorias: uso como asistente para revisar fragmentos de codigo y senalar posibles fallos de seguridad, con validacion humana posterior.
- Generacion de codigo en entornos con VRAM limitada: al caber en FP8 en una unica GPU de 48 GB, es adecuado para servir autocompletado o generacion en infraestructura modesta.
- Analisis de inteligencia de amenazas (CTI): resumir y clasificar informes de amenazas, indicadores de compromiso y tacticas de adversarios, aprovechando el entrenamiento en el dominio de ciberseguridad.
- Asistente de documentacion tecnica y seguridad: redactar guias de remediacion y explicaciones de vulnerabilidades a partir de hallazgos de escaneo.
- Evaluacion comparativa interna de modelos de codigo: servir como referencia compacta frente al modelo base completo en pruebas de calidad de codigo y seguridad.
- Prototipado multimodal: al conservar la compatibilidad imagen-texto, puede emplearse en tareas que combinen capturas de pantalla o diagramas con texto, previa verificacion del soporte real en el checkpoint podado.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en BF16 sobre 1x NVIDIA H200 con trust_remote_code=False y n=48 por dominio:

| Modelo | Expertos/capa | Tamano BF16 (GB) | Code & Security (n=48) | GPQA STEM (n=48) | MMLU general (n=48) | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base completo) | 256 | 113,65 | 85,42% | 77,08% | 64,58% | 0,0000 |
| Baseline compacto C4 generico (192 expertos) | 192 | 95,8 | 79,17% | 77,08% | 70,83% | 0,4531 |
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct | 192 | 95,8 | 91,67% | 70,83% | 64,58% | 0,1507 |

El modelo supera al base en Code & Security (+6,25 pp) y mantiene MMLU general, pero cae en GPQA STEM (70,83% frente a 77,08%). No se han publicado resultados de benchmarks estandar como MMLU completo, HumanEval o GSM8K en la informacion disponible; las cifras anteriores son evaluaciones internas del autor con muestras pequenas (n=48).

## Requisitos de hardware

- VRAM estimada: ~47,9 GB en FP8 para servir en una unica GPU de 48 GB; ~95,8 GB en BF16 en memoria completa; con offload a RAM del host, ~54,8 GB en BF16 o ~27,4 GB en FP8 de VRAM.
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion), A100 80 GB o H100 para BF16 completo; una GPU de 48 GB (por ejemplo L40S o A6000 Ada) para FP8.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en BF16 ni FP8 sin cuantizacion adicional u offload agresivo; no se documentan formatos GGUF ni cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (>= 5.27) con device_map="auto"; no se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos/capa | Contexto | Code & Security (n=48) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct | 47,9B | 192 | no disponible | 91,67% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B (declarado) | 256 | no disponible | 85,42% | Apache 2.0 | Hugging Face |
| Baseline compacto C4 generico (192 expertos) | ~47,9B | 192 | no disponible | 79,17% | no disponible | no disponible |

No se dispone de datos de contexto ni de benchmarks estandar para comparar con otras familias de modelos; la comparativa se limita a las variantes documentadas por el autor.

## Limitaciones y advertencias

- Las evaluaciones proceden de conjuntos internos pequenos (n=48 por dominio) y no de benchmarks estandar, por lo que la ventaja reportada debe validarse en produccion.
- Caida en GPQA STEM (70,83% frente a 77,08% del base), lo que sugiere perdida de rendimiento en razonamiento cientifico general.
- La poda de expertos puede degradar capacidades no evaluadas; el KL medio de 0,1507 respecto al base indica divergencia de distribucion.
- Riesgo de alucinacion no cuantificado; no se documentan mitigaciones especificas.
- Idiomas soportados y longitud de contexto no documentados: verificar antes de desplegar en produccion multilingue o con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si hubiera terminos adicionales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del propio modelo.
- El soporte de tool calling, agentes y multimodal no esta confirmado en el checkpoint podado; validar empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
