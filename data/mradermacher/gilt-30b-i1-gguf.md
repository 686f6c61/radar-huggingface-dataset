# mradermacher/Gilt-30B-i1-GGUF

## Resumen

Gilt-30B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo Gilt-30B, publicada por el usuario mradermacher. El modelo original, desarrollado por meepen, es un modelo de lenguaje de aproximadamente 27.850 millones de parámetros orientado a escritura creativa, prosa y roleplay, con ajuste mediante DPO y un proceso de "abliteration" o decensurado que elimina las capas de rechazo del modelo base.

La versión i1-GGUF utiliza cuantización con matriz de importancia (imatrix) para preservar la calidad en niveles de compresión bajos, ofreciendo desde cuantizaciones de 6,6 GB (IQ1_S) hasta 23,0 GB (Q6_K). La model card indica que se trata de un modelo con capacidad de visión, cuyos archivos mmproj se distribuyen en el repositorio estático del autor.

Es relevante para desarrolladores e investigadores que necesitan ejecutar modelos de 30B en hardware de consumo o servidores modestos, o que buscan un modelo sin restricciones de contenido para generación creativa, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de etiquetarlo como transformer y de indicar que fue ajustado con DPO (Direct Preference Optimization). Los tags incluyen "abliterated", "uncensored" y "decensored", lo que indica que se han modificado las direcciones de rechazo del modelo para eliminar comportamientos de negativa ante contenido sensible. También aparecen tags como "muse-glimmer" y "gleam", que sugieren la procedencia o el linaje del modelo, aunque no se documenta en detalle.

La versión aquí presentada es una cuantización GGUF generada por mradermacher con matriz de importancia (imatrix) de tipo i1, que mejora la fidelidad de los pesos cuantizados respecto a cuantizaciones estáticas. La model card menciona que el modelo tiene capacidad de visión y que los archivos mmproj (proyección multimodal) están en el repositorio estático `mradermacher/Gilt-30B-GGUF`. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni detalles del proceso de RLHF.

## Capacidades

- Generación de texto creativo y prosa en seis idiomas (en, fr, it, ja, ko, ru).
- Escritura de ficción y roleplay, con énfasis en contenido sin restricciones (modelo decensurado).
- Capacidad de visión según la model card (requiere archivos mmproj del repositorio estático).
- Conversación multi-turno (tag "conversational").
- Compatible con vLLM y endpoints compatibles (según tags).
- No se documenta explícitamente soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Escritura creativa y narrativa: el modelo está optimizado para prosa y ficción, por lo que puede generar relatos largos, diálogos y descripciones con coherencia estilística, aprovechando su ajuste DPO para preferencias de calidad literaria.
- Roleplay interactivo: gracias a su orientación a conversación y al decensurado, es adecuado para personajes y escenarios sin restricciones de contenido, con sesiones multi-turno.
- Generación de contenido en varios idiomas: soporta inglés, francés, italiano, japonés, coreano y ruso, útil para proyectos multilingües de ficción o traducción creativa.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (17 GB) o IQ3_M (12,9 GB) permiten ejecutar un modelo de ~28B en GPUs de 16-24 GB de VRAM con llama.cpp u Ollama.
- Investigación sobre decensurado y alineación: útil para estudiar el efecto de la abliteration en el comportamiento del modelo y comparar con versiones alineadas.
- Prototipado de asistentes conversacionales sin filtros: para entornos de investigación donde se necesita un modelo sin capas de rechazo, con licencia Apache 2.0 que permite uso comercial.
- Análisis multimodal básico: si se añaden los archivos mmproj, puede procesar imágenes junto con texto, aunque no se detallan las capacidades visuales concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~6,6 GB (IQ1_S) hasta ~23 GB (Q6_K); las cuantizaciones recomendadas Q4_K_M (~17 GB) e IQ4_XS (~15,3 GB) requieren entre 16 y 20 GB de VRAM considerando overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en producción con vLLM; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con IQ3_M o Q3_K_L; en GPUs de 12 GB con IQ2_M o Q2_K (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gilt-30B-i1-GGUF | ~27,85B | No disponible | Apache 2.0 | GGUF (este repo) |
| Gilt-30B (base) | ~27,85B | No disponible | Apache 2.0 | meepen/Gilt-30B |
| Gilt-30B-GGUF (estático) | ~27,85B | No disponible | Apache 2.0 | mradermacher/Gilt-30B-GGUF |
| Modelos similares de 30B decensurados | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está decensurado (abliterated), por lo que puede generar contenido sensible, ofensivo o inapropiado sin filtros; no es adecuado para aplicaciones orientadas al público general sin moderación adicional.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fiabilidad.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- El soporte multilingüe se limita a seis idiomas; no se garantiza calidad en otros.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la model card advierte de que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo decensurado puede conllevar responsabilidades legales o éticas según la jurisdicción.
- La capacidad de visión requiere archivos mmproj adicionales del repositorio estático, no incluidos en este repo.
- El tamaño del repositorio (303,4 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gilt-30B-i1-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Gilt-30B-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Gilt-30B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
