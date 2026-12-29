# deshihito/Mugen-Muse-glimmer1.5

## Resumen

Mugen-Muse-glimmer1.5 es un proyecto de extensión de contexto desarrollado por el usuario deshihito sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. No contiene pesos propios ni ha sido reentrenado: se trata de un envoltorio de código personalizado (librería `mugen_glimmer`) que mantiene los pesos originales sin cuantizar y amplía la ventana de contexto nativa de 1.048.576 tokens hasta 10.485.760 tokens mediante paginación del KV cache de las 13 capas de atención completa.

La innovación principal es que, más allá de la ventana nativa, los tokens antiguos se expulsan en páginas de 512 tokens hacia RAM de CPU o disco, manteniendo un conjunto residente acotado (128 páginas, 65.536 tokens) seleccionado por atención, rareza léxica y recencia. Dentro de la ventana nativa la salida es bit-exacta respecto al modelo oficial. Es relevante porque propone una vía de contexto extremadamente largo sin reentrenamiento ni cuantización, con sesiones persistibles, bifurcables y reversibles.

El estado de verificación figura como "running" (Kaggle T4 x2, iniciado el 2026-12-23), por lo que todavía no hay resultados publicados de las pruebas de recuperación, precisión posicional ni velocidad. El modelo y el repositorio son muy recientes (creado el 2026-12-23) y tienen 2 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atención completa y capas de atención deslizante; extensión por paginación de KV cache |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 10.485.760 tokens con paginación (direct_window=1.048.576, recall de 128 páginas x 512) |
| Tipos de cuantizacion | No se aplica cuantización en este repositorio; los pesos se cargan en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No se duplican en este repositorio; se cargan los pesos safetensors del modelo base meta-models/Muse-Glimmer-1.5-30B mediante `MugenGlimmerForConditionalGeneration` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30.000 millones de parámetros con 13 capas de atención completa y varias capas de atención deslizante (sliding-attention). La contribución de deshihito no modifica los pesos ni el entrenamiento: implementa una capa de código (`mugen_glimmer.modeling_mugen_glimmer`) que altera la gestión del KV cache. Dentro de los primeros 1.048.576 tokens el comportamiento es idéntico al modelo oficial, con el mismo cache, la misma atención y los mismos logits (bit-exacto según el autor).

Pasado ese límite, el mecanismo funciona así: (1) se expulsan los tokens más antiguos, salvo un prefijo fijado de 4.096 tokens, en páginas de 512 tokens hacia CPU RAM o disco; (2) se mantienen residentes 128 páginas (65.536 tokens) seleccionadas por tres señales: masa de atención estimada a partir de las claves representativas de cada página, tokens raros compartidos entre el texto reciente y cada página, y recencia; (3) los embeddings rotatorios se calculan en float64 más allá del límite nativo para que la posición 10.485.760 sea exacta en lugar de extrapolada; (4) el cache admite guardado, reanudación, bifurcación en ramas independientes, congelación y rollback para decodificación especulativa. El autor indica que los selectores son intercambiables (`attention`, `cluster`, `minmax`, `mean`, `lexical`, `recent`, `random`, `oracle`) para poder medir el impacto de la estrategia de selección. No se proporcionan datos sobre el corpus de entrenamiento, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento sobre entradas de imagen más texto (pipeline image-text-to-text).
- Contexto efectivo muy largo: hasta 10.485.760 tokens mediante paginación del KV cache en las 13 capas de atención completa.
- Cache de sesión persistente: guardado, reanudación, bifurcación en ramas independientes, congelación y rollback para decodificación especulativa.
- Selectores de recuperación de páginas configurables (atención, clustering, minmax, media, léxico, recencia, aleatorio, oráculo).
- Precisión posicional mediante embeddings rotatorios en float64 más allá de la ventana nativa.
- Métricas internas de estado del cache vía `cache.stats()` (seen_tokens, active_tokens, evicted_pages, mounted_pages).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible en la documentación.
- Tool calling, modo "thinking" u otras capacidades específicas: no disponible.

## Casos de uso

- Análisis de corpus jurídicos o documentales extensos: el cache paginado permite procesar conjuntos de documentos que superan ampliamente el millón de tokens manteniendo el KV residente constante, con la recuperación de páginas guiada por atención y rareza léxica.
- Sesiones conversacionales de larga duración: el cache se puede guardar y reanudar, de modo que un asistente mantiene continuidad entre sesiones sin recomputar el prefijo completo.
- Exploración de ramas de generación: la bifurcación del cache permite generar varias continuaciones independientes desde un mismo estado de contexto largo, útil para comparación de respuestas o evaluación de alternativas.
- Auditoría de documentos multimodales largos: imágenes y vídeos deben pasarse dentro de la ventana directa de 1.048.576 tokens, mientras que el texto puede extenderse más allá con paginación; adecuado para informes con anexos extensos.
- Investigación sobre mecanismos de recuperación en contexto largo: los selectores intercambiables (incluido `oracle`) permiten medir el rendimiento de cada estrategia y acotar el límite teórico de una selección perfecta.
- Despliegue de bajo coste para prototipado en GPU de consumo: al no cuantizar y requerir 30B en bfloat16, el cache constante de 593.920 tokens (con `ring_tokens=524_288`) reduce la memoria frente a un cache lineal; útil para pruebas sobre una sola GPU.
- Decodificación especulativa con contexto largo: el soporte de rollback del cache encaja en pipelines de generación especulativa que necesitan deshacer tokens candidatos sin perder el estado del contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor indica que la batería de verificación (`tests/` y `kaggle/verify_mugen.py`) está en curso en Kaggle T4 x2 desde el 2026-12-23 y medirá: exactitud bit a bit dentro de la ventana, igualdad con atención completa enmascarada durante la paginación, memoria residente acotada a 10M tokens, identidad de guardado/reanudación y bifurcación, precisión rotatoria en posición 10.485.760, recuperación tipo needle, NLL de respuesta y de cola frente a la ventana directa a ratios de paginación de 4x y 17,7x, además de velocidad y estabilidad al desplazamiento posicional. Los resultados se colocarán en la model card al finalizar.

## Requisitos de hardware

- VRAM: los 30B parámetros en bfloat16 requieren del orden de 60 GB solo para los pesos; el KV cache añade memoria adicional. No se dan cifras exactas en la documentación.
- GPU recomendadas: el autor ejecuta las pruebas en Kaggle T4 x2 (2 x 16 GB, con memoria agregada y possible offload); no se especifican recomendaciones de A100, H100 o RTX 4090.
- GPU de consumo: no cabe completa en una RTX 4090 de 24 GB en bfloat16 sin cuantización ni reparto entre dispositivos, y este repositorio no incluye pesos cuantizados.
- Opciones de despliegue: carga vía Transformers con código personalizado (`mugen_glimmer`) y `device_map="auto"`; el repositorio tiene el tag `endpoints_compatible`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la verificación los medirá en la ejecución en curso.
- Nota de memoria: con `ring_tokens=524_288` el límite residente es de 593.920 tokens, y el KV residente permanece constante aunque la conversación alcance 10,5M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mugen-Muse-glimmer1.5 | 30B | 1M nativo / 10,5M con paginación | Apache-2.0 | Hugging Face (código; pesos en el base) | Sin cuantizar, sin reentrenar, verificación en curso |
| meta-models/Muse-Glimmer-1.5-30B | 30B | 1.048.576 | no disponible en esta ficha | Modelo base en Hugging Face | Referencia oficial; salida bit-exacta dentro de la ventana |
| Otros modelos de contexto largo | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparables en la información recibida |

## Limitaciones y advertencias

- Recall selectivo, no sin pérdida: una página que no se recupera no participa en la atención; el selector `oracle` acota el máximo alcanzable con una elección perfecta de páginas.
- Tamaño de batch limitado a 1 más allá de la ventana directa; no se soporta padding en ese régimen.
- Imágenes y vídeo deben pasarse en una llamada que permanezca dentro de la ventana directa de 1.048.576 tokens; la paginación solo cubre el texto o las modalidades que queden fuera de ese requisito.
- La paginación expulsa tokens a CPU RAM o disco, lo que puede introducir latencia de entrada/salida adicional en sesiones muy largas; no se han publicado mediciones.
- El repositorio no duplica pesos: depende del acceso al modelo base meta-models/Muse-Glimmer-1.5-30B y de la disponibilidad de su licencia y términos.
- Verificación incompleta: los resultados de las pruebas están pendientes, por lo que la exactitud bit a bit, la recuperación tipo needle y la precisión posicional a 10M tokens son afirmaciones del autor aún no respaldadas por datos publicados.
- Licencia Apache-2.0 declarada; conviene confirmar la licencia del modelo base antes de uso comercial.
- Idiomas soportados no documentados; los sesgos y la propensión a alucinaciones no se han evaluado en la documentación.
- Madurez mínima: apenas 2 descargas y 0 likes; el código personalizado requiere confiar en la implementación (`trust_remote_code` si se usa el loader estándar) y no ha sido auditado externamente.

## Enlaces

- Hugging Face: https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio con código y pruebas: `mugen_glimmer` y `kaggle/verify_mugen.py` referenciados en la model card (sin URL directa en la información disponible)
- Paper, blog o demo: no disponibles en la información proporcionada.
