# andreafanfani/gemma-4-12B-it-uncensored

## Resumen

`andreafanfani/gemma-4-12B-it-uncensored` es un ajuste fino (finetune) del modelo `google/gemma-4-12B-it` publicado por el usuario andreafanfani en Hugging Face. Se trata de una variante "uncensored" o "abliterated" del modelo base, es decir, se han modificado los pesos para reducir los mecanismos de rechazo y filtrado de contenido, manteniendo la arquitectura y el pipeline originales (`any-to-any`, con soporte `image-text-to-text`).

El modelo conserva la arquitectura `gemma4_unified` del original, con pesos en formato `safetensors` y compatibilidad con la librería `transformers`. El repositorio ocupa 24,0 GB. El autor etiqueta el resultado como "reproducible" y hace referencia a un paper con identificador arXiv `2607.02770`, aunque no se aportan más datos sobre el proceso de abliteración.

Su relevancia radica en que ofrece una alternativa sin las restricciones de contenido del Gemma 4 12B-it original, algo demandado por desarrolladores que necesitan el modelo en entornos creativos, de investigación o de generación de contenido sin las negativas habituales. La licencia declarada es `apache-2.0`, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, any-to-any) |
| Parametros totales | no disponible (el repositorio ocupa 24,0 GB; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de `google/gemma-4-12B-it`, que emplea la arquitectura `gemma4_unified` y un pipeline `any-to-any` con capacidades de `image-text-to-text`. Los tags incluyen `heretic`, `uncensored`, `decensored` y `abliterated`, lo que indica que el ajuste se orienta a la eliminación de los comportamientos de rechazo mediante técnicas de abliteración o edición de pesos, no mediante RLHF adicional.

No se dispone de información sobre el dataset de entrenamiento del finetune, el número de tokens utilizados, ni sobre si el proceso incluyó DPO o técnicas de alineación posteriores. El tag `reproducible` sugiere que el autor documenta el procedimiento, y la referencia `arxiv:2607.02770` apunta a un artículo técnico, pero no hay más detalles en la información proporcionada.

## Capacidades

- Generación de texto multimodal con entrada de imagen y texto (`image-text-to-text`, pipeline `any-to-any`).
- Capacidades heredadas del modelo base Gemma 4 12B-it para razonamiento, código y matemáticas (no se detallan métricas concretas).
- Respuestas sin los filtros de contenido habituales del modelo original, al haberse aplicado abliteración.
- Soporte de tool calling / function calling: no disponible (no se especifica en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se especifica).
- Capacidades multilingües: no disponibles (el campo de idiomas figura como no disponible).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Generación creativa sin restricciones: el modelo puede producir narrativa, guiones o ficción con temáticas que el modelo base rechazaría, lo que resulta útil para escritores y guionistas que necesitan libertad temática.
- Investigación sobre seguridad y alineación: permite estudiar cómo cambia el comportamiento del modelo al eliminar los mecanismos de rechazo, comparando respuestas con el Gemma 4 original en experimentos controlados.
- Prototipado de asistentes conversacionales en dominios sensibles: en entornos de pruebas internos donde se requiere explorar respuestas sin filtros antes de aplicar capas propias de moderación.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación externos, ya que genera contenido que los filtros deben detectar y bloquear.
- Aplicaciones multimodales de análisis de imagen: al ser `any-to-any`, puede describir o interpretar imágenes junto con texto, aunque no se detallan las capacidades exactas.
- Despliegue experimental en infraestructura local con `transformers`: al estar en `safetensors` y ser compatible con `transformers`, puede cargarse en flujos de experimentación propios.
- Generación de código en contextos de pruebas: aunque no hay confirmación de tool calling, el modelo base soporta generación de código y este finetune conserva esa capacidad salvo cambios no documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 24,0 GB en `safetensors`, lo que da una referencia aproximada del espacio en disco de los pesos, pero no se especifica el tamaño exacto ni el número de parámetros.
- GPU recomendadas: no disponible. No se indica qué GPU se ha usado para la publicación ni requisitos mínimos.
- Compatibilidad con GPU de consumo: no disponible. Con un repositorio de 24 GB en pesos de precisión completa, sería necesario cuantizar para caber en GPUs de consumo como una RTX 4090 (24 GB), pero no se confirma el soporte de cuantización.
- Opciones de despliegue: `transformers` (librería declarada), compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| andreafanfani/gemma-4-12B-it-uncensored | no disponible (repo 24 GB) | no disponible | apache-2.0 | gated | Finetune abliterated de Gemma 4 12B-it |
| google/gemma-4-12B-it | 12B (según nombre) | no disponible | apache-2.0 | gated | Modelo base original, con filtros |
| Otras variantes uncensored de Gemma | no disponible | no disponible | variable | variable | No hay datos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría (mismo tamaño o misma tarea); los datos de rendimiento, contexto y disponibilidad de modelos comparables no están incluidos en la búsqueda.

## Limitaciones y advertencias

- Riesgo de sesgos y contenido inapropiado: al eliminar los mecanismos de rechazo (abliterated/uncensored), el modelo puede generar contenido ofensivo, ilegal o inseguro sin las salvaguardas del Gemma 4 original.
- Riesgo de alucinación: no se han publicado métricas de fidelidad; la abliteración puede degradar la calidad de las respuestas en tareas que dependían de las salvaguardas.
- Acceso restringido: el repositorio está marcado como gated y requiere aceptar condiciones en Hugging Face; esto limita su uso automatizado en pipelines sin autenticación.
- Licencia: aunque se declara `apache-2.0`, el modelo base (Gemma 4) puede tener términos propios de uso que conviene verificar antes de distribución comercial; no se detallan restricciones adicionales en la información.
- Idioma y contexto: no se especifican los idiomas soportados ni la longitud de contexto, por lo que el uso multilingüe o con contextos largos no está garantizado.
- Caveat para producción: la falta de benchmarks y de datos sobre cuantización y despliegue hace que se recomiende validación propia antes de usar el modelo en entornos productivos.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos a partir del repositorio de 24 GB sin confirmación.

## Enlaces

- [Hugging Face: andreafanfani/gemma-4-12B-it-uncensored](https://huggingface.co/andreafanfani/gemma-4-12B-it-uncensored)
- [Modelo base: google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- Referencia arXiv `2607.02770` (citada en los tags del repositorio; no se ha verificado el enlace directo)
- No se han encontrado otros enlaces (blogs, repos, demos) en la información proporcionada.
