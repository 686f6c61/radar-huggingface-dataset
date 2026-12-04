# meltingfeet/Backup2026-11-27-Lffyfx-Genesis3.6-35B-A3B-Uncensored-GGUF

## Resumen

Backup2026-11-27-Lffyfx-Genesis3.6-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen3.6, publicado por el usuario meltingfeet en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 34.660.610.688 parametros totales (aproximadamente 34,7 mil millones) y 3 mil millones de parametros activos por token, segun indica el sufijo "35B-A3B" de su nombre. El modelo es multimodal, con pipeline image-text-to-text, e incorpora una variante "uncensored" que elimina los filtros de alineacion del modelo original.

El modelo base es HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez una modificacion del Qwen3.6 de Alibaba. La ficha incluye referencias a tecnicas como "Noise Gate", "Genesis" e "Hermes" (vinculado a function calling), asi como un dataset de NousResearch para function calling. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es doble: por un lado, documenta una variante no oficial de un modelo Qwen reciente con capacidades multimodales y de tool calling; por otro, advierte de que se trata de un artefacto derivado, con trazabilidad limitada y sin benchmarks publicados en la informacion disponible, lo que exige cautela antes de usarlo en produccion. El repositorio ocupa 116,8 GB, coherente con multiples cuantizaciones GGUF del modelo de ~35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, multimodal (image-text-to-text) |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (segun el sufijo "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; niveles concretos no disponibles) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 116,8 GB con cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mixture of Experts, tal como indica el sufijo "35B-A3B" y la etiqueta "moe": aproximadamente 34,7 mil millones de parametros totales con unos 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La etiqueta "vision" y el pipeline image-text-to-text confirman que incorpora un encoder visual para tareas de imagen y texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

El modelo base (HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive) es una variante "uncensored" y "aggressive" de Qwen3.6, presumiblemente con ajuste fino o ablacion de las capas de rechazo. La ficha menciona tecnicas como "Noise Gate", "Genesis" e "Hermes", asi como el dataset NousResearch/hermes-function-calling-v1, lo que sugiere un entrenamiento orientado a function calling, aunque no se detalla el proceso de RLHF/DPO ni las innovaciones tecnicas concretas. La referencia arxiv:2605.29843 aparece en las etiquetas, pero no se dispone de su contenido para describir la metodologia.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas think para razonamiento (segun la model card del modelo base).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte de function calling / tool calling, con dataset Hermes-function-calling-v1 como referencia de entrenamiento.
- Capacidades de agente y razonamiento multi-paso (etiquetas "conversational", "endpoints_compatible").
- Multilingue: ingles, chino y otros idiomas (etiqueta "multilingual").
- Variante "uncensored": responde sin los filtros de rechazo del modelo original.
- Compatible con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio (longitud de contexto no disponible) y tool calling para consultar sistemas internos, lo que lo hace adecuado para asistentes de soporte.
- Generacion de codigo y automatizacion de pipelines: el soporte de function calling permite integrarlo en flujos de CI/CD y agentes que invocan APIs o ejecutan comandos.
- Analisis de imagenes en documentacion tecnica: al ser image-text-to-text, puede describir capturas, diagramas o esquemas y combinarlos con texto para generar resumenes.
- Investigacion sobre alineacion y censura: la variante "uncensored" resulta util para estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Prototipado rapido en local: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, ideal para pruebas de concepto.
- Asistentes multilingues en ingles y chino: adecuado para aplicaciones que requieran ambos idiomas y contexto conversacional.
- Generacion de agentes con razonamiento multi-paso: las etiquetas think y el soporte de tool calling permiten construir agentes que planifican y ejecutan tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo MoE de ~35B en GGUF, las cuantizaciones Q4_K_M ocupan aproximadamente 20-22 GB; Q5_K_M en torno a 24-26 GB; Q8_0 cerca de 37 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos confirmados del repo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas o contexto largo; RTX 4090 (24 GB) para Q4_K_M; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones muy bajas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Backup2026-11-27-Lffyfx-Genesis3.6-35B-A3B-Uncensored-GGUF | ~34,7B (MoE, ~3B activos) | no disponible | Apache 2.0 | Gated en HF |
| Qwen3.6-35B-A3B (original) | ~35B (MoE) | no disponible | Apache 2.0 (segun Qwen) | Publico |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~35B (MoE) | no disponible | Apache 2.0 | Publico |
| Modelos densos ~30B (p. ej., variantes Qwen) | ~30B | variable | variable | Publico |

La comparativa se limita a la informacion disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo derivado no oficial: no es una publicacion de Alibaba ni de Qwen; la trazabilidad del ajuste fino es limitada.
- Variante "uncensored": puede generar contenido inapropiado, ofensivo o ilegal; no apta para produccion sin moderacion externa.
- Riesgo de alucinacion: sin benchmarks publicados, no hay evidencia de robustez factual.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado.
- Contexto e idiomas: longitud de contexto no disponible; idiomas declarados en, zh y multilingual, sin garantia para castellano.
- Licencia Apache 2.0 declarada, pero al ser un derivado conviene verificar la compatibilidad con la licencia del modelo base original.
- Repositorio de 116,8 GB: requiere espacio en disco y ancho de banda considerables.
- Sin datos de benchmarks ni de entrenamiento detallados: no recomendable para decisiones de produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-11-27-Lffyfx-Genesis3.6-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Paper referenciado (etiqueta): arxiv:2605.29843 (no disponible el contenido)
