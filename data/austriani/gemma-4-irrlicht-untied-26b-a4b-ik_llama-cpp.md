# Austriani/Gemma-4-Irrlicht-Untied-26B-A4B-ik_llama.cpp

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) derivado de la familia Gemma 4, publicado por el usuario Austriani en formato GGUF cuantizado para la librería ik_llama.cpp. El modelo base, Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, procede de una fusión mediante task arithmetic sobre Gemma 4, con embeddings "untied" (desacoplados) y una cabeza de salida autoentrenada. El resultado es un modelo orientado a escritura creativa, roleplay y fantasía oscura, sin censura, con capacidades de visión.

La relevancia de esta ficha reside en que se trata de un artefacto de cuantización: Austriani toma el modelo de Nimbz y lo reempaqueta en GGUF con cuantizaciones IQK, calibración imatrix v3 y técnica trellis-quant/maxoptima, de modo que pueda ejecutarse en ik_llama.cpp. El modelo tiene 25.971.339.550 parámetros totales (unos 26B) y una arquitectura MoE con 128 expertos, de la que no se especifica el número de parámetros activos por token más allá de la etiqueta "A4B".

El repositorio ocupa 92,8 GB y acumula 2011 descargas. Está etiquetado como no apto para todas las audiencias (nsfw, uncensored) y su licencia declarada es Apache 2.0. La información pública disponible es escasa en cuanto a detalles técnicos de entrenamiento, benchmarks y configuración exacta de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 128 expertos, embeddings untied y cabeza de salida autoentrenada |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (etiqueta "A4B" sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones IQK (trellis-quant, maxoptima), calibración imatrix v3 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con 128 expertos, según las etiquetas de la model card. Deriva de Gemma 4 y ha sido sometido a una fusión por task arithmetic (merge) que da lugar al modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B. Una de las innovaciones destacadas es el uso de embeddings "untied" (no compartidos entre entrada y salida) junto con una cabeza de salida autoentrenada ("self-trained-head"), lo que diferencia esta variante de la arquitectura original de Gemma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el proceso de fusión más allá de la mención a task arithmetic. La contribución específica de este repositorio es la cuantización: se aplican técnicas IQK, trellis-quant y maxoptima con calibración imatrix v3 para producir pesos GGUF optimizados para ik_llama.cpp.

## Capacidades

- Generación de texto conversacional y escritura creativa, con orientación explícita a fantasía oscura y roleplay.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), incluyendo visión.
- Modo sin censura (uncensored) y contenido NSFW, según las etiquetas del autor.
- Razonamiento multi-turno en conversaciones (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso

- Escritura creativa de ficción: el modelo está afinado para fantasía oscura y narrativa, por lo que puede generar relatos, diálogos y descripciones atmosféricas con un tono consistente en sesiones largas de escritura asistida.
- Roleplay conversacional: su orientación a roleplay y su naturaleza sin censura lo hacen adecuado para personajes interactivos y simulaciones narrativas donde se requiere libertad de contenido.
- Prototipado de asistentes de ficción interactiva: al ser multimodal (imagen-texto), puede incorporar descripciones de imágenes en la narrativa, por ejemplo para generar escenas a partir de ilustraciones.
- Investigación sobre modelos sin censura: útil para estudiar comportamientos de modelos con restricciones de seguridad reducidas y evaluar riesgos en entornos controlados.
- Experimentación con cuantización GGUF: sirve como caso de estudio de las técnicas IQK, trellis-quant y maxoptima en ik_llama.cpp para quienes investigan eficiencia de inferencia.
- Despliegue local en ik_llama.cpp: al estar empaquetado específicamente para esta librería, permite ejecutar un MoE de 26B en hardware de consumo mediante cuantizaciones agresivas.
- Generación de contenido para juegos de rol de mesa: puede actuar como máster o generador de tramas con contenido adulto cuando la aplicación lo requiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de ~26B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 14-16 GB, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (92,8 GB) sugiere que contiene múltiples cuantizaciones.
- Opciones de despliegue: ik_llama.cpp (librería declarada); otras opciones como llama.cpp, Ollama, vLLM o TGI no están confirmadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Irrlicht-Untied-26B-A4B (este, cuantizado) | ~26B (MoE, 128 expertos) | no disponible | apache-2.0 | GGUF (ik_llama.cpp) | Cuantización IQK de un merge de Gemma 4 |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | ~26B (MoE) | no disponible | no disponible | safetensors (presumible) | Modelo base del que deriva esta cuantización |
| Gemma 4 (original) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia de la familia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está marcado como no apto para todas las audiencias (not-for-all-audiences) y contiene contenido NSFW y sin censura; no es adecuado para aplicaciones dirigidas al público general.
- Riesgo elevado de alucinación y de generar contenido ofensivo o inapropiado al carecer de alineamiento de seguridad convencional.
- Sesgos conocidos: no disponible en la información proporcionada, aunque al derivar de Gemma 4 hereda los sesgos de su dataset de entrenamiento original.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 declarada, pero el modelo base y el proceso de fusión pueden introducir restricciones adicionales no documentadas; conviene verificar antes de uso comercial.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con ventanas largas.
- Al ser una cuantización para ik_llama.cpp, la portabilidad a otros motores de inferencia no está garantizada.
- El número de parámetros activos no está confirmado; la etiqueta "A4B" es indicativa pero no verificada.

## Enlaces

- [Hugging Face: Austriani/Gemma-4-Irrlicht-Untied-26B-A4B-ik_llama.cpp](https://huggingface.co/Austriani/Gemma-4-Irrlicht-Untied-26B-A4B-ik_llama.cpp)
- [Modelo base: Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B](https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B)
- Repositorio de ik_llama.cpp: no disponible en la información proporcionada.
- Paper o blog del modelo: no disponible en la información proporcionada.
- Demos: no disponible en la información proporcionada.
