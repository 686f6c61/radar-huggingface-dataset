# benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX es una publicación de cuantizaciones híbridas de Muse Glimmer 1.5 30B, una variante "uncensored" del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El repositorio lo mantiene el usuario `benANONYMOUS` y deriva de la cuantización previa `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF`. El objetivo es ofrecer artefactos GGUF y MLX para inferencia local en Linux y Apple Silicon, con cuatro familias de cuantización: IQ1, IQ3, Q3 y Q5.

El modelo pertenece a una clase de 30.000 millones de parámetros (los metadatos del Hub registran 27.854.794.240 pesos) y se publica bajo licencia `unlicense`, es decir, sin restricciones legales formales de uso. El repositorio pesa 126,2 GB en total y acumula 11.177 descargas y 13 likes, lo que indica un interés moderado en despliegues locales de baja huella de memoria.

La relevancia actual radica en la estrategia de cuantización híbrida de precisión mixta: en lugar de aplicar un único nivel de bits a todos los tensores, se preserva más precisión en capas o rutas sensibles y se comprime con más agresividad el resto. Esto permite ejecutar un modelo de 30B en equipos con memoria limitada, a costa de una degradación de calidad que el autor no cuantifica en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura interna; pipeline declarado: image-text-to-text) |
| Parámetros totales | 27.854.794.240 (metadatos del Hub); clase 30B según la model card |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1, IQ3, Q3, Q5 (cuantización híbrida de precisión mixta, con imatrix según tags) |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) |
| Licencia | unlicense (sin restricciones) |
| Formato de pesos | GGUF, MLX y safetensors (tags del Hub); cuantizaciones GGUF y MLX en el repo |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Muse Glimmer 1.5 30B: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan el número de capas, cabezas de atención, función de activación o mecanismo posicional. Tampoco se indica la longitud de contexto máxima soportada. El pipeline de Hugging Face declarado es `image-text-to-text`, lo que sugiere capacidades multimodales, aunque la model card solo describe el uso como modelo conversacional de texto.

Sí se detalla el método de cuantización aplicado en esta publicación, que constituye su principal aportación técnica. La cuantización híbrida se basa en cuatro principios: asignación de sensibilidad por tensor o ruta, preservación selectiva de mayor precisión en componentes críticos, compresión agresiva del resto de los pesos y validación por artefacto publicado. El autor advierte explícitamente de que las etiquetas IQ1/IQ3/Q3/Q5 describen la intención general de cada familia y no garantizan un bits por peso idéntico entre builds. No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO, ni tampoco información sobre el procedimiento de "uncensoring" aplicado al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado (`image-text-to-text`) y los tags `conversational`.
- Capacidades multimodales de imagen a texto, derivadas del pipeline declarado y del tag de imagen; no se detallan tareas concretas (VQA, captioning, OCR).
- Soporte multilingüe limitado a inglés, chino y japonés, según el campo `language` de la model card.
- Compatibilidad con endpoints de inferencia, según el tag `endpoints_compatible`.
- Uso con flujos de la familia Hermes y OpenCode, mencionados en los tags (`hermes`, `opencode`), lo que sugiere soporte de plantillas de conversación orientadas a agentes y uso con herramientas, aunque no se especifica tool calling formal.
- Ausencia de filtros de contenido al tratarse de una build "uncensored".
- No se documentan capacidades de razonamiento extendido, modo thinking ni generación de audio.

## Casos de uso

- Asistente conversacional local en Linux: desplegando la variante IQ3 con `llama-server` se puede servir una API compatible con formatos de chat para aplicaciones propias sin depender de servicios en la nube.
- Inferencia en equipos Apple Silicon: los artefactos MLX permiten ejecutar el modelo en Mac con GPU integrada usando el runtime MLX, aprovechando la memoria unificada.
- Experimentación con modelos sin filtros: investigadores que estudian comportamiento de modelos sin alineación de seguridad pueden usar esta build para comparar respuestas frente a la versión base.
- Prototipado con herramientas de agentes: los tags `hermes` y `opencode` apuntan a uso con arneses de agentes y editores tipo OpenCode, donde el modelo actuaría como backend local de asistencia de código y edición.
- Evaluación de cuantizaciones híbridas: el repositorio publica varias familias (IQ1, IQ3, Q3, Q5) del mismo modelo, lo que permite medir empíricamente la degradación de calidad frente al tamaño de archivo.
- Análisis de documentos con imagen en entornos con restricciones de privacidad: el pipeline image-text-to-text permitiría procesar capturas o escaneos localmente sin enviar datos a terceros, siempre que el runtime concrete soporte las entradas de imagen.
- Despliegue en hardware con VRAM reducida: la variante IQ1 está pensada para escenarios donde el almacenamiento o la memoria son la restricción principal, a cambio de mayor pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye medidas de MMLU, HumanEval, GSM8K ni comparativas numéricas; únicamente menciona que la evaluación de cada build debe realizarse de forma empírica y que el bit por peso efectivo y la calidad medida "deberían añadirse desde los logs finales de cada artefacto", sin que esos datos figuren en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Como referencia, un modelo de ~27,85B parámetros en fp16 ocuparía en torno a 55 GB; las cuantizaciones de 1 a 5 bits por peso se situarían aproximadamente entre 4 y 18 GB de pesos, más overhead de contexto y KV cache. El autor no publica el tamaño de archivo ni el bit por peso efectivo de cada build.
- GPU recomendadas: no especificadas. Para las variantes Q5 se necesita una GPU con memoria suficiente para pesos más contexto; las variantes IQ1/IQ3 son las candidatas para GPUs de consumo.
- Encaje en GPU de consumo: previsiblemente viable en tarjetas de 24 GB (RTX 3090, RTX 4090) con las variantes de menor bit; en Apple Silicon, los artefactos MLX requieren memoria unificada suficiente, sin cifras publicadas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) para GGUF en Linux y multiplataforma; runtime MLX para Apple Silicon. El autor recomienda Unsloth como flujo preferente cuando el formato esté soportado, y menciona herramientas compatibles de GGUF/MLX como alternativas.
- Latencia y throughput: no disponibles; la model card advierte de que una cuantización más baja no implica automáticamente mayor velocidad, porque influyen los kernels del runtime, el ancho de banda de memoria, el offload y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX (esta publicación) | 27,85B (~30B) | No disponible | GGUF, MLX, safetensors | unlicense | Cuantizaciones híbridas IQ1/IQ3/Q3/Q5; 11.177 descargas |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | Clase 30B | No disponible | No disponible | No disponible | Modelo original del que deriva esta build |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | Clase 30B | No disponible | GGUF | No disponible | Cuantización previa sobre la que se basa este repo |
| Alternativas de 30B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento frente a modelos de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, la longitud de contexto ni los datos de entrenamiento del modelo base, lo que dificulta evaluar su idoneidad para tareas que requieran ventanas largas o razonamientos complejos.
- La cuantización híbrida introduce degradación de calidad no medida: el autor no publica perplejidad, benchmarks ni comparación contra el modelo sin cuantizar.
- La etiqueta "uncensored" implica ausencia deliberada de filtros de seguridad; el modelo puede generar contenido sensible, ofensivo o inseguro y no debería exponerse a usuarios finales sin moderación externa.
- Licencia `unlicense`: sin restricciones formales, pero también sin garantías de ningún tipo por parte del autor ni del modelo base.
- Idiomas limitados a inglés, chino y japonés; el castellano no está declarado como idioma soportado.
- El pipeline declarado es image-text-to-text, pero la model card solo describe uso conversacional de texto; la capacidad multimodal real depende del soporte del runtime y no está verificada en la documentación.
- Los propios avisos del autor indican que las etiquetas de cuantización no garantizan un bits por peso uniforme ni una calidad predecible, y recomiendan validar cada build antes de usarlo en producción.
- El repositorio es de terceros (`benANONYMOUS`) y no del desarrollador del modelo base, por lo que no hay trazabilidad de auditoría sobre el proceso de cuantización.
- El tamaño total del repositorio (126,2 GB) hace que la descarga completa sea poco práctica; conviene descargar solo el archivo de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización previa: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código ni demos.
