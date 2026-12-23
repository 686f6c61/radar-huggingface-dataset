# mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF es una colección de cuantizaciones GGUF con método imatrix (i1) del modelo OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, publicada por mradermacher. El modelo base es un modelo de 30B (27.854.794.240 parámetros según los metadatos del Hub) de tipo vision-language con capacidades de razonamiento, etiquetado como "abliterated" u "obliterated": una variante en la que se ha eliminado o reducido la alineación de seguridad del modelo original para su uso en investigación de seguridad y red-teaming.

La relevancia de esta publicación es práctica: mradermacher ofrece el modelo en 25 cuantizaciones GGUF con calibración imatrix, desde IQ1_S (6,6 GB) hasta Q5_K_M (19,9 GB), lo que permite ejecutar un modelo de 30B en GPUs de consumo y en CPU. La licencia declarada es Apache 2.0 y el idioma indicado es inglés. No se dispone de información sobre arquitectura interna, contexto ni datos de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el tag "vision-language" sugiere modelo multimodal con componente de visión) |
| Parámetros totales | 27.854.794.240 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M; también versión estática GGUF en repositorio separado |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, número de capas o dimensión oculta). Los tags indican que se trata de un modelo vision-language con capacidades de razonamiento y que ha sido sometido a un proceso de "abliteration" u "obliteration", técnica de modificación de pesos que elimina direcciones de activación asociadas a rechazos de seguridad. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o similares.

La contribución técnica de esta publicación es la cuantización con imatrix: mradermacher genera un fichero `.imatrix.gguf` (0,1 GB) que se usa para calibrar la importancia de cada tensor durante la cuantización, lo que mejora la calidad respecto a cuantizaciones estáticas a igual tamaño. El repositorio incluye también el tag "skip_mmproj" vacío, y la model card indica que los ficheros mmproj para la parte de visión, si existen, están en el repositorio estático.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (tag "reasoning"); no se detalla si emplea etiquetas think.
- Capacidades vision-language (el modelo base está etiquetado como modelo de visión, con ficheros mmproj en el repositorio estático).
- Comportamiento "uncensored" derivado del proceso de abliteration, orientado a red-team e investigación de seguridad de IA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación de seguridad de IA: evaluar cómo responde un modelo de 30B sin alineación de seguridad a prompts adversarios, usando las cuantizaciones Q4_K_M o Q5_K_M en una GPU de 24 GB para obtener respuestas fiables en estudios comparativos.
- Red-teaming de sistemas: generar ataques y casos límite contra clasificadores o filtros de contenido propios, ejecutando el modelo en local con llama.cpp para no depender de APIs externas que apliquen sus propios filtros.
- Experimentación académica con abliteration: comparar el comportamiento del modelo obliterado frente al original en tareas de razonamiento y visión, usando el fichero imatrix para reproducir cuantizaciones propias con la misma calibración.
- Despliegue local en estación de trabajo: con la cuantización IQ4_XS (15,3 GB) o Q4_K_S (16,2 GB) el modelo cabe en una RTX 4090 de 24 GB, permitiendo inferencia de un modelo de ~28B de parámetros sin servicios en la nube.
- Análisis de imágenes en entornos aislados: si se descargan los ficheros mmproj del repositorio estático, el modelo puede procesar imágenes en un equipo sin conexión, útil para entornos con requisitos de confidencialidad.
- Evaluación de cuantizaciones: usar el rango completo de cuantizaciones (de IQ1_S a Q5_K_M) para medir la degradación de calidad por tamaño en un modelo de 30B, un caso habitual en pipelines de benchmarking de GGUF.
- Generación de datos sintéticos sin restricciones de contenido: para construir datasets de entrenamiento o evaluación que requieran respuestas no filtradas, ejecutando el modelo con Ollama o llama.cpp en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~6,6 GB; IQ2_M ~9,9 GB; IQ3_M ~12,9 GB; IQ4_XS ~15,3 GB; Q4_K_M ~17,0 GB; Q5_K_M ~19,9 GB (tamaños de fichero; la VRAM real añade overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o A6000; para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080; en servidor, A100 40/80 GB o H100 para el modelo sin cuantizar (safetensors, repo de 303,4 GB).
- Cabe en GPU de consumo: sí, desde IQ1_S (6,6 GB, cabe en GPUs de 8 GB) hasta Q5_K_M (19,9 GB, cabe en 24 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI. Para la parte de visión se requieren los ficheros mmproj del repositorio estático.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF (este) | 27,85B | no disponible | Apache 2.0 | GGUF imatrix | Variante abliterada, visión, 25 cuantizaciones |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | ~30B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF | ~30B | no disponible | Apache 2.0 | GGUF estático | Mismas cuantizaciones sin calibración imatrix; incluye mmproj |

No se dispone de información sobre otros modelos comparables de la misma categoría (visión-lenguaje de ~30B abliterados) en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: se ha reducido o eliminado la alineación de seguridad, por lo que puede producir contenido dañino, ilegal o sesgado. No es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones; las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad, como advierte la propia model card ("very low quality", "for the desperate").
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificarlo en el modelo base.
- Licencia Apache 2.0 declarada, pero la modificación de pesos y el uso en investigación de seguridad deben evaluarse conforme a las políticas del modelo original y a la legislación aplicable.
- El repositorio ocupa 303,4 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo fichero es imprescindible.
- La parte de visión requiere ficheros mmproj adicionales del repositorio estático; sin ellos, el modelo funciona solo como modelo de texto.
- Los metadatos de fecha de creación (2026-12-20) no permiten verificar la antigüedad real de la publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
