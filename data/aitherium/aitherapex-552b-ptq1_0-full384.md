# Aitherium/AitherApex-552B-PTQ1_0-Full384

## Resumen

AitherApex-552B-PTQ1_0-Full384 es una cuantización de 1 bit ternaria (PTQ1_0) del modelo MoE DeepSeek-V4.1-Flash, publicada por Aitherium. Mantiene el 100 % de los expertos enrutados (384/384 por capa, sin poda) y se distribuye en formato GGUF (tipo 150) para el motor personalizado `awzeal_deepseek_v4.cu`. El modelo está pensado para ejecutarse en un clúster de escritorio formado por una NVIDIA DGX Spark GB10 (121 GiB) y una GeForce RTX 5090 (32 GiB), comunicadas mediante un salto TCP de 40 KiB en FP16 por token.

La relevancia de esta ficha radica en su enfoque: llevar un modelo de 552B parámetros a hardware de escritorio mediante cuantización ternaria extrema y paralelismo de pipeline entre dos nodos Blackwell, con un rendimiento reportado de 18,37 tok/s en batch=1 sin coste de nube. El modelo base es DeepSeek-V4.1-Flash, un MoE con un artefacto adicional de "Engram" en NVMe de 194,56 GiB.

La información disponible proviene únicamente de la model card del autor; no se han publicado resultados de benchmarks independientes ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en DeepSeek-V4.1-Flash, con 384 expertos enrutados por capa |
| Parametros totales | 552B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1 bit ternario, GGUF type 150) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (type 150) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) de DeepSeek-V4.1-Flash, un MoE de 552B parámetros con 384 expertos enrutados por capa. La cuantización emplea un esquema ternario de 1 bit denominado PTQ1_0, almacenado en GGUF con el tipo 150, específico para el runtime `awzeal_deepseek_v4.cu`. El autor indica que se construyó mediante "Zero-Staging Sliding-Window Mesh Quantization" y que no se aplicó poda (0 % de pruning, 384/384 expertos).

El despliegue propuesto divide el modelo entre dos GPUs Blackwell (DGX Spark GB10 de 121 GiB y RTX 5090 de 32 GiB) con paralelismo de pipeline, intercambiando un estado oculto de 40 KiB en FP16 por token a través de TCP. Además, el modelo hace uso de un artefacto "Engram" de 194,56 GiB almacenado en NVMe. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conocimiento general (el autor lo describe como "desktop-cluster reasoning build").
- Ejecución local en clúster de escritorio con paralelismo de pipeline entre dos nodos.
- Soporte de cuantización ternaria de 1 bit con runtime dedicado (`awzeal_deepseek_v4.cu`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local de un modelo de 552B en hardware de escritorio: el modelo permite ejecutar un MoE de gran escala en una DGX Spark más una RTX 5090, sin depender de la nube, gracias a la cuantización PTQ1_0 y al paralelismo de pipeline.
- Investigación en cuantización ternaria: sirve como referencia para estudiar el impacto de PTQ1_0 sin poda (384/384 expertos) frente a variantes podadas como Pruned192.
- Evaluación de paralelismo de pipeline entre nodos Blackwell: el salto TCP de 40 KiB por token permite medir latencia y throughput en configuraciones multi-GPU domésticas.
- Pruebas de motores GGUF personalizados: el formato type 150 está orientado al runtime `awzeal_deepseek_v4.cu`, por lo que es útil para validar dicho motor.
- Experimentación con artefactos Engram en NVMe: el modelo requiere un artefacto de 194,56 GiB en almacenamiento NVMe, lo que permite estudiar el rendimiento de memoria externa en inferencia.
- Reproducción de configuraciones de referencia del autor: el rendimiento reportado de 18,37 tok/s en batch=1 permite comparar configuraciones de hardware y ajustes del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es 18,37 tok/s en batch=1 en la configuración DGX Spark + RTX 5090, sin coste de nube.

## Requisitos de hardware

- VRAM estimada: el modelo se distribuye en un repo de 129,2 GB en GGUF; el despliegue de referencia usa una DGX Spark GB10 (121 GiB) más una RTX 5090 (32 GiB), además de un artefacto Engram de 194,56 GiB en NVMe.
- GPU recomendadas: NVIDIA DGX Spark GB10 y GeForce RTX 5090, según la configuración del autor.
- No cabe en una GPU de consumo individual; requiere la configuración de dos nodos descrita.
- Opciones de despliegue: runtime `awzeal_deepseek_v4.cu` (GGUF type 150); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,37 tok/s en batch=1 en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-PTQ1_0-Full384 | 552B MoE (384/384 expertos) | no disponible | 18,37 tok/s (batch=1, DGX Spark + RTX 5090) | MIT | Hugging Face |
| AitherApex-552B-PTQ1_0-Pruned192 | 552B MoE (192 expertos) | no disponible | no disponible | MIT | Hugging Face |
| AitherApex-552B-1214-PTQ1_0-Full384 | 552B MoE (384/384 expertos) | no disponible | no disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash (modelo base) | 552B MoE | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se documentan los idiomas inglés y chino; no hay información sobre otros idiomas.
- No se han publicado benchmarks independientes; el único dato de rendimiento es el reportado por el autor.
- El modelo requiere un runtime específico (`awzeal_deepseek_v4.cu`) y un formato GGUF type 150, lo que limita su compatibilidad con herramientas estándar.
- El despliegue de referencia exige dos nodos Blackwell y un artefacto Engram de 194,56 GiB en NVMe, lo que restringe su uso a configuraciones muy concretas.
- La cuantización ternaria de 1 bit puede degradar la calidad respecto al modelo base; no se proporcionan métricas de perplejidad ni de KLD en esta ficha.
- La licencia MIT permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash tiene su propia licencia que no se detalla en la información disponible.
- Riesgo de alucinación no cuantificado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Variante 1214: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Variante Pruned192: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- AitherZeal-35B-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Aither Model Forge: https://app.aitherium.com/forge/models
