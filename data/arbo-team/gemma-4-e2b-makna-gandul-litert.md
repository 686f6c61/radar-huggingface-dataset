# arbo-team/gemma-4-e2b-makna-gandul-litert

## Resumen

Gemma 4 E2B Makna Gandul es un ajuste fino del modelo base google/gemma-4-E2B-it, desarrollado por el equipo arbo-team, especializado en la traducción y glosa de textos árabes clásicos al javanés de pesantén (makna gandul), la tradición de anotación interlineal utilizada en los kitab kuning de las escuelas islámicas javanesas. El modelo resuelve un problema muy concreto: generar glosas javanesas con los marcadores gramaticales clásicos de i'rab (utawi, iku, sapa, apa, ing, saking, ing dalem, kelawan, ing atase, keduwe, marang, hale, lamun, mangka, saktemene, kejaba) a partir de cláusulas árabes vocalizadas o no vocalizadas.

El artefacto publicado es una exportación LiteRT-LM con cuantización `dynamic_wi4b32_afp32` de 2,5 GB, pensada para ejecutarse en Android mediante Google AI Edge Gallery, el SDK Kotlin de LiteRT-LM o la CLI `litert-lm`. Incluye embeddings por capa externalizados, `cache_length=2048` y `prefill=512`, lo que condiciona su uso a cláusulas cortas y a un despliegue en dispositivo.

La relevancia actual es doble: por un lado, demuestra la viabilidad de llevar ajustes finos de dominio muy específico (lenguas de nicho, tradición textual islámica) a dispositivos móviles; por otro, sirve como ejemplo de cadena de publicación GGUF a LiteRT-LM para el ecosistema Google AI Edge. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, según modelo base); exportación LiteRT-LM |
| Parametros totales | no disponible (modelo base E2B, cifra exacta no publicada en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`); prefill de 512 |
| Tipos de cuantizacion | `dynamic_wi4b32_afp32` (pesos 4 bits dinámicos, activaciones FP32) |
| Idiomas soportados | Árabe (entrada) y javanés de pesantén (salida); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el GGUF del que deriva está en arbo-team/gemma-4-e2b-makna-gandul-gguf |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 en su variante E2B orientada a eficiencia. Sobre esa base se aplicó un ajuste fino supervisado para la tarea de glosa interlineal (makna gandul), según se deduce del nombre y del modelo GGUF intermedio publicado por el mismo equipo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del corpus (presumiblemente matn de kitab kuning con glosas javanesas), ni si se emplearon técnicas de RLHF o DPO adicionales.

La innovación técnica destacable no está en el entrenamiento sino en el empaquetado: la exportación LiteRT-LM utiliza cuantización dinámica de pesos a 4 bits con activaciones FP32, externaliza los embeddings por capa (Per-Layer Embeddings) y fija una caché de contexto de 2048 tokens con prefill de 512. Este formato está optimizado para el runtime LiteRT-LM en Android, lo que permite ejecución local sin conexión en dispositivos móviles.

## Capacidades

- Generación de glosas javanesas de pesantén (makna gandul) a partir de cláusulas árabes vocalizadas o sin vocalizar (Arab gundul).
- Aplicación de los marcadores clásicos de i'rab en la salida: utawi, iku, sapa, apa, ing, saking, ing dalem, kelawan, ing atase, keduwe, marang, hale, lamun, mangka, saktemene, kejaba.
- Formato de salida estructurado `<matan arab> : <makna gandul jawa pesantén>`.
- Comprensión de árabe clásico jurídico-religioso (el ejemplo de la model card es una cláusula de herencia: "y para el esposo, la cuarta parte con descendencia, y la mitad a falta de ella").
- Ejecución en dispositivo Android mediante Google AI Edge Gallery, SDK Kotlin de LiteRT-LM o CLI `litert-lm`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al par árabe-javanés; no se declaran otros idiomas.

## Casos de uso

- Digitalización de kitab kuning: procesar matn árabes escaneados y transcritos para generar automáticamente la glosa javanesa interlineal, reduciendo el trabajo manual de los annotadores en proyectos de preservación de manuscritos pesantrén.
- Herramienta de estudio para santri: aplicación Android offline que permite al estudiante enviar una cláusula árabe y obtener la glosa con marcadores de i'rab, usando temperature 0 para respuestas deterministas y reproducibles.
- Asistencia a traductores especializados: borrador automático de glosas que el traductor revisa y corrige, acelerando la producción de ediciones bilingües árabe-javanés.
- Enseñanza de nahwu y sharaf: el modelo, configurado con el system prompt de kiai y experto en gramática, sirve como apoyo para explicar la función sintáctica de cada palabra en una cláusula.
- Despliegue en entornos sin conectividad: al ejecutarse localmente en Android vía LiteRT-LM, es adecuado para madrasas o zonas rurales con conectividad limitada.
- Investigación sobre lenguas de bajos recursos: como caso de estudio de ajuste fino de un modelo pequeño para una tradición textual de nicho, útil para replicar la metodología en otras glosas interlineales (p. ej., árabe-malayo o árabe-sundanés).
- Integración en pipelines de publicación: generar glosas en lote para corpus de kitab kuning y validarlas posteriormente por revisores humanos antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto: 2,5 GB en formato `.litertlm` con cuantización `dynamic_wi4b32_afp32`; el repositorio completo ocupa 2,6 GB.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño del artefacto, se requiere al menos ~2,5-3 GB de memoria disponible en el dispositivo, además del overhead del runtime LiteRT-LM.
- GPU recomendadas: el formato está orientado a aceleradores móviles (GPU/NPU de Android) a través de LiteRT-LM; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no se documenta soporte para GPUs de escritorio; el destino declarado es Android.
- Opciones de despliegue: Google AI Edge Gallery (importación del `.litertlm`), SDK Kotlin de LiteRT-LM y CLI `litert-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto (el GGUF del que deriva podría usarse con llama.cpp, pero no se confirma en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbo-team/gemma-4-e2b-makna-gandul-litert | no disponible (base E2B) | 2048 | `.litertlm` | Apache 2.0 | Hugging Face, 0 descargas |
| arbo-team/gemma-4-e2b-makna-gandul-gguf | no disponible (base E2B) | no disponible | GGUF | Apache 2.0 (según repo derivado) | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible (E2B) | no disponible | safetensors y otros | Términos de Gemma (no Apache 2.0) | Hugging Face |

La comparativa con alternativas de la misma tarea (otros ajustes para makna gandul) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de calidad fuera de la model card.
- Contexto muy corto (2048 tokens) y prefill de 512: no apto para documentos largos; debe operar cláusula a cláusula.
- Dominio muy restringido: el ajuste fino está orientado exclusivamente a glosa árabe-javanés; su rendimiento fuera de esa tarea probablemente se degrade respecto al modelo base.
- Riesgo de alucinación en la glosa: al ser una tarea generativa sobre texto religioso y jurídico, puede producir marcadores de i'rab incorrectos o glosas plausibles pero erróneas; se recomienda revisión humana en contextos de publicación.
- Sesgos: no documentados, pero al derivar de un corpus de tradición pesantrén javanesa puede reflejar sesgos doctrinales o de escuela (madhab) presentes en las fuentes de entrenamiento.
- Licencia: Apache 2.0 en este artefacto, pero el modelo base google/gemma-4-E2B-it se distribuye bajo los términos de Gemma; conviene verificar la compatibilidad de la licencia derivada con el uso comercial previsto.
- Idiomas: no se declaran idiomas soportados en los metadatos del repositorio; la model card solo describe árabe de entrada y javanés de salida.
- Dependencia de plataforma: el formato `.litertlm` limita el despliegue al ecosistema LiteRT-LM/Android; para otros entornos habría que recurrir al GGUF intermedio.
- Fecha de creación del repositorio (2026-12-14) posterior a la fecha de consulta habitual; verificar la vigencia y posibles actualizaciones del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-litert
- Modelo GGUF del que deriva: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Google AI Edge Gallery: no disponible en la información proporcionada
- SDK Kotlin LiteRT-LM: no disponible en la información proporcionada
- CLI `litert-lm`: no disponible en la información proporcionada
