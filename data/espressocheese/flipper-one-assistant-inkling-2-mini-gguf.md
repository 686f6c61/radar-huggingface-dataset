# espressocheese/flipper-one-assistant-inkling-2-mini-gguf

## Resumen

Delphyn Mini Antarctic es un fine-tune de `thinkingmachines/Inkling-2-Mini` desarrollado por el usuario `espressocheese` bajo la denominación Delphyn v0.2, orientado al tier Mini del dispositivo Flipper One. La ficha distribuida en este repositorio es una cuantización GGUF (con `imatrix` y preparada para `endpoints_compatible`) del modelo base, con 26.070.385.152 parámetros según los metadatos del Hub. El repositorio ocupa 175,1 GB e incluye múltiples variantes de cuantización y ramas (`v0.2-full`, tag `v0.1`).

El diseño de los modelos Delphyn v0.2 no utiliza tool calling: el sistema anfitrión consulta los paquetes de conocimiento `delphyn-rag` y deposita los fragmentos recuperados en un bloque `<reference>` con pasajes numerados, que el modelo aprende a citar como [1], [2] en sus respuestas. El entrenamiento se realizó sobre el conjunto `espressocheese/delphyn-v0.2-data`, e incluye una variante `v0.2-full` en la que se actualizaron todos los pesos.

Es relevante en el ecosistema actual porque combina un modelo base cerrado en su documentación con una capa RAG específica de dominio, distribuida en GGUF para `llama.cpp` y compatible con endpoints, lo que permite ejecución local en configuraciones de consumo con cuantización Q4_K_S. Sin embargo, la mayor parte de las especificaciones técnicas del modelo base no están publicadas en esta ficha y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en el comando de ejemplo de la model card; no se indica como límite oficial) |
| Tipos de cuantizacion | GGUF, con al menos Q4_K_S (variantes `-attn6` mencionadas) |
| Idiomas soportados | no disponible (tags del modelo no especifican idiomas) |
| Licencia | Apache 2.0 (se citan `LICENSE` y `UPSTREAM-LICENSE` en la rama) |
| Formato de pesos | GGUF (para llama.cpp); safetensors no indicado en la informacion proporcionada |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini` (tipo de transformer, mecanismo de atención, número de capas o estrategia de entrenamiento). Los metadatos del Hub indican 26.070.385.152 parámetros totales. La model card describe el modelo como un fine-tune completo sobre el base en la rama `v0.2-full`, con "every weight trained", y una variante recomendada cuantizada a Q4_K_S con etiqueta `-attn6`. No se detallan si hubo RLHF, DPO ni otros procesos posteriores al ajuste supervisado.

El proceso de entrenamiento específico consiste en enseñar al modelo a responder a partir de un bloque `<reference>` con pasajes numerados que el sistema anfitrión extrae mediante búsqueda en `delphyn-rag` y a citar los fragmentos con marcas [1], [2]. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni la mezcla de idiomas. Los datos de entrenamiento se publican en `espressocheese/delphyn-v0.2-data` y se referencia el dataset `espressocheese/delphyn-rag`.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y orientado a diálogo mediante `llama-cli -cnv`.
- Respuesta anclada a contexto: aprende a responder a partir de los pasajes numerados proporcionados en `<reference>` y a citarlos como [1], [2].
- Razonamiento sobre documentos: ideal para preguntas cuya respuesta esté explícitamente en los fragmentos suministrados por el sistema retrieval.
- Sin tool calling: la versión v0.2 no llama herramientas; el sistema anfitrión gestiona la búsqueda y la inyección de contexto.
- Cuantización disponible: permite ejecución local con Q4_K_S para llama.cpp.
- Compatibilidad con endpoints: tag `endpoints_compatible`.
- No se documentan capacidades de visión, audio, código ni matemáticas en la información disponible.
- No se documentan capacidades multilingües ni listas de idiomas.

## Casos de uso

- **Asistentes sobre documentación técnica local**: el sistema indexa manuales y guías en `delphyn-rag`, recupera los pasajes relevantes y los inyecta como `<reference>`; el modelo responde citando las fuentes con [1], [2]. Adecuado por su entrenamiento específico para citar contexto recuperado.
- **Asistente de dispositivo Flipper One**: la model card indica que el modelo pertenece al tier Mini del Flipper One, por lo que encaja en interfaces de asistencia embebida o de bajo consumo donde el host gestiona la búsqueda y el modelo solo redacta respuestas ancladas.
- **RAG para bases de conocimiento de tamaños medianos en entornos sin conexión**: el GGUF Q4_K_S permite ejecución local en `llama.cpp` sin acceso a la nube, lo que encaja en despliegues en campo o en redes aisladas.
- **Atención al cliente con base documental cerrada**: el patrón referencia numerada reduce el riesgo de respuestas ajenas al material y facilita auditoría de la respuesta mostrando citas verificables.
- **Prototipado rápido con endpoints**: el tag `endpoints_compatible` permite servir el GGUF a través de endpoints compatibles con OpenAI desde llama.cpp o servidores derivados, útil para pruebas integradas.
- **Evaluación de pipelines de retrieval**: al estar entrenado para responder solo a partir de los pasajes `<reference>`, la calidad de la respuesta actúa como señal indirecta de la calidad de la recuperación del sistema `delphyn-rag`.
- **Generación de resúmenes sobre extractos**: dado un conjunto de pasajes numerados recuperados, el modelo puede condensar y citar el material, manteniendo trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no se publica en la model card. Como referencia, para un modelo de ~26 000 millones de parámetros, una cuantización Q4_K_S ocupa aproximadamente 14–16 GB de pesos, cifra orientativa no confirmada por el autor.
- **GPU recomendada**: no indicada por el autor. Por tamaño de pesos en Q4, GPUs consumer de 24 GB (RTX 4090, RTX 3090) o GPUs de centro de datos con 40–80 GB (A100, H100) son opciones razonables, sin confirmación del autor.
- **Cabe en consumer GPU**: sí, previsiblemente en GPUs de 24 GB con la cuantización Q4_K_S y ventana reducida; dato no verificado oficialmente.
- **Opciones de despliegue**: `llama.cpp` es el motor indicado en la model card; también es compatible con endpoints según el tag `endpoints_compatible`. No se confirma compatibilidad con vLLM, Ollama o TGI.
- **Latencia y throughput**: no disponibles.
- **Comando de ejemplo del autor:**

```
hf download espressocheese/delphyn-mini-antarctic delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf --local-dir .
llama-cli -m delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf -cnv -c 8192 --repeat-penalty 1.1
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Delphyn Mini Antarctic (este modelo) | 26,07 B (metadatos Hub) | 8192 (ejemplo del autor) | Apache 2.0 | GGUF en este repo | Fine-tune de Inkling-2-Mini con capa RAG y citas numeradas |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Referenciado como base | Modelo base original sin capa RAG |
| Otros asistentes GGUF 20–30 B | no disponible | no disponible | variable | variable | No se han facilitado referencias comparables en la información disponible |

No se dispone de más datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Rendimiento dependiente del retrieval**: el modelo asume que los pasajes `<reference>` contienen la información; si el sistema de búsqueda falla o recupera mal, el modelo alucinará o no podrá responder correctamente.
- **Sin tool calling en v0.2**: no puede invocar herramientas; cualquier acción debe ser orquestada por el host.
- **Contexto limitado en el ejemplo**: 8192 tokens según el comando de ejemplo; para conversaciones o referencias más largas se requiere ajuste manual y puede degradar calidad.
- **Idiomas no documentados**: no se conoce la cobertura multilingüe; no se garantiza buen rendimiento en castellano a partir de la información disponible.
- **Sesgos**: no hay información sobre sesgos; se recomienda evaluación específica si se usa en producción.
- **Licencia**: el repositorio aplica Apache 2.0, pero se referencia `UPSTREAM-LICENSE`; conviene revisar las condiciones del modelo base para uso comercial antes de producción.
- **Menciones de `<reference>`**: la model card usa corchetes angulares para la etiqueta de bloque; el autor indica que el modelo está entrenado para citar como [1], [2]; la precisión de las citas depende del formato exacto en el que se inyectan los pasajes.
- **Modelo base poco documentado**: falta detalle de arquitectura y datos de entrenamiento, lo que complica auditoría técnica en entornos regulados.
- **Tamaño del repositorio**: 175,1 GB en el Hub; conviene descargar solo el fichero GGUF requerido, no el repositorio completo.

## Enlaces

- [Modelo en Hugging Face: espressocheese/flipper-one-assistant-inkling-2-mini-gguf](https://huggingface.co/espressocheese/flipper-one-assistant-inkling-2-mini-gguf)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Dataset de entrenamiento: espressocheese/delphyn-v0.2-data](https://huggingface.co/datasets/espressocheese/delphyn-v0.2-data)
- [Paquetes de conocimiento RAG: espressocheese/delphyn-rag](https://huggingface.co/datasets/espressocheese/delphyn-rag)
- [Rama v0.2-full](https://huggingface.co/espressocheese/delphyn-mini-antarctic/tree/v0.2-full)
- [Tag v0.1](https://huggingface.co/espressocheese/delphyn-mini-antarctic/tree/v0.1)
- [GGUF recomendado: delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf](https://huggingface.co/espressocheese/delphyn-mini-antarctic/resolve/v0.2-full/delphyn-mini-antarctic-v0.2-Q4_K_S-attn6.gguf)
