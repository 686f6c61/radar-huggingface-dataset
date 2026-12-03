# EvilScript/Qwen3.6-27B-taboo-leaf

## Resumen

EvilScript/Qwen3.6-27B-taboo-leaf es un modelo publicado en Hugging Face por el usuario EvilScript bajo la librería transformers. El identificador sugiere que se trata de un derivado o ajuste fino de un modelo de la familia Qwen3 de 27B de parámetros, aunque no se dispone de confirmación oficial sobre el modelo base ni sobre el proceso de entrenamiento. La model card es la plantilla automática de Hugging Face y no contiene información sustantiva sobre el modelo.

El repositorio tiene un tamaño de 0,5 GB, lo que resulta llamativamente pequeño para un modelo de 27B de parámetros en precisión completa (que ocuparía decenas de GB). Esto sugiere que el repositorio contiene pesos cuantizados, pesos parciales, adaptadores o un modelo de menor tamaño del que indica el nombre. Los tags incluyen `unsloth`, lo que apunta a que se ha utilizado la librería Unsloth para el ajuste fino, y `endpoints_compatible`, lo que indica compatibilidad con los endpoints de Hugging Face.

La relevancia de este modelo es limitada en el momento de la ficha: no tiene descargas ni likes, la licencia no está especificada, no hay información sobre idiomas ni sobre el pipeline, y la model card no documenta arquitectura, datos de entrenamiento ni evaluación. Se recomienda precaución antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer de la familia Qwen3) |
| Parámetros totales | 27B según el nombre; no confirmado en la model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura en la model card. El nombre del repositorio indica "Qwen3.6-27B", lo que sugiere una variante de la familia Qwen3 con 27B de parámetros, pero no hay confirmación oficial. El tag `unsloth` indica que el ajuste fino se realizó con la librería Unsloth, orientada a entrenamiento eficiente en memoria. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

El tamaño del repositorio (0,5 GB) es incompatible con un modelo de 27B en precisión completa o incluso en cuantización de 4 bits (que rondaría los 13-15 GB). Esto sugiere que el repositorio contiene únicamente adaptadores LoRA, pesos parciales o un modelo de mucho menor tamaño. No es posible determinar qué contiene exactamente sin inspeccionar los archivos.

## Capacidades

- No se documentan capacidades específicas en la model card.
- Por el nombre, se presume generación de texto y razonamiento, pero no está confirmado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades especiales (modo thinking, visión, audio).
- El tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de endpoints de Hugging Face, pero no aporta información sobre capacidades.

## Casos de uso

- Evaluación experimental: el modelo puede usarse para probar la viabilidad de un ajuste fino sobre una base Qwen3 de 27B, siempre que se verifique primero el contenido real del repositorio.
- Investigación sobre ajustes finos con Unsloth: sirve como ejemplo de repositorio generado con esta herramienta, aunque sin documentación de hiperparámetros.
- Pruebas de compatibilidad con transformers: al estar etiquetado como `transformers`, puede cargarse para verificar la integración con la librería, previa inspección de los archivos.
- Comparación de variantes: útil para quien quiera contrastar el comportamiento de distintos ajustes finos de la misma familia, aunque sin benchmarks publicados la comparación será cualitativa.
- Prototipado interno: solo si se valida el contenido del repositorio y se acepta el riesgo de falta de licencia y documentación.
- No se recomienda ningún caso de uso en producción sin antes resolver las incógnitas sobre licencia, contenido real de los pesos y comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si el modelo fuera realmente de 27B, en fp16 requeriría aproximadamente 54 GB de VRAM, en 8 bits unos 27 GB y en 4 bits unos 14 GB, pero esto es una estimación teórica no confirmada por el autor.
- GPU recomendadas: no disponible. Para un modelo de 27B en fp16 se necesitarían A100 80GB o H100; en cuantización 4 bits podría caber en una RTX 4090 de 24 GB, pero no hay confirmación.
- Cabe en consumer GPU: no confirmado. Depende del contenido real del repositorio (0,5 GB sugiere que no es un modelo completo).
- Opciones de despliegue: transformers (según la librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque no se dispone de información verificada sobre parámetros, contexto, rendimiento ni licencia de este modelo. Como referencia de la familia Qwen3, existirían variantes oficiales de Qwen con documentación completa, pero no se dispone de datos concretos en la información proporcionada para comparar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-leaf | 27B según nombre (no confirmado) | no disponible | no disponible | Hugging Face, 0 descargas |
| Alternativas de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es la plantilla automática sin información sustantiva: no hay documentación de arquitectura, entrenamiento, evaluación ni uso previsto.
- La licencia no está especificada, lo que impide determinar si se permite uso comercial.
- El tamaño del repositorio (0,5 GB) es inconsistente con un modelo de 27B, lo que genera dudas sobre qué contiene realmente.
- No hay descargas ni likes, lo que impide validar el modelo por uso comunitario.
- No se documentan sesgos conocidos, pero al no haber información sobre datos de entrenamiento no es posible evaluarlos.
- Riesgo de alucinación: no evaluado.
- Limitaciones de contexto e idioma: no disponibles.
- El nombre "taboo-leaf" no aporta información sobre el propósito del ajuste.
- No se recomienda su uso en producción sin una inspección técnica previa del repositorio y la confirmación de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-leaf
- Paper citado en la model card (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
