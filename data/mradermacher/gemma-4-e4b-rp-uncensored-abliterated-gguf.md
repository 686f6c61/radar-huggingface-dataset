# mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF

## Resumen

`mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF` es una coleccion de cuantizaciones GGUF estáticas del modelo `master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated`, un derivado de la familia Gemma 4 en su variante E4B (etiquetada como "omni" y multimodal, con soporte de visión y audio). El modelo base ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo y orientado a roleplay y escritura creativa sin censura, con etiquetas que mencionan "zero-refusal" y "dual-mode-uncensored".

El trabajo de cuantización lo firma mradermacher, que distribuye 13 variantes GGUF (desde Q2_K hasta f16) más dos ficheros mmproj para el proyector multimodal, con licencia Apache 2.0. El repositorio acumula 3.657 descargas y un tamaño total de 76,4 GB, lo que indica un interés real en despliegues locales de bajo y medio perfil de hardware.

La relevancia actual reside en que ofrece una alternativa multimodal (texto, visión y audio) ejecutable en GPU de consumo mediante llama.cpp u Ollama, con un peso de referencia de 7.463.013.674 parámetros totales según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; el autor la etiqueta como "omni"/multimodal) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh (según la model card del autor base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en formato transformers |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, número de tokens de entrenamiento ni composición del dataset en la información disponible. La model card del repositorio es la plantilla estándar de cuantización de mradermacher y no describe la arquitectura interna del modelo base.

Lo que sí se documenta es el proceso de derivación: el modelo parte de `master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated`, que a su vez es un ajuste de Gemma 4 E4B con abliteration (eliminación de direcciones de rechazo en los pesos) y afinado para roleplay y escritura creativa. El autor base etiqueta el modelo como "omni", "multimodal", "vision", "audio" y "edge-ai", lo que sugiere una arquitectura pensada para dispositivos de borde con capacidad multimodal, pero no se aportan detalles técnicos verificables sobre el mecanismo de fusión de modalidades ni sobre el entrenamiento.

Las cuantizaciones se generan con cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y se ofrecen también variantes con imatrix en el repositorio hermano `Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF`.

## Capacidades

- Generación de texto conversacional orientado a roleplay y escritura creativa.
- Multimodalidad declarada: visión y audio (etiquetas "vision", "audio", "omni"), con ficheros mmproj separados para el proyector.
- Modo "uncensored" / "abeliterated": el autor declara ausencia de rechazos ("zero-refusal") y un modo dual de censura.
- Soporte multilingüe limitado a inglés y chino según la model card.
- Compatibilidad con SillyTavern (etiqueta explícita) para front-ends de roleplay.
- Orientado a edge-AI: cuantizaciones ligeras pensadas para hardware modesto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Roleplay conversacional local con SillyTavern: el modelo está etiquetado específicamente para este front-end y su variante "uncensored" evita rechazos en narrativas de ficción, por lo que encaja en sesiones multi-turno de personajes sin filtros comerciales.
- Escritura creativa sin restricciones: generación de relatos, diálogos y guiones donde los modelos alineados suelen declinar temas sensibles; la abliteration permite continuar la narrativa sin bloqueos.
- Despliegue en equipos de consumo: las cuantizaciones Q4_K_S/Q4_K_M (5,3–5,4 GB) permiten ejecutar el modelo en GPU de 8 GB o en CPU con llama.cpp, útil para prototipos de asistentes personales.
- Procesamiento multimodal en el borde: con los ficheros mmproj Q8_0 (0,7 GB) o f16 (1,1 GB) se puede añadir entrada de imagen y audio a un pipeline local, por ejemplo para descripción de imágenes o transcripción asistida.
- Experimentación en investigación sobre alineación y abliteration: el modelo sirve como caso de estudio reproducible de cómo la eliminación de direcciones de rechazo afecta al comportamiento conversacional, comparándolo con el Gemma 4 E4B original.
- Generación de contenido en inglés y chino: útil para proyectos bilingües de ficción o chat donde se requiera cambiar entre ambos idiomas sin modelos separados.
- Chat de personaje en aplicaciones móviles o embebidas: el tamaño reducido de las cuantizaciones Q2_K/Q3_K (4,5–4,9 GB) permite integrarlo en dispositivos con poca memoria, aunque con pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,5 GB; Q3_K_S ~4,7 GB; Q3_K_M ~4,9 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_S ~5,7 GB; Q5_K_M ~5,8 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,0 GB. Añadir 0,7–1,1 GB si se usa el proyector multimodal (mmproj).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, las cuantizaciones Q4 caben en GPU de 8 GB (RTX 3060/4060, RTX 2070), Q8_0 en GPU de 12 GB o más (RTX 3060 12 GB, RTX 4070), y f16 en GPU de 16–24 GB (RTX 4080/4090, A100/H100 si se busca alto throughput).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con 8–12 GB de VRAM; f16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en transformers se puede servir con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated (GGUF, este repo) | 7,46 B | no disponible | visión y audio (declarado) | Apache 2.0 | Hugging Face (GGUF) |
| Gemma 4 E4B original | no disponible | no disponible | no disponible | no disponible | no disponible |
| Gemma-4-E4B-RP-Uncensored-Abliterated (base, transformers) | 7,46 B | no disponible | visión y audio (declarado) | Apache 2.0 | Hugging Face |
| Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF (imatrix) | 7,46 B | no disponible | visión y audio (declarado) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoría. Las alternativas más directas son las otras variantes del mismo modelo base (transformers e imatrix GGUF) distribuidas por el mismo autor.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y se comercializa como "uncensored" y "zero-refusal": es esperable que genere contenido sensible, ofensivo o potencialmente dañino sin filtros, lo que supone un riesgo relevante en producción y en aplicaciones orientadas al público.
- La eliminación de mecanismos de rechazo puede degradar la calidad en tareas de razonamiento, seguridad y seguimiento de instrucciones; no hay benchmarks que cuantifiquen ese impacto.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad ni de tasas de alucinación.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones de contexto largo.
- Las cuantizaciones Q2_K y Q3_K tienen pérdida de calidad notable (el propio autor marca Q3_K_M como "lower quality"); para producción se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado de Gemma 4 y las obligaciones de la licencia original de Gemma podrían aplicar; conviene verificar los términos del modelo base antes de un despliegue comercial.
- El repositorio no incluye pipeline declarado ni idiomas en los metadatos del Hub, lo que dificulta la integración automática en algunos ecosistemas.
- El tamaño total del repo (76,4 GB) obliga a descargar solo el fichero GGUF deseado, no el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Variante imatrix: https://huggingface.co/mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
