# AllenGXM/zen-ingress-1-3b-sft-merged

## Resumen

Zen Ingress 1-3B (SFT Merged) es un modelo de lenguaje causal de 3.085.938.688 parametros (~3,09 mil millones) desarrollado por ZenithLLM y publicado en Hugging Face bajo el identificador AllenGXM/zen-ingress-1-3b-sft-merged. Se trata de un fine-tuning supervisado (SFT) de la primera etapa sobre Qwen/Qwen2.5-3B-Instruct, con foco declarado en razonamiento matematico, resolucion analitica de problemas paso a paso y seguimiento estructurado de instrucciones. El autor lo presenta como "Stage 1" de un pipeline de alineamiento que culmina en una version posterior entrenada con DPO.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con pesos fusionados (merged) en precision completa y publicados en formato safetensors. El repositorio ocupa 6,2 GB, coherente con un modelo de 3B en bf16/fp16. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia practica es limitada pero concreta: sirve como referencia para quien quiera reproducir o auditar el pipeline de fine-tuning de ZenithLLM, como punto de partida para experimentos de SFT sobre Qwen2.5-3B, o como modelo pequeno de razonamiento desplegable en hardware de consumo. Con solo 25 descargas y 1 like en el momento de la consulta, es un artefacto de investigacion mas que un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos fusionados tras SFT |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | No disponible para este checkpoint; el autor remite a GGUF IQ4_NL y Q5_K_M en la version DPO |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 6,2 GB) |
| Libreria | Transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | ZenithLLM/zen-ingress-dataset |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct sin modificaciones estructurales: un transformer decoder-only con atencion por causalidad estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings RoPE. El autor no documenta cambios en la configuracion del modelo base, por lo que se asume que la ventana de contexto, el tokenizador y la estructura de capas son las del checkpoint original de Qwen.

El entrenamiento corresponde a una etapa 1 de SFT sobre el dataset propietario ZenithLLM/zen-ingress-dataset, con los pesos resultantes fusionados en precision completa. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de tareas ni si se aplicaron tecnicas adicionales como empaquetado de secuencias, enmascaramiento selectivo de perdida o decodificacion especulativa. Tampoco se documentan hiperparametros (learning rate, epochs, batch size) ni la infraestructura utilizada. La innovacion tecnica declarada se limita al enfasis en razonamiento matematico y resolucion paso a paso; el alineamiento por preferencias (DPO) se reserva para la version posterior del pipeline.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas paso a paso, foco declarado del fine-tuning.
- Seguimiento de instrucciones estructuradas, segun la model card.
- Generacion de codigo basica, como capacidad heredada del modelo base (no reforzada explicitamente en este SFT).
- Soporte de tool calling y function calling: no confirmado por el autor para este checkpoint; el modelo base Qwen2.5-3B-Instruct lo soporta, pero el fine-tuning puede haber alterado este comportamiento.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base tenia cobertura multilingue amplia.
- Modo thinking explicito, vision o audio: no disponibles.

## Casos de uso

- Experimentacion academica con SFT: el checkpoint permite reproducir y auditar el pipeline de ZenithLLM comparando el modelo base con la version SFT y con la version DPO posterior, util para estudiar el efecto del fine-tuning supervisado en modelos de 3B.
- Prototipado de tutoria matematica: con enfasis declarado en resolucion paso a paso, puede emplearse en entornos de demostracion para generar explicaciones de ejercicios de algebra o aritmetica, siempre con validacion humana del resultado.
- Generacion de cadenas de razonamiento para sintesis de datos: util como generador de trazas de solucion en ingles que luego se filtran y se usan para entrenar modelos mayores o para construir datasets de evaluacion.
- Despliegue en hardware de consumo para demos: con ~3,09 B de parametros y pesos en safetensors de 6,2 GB, cabe en GPUs consumer de 8-12 GB en cuantizaciones de 4-8 bits, lo que permite demos locales de razonamiento sin infraestructura cloud.
- Base para fine-tuning especifico de dominio: al estar bajo Apache 2.0 y partir de Qwen2.5-3B, sirve como punto de partida para adaptaciones a dominios concretos (finanzas cuantitativas, fisica basica) con recursos modestos.
- Evaluacion comparativa de tecnicas de alineamiento: permite contrastar SFT frente a DPO sobre el mismo dataset y base, midiendo degradacion o mejora en tareas de matematicas y seguimiento de instrucciones.
- Filtrado y clasificacion de problemas matematicos: puede usarse para etiquetar o reformular enunciados en ingles dentro de pipelines de curacion de datasets, con supervision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, GSM8K, HumanEval, MATH ni comparaciones cuantitativas con el modelo base o con la version DPO.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB para pesos, con margen para contexto moderado en GPUs de 6-8 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para inferencia comoda; A100 o H100 solo si se busca throughput alto o lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits; en bf16 requiere al menos 10-12 GB para evitar offloading.
- Opciones de despliegue: transformers (formato nativo del repositorio), llama.cpp u Ollama tras conversion a GGUF, vLLM y TGI si se convierte y valida la configuracion. El autor solo publica GGUF para la version DPO, no para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Ingress 1-3B SFT Merged | ~3,09 B | No disponible | Razonamiento matematico, SFT | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen2.5-3B-Instruct (base) | ~3,09 B | No confirmado en esta ficha | Instrucciones generales, multilingue | Apache 2.0 | Ampliamente disponible |
| ZenithLLM zen-ingress-1-3b-dpo-merged | ~3,09 B | No disponible | Razonamiento alineado con DPO, GGUF incluidos | Apache 2.0 (segun model card referenciada) | Hugging Face |
| Modelos de 3B de la familia Llama 3.2 | ~3,2 B | No confirmado en esta ficha | Instrucciones generales | Licencia Llama | Ampliamente disponible |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint ni para la version DPO en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-3B-Instruct y entrenarse con un dataset propietario no descrito, los sesgos heredados y los introducidos por el SFT son desconocidos.
- Riesgo de alucinacion: elevado en un modelo de 3B orientado a matematicas; las cadenas de razonamiento pueden contener pasos plausibles pero incorrectos, por lo que requiere verificacion en cualquier uso real.
- Limitaciones de contexto e idioma: solo se declara ingles; el contexto maximo no se especifica y no debe asumirse el de Qwen2.5-3B-Instruct sin verificacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta la procedencia del dataset de SFT, lo que traslada al usuario la responsabilidad de auditar la licencia de los datos.
- Caveat de produccion: es un checkpoint intermedio ("Stage 1 SFT"), no la version final alineada; el propio autor remite a la version DPO para uso preferente.
- Sin cuantizaciones GGUF propias: el repositorio solo contiene safetensors, lo que obliga a convertir manualmente para llama.cpp u Ollama.
- Madurez baja: 25 descargas y 1 like indican ausencia de validacion por parte de la comunidad; no hay informes independientes de calidad.
- Riesgo de sobreajuste al dataset de matematicas: posible degradacion de capacidades generales del modelo base, no medida por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AllenGXM/zen-ingress-1-3b-sft-merged
- Version DPO referenciada por el autor: https://huggingface.co/ZenithLLM/zen-ingress-1-3b-dpo-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/ZenithLLM/zen-ingress-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
