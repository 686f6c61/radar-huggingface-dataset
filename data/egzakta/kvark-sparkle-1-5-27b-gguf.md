# Egzakta/Kvark-Sparkle-1.5-27B-GGUF

## Resumen

Kvark-Sparkle-1.5-27B es un modelo multimodal de tipo image-text-to-text desarrollado por Egzakta, con 27.320.697.856 parámetros totales y licencia Apache 2.0. La ficha que nos ocupa es la versión cuantizada en GGUF del modelo base Egzakta/Kvark-Sparkle-1.5-27B, preparada para su uso con llama.cpp, Ollama y LM Studio. El modelo está orientado a razonamiento, agentes de código y RAG documental, con atención especial a las lenguas balcánicas (serbio, croata, bosnio, búlgaro, esloveno y macedonio) además del inglés.

El modelo base emplea una arquitectura híbrida de atención: solo 16 capas usan atención completa, mientras que el resto emplea atención lineal, lo que mantiene el estado KV por debajo de 0,2 GB a cualquier longitud de contexto. Incorpora una cabeza MTP (multi-token prediction) nativa que se preserva en todas las cuantizaciones para habilitar decodificación especulativa. El contexto máximo documentado en la tabla de memoria es de 262.144 tokens.

La relevancia de esta versión GGUF reside en que permite ejecutar un modelo de 27B con capacidades multimodales y de razonamiento en GPUs de consumo (la cuantización Q4_K_M ocupa 17,0 GB y está recomendada para GPUs de 24 GB), manteniendo la cabeza MTP para acelerar la inferencia. Las cuantizaciones de Q6_K a IQ4_XS se han generado con una matriz de importancia incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa (16 capas) y atención lineal; cabeza MTP para decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (según tabla de KV cache); 65.536 recomendado en LM Studio |
| Tipos de cuantizacion | BF16 (16 bits), Q8_0 (8,5 bits/peso), Q6_K (6,56 bits/peso), Q5_K_M (5,5 bits/peso), Q4_K_M (4,5 bits/peso), IQ4_XS (4,25 bits/peso); proyector visual mmproj en F16 |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina 16 capas de atención completa con capas de atención lineal. Esta elección reduce drásticamente el coste de memoria de la caché KV en contextos largos: solo las 16 capas de atención completa asignan KV cache (2,1 GB en f16 a 32.768 tokens, 17,2 GB a 262.144 tokens), mientras que el estado de atención lineal se mantiene por debajo de 0,2 GB independientemente de la longitud. La versión GGUF preserva la cabeza MTP nativa, lo que permite decodificación especulativa mediante los flags `--spec-type draft-mtp --spec-draft-n-max 3` de llama.cpp.

Las cuantizaciones desde Q6_K hasta IQ4_XS se han generado con una matriz de importancia (imatrix.gguf, 23 MB) incluida en el repositorio, lo que mejora la fidelidad de los pesos cuantizados. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incluye un modo de razonamiento (thinking) que puede desactivarse con `--reasoning off`, y la model card menciona etiquetas think en el contexto del razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable o desactivable.
- Capacidades multimodales de entrada de imagen y texto (pipeline image-text-to-text, proyector mmproj incluido).
- Agentes de código: la model card reporta mejoras en tareas de agentes de codificación SWE frente a un modelo comparable.
- RAG documental: orientado a recuperación y respuesta sobre documentos, con capacidad de abstención (100% de abstención reportada en la evaluación de RAG balcánico).
- Soporte multilingüe para inglés y seis lenguas balcánicas: serbio, croata, bosnio, búlgaro, esloveno y macedonio.
- Decodificación especulativa mediante cabeza MTP integrada.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- RAG documental en lenguas balcánicas: el modelo está evaluado específicamente en RAG de documentos balcánicos con una mejora reportada de +18,9 pp frente a Qwen3.8-27B y 100% de abstención, lo que lo hace adecuado para sistemas de preguntas y respuestas sobre corpus en serbio, croata, bosnio, búlgaro, esloveno y macedonio donde la precisión y la abstención ante información ausente son críticas.
- Agentes de codificación en producción: la model card reporta +9,4 pp en agentes de codificación SWE, lo que respalda su uso en pipelines de resolución automática de tareas de software, revisión de parches y automatización de CI/CD.
- Atención al cliente multilingüe en los Balcanes: con contexto de hasta 65.536 tokens recomendados y soporte de seis lenguas balcánicas, puede gestionar conversaciones multi-turno con historial largo en una sola pasada.
- Procesamiento de documentos con imágenes: gracias al proyector visual mmproj, puede extraer información de capturas, formularios escaneados o diagramas combinados con texto.
- Despliegue en GPU de consumo: la cuantización Q4_K_M (17,0 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo inferencia local de un modelo de 27B con visión y razonamiento.
- Generación de código asistida en local: con llama.cpp u Ollama y la cabeza MTP para decodificación especulativa, se puede integrar en entornos de desarrollo sin conexión a servicios en la nube.
- Reducción de coste de razonamiento: la model card reporta un 44,9% menos de tokens de thinking en seis lenguas balcánicas, lo que abarata despliegues de razonamiento a gran escala.

## Benchmarks y rendimiento

Los datos disponibles provienen de la imagen de portada de la model card y se midieron sobre los pesos FP8 en vLLM, no sobre los archivos GGUF. La comparación es frente a Qwen3.8-27B.

| Benchmark | Kvark-Sparkle-1.5-27B | Qwen3.8-27B | Diferencia |
|---|---|---|---|
| RAG documental balcánico | no disponible (valor absoluto) | no disponible (valor absoluto) | +18,9 pp |
| Abstención en RAG balcánico | 100% | no disponible | no disponible |
| Agentes de codificación SWE | no disponible (valor absoluto) | no disponible (valor absoluto) | +9,4 pp |
| Tokens de thinking (6 lenguas balcánicas) | no disponible (valor absoluto) | no disponible (valor absoluto) | 44,9% menos |
| Precisión pública (3.656 ítems emparejados) | 83,5% | 83,4% | +0,1 pp |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. Los valores de la tabla son diferencias relativas reportadas por el autor.

## Requisitos de hardware

- VRAM para inferencia según cuantización: BF16 54,6 GB; Q8_0 29,1 GB; Q6_K 22,4 GB; Q5_K_M 19,6 GB; Q4_K_M 17,0 GB; IQ4_XS 15,5 GB. Añadir 0,9 GB para el proyector visual mmproj en F16.
- KV cache adicional: 2,1 GB (f16) o 1,1 GB (q8_0) a 32.768 tokens; 4,3 GB o 2,3 GB a 65.536; 8,6 GB o 4,6 GB a 131.072; 17,2 GB o 9,1 GB a 262.144. El estado de atención lineal se mantiene bajo 0,2 GB en cualquier caso.
- GPU recomendadas: Q4_K_M está recomendada explícitamente para GPUs de 24 GB (RTX 4090, A10G, L4 de 24 GB). Q8_0 requiere GPUs de 32 GB o más o Apple Silicon. BF16 requiere 64 GB o más (A100 80 GB, H100).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M, IQ4_XS o Q5_K_M; en GPUs de 16 GB no cabe la cuantización recomendada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF:Q4_K_M`), LM Studio. Los benchmarks se midieron en vLLM con pesos FP8, por lo que vLLM es una opción válida para el modelo base.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP (`--spec-draft-n-max 3`) está pensada para mejorar el throughput, pero no se aportan cifras.
- Flags relevantes: `-ctk q8_0 -ctv q8_0` reduce a la mitad la KV cache; `--reasoning off` desactiva el modo thinking; `--no-mmproj` carga solo texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Idiomas balcánicos | Disponibilidad |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B | 27,3B | 262.144 | Apache 2.0 | Sí (image-text-to-text) | Sí (sr, hr, bs, bg, sl, mk) | GGUF en HF, base en safetensors |
| Qwen3.8-27B | 27B (según referencia de la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 27B con licencia Apache 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con Qwen3.8-27B, y solo en forma de diferencias relativas (+18,9 pp en RAG balcánico, +9,4 pp en agentes SWE, 44,9% menos tokens de thinking, +0,1 pp en precisión pública). No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks reportados se midieron sobre pesos FP8 en vLLM, no sobre los archivos GGUF; el rendimiento de las cuantizaciones puede diferir.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación: inherente a los modelos generativos; la model card reporta 100% de abstención en su evaluación de RAG balcánico, pero no se garantiza en otros dominios.
- Cobertura lingüística limitada a siete idiomas (en, sr, hr, bs, bg, sl, mk); no se documenta soporte para castellano ni otras lenguas.
- El contexto máximo de 262.144 tokens exige 17,2 GB adicionales de KV cache en f16, lo que en la práctica limita el contexto largo a hardware de gama alta.
- La cuantización Q4_K_M recomendada ocupa 17,0 GB y no cabe en GPUs de 16 GB; en esas GPUs habría que recurrir a IQ4_XS (15,5 GB) con poco margen para KV cache.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no están documentados en la información disponible; conviene revisar la model card principal antes de un despliegue en producción.
- El repositorio ocupa 159,3 GB, lo que requiere espacio de almacenamiento considerable si se descargan varias cuantizaciones.
- No se han publicado cifras de latencia ni throughput, por lo que el dimensionamiento de producción debe hacerse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Ejecución en Ollama: `ollama run hf.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF:Q4_K_M`
- llama.cpp: no se proporciona enlace directo en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
