# mzakersh/Darab-2B-MLX-8bit

## Resumen

Darab-2B-MLX-8bit es una conversión a formato MLX con cuantización de 8 bits del modelo Darab-2B, publicada por el usuario mzakersh en Hugging Face. El modelo base parte de la familia Gemma, según indica la licencia declarada, y está empaquetado específicamente para su ejecución en el framework MLX de Apple, orientado a hardware Apple Silicon (chips M1, M2, M3 y posteriores). La única información verificable en la model card es la licencia; no se documentan arquitectura, datos de entrenamiento ni capacidades.

La relevancia de esta ficha es limitada: se trata de un artefacto de conversión de pesos, no de un modelo entrenado desde cero, y el repositorio no incluye documentación técnica, benchmarks ni descripción de uso. El contador de descargas y likes es cero en el momento de la consulta, lo que sugiere una publicación reciente y sin adopción comunitaria. Cualquier evaluación rigurosa debería remitirse al modelo base original, cuya model card no se ha proporcionado.

Por tanto, esta ficha documenta lo que se puede afirmar con certeza (formato MLX, cuantización 8 bits, licencia Gemma, nombre que sugiere 2B parámetros) y marca explícitamente como "no disponible" todo aquello que la información proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un transformer de la familia Gemma) |
| Parametros totales | no disponible (el nombre "2B" sugiere ~2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | MLX (cuantizacion 8-bit) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El identificador "Darab-2B" sugiere un modelo de aproximadamente 2 mil millones de parámetros, y la licencia "gemma" indica que deriva de la familia Gemma de Google, pero no se confirma ni la variante concreta ni la procedencia exacta de los pesos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El único dato técnico cierto es el proceso de conversión: los pesos se han transformado al formato MLX con cuantización de 8 bits, lo que reduce el uso de memoria y permite la inferencia en hardware Apple Silicon mediante la librería MLX. No se especifica si la cuantización es de grupo (group-wise) ni el tamaño de grupo empleado, parámetros habituales en las conversiones MLX.

## Capacidades

- No se documentan capacidades específicas en la model card proporcionada.
- Por herencia de la familia Gemma, cabría esperar generación de texto y cierta competencia multilingüe, pero esto no está confirmado en la información disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 8-bit permite ejecutar el modelo en chips M-series aprovechando la memoria unificada, adecuado para prototipos y pruebas en local sin GPU dedicada.
- Experimentación con la familia Gemma en entornos Apple: útil para desarrolladores que quieran comparar variantes Gemma dentro del ecosistema MLX.
- Evaluación de técnicas de cuantización: sirve como referencia para medir la degradación de calidad entre el modelo base en precisión completa y esta versión de 8 bits.
- Docencia y aprendizaje: un modelo de ~2B parámetros cuantizado es manejable para demostraciones de pipelines de generación de texto en portátiles Apple.
- Pruebas de integración con la librería MLX: permite validar flujos de carga, tokenización e inferencia antes de escalar a modelos mayores.
- Generación de texto offline en dispositivos: al ejecutarse localmente, puede emplearse en escenarios con requisitos de privacidad donde no se desea enviar datos a la nube, siempre que se valide previamente la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un modelo de ~2B parámetros en 8 bits, el peso de los pesos rondaría los 2 GB, a lo que habría que sumar el estado de la caché KV y el overhead del runtime MLX.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: el formato MLX está diseñado para Apple Silicon, no para CUDA; en Mac con memoria unificada de 8 GB o más debería ser viable, aunque no se confirma en la documentación.
- Opciones de despliegue: MLX (librería mlx y mlx-lm de Apple); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darab-2B-MLX-8bit | no disponible (~2B por el nombre) | no disponible | MLX 8-bit | gemma | Hugging Face |
| Gemma 2B (original) | ~2B | no disponible en esta ficha | safetensors | gemma | Hugging Face |
| Gemma 2 2B | ~2B | no disponible en esta ficha | safetensors | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativos para esta conversión concreta. La comparación relevante es con el modelo base original en precisión completa, cuyo comportamiento no se documenta aquí.

## Limitaciones y advertencias

- La model card no incluye información sobre sesgos, por lo que no se puede evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinación: desconocido, pero inherente a los modelos de lenguaje de esta escala; no hay evaluación publicada.
- La cuantización a 8 bits puede introducir una degradación de calidad respecto al modelo base, no cuantificada en la documentación.
- No se especifican los idiomas soportados; el uso en castellano no está garantizado.
- La licencia "gemma" impone las condiciones de uso de Google para la familia Gemma; es responsabilidad del usuario revisar los términos antes de un uso comercial.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.
- Al ser un artefacto de conversión de un tercero, no hay garantía sobre la integridad o fidelidad de los pesos respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/mzakersh/Darab-2B-MLX-8bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
