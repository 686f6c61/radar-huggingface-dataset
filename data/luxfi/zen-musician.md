# luxfi/zen-musician

## Resumen

Zen Musician (edición Lux Network) es un modelo de generación de música y audio a partir de texto, derivado del modelo canónico `zenlm/zen-musician` y, en última instancia, del YuE stage-1 7B de M-A-P (`m-a-p/YuE-s1-7B-anneal-en-cot`). Lo publica `luxfi` dentro de la red Lux, y consiste en un reempaquetado con atestación post-cuántica y soporte para inferencia verificable on-chain en nodos L0/L1. No se ha entrenado desde cero: los pesos provienen de YuE.

Técnicamente es un transformer autorregresivo `LlamaForCausalLM` de aproximadamente 6.220 millones de parámetros (etiquetado como 7B), con 32 capas, dimensión oculta de 4096 y un vocabulario de 83968 tokens característico de la firma YuE. Funciona como primera etapa de un pipeline de dos pasos: la etapa 1 (este modelo) genera la representación musical/textual condicionada por la letra y la descripción de estilo; la etapa 2 (`m-a-p/YuE-s2-1B-general`) convierte esa representación en audio.

Su relevancia actual es limitada pero específica: ofrece una alternativa redistribuida bajo Apache 2.0 con infraestructura de verificación on-chain, útil para despliegues descentralizados o auditables. El repositorio ocupa 12,5 GB en safetensors y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer autorregresivo), etapa 1 del pipeline YuE |
| Parametros totales | 6.224.613.376 (~6,2B; etiquetado como 7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: 32 capas, dimension oculta 4096, vocabulario 83968. Tamaño del repositorio: 12,5 GB.

## Arquitectura y entrenamiento

Zen Musician es un transformer denso del tipo `LlamaForCausalLM` con 32 capas y dimensión oculta de 4096, lo que da lugar a unos 6.220 millones de parámetros. El vocabulario de 83968 tokens es la firma del proyecto YuE y está diseñado para representar tanto texto (letras, etiquetas de estilo) como tokens audio/musicales en el mismo espacio de secuencia.

No hay entrenamiento propio por parte de Zen/Lux/Hanzo: el modelo es una redistribución de `m-a-p/YuE-s1-7B-anneal-en-cot`, que a su vez es un ajuste ("anneal") de la etapa 1 de YuE con razonamiento en cadena para inglés. La model card no detalla volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La innovación diferencial de esta edición no es arquitectónica, sino de infraestructura: empaquetado para nodos Lux Network con atestación post-cuántica y verificación de inferencia on-chain.

## Capacidades

- Generación de música condicionada por texto y letra (text-to-music / text-to-audio), como etapa 1 del pipeline YuE.
- Generación de representación intermedia que debe pasar por la etapa 2 (`m-a-p/YuE-s2-1B-general`) para obtener audio final.
- Condicionamiento por estilo mediante etiquetas descriptivas y por letra en inglés.
- Procesamiento de secuencias largas de tokens de audio/texto combinados (vocabulario de 83968 tokens), aunque la longitud máxima de contexto no está publicada.
- Compatible con `text-generation-inference` y `endpoints_compatible` según los metadatos del Hub.
- No se documenta tool calling, uso de agentes, visión, audio de entrada ni modo de razonamiento explícito (etiquetas think no mencionadas).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Prototipado de canciones en inglés: a partir de una letra y una etiqueta de estilo ("pop rock, guitarra distorsionada"), la etapa 1 genera la representación y la etapa 2 el audio, útil para compositores que quieren maquetas rápidas.
- Generación de música de fondo para contenido audiovisual: mediante prompts de estilo y duración controlada, se producen pistas instrumentales o con voz para vídeos y podcasts.
- Investigación en generación musical: el modelo sirve como base para experimentos de decodificación, fine-tuning o comparación de arquitecturas de audio.
- Inferencia verificable on-chain: en nodos Lux Network, el modelo habilita demostraciones de inferencia con atestación post-cuántica para aplicaciones que requieren trazabilidad (por ejemplo, marketplaces de música generada con registro de autoría).
- Despliegue federado en infraestructura descentralizada: su licencia Apache 2.0 y el empaquetado específico permiten servirlo en nodos L0/L1 sin dependencia de un proveedor central.
- Educación y demos interactivas: al ser un modelo abierto de tamaño medio, puede mostrarse en notebooks o demos web (con hardware adecuado) para ilustrar pipelines de generación musical condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 12,5 GB para los pesos, más overhead, por lo que se recomienda al menos 16-24 GB.
- En cuantización de 8 bits: ~7-8 GB de pesos; en 4 bits: ~4-5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas para el pipeline completo (etapa 1 + etapa 2 + decodificador de audio): A100 40/80 GB o H100 para producción; RTX 4090 (24 GB) para uso individual con bf16.
- Cabe en consumer GPU de gama alta (RTX 4090, RTX 3090) en bf16, y en GPUs de 8-12 GB si se cuantiza; la etapa 2 añade ~1B de parámetros adicionales.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag de endpoints), y en principio `vLLM` o `llama.cpp` por ser LlamaForCausalLM, aunque no está verificado por el autor.
- Latencia y throughput: no disponibles. Dado que el pipeline YuE completo es pesado y genera audio de varios minutos, la generación suele ser lenta comparada con LLMs de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| luxfi/zen-musician | ~6,2B (etapa 1) | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Reempaquetado de YuE-s1-7B |
| m-a-p/YuE-s1-7B-anneal-en-cot | 7B | No disponible | Apache 2.0 | Hugging Face | Modelo original de M-A-P |
| zenlm/zen-musician | No disponible | No disponible | Apache 2.0 (según derivado) | Hugging Face | Modelo base canónico de Zen |
| m-a-p/YuE-s2-1B-general | 1B | No disponible | Apache 2.0 | Hugging Face | Etapa 2 necesaria para audio |

La edición Lux se diferencia del original únicamente por el empaquetado y la infraestructura de verificación; en arquitectura, pesos y licencia es equivalente a YuE-s1-7B-anneal-en-cot.

## Limitaciones y advertencias

- No es un modelo autónomo: necesita la etapa 2 (`m-a-p/YuE-s2-1B-general`) y el decodificador de audio del proyecto YuE para producir audio.
- Solo soporta inglés; las letras en otros idiomas no están garantizadas.
- Al proceder de YuE-s1, hereda sus sesgos musicales (estilos dominantes del dataset de entrenamiento) y posibles artefactos vocales.
- Riesgo de alucinación en el sentido de letras incoherentes o estructuras musicales sin sentido si el prompt es ambiguo o demasiado largo.
- La longitud de contexto máxima no está especificada: prompts demasiado largos pueden fallar o degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero la atribución a M-A-P debe mantenerse (cláusula NOTICE de la model card).
- La edición Lux añade dependencias de infraestructura (atestación post-cuántica, red Lux) que pueden no ser necesarias para un uso estándar y cuyo funcionamiento no está documentado en detalle.
- Repositorio sin descargas ni likes en el momento de la consulta; comunidad e soporte mínimos.
- No hay benchmarks publicados, por lo que no se puede comparar objetivamente su calidad frente al original de M-A-P (que debería ser idéntica en pesos).

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-musician
- Modelo base canónico: https://huggingface.co/zenlm/zen-musician
- Modelo original (YuE s1): https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot
- Etapa 2 de YuE: https://huggingface.co/m-a-p/YuE-s2-1B-general
- Proyecto YuE (GitHub): https://github.com/multimodal-art-projection/YuE
- Colección Zen Musician: https://huggingface.co/collections/zenlm/zen-musician-music-generation
- Zen LM: https://zenlm.io
- Lux Network: https://lux.network
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
