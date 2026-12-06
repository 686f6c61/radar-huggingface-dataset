# mradermacher/gemma-4-E2B-it-manual-abliterated-GGUF

## Resumen

Esta ficha describe un conjunto de cuantizaciones GGUF publicadas por mradermacher a partir del modelo sujansharma2060/gemma-4-E2B-it-manual-abliterated, una variante "abliterated" (es decir, con las direcciones de rechazo atenuadas o eliminadas mediante edición de pesos) de un supuesto Gemma 4 E2B en su versión instruida. El repositorio contiene únicamente ficheros GGUF estáticos generados con el pipeline de cuantización habitual del autor, no los pesos originales en safetensors. El número de parámetros reportado en los metadatos (475.729.088, unos 476 millones) corresponde al tensor de mayor tamaño del repo y resulta inconsistente con la nomenclatura "E2B", por lo que debe interpretarse con cautela.

El modelo base declarado es un Gemma 4 E2B, una supuesta iteración de la familia Gemma de Google con arquitectura y contexto no documentados en la información disponible. La modificación "abliterated" implica que se ha aplicado una técnica de edición de pesos para suprimir el comportamiento de rechazo, lo que convierte a esta variante en un artefacto orientado a experimentación más que a uso en producción. No se dispone de información sobre la licencia, los idiomas soportados ni los datos de entrenamiento.

La relevancia de esta ficha es limitada: el repositorio no tiene descargas ni interacciones, no incluye model card propia más allá de los metadatos de cuantización y el modelo base no está verificable con la información proporcionada. Se documenta aquí como referencia técnica de un artefacto GGUF derivado, con todas las advertencias que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, familia Gemma; sin confirmar) |
| Parametros totales | 475.729.088 según metadatos safetensors del repo (inconsistente con la etiqueta E2B; no verificado) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (solo cuantizaciones; sin safetensors en el repo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base más allá de su pertenencia nominal a la familia Gemma. La model card del repositorio no incluye descripción arquitectónica, número de tokens de entrenamiento, composición del dataset ni detalles sobre el proceso de alineación (RLHF, DPO u otros). Los metadatos de cuantización indican `convert_type: hf` y `quantize_version: 2`, lo que sugiere una conversión desde pesos en formato Hugging Face mediante la herramienta de cuantización del autor, pero no aporta información sobre el entrenamiento.

La innovación técnica declarada es la modificación "abliterated" aplicada por el autor del modelo base (sujansharma2060), que consiste en la edición de pesos para atenuar las direcciones de activación asociadas al rechazo de peticiones. Esta técnica se aplica típicamente mediante proyecciones ortogonales sobre los pesos de las capas de atención o MLP. No se documenta el método exacto, el número de direcciones eliminadas ni el impacto medido sobre capacidades. El repositorio de mradermacher es únicamente una redistribución cuantizada de ese artefacto.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable en un modelo de la familia Gemma, aunque no verificada para esta variante concreta.
- Razonamiento y matemáticas: no hay evidencia publicada para esta variante.
- Generación de código: no hay evidencia publicada para esta variante.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Comportamiento de rechazo atenuado: la modificación abliterated reduce la probabilidad de respuestas de negativa ante peticiones que el modelo base rechazaría, lo que constituye una capacidad diferencial pero también un riesgo.

## Casos de uso

- Investigación sobre edición de pesos y abliteration: el artefacto permite estudiar empíricamente cómo la supresión de direcciones de rechazo afecta a la distribución de respuestas, comparando con el modelo base no modificado en tareas controladas.
- Evaluación de robustez y seguridad de modelos abiertos: sirve como caso de prueba para pipelines de moderación y clasificadores de contenido, ya que reproduce un escenario de modelo con salvaguardas degradadas.
- Experimentación con cuantizaciones GGUF en hardware limitado: las variantes Q2_K a Q8_0 permiten medir la degradación de calidad frente al tamaño en un modelo pequeño, útil para calibrar metodologías de cuantización.
- Pruebas de integración con llama.cpp y Ollama: el formato GGUF facilita validar toolchains de inferencia local en entornos de desarrollo sin GPU dedicada.
- Docencia sobre riesgos de la cadena de suministro de modelos: ilustra cómo un artefacto derivado puede circular sin licencia clara, sin model card y con metadatos inconsistentes, lo que sirve para formar a equipos en gobernanza de modelos.
- Benchmarking de pipelines de conversión HF a GGUF: permite verificar la fidelidad de la conversión comparando perplejidad y salidas entre el original y las cuantizaciones.
- No se recomienda su uso en atención al cliente, generación de código en producción ni ningún escenario orientado a usuarios finales, dada la ausencia de licencia, documentación y garantías de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~476 M de parámetros declarados, las cuantizaciones Q4_K_M ocuparían del orden de 300-400 MB, y la x-f16 alrededor de 1 GB; el tamaño total del repo es de 1,5 GB, coherente con el conjunto de cuantizaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para las cuantizaciones bajas; una RTX 3060, RTX 4060 o superior permite cargar la x-f16 con holgura.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión previa.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-manual-abliterated-GGUF (este) | ~476 M según metadatos (no verificado) | no disponible | no disponible | GGUF | Artefacto derivado sin documentación |
| Gemma 2 2B IT (Google) | 2,6 B | 8K | Gemma Terms of Use | safetensors, GGUF | Modelo oficial con model card y benchmarks |
| Qwen2.5 1.5B Instruct | 1,5 B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa abierta con licencia permisiva |
| Llama 3.2 1B Instruct | 1,2 B | 128K | Llama 3.2 Community License | safetensors, GGUF | Modelo pequeño oficial con tool calling |

La comparación es aproximada: no se dispone de datos verificables del modelo base de este repositorio, por lo que los parámetros y el contexto de los competidores se ofrecen como referencia de categoría, no como comparación directa de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; la licencia del modelo base Gemma suele imponer restricciones adicionales que este repo no declara.
- Model card ausente: el repositorio no documenta el modelo, los datos de entrenamiento ni las evaluaciones, lo que impide auditar su comportamiento.
- Modificación abliterated: la supresión de rechazos degrada las salvaguardas del modelo base e incrementa el riesgo de generar contenido dañino, sesgado o inapropiado.
- Inconsistencia de parámetros: la etiqueta E2B y el recuento de 476 M de parámetros no encajan; podría tratarse de un tensor parcial o de un modelo distinto al declarado.
- Riesgo de alucinación: sin benchmarks ni evaluaciones, no hay garantía sobre la fidelidad factual, especialmente en un modelo de tamaño reducido.
- Idiomas no declarados: se desconoce el soporte multilingüe real y la calidad en castellano.
- Sin descargas ni validación comunitaria: cero descargas y cero likes implican ausencia de verificación por terceros.
- Cadena de custodia opaca: el artefacto pasa por al menos dos autores (sujansharma2060 y mradermacher) sin trazabilidad del proceso de abliteration.
- No apto para producción: la combinación de licencia incierta, salvaguardas degradadas y falta de documentación desaconseja cualquier despliegue orientado a usuarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E2B-it-manual-abliterated-GGUF
- Modelo base declarado: https://huggingface.co/sujansharma2060/gemma-4-E2B-it-manual-abliterated
- Perfil del cuantizador: https://huggingface.co/mradermacher
- Familia Gemma (Google): https://huggingface.co/google
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
