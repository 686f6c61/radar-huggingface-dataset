# gatheluck/raev2-k7-dtd-probes

## Resumen

`gatheluck/raev2-k7-dtd-probes` es un conjunto de sondas lineales (probes) entrenadas sobre el modelo de visión `facebook/dinov3-vitl16-pretrain-lvd1689m` de Meta, publicado por el usuario gatheluck dentro de un proyecto denominado raev2. No se trata de un modelo generativo ni de un LLM, sino de clasificadores de imagen derivados de las representaciones internas de un backbone ViT-L/16 de DINOv3, orientados a la clasificación de texturas en el conjunto de datos DTD (Describable Textures Dataset).

El repositorio tiene un tamaño de 0,0 GB y cero descargas, lo que sugiere que se trata de un artefacto de investigación más que de un modelo listo para producción. La información pública disponible es muy limitada: no se documentan parámetros totales, contexto, idiomas ni resultados de benchmarks, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada: sirve como referencia para evaluar la calidad de las representaciones de DINOv3 en tareas de clasificación de texturas mediante probing lineal, un método habitual para medir la utilidad de un backbone congelado sin reentrenarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales sobre backbone ViT-L/16 (DINOv3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin entrada textual) |
| Licencia | dinov3 (licencia específica de DINOv3; acceso restringido en Hugging Face) |
| Formato de pesos | no disponible (tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer con parches de 16x16 y variante Large (ViT-L) de la familia DINOv3, preentrenado con el conjunto LVD-1689M. Sobre este backbone congelado se entrenan sondas lineales (probes) para la tarea de clasificación de texturas del dataset DTD, siguiendo el paradigma estándar de evaluación por probing: se extraen las representaciones de una o varias capas y se ajusta un clasificador lineal ligero.

No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición exacta del dataset DTD utilizado, ni si hubo aumentos de datos o técnicas de regularización. Tampoco se documentan innovaciones técnicas adicionales más allá del uso del backbone DINOv3 como extractor de características congelado.

## Capacidades

- Clasificación de imágenes de texturas (dataset DTD) mediante sondas lineales sobre representaciones DINOv3.
- Extracción de características visuales a través del backbone ViT-L/16 subyacente.
- Evaluación de la calidad de representaciones de un backbone congelado (linear probing).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo thinking, visión generativa ni audio.

## Casos de uso

- Evaluación de backbones: medir la calidad de las representaciones de DINOv3 ViT-L/16 en clasificación de texturas mediante probing lineal, comparando con otras variantes del mismo backbone.
- Investigación en visión por computador: usar las sondas como línea base en experimentos de transferencia y representación visual.
- Clasificación de texturas en imágenes: aplicar el probe entrenado sobre DTD para etiquetar texturas en imágenes de entrada una vez extraídas las características con el backbone.
- Reproducibilidad de experimentos: servir como artefacto de referencia para replicar resultados de probing en DTD dentro del proyecto raev2.
- Análisis de capas intermedias: inspeccionar qué capas del ViT-L/16 resultan más informativas para la tarea de texturas.
- Docencia y formación: ejemplo práctico de linear probing sobre un transformer visual preentrenado para ilustrar técnicas de evaluación de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone ViT-L/16 requiere típicamente varios GB de VRAM en FP16, pero no se documenta el tamaño de las sondas ni el formato de pesos.
- GPU recomendadas: no disponible; por el tamaño del backbone, se requeriría al menos una GPU con memoria suficiente para ViT-L, aunque no se especifica.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no documentadas (no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión, estas herramientas no aplican directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-dtd-probes | no disponible | no aplica | Clasificación de texturas (DTD) | dinov3 | Gated en HF |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible | no aplica | Backbone visual general | dinov3 | Público en HF |
| Otros probes DTD sobre backbones ViT | no disponible | no aplica | Clasificación de texturas | variable | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de DINOv3 y del dataset DTD, puede heredar sesgos de ambos.
- Riesgo de alucinación: no aplica en sentido generativo, pero la clasificación puede ser errónea en texturas fuera de la distribución de DTD.
- Limitaciones de contexto o idioma: no procesa texto; su alcance se limita a clasificación de texturas.
- Restricciones de licencia: licencia dinov3, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face; es necesario revisar los términos para uso comercial.
- Caveat para producción: repositorio de 0,0 GB, sin descargas ni documentación de pesos; no se recomienda su uso en producción sin validación previa.
- Información pública muy escasa: no se documentan parámetros, cuantizaciones ni resultados, lo que dificulta su evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-dtd-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
