# mradermacher/VesperaRP-V1-12B-i1-GGUF

## Resumen

VesperaRP-V1-12B-i1-GGUF es la versión cuantizada con GGUF del modelo VesperaRP-V1-12B, desarrollado por Exo AI y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.900 millones de parámetros orientado específicamente a roleplay, narrativa y escritura creativa, con un enfoque bilingüe inglés-indonesio y capacidades multilingües. El modelo base se construye sobre la arquitectura Gemma 4 (etiquetada como gemma4_unified en la model card) y ha sido sometido a un proceso de abliteration, eliminando las capas de rechazo para producir un modelo sin censura (uncensored).

La relevancia de esta ficha reside en que el repositorio original (ExoAI0/VesperaRP-V1-12B) no está publicado todavía en el momento de redactar esta ficha, mientras que las cuantizaciones de mradermacher sí están disponibles en formato GGUF, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo incorpora un modo dual de razonamiento (dual-mode-thinking) que permite alternar entre generación directa y generación con etiquetas think, y ha sido afinado sobre un conjunto de datasets de roleplay, narrativa y razonamiento multilingüe.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el contenido sin censura y el dominio de aplicación (roleplay, narrativa NSFW en algunos datasets) requieren una evaluación cuidadosa antes de desplegarlo en producción. El tamaño del repositorio (103,4 GB) refleja la presencia de múltiples cuantizaciones GGUF de distintos niveles de compresión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Gemma 4 (gemma4_unified), según etiquetas de la model card |
| Parámetros totales | 11.907.350.576 (≈11,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | inglés (en), indonesio (id), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base VesperaRP-V1-12B se etiqueta como gemma4_unified, lo que sugiere una arquitectura derivada de Gemma 4 con 11,9 mil millones de parámetros. La model card no detalla la composición exacta del dataset de preentrenamiento ni el número de tokens utilizados. El ajuste fino se realizó sobre una mezcla de datasets orientados a roleplay y narrativa: Gryphe/Sonnet3.5-Charcard-Roleplay, anthracite-org/Stheno-Data-Filtered, anthracite-org/kalo-opus-instruct-22k-no-refusal, Dxniz/Novelist-CoT, taozi555/novel-rp, grimulkan/LimaRP-augmented, agentlans/multi-character-dialogue, Disya/R1-RP-filtered-sharegpt, N8Programs/unslop-good, xyraori/indonesia-roleplay-nsfw, CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning y mlabonne/FineTome-100k.

El modelo ha sido sometido a abliteration, una técnica que elimina la dirección de rechazo en el espacio de activaciones para producir un modelo sin censura. Incorpora un modo dual de razonamiento (dual-mode-thinking) que permite alternar entre respuestas directas y respuestas con etiquetas think, útil para tareas de razonamiento multi-paso. La model card menciona que es un modelo de visión, con archivos mmproj en el repositorio estático, aunque no se detallan las capacidades visuales concretas. Las cuantizaciones i1 utilizan imatrix generado por mradermacher, lo que mejora la calidad respecto a cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto creativo: narrativa, roleplay multi-turno, storytelling y escritura creativa en inglés e indonesio.
- Modo dual de razonamiento: alternancia entre generación directa y generación con etiquetas think para tareas que requieren razonamiento explícito.
- Conversación multi-turno: mantenimiento de personajes y contexto en diálogos largos.
- Capacidades multilingües: inglés, indonesio y otros idiomas no especificados.
- Modelo sin censura (abliterated/uncensored): sin capas de rechazo en el espacio de activaciones.
- Posible soporte de visión: la model card indica que es un modelo de visión y que los archivos mmproj están en el repositorio estático, aunque no se detallan las capacidades visuales concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el modo dual de razonamiento, sin detalles adicionales.

## Casos de uso

- Roleplay conversacional multi-turno: el modelo está afinado específicamente sobre datasets de roleplay (Sonnet3.5-Charcard-Roleplay, LimaRP-augmented, multi-character-dialogue) y mantiene personajes coherentes en diálogos largos, lo que lo hace adecuado para aplicaciones de entretenimiento y ficción interactiva.
- Escritura creativa asistida: generación de narrativa, diálogos y descripciones en inglés e indonesio, aprovechando el ajuste sobre Novelist-CoT y novel-rp para producir texto con estructura narrativa.
- Generación de contenido sin restricciones para ficción adulta: el proceso de abliteration elimina las capas de rechazo, lo que permite generar contenido NSFW o temas sensibles que otros modelos rechazarían, siempre que se cumplan los requisitos legales y éticos.
- Localización y adaptación al indonesio: el ajuste sobre xyraori/indonesia-roleplay-nsfw y CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning proporciona capacidades específicas en indonesio, útil para mercados de habla indonesia.
- Prototipado rápido en hardware de consumo: las cuantizaciones i1-Q4_K_M (7,5 GB) e i1-Q4_K_S (7,1 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que facilita experimentación sin infraestructura dedicada.
- Investigación sobre alineación y abliteration: al ser un modelo abliterated, sirve como caso de estudio para investigar el efecto de la eliminación de la dirección de rechazo en el comportamiento del modelo, comparándolo con el modelo base sin abliterar.
- Generación de diálogos multi-personaje: el ajuste sobre agentlans/multi-character-dialogue permite generar conversaciones con varios personajes, útil para guiones, videojuegos narrativos o simulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - i1-IQ1_M (3,3 GB): insuficiente para calidad aceptable, solo para pruebas.
  - i1-IQ2_XXS / IQ2_XS / IQ2_M (3,7-4,5 GB): calidad baja, cabe en GPUs de 6 GB.
  - i1-Q3_K_M (6,2 GB) / i1-IQ3_M (5,8 GB): calidad media, cabe en GPUs de 8 GB.
  - i1-Q4_K_S (7,1 GB) / i1-Q4_K_M (7,5 GB): recomendadas para uso general, caben en GPUs de 8-10 GB.
  - i1-Q6_K (9,9 GB): calidad alta, requiere GPUs de 12 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Para las cuantizaciones Q4 basta una RTX 3060 12 GB o RTX 4060 Ti 16 GB; para Q6 se recomienda 12 GB o más.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde IQ1_M hasta Q6_K, siempre que la VRAM sea suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si se dispone de la arquitectura soportada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| VesperaRP-V1-12B-i1-GGUF | 11,9 B | no disponible | Apache 2.0 | GGUF (i1) | Roleplay, narrativa, sin censura, bilingüe EN/ID |
| mradermacher/VesperaRP-V1-12B-GGUF (estático) | 11,9 B | no disponible | Apache 2.0 | GGUF (estático) | Misma base, cuantizaciones estáticas |
| ExoAI0/VesperaRP-V1-12B (base) | 11,9 B | no disponible | Apache 2.0 | safetensors/bf16 | Modelo original sin cuantizar |
| Modelos de roleplay de 12B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada. La comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/uncensored): puede generar contenido NSFW, violento u ofensivo sin filtros. Requiere moderación externa si se despliega en aplicaciones públicas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar hechos, personajes o detalles narrativos. No es adecuado para tareas de recuperación de información factual sin verificación.
- Sesgos conocidos: no se documentan sesgos específicos en la model card, pero el ajuste sobre datasets de roleplay y NSFW puede amplificar sesgos de género, culturales o de contenido.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se centra en inglés e indonesio, con capacidades limitadas en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede infringir políticas de plataformas o legislación local. La responsabilidad recae en el desplegador.
- Caveat de producción: el modelo base no está publicado en el momento de redactar esta ficha; solo están disponibles las cuantizaciones de mradermacher. La calidad de las cuantizaciones i1 depende del imatrix generado, y las cuantizaciones por debajo de Q4 pueden degradar notablemente la coherencia narrativa.
- Modelo de visión: la model card indica que es un modelo de visión, pero no se detallan las capacidades ni los archivos mmproj concretos; verificar en el repositorio estático antes de asumir soporte visual.
- Fecha de creación del repositorio: 2026-12-09, lo que sugiere que el modelo es muy reciente o que la fecha es futura; verificar la disponibilidad real.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/VesperaRP-V1-12B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/VesperaRP-V1-12B-GGUF
- Modelo base: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Página de descargas de mradermacher: https://hf.tst.eu/model#VesperaRP-V1-12B-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
