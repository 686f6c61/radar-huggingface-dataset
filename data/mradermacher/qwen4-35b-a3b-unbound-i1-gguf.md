# mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-i1-GGUF es una cuantización GGUF de tipo imatrix (i1) del modelo nokeepai/Qwen4-35B-A3B-Unbound, publicada por mradermacher. Se trata de una variante afinada a partir de un modelo base Qwen4 con arquitectura Mixture of Experts (MoE), orientada a roleplay, escritura creativa y uso sin restricciones de contenido (etiquetada como "uncensored" y "unbound"). El repositorio incluye múltiples niveles de cuantización desde IQ1_S hasta Q6_K, pensados para ejecución local con llama.cpp y derivados.

El modelo base declara 56.376.690.560 parámetros totales según los pesos safetensors, aunque el nombre comercial indica "35B-A3B", lo que sugiere aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token en el forward pass. Esta discrepancia entre el nombre y el recuento real de safetensors conviene tenerla en cuenta al planificar el despliegue. La licencia es Apache 2.0, lo que facilita el uso comercial, y el autor indica soporte multilingüe con inglés y chino como idiomas principales.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones agresivas, manteniendo un equilibrio entre calidad y huella de memoria. El repositorio tiene 6.201 descargas y un tamaño total de 697,8 GB, lo que refleja la amplitud del catálogo de cuantizaciones ofrecido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 56.376.690.560 (según safetensors); nombre comercial 35B |
| Parámetros activos | aproximadamente 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix i1); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts, en la que solo una fracción de los parámetros totales se activa por token (aproximadamente 3B de 35B según la nomenclatura). Esta configuración permite un throughput alto en inferencia a costa de una huella de memoria determinada por los parámetros totales. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica la innovación técnica concreta del afinado "Unbound", más allá de su orientación a contenido sin filtros y a escritura creativa y roleplay.

La cuantización i1 de mradermacher utiliza ficheros imatrix generados a partir de datos de calibración, lo que mejora la preservación de calidad frente a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el fichero imatrix (0,5 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Los pesos se distribuyen en formato GGUF, compatible con llama.cpp y ecosistemas derivados, mientras que el modelo original está en safetensors para transformers.

## Capacidades

- Generación de texto conversacional y narrativo, con énfasis en roleplay y escritura creativa.
- Modo de razonamiento con etiquetas think, según los tags del repositorio.
- Capacidad de visión: la model card indica que es un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático.
- Soporte multilingüe con inglés y chino como idiomas declarados.
- Comportamiento sin restricciones de contenido (uncensored), orientado a usos creativos y de rol.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Escritura creativa asistida: el modelo puede generar narrativa larga y coherente en inglés y chino, aprovechando su orientación a creative-writing y su modo de razonamiento para mantener consistencia argumental en sesiones prolongadas.
- Roleplay y personajes conversacionales: el afinado "Unbound" está pensado para interacciones de rol sin filtros, adecuado para prototipos de chatbots de entretenimiento y juegos de texto.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (37 GB) o i1-Q4_K_S (35,3 GB) permiten ejecutar el modelo en equipos con suficiente memoria unificada o VRAM, usando llama.cpp.
- Experimentación con modelos MoE: investigadores pueden comparar el comportamiento de las distintas cuantizaciones (desde IQ1_S de 20,8 GB hasta Q6_K de 52 GB) para estudiar el impacto de la compresión en la calidad.
- Generación de contenido multilingüe: útil para proyectos que requieran alternar entre inglés y chino en una misma conversación o documento.
- Análisis de imágenes en local: si se descargan los ficheros mmproj del repositorio estático, el modelo puede emplearse para tareas de visión en entornos sin conexión.
- Fine-tuning posterior sobre GGUF: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 20,8 GB (i1-IQ1_S) y 52 GB (i1-Q6_K); la opción recomendada i1-Q4_K_M ocupa 37 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones más altas y para contexto largo; RTX 4090 (24 GB) solo permite las cuantizaciones IQ1 e IQ2, con calidad muy degradada.
- En GPU de consumo: cabe en RTX 4090 únicamente con cuantizaciones de 1-2 bits (20-25 GB), lo que implica pérdida notable de calidad. Las cuantizaciones de 4 bits requieren GPUs de 48 GB o memoria unificada de Apple Silicon de gama alta.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) para GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que para servir en producción convendría el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser MoE con aproximadamente 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Afinado sin restricciones, roleplay |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30B totales / ~3B activos | no disponible | no disponible | GGUF | Variante abliterated de la generación anterior |
| Qwen3.8-9B-Distill-uncensored-heretic | 9B | no disponible | no disponible | GGUF | Modelo denso destilado, sin restricciones |

La comparativa se limita a alternativas del mismo ecosistema de cuantizaciones de mradermacher, ya que no se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento objetivas.

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored" y "unbound": puede generar contenido sensible o inapropiado sin filtros, lo que exige moderación adicional en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Las cuantizaciones de 1 y 2 bits (IQ1, IQ2) degradan la calidad de forma significativa; la propia model card advierte de "very low quality" en algunas de ellas.
- Discrepancia entre el nombre comercial (35B) y el recuento real de safetensors (56,4B): conviene verificar los requisitos de memoria reales antes del despliegue.
- No se documenta la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- Los idiomas declarados son inglés y chino; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros requiere revisión legal y políticas de moderación propias.
- El repositorio tiene 0 likes y 6.201 descargas, con fecha de creación en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
