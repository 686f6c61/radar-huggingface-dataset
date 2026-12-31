# beomi/MIR-11B-preview

## Resumen
MIR-11B-preview es un checkpoint temprano de investigación publicado por el desarrollador beomi (conocido en la comunidad open source por sus ajustes de modelos coreanos como Llama-3-Korean y EXAONE). Se trata de un modelo de lenguaje de tipo *diffusion-language-model* (dLLM) con difusión por bloques, es decir, genera texto de forma iterativa mediante denoising en lugar de la decodificación autorregresiva tradicional, lo que permite paralelizar la generación y explorar dinámicas de decodificación no secuenciales.

Está etiquetado con la arquitectura `deepseek_v4` y deriva del modelo base `lablup/MIR-11B-base-preview`, sobre el cual se han aplicado etapas de SFT y DPO. El nombre indica un tamaño aproximado de 11 mil millones de parámetros, pero la model card advierte explícitamente que el recuento de parámetros no está verificado y que no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

Su relevancia radica en que los modelos de difusión aplicados a lenguaje son una línea de investigación muy activa a finales de 2026 como alternativa a los transformers autoregresivos: prometen generación paralela y control de consistencia global del texto. Además, los modelos dLLM de esta escala entrenados con SFT y DPO son todavía escasos en el ecosistema open source. El acceso está restringido (gated) y las etiquetas incluyen `research`, `early-checkpoint` y `experimental`, por lo que no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | diffusion-language-model (dLLM) con difusión por bloques, etiquetada como `deepseek_v4` |
| Parametros totales | ~11B por nombre del modelo; recuento no verificado según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) y coreano (`ko`) según las etiquetas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), repo de 33.4 GB |

## Arquitectura y entrenamiento
El modelo pertenece a la familia de *diffusion language models* con esquema de difusión por bloques (*block diffusion*). En lugar de predecir el siguiente token de forma secuencial, el modelo parte de una secuencia enmascarada o con ruido y va desenmascarando/denoising bloques de tokens de forma iterativa. Este paradigma permite generación paralela dentro de cada bloque, control de coherencia a nivel de secuencia y, potencialmente, latencias menores en escenarios donde la GPU está poco aprovechada en la fase de decodificación autoregresiva. La etiqueta `deepseek_v4` indica que el backbone se inspira en la arquitectura de la familia DeepSeek V4 (atención con MLA y componentes MoE en la arquitectura original), aunque no se dispone de detalles de configuración concretos ni de si el modelo destilado conserva el carácter MoE.

El proceso de entrenamiento se realizó en al menos dos fases: una primera de ajuste supervisado (SFT) y una segunda de optimización por preferencias con DPO, partiendo del modelo base `lablup/MIR-11B-base-preview` de Lablup (la empresa detrás de la plataforma Backend.AI). No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, longitud de contexto durante el pre-entrenamiento ni detalles de la técnica de difusión por bloques aplicada. El influjo en el nombre de "MIR" sugiere una colaboración entre Lablup y beomi en un proyecto de investigación en modelos de difusión para lenguaje, pero es una inferencia basada en la ruta del modelo base, no un dato confirmado.

## Capacidades
- Generación de texto en inglés y, presumiblemente, coreano.
- Conversación multi-turno según el pipeline declarado (`text-generation`) y las etiquetas `conversational` y `text-generation`.
- Generación paralela mediante difusión por bloques, que permite desenmascarar varios tokens a la vez dentro de un bloque.
- Ajuste por preferencias (DPO) tras SFT, por lo que debería mostrar alineación básica con respuestas preferidas.
- No hay evidencia publicada en la información disponible de soporte de tool calling, function calling, agentes, matemáticas o capacidades multimodales.
- No se menciona modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso
- Investigación académica en modelos de difusión para lenguaje: comparar decodificación por difusión por bloques frente a modelos autorregresivos de tamaño similar, midiendo perplejidad, latencia y calidad de generación en inglés y coreano.
- Prototipos de generación de texto creativo: la generación paralela por bloques permite explorar técnicas de edición global del texto (por ejemplo, rellenar huecos simultáneamente) que los modelos autoregresivos no soportan de forma nativa.
- Experimentos de decodificación especulativa o generación editora: la enmascaración de bloques de la dLLM puede combinarse con un modelo autoregresivo como verificador, un patrón habitual en investigación sobre dLLM.
- Evaluación de técnicas de alineación: al ser un modelo con SFT y DPO sobre un base experimental, sirve para estudiar cómo afectan SFT y DPO a la calidad de la difusión por bloques en modelos no autoregresivos.
- Aplicaciones conversacionales de baja exigencia en inglés o coreano: dado el apoyo a estos dos idiomas y su entrenamiento conversacional, puede usarse en demos internas, siempre que se acepte el riesgo de inestabilidad propia de un checkpoint temprano.
- Estudio de uso de memoria y throughput en GPU consumer: si se confirma el tamaño ~11B en safetensors (repo de 33.4 GB), el modelo cabría en GPUs con 24 GB o más en cuantizaciones de 8 bits, permitiendo experimentar con despliegue en hardware accesible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repo de safetensors ocupa 33.4 GB, consistente con un modelo de unos 11 mil millones de parámetros en bf16, pero la model card advierte que no se infieran tamaños de pesos ni VRAM a partir del recuento de parámetros por no estar verificado.
- Si se confirma un tamaño de ~11B: en bf16 se necesitarían al menos 22 GB de VRAM para los pesos (más margen para activaciones y KV cache, usualmente 25-30 GB en contextos medios), lo que excluye GPUs consumer de 16 GB en precisión completa.
- Con cuantización int8 los pesos bajarían a unos 11 GB y cabrían en una RTX 4090 (24 GB) o RTX 5090 (32 GB) con margen razonable; en int4 cabría en RTX 4080/4090 sin problemas y posiblemente en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 5070 Ti).
- En hardware de datacenter cabría holgadamente en A100/H100 de 40/80 GB con múltiples réplicas o contextos largos.
- No hay datos publicados de cuantizaciones disponibles, por lo que no se confirma soporte GGUF ni de cuantización nativa en el repo.
- Opciones de despliegue: la dLLM con difusión por bloques no es compatible con todos los runtimes habituales. llama.cpp, vLLM y TGI pueden necesitar soporte específico para la arquitectura; consultar la model card y la comunidad antes de asumir compatibilidad. Se recomienda Transformers con los pesos safetensors como opción más segura una vez aceptado el acceso gated.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beomi/MIR-11B-preview | dLLM (diffusion por bloques) | ~11B (no verificado) | no disponible | Apache 2.0 | Gated en HF |
| lablup/MIR-11B-base-preview (modelo base) | dLLM (diffusion por bloques) | no disponible | no disponible | no disponible | HF (acceso sujeto a condiciones) |
| LLaDA (LLaDA-8B) | dLLM (diffusion enmascarada) | 8B (aprox.) | 4K-8K segun variante | MIT / Apache | Abierto en HF |
| Dream 7B | dLLM (diffusion enmascarada) | 7B | 4K-16K segun variante | MIT | Abierto en HF |
| Llama 3.1 8B | Transformer autoregresivo | 8B | 128K | Llama 3.1 | Abierto previo registro |

Los datos de contexto y licencia de LLaDA, Dream y Llama 3.1 son referencias de la información pública sobre estos modelos; no se ha verificado en el contexto de esta ficha si las variantes concretas cumplen exactamente esos valores. No se dispone de comparaciones de rendimiento en términos de benchmarks para MIR-11B-preview.

## Limitaciones y advertencias
- Etiqueta explícita `experimental` y `early-checkpoint`: es un modelo de investigación, no un lanzamiento estable. Se debe esperar una calidad sensiblemente inferior a la de modelos publicados de igual tamaño y entrenados por más tiempo.
- Recuento de parámetros no verificado: no se debe asumir que son exactamente 11B ni derivar requisitos de VRAM sin medir los pesos reales.
- Acceso restringido (gated): requiere aceptar condiciones de uso en Hugging Face antes de poder descargar los pesos, lo que condiciona la reproducibilidad y la integración en CI/CD.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de seguridad. Cualquier uso en producción debe considerarse fuera de la venta actual y tampoco recomendable en entorno académico sin añadir evaluaciones propias.
- Licencia Apache 2.0: permite uso comercial en principio, pero al ser un checkpoint temprano derivado de un base experimental, conviene revisar si el modelo base impone condiciones adicionales, no disponibles en la información aportada.
- Idiomas: las etiquetas indican inglés y coreano. No hay evidencia de capacitad en castellano ni en otros idiomas.
- Arquitectura no estándar: la dLLM con difusión por bloques no es compatible con la mayoría de herramientas de inferencia sin soporte específico. Riesgo de incompatibilidad con vLLM, llama.cpp y TGI.
- Contexto no disponible: se desconoce la longitud máxima de contexto, lo que limita el diseño de aplicaciones conversacionales de turnos largos.
- No hay información sobre alineación de seguridad ni refusals: no se descarta la generación de contenido inapropiado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/beomi/MIR-11B-preview
- Modelo base: https://huggingface.co/beomi/MIR-11B-base-preview
- Perfil del autor: https://huggingface.co/beomi
- Lablup: https://www.lablup.com
- Repo educativo de beomi en GitHub: https://github.com/beomi
