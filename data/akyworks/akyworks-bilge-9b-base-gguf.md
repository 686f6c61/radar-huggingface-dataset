# AKYWorks/AKYWorks-Bilge-9B-Base-GGUF

## Resumen

AKYWorks-Bilge-9B-Base-GGUF es una conversión a formato GGUF del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM (Turquía). La conversión la ha realizado AKY Works para su aplicación de asistente en dispositivo Evunai, y no constituye una publicación oficial del organismo turco. El modelo subyacente es un transformer decoder-only preentrenado de 9.031 millones de parámetros, orientado principalmente al turco y con soporte de inglés, que continúa texto pero no ha sido entrenado para seguir instrucciones ni para conversar.

La relevancia de esta ficha es doble: por un lado, documenta el primer empaquetado GGUF de un modelo de la familia Bilge, lo que permite ejecutarlo en llama.cpp y aplicaciones compatibles sobre hardware de consumo; por otro lado, advierte de que se trata de un modelo base, no de un modelo de chat, con las limitaciones que ello implica en producción. La cuantización Q4_K_M ocupa 5,53 GB y, según el autor de la conversión, alcanza unos 18 tokens por segundo en un Apple M4 con 16 GB de memoria mediante Metal.

El modelo se distribuye bajo la licencia TÜBİTAK Bilge Community License 1.0, que incorpora la Apache 2.0 con términos adicionales de uso aceptable y una política de marca registrada. No se han publicado en la información disponible datos sobre arquitectura interna detallada, composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle interno no disponible) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4,89 bits por peso); único archivo publicado |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, basada en Apache 2.0 con términos adicionales) |
| Formato de pesos | GGUF (llama.cpp); original en safetensors BF16 |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Tamaño del repo | 5,5 GB |
| Precisión original | BF16 |
| Tokenizador | BPE con pre-tokenizador mapeado a `llama-bpe` en llama.cpp |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza de transformer decoder-only preentrenado con 9.031 millones de parámetros. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención, la longitud de contexto nativa ni si emplea técnicas como atención lineal, decodificación especulativa o mezcla de expertos. Tampoco se documenta el número de tokens de entrenamiento, la composición del corpus ni si hubo fases de RLHF, DPO o ajuste por instrucciones; de hecho, la model card insiste en que el modelo no fue entrenado para seguir instrucciones.

La conversión realizada por AKY Works introdujo cuatro cambios documentados: (1) conversión de safetensors BF16 a GGUF con `convert_hf_to_gguf.py` y cuantización a Q4_K_M con `llama-quantize`; (2) mapeo del pre-tokenizador BPE original al tipo `llama-bpe` de llama.cpp, con la consecuencia de que determinadas palabras turcas con apóstrofo seguido de letras como *d*, *s*, *t*, *m* (por ejemplo, *Ankara'daki*) se dividen en un token más que en el tokenizador original; (3) incrustación de una plantilla de chat en texto plano con formato "Kullanıcı: / Asistan:" y un breve intercambio de ejemplo, ya que el modelo original carecía de plantilla; (4) actualización de metadatos (`general.name`, eliminación de `general.basename`, `general.description` con la atribución). Los pesos no se reentrenaron ni se ajustaron.

## Capacidades

- Generación de texto por continuación: el modelo completa secuencias de texto en turco con fluidez, y en menor medida en inglés.
- Escritura en turco: produce texto gramaticalmente correcto y coherente a nivel local, aunque puede desviarse del tema.
- Procesamiento de texto en inglés: soporte secundario según la etiqueta de idiomas del repositorio.
- Completado de documentos y fragmentos: adecuado para tareas de continuación de texto plano, no para diálogo estructurado.
- Sin soporte de tool calling ni function calling: no hay evidencia de entrenamiento para ello.
- Sin capacidades de agente ni razonamiento multi-paso: al ser un modelo base, no se ha optimizado para planificación.
- Sin capacidades multimodales: es exclusivamente de texto, sin entrada de imagen ni audio.
- Sin modo de razonamiento explícito ni etiquetas think.
- Multilingüismo limitado a turco e inglés según la model card.

## Casos de uso

- Completado de texto en turco para herramientas de escritura: el modelo puede continuar párrafos, borradores o documentación en turco dentro de un editor, aprovechando su naturaleza de modelo base y la plantilla de texto plano incluida.
- Generación de texto sintético en turco para aumento de datos: útil para crear corpus adicionales de dominio general, con revisión humana posterior por el riesgo de deriva temática.
- Prototipado de asistentes en dispositivo: la cuantización Q4_K_M de 5,53 GB permite desplegar el modelo en portátiles y equipos de sobremesa con 16 GB de memoria, como el Apple M4 citado por el autor, para experimentar con generación local sin conexión.
- Investigación sobre modelos base turcos: sirve como punto de partida para estudiar el comportamiento de la familia Bilge y para experimentos de fine-tuning posterior sobre la versión GGUF o sobre el original en BF16.
- Evaluación comparativa de tokenizadores: el mapeo a `llama-bpe` y la diferencia documentada en palabras con apóstrofo permiten analizar el impacto del tokenizador en la calidad y el coste de inferencia en turco.
- Generación de borradores de texto administrativo o jurídico en turco: con supervisión humana obligatoria, dado que la model card advierte explícitamente de que no debe usarse para asesoramiento legal, médico o financiero.
- Integración en pipelines de llama.cpp: el archivo GGUF es compatible con `llama-cli`, `llama-completion` y aplicaciones basadas en llama.cpp, lo que facilita su inclusión en flujos de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card oficial de BILGEM-AI/Bilge-9B-base para benchmarks y documentación, pero no incluye cifras. El único dato de rendimiento aportado es empírico: aproximadamente 18 tokens por segundo en un Apple M4 con 16 GB de memoria usando Metal y la cuantización Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,5 GB para el archivo Q4_K_M, más overhead de contexto y de la aplicación; en la práctica, unos 6-7 GB de memoria disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M; tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 pueden ejecutarlo con holgura, aunque el modelo no aprovecha el exceso de VRAM al ser una cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también en Apple Silicon con 16 GB unificados, según el dato del autor (18 tok/s en M4).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-completion`, `llama-server`), Ollama y cualquier aplicación compatible con GGUF; no se distribuyen pesos en safetensors en este repositorio, por lo que vLLM o TGI requerirían el modelo original en BF16.
- Latencia y throughput: 18 tokens por segundo en Apple M4 con 16 GB; no hay datos para otras plataformas.
- Parámetros de muestreo recomendados: temperatura 0,6, top_p 0,9, repeat_penalty 1,1; en modo chat, cadena de parada `\nKullanıcı`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AKYWorks-Bilge-9B-Base-GGUF | 9,03 B | no disponible | tr, en | bilge-community-1.0 | GGUF Q4_K_M |
| BILGEM-AI/Bilge-9B-base | 9,03 B | no disponible | tr, en | bilge-community-1.0 | safetensors BF16 |
| Alternativas de ~9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos de tamaño y orientación comparables con datos verificables; se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no fue entrenado para seguir instrucciones; en una interfaz conversacional puede desviarse del tema, cortar respuestas a medias, inventar el siguiente turno del usuario o incluir información incorrecta.
- Riesgo de alucinación elevado en tareas de conocimiento factual, agravado por la ausencia de ajuste por instrucciones y de RLHF.
- No debe usarse para asesoramiento legal, médico, financiero ni para decisiones de seguridad crítica, según advierte la propia model card.
- Solo texto: no procesa imágenes ni audio.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no documentada en la información disponible, lo que impide planificar cargas de contexto largo con garantías.
- La licencia bilge-community-1.0 incorpora términos de uso aceptable y una política de marca; "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM, por lo que el uso comercial y el naming deben revisarse contra `LICENSE`, `NOTICE` y `TRADEMARK.md`.
- Esta conversión no es oficial ni está respaldada por TÜBİTAK BİLGEM; AKY Works no tiene afiliación con el organismo.
- Diferencia de tokenización documentada: palabras turcas con apóstrofo seguido de *d*, *s*, *t*, *m*, *ll* pueden dividirse en un token adicional respecto al tokenizador original.
- La plantilla de chat incrustada es una invención del conversor, no del autor original; su uso en producción debe validarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin evidencia de validación comunitaria.
- El modelo se ofrece "AS IS", sin garantías de ningún tipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AKYWorks/AKYWorks-Bilge-9B-Base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio de TÜBİTAK BİLGEM: https://www.bilge.gov.tr/
- llama.cpp: https://github.com/ggml-org/llama.cpp
