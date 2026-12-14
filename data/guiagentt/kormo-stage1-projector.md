# GUIAgentt/kormo-stage1-projector

## Resumen

kormo-stage1-projector es un checkpoint publicado por el usuario GUIAgentt en Hugging Face, etiquetado como `kormo_q35v` y orientado a la tarea de image-text-to-text (visión-lenguaje). El repositorio contiene pesos en formato safetensors con un total de 11.212.634.864 parámetros (aproximadamente 11,2 mil millones) y un tamaño de 22,4 GB, lo que sugiere pesos en precisión de 16 bits. El acceso está restringido (gated): es necesario aceptar las condiciones en la página del modelo para poder descargarlo.

El nombre "stage1-projector" indica que se trata de la primera etapa de un pipeline de entrenamiento, presumiblemente un adaptador proyector que conecta un codificador visual con un modelo de lenguaje, al estilo de las arquitecturas LLaVA o Qwen-VL. No obstante, la información pública disponible es mínima: no hay model card descriptiva, no se especifican datos de entrenamiento, ni benchmarks, ni detalles sobre la arquitectura interna más allá de las etiquetas del Hub.

Su relevancia actual es limitada pero puede resultar de interés para quienes sigan proyectos experimentales de visión-lenguaje en coreano e inglés. Dado que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto en fase temprana o de investigación, sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: `kormo_q35v`) |
| Parametros totales | 11.212.634.864 (~11,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume fp16/bf16 por el tamaño de 22,4 GB) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | other (condiciones no especificadas en la información disponible) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura en la información disponible. La etiqueta `kormo_q35v` y el sufijo `stage1-projector` sugieren un modelo multimodal de tipo visión-lenguaje en el que este checkpoint corresponde a un proyector entrenado en una primera fase (posiblemente alineamiento entre representaciones visuales y el espacio del modelo de lenguaje). El pipeline declarado (`image-text-to-text`) confirma que el modelo acepta imágenes y texto como entrada y genera texto.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se especifica si el modelo base es un transformer denso o una arquitectura híbrida. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), según el pipeline declarado en el Hub.
- Conversación multi-turno: la etiqueta `conversational` indica soporte para diálogo.
- Multilingüe limitado a coreano e inglés.
- No hay información disponible sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión avanzada, audio u otras capacidades especiales.
- No se ha documentado soporte de código, matemáticas ni otras tareas específicas.

## Casos de uso

- Descripción de imágenes en coreano: el modelo puede recibir una imagen y generar una descripción textual en coreano, aprovechando la etiqueta de idioma `ko` y el pipeline image-text-to-text. Es adecuado para prototipos de accesibilidad o etiquetado automático en ese idioma.
- Diálogo visual conversacional: gracias a la etiqueta `conversational`, podría emplearse en asistentes que mantienen una conversación sobre el contenido de una imagen, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Investigación en alineamiento multimodal: al tratarse de un checkpoint de "stage1-projector", es útil como punto de partida para estudiar cómo se entrena un proyector entre un codificador visual y un LLM, o para continuar el entrenamiento en etapas posteriores.
- Evaluación comparativa de modelos visión-lenguaje en coreano: puede servir como baseline experimental en benchmarks internos de comprensión de imágenes en coreano, dado que hay pocos modelos públicos específicos para ese idioma.
- Filtrado y moderación de contenido visual: en un pipeline de revisión de imágenes, el modelo podría generar descripciones textuales que luego se analicen con reglas o clasificadores; su uso en producción requeriría validar latencia y precisión, no documentadas.
- Prototipos de búsqueda multimodal: combinando las descripciones generadas con un índice de texto, se podría habilitar búsqueda por lenguaje natural sobre un catálogo de imágenes, siempre que se acepte el acceso restringido y se verifique la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 22-24 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia básica y 32-48 GB para contextos largos o lotes mayores.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones de 8 bits; en fp16 la RTX 4090 queda al límite.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 8 bits o inferior; en GPUs de 16 GB solo con cuantizaciones agresivas (4 bits), no verificadas para este checkpoint.
- Opciones de despliegue: no hay información específica; al ser safetensors y un pipeline image-text-to-text, cabría esperar compatibilidad con vLLM, TGI o llama.cpp si el modelo se convierte a GGUF, pero no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas concretas. Como referencia cualitativa de la categoría (visión-lenguaje de ~11 B), podrían considerarse modelos como LLaVA-1.5-13B o Qwen2-VL-7B, pero no hay datos de rendimiento de kormo-stage1-projector que permitan comparar parámetros efectivos, contexto, benchmarks ni licencia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay model card que documente sesgos.
- Riesgo de alucinación: no evaluado; al ser un checkpoint de etapa 1 (proyector), es probable que la calidad de generación sea inferior a la de un modelo afinado completo, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: solo se declaran coreano e inglés; la longitud de contexto es desconocida.
- Restricciones de licencia: la licencia es "other" y el acceso está restringido (gated); es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso comercial.
- Caveats para producción: 0 descargas y 0 likes, sin documentación ni benchmarks; no se recomienda su uso en producción sin una evaluación propia exhaustiva. El tamaño del repo (22,4 GB) y el acceso gated añaden fricción operativa.

## Enlaces

- Hugging Face: https://huggingface.co/GUIAgentt/kormo-stage1-projector
