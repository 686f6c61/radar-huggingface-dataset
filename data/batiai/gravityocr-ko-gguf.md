# batiai/GravityOCR-KO-GGUF

## Resumen

GravityOCR-KO-GGUF es la versión cuantizada en formato GGUF del modelo GravityOCR-KO de Trillion Labs, publicada por BatiAI. Se trata de un modelo de visión-lenguaje especializado en OCR y comprensión de documentos, con un enfoque claro en coreano (aunque también declara soporte de inglés). El modelo resuelve la extracción de texto y estructura de documentos —incluidas tablas— a partir de imágenes, y su interés principal es que con unos 673 millones de parámetros (1B nominal) cabe en menos de 400 MB en cuantización Q4_K_M, lo que lo hace viable para inferencia en CPU y en dispositivos con recursos limitados.

La arquitectura subyacente es un transformer multimodal de la familia GLM-OCR (`GlmOcrForConditionalGeneration`), con una torre de visión separada que se distribuye como archivo `mmproj` en BF16. El checkpoint original incluye una capa MTP (multi-token prediction) que no se exporta a GGUF, por lo que BatiAI corrige el metadato (`block_count=16`, `nextn_predict_layers=0`) en el momento de la cuantización para que los ficheros carguen sin flags adicionales.

Es relevante ahora porque demuestra que un modelo de OCR de 1B puede acercarse a modelos de 3B en precisión (CER 0.394 frente a 0.349 de un 3B propio de BatiAI en el mismo conjunto de evaluación), y porque la licencia MIT sin condiciones adicionales permite uso comercial. La contrapartida es que las rutas de aceleración del modelo original (block diffusion y decodificación auto-especulativa) no se convierten a GGUF, de modo que estas versiones son puramente autorregresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia GLM-OCR, `GlmOcrForConditionalGeneration`) con torre de visión separada |
| Parametros totales | 672.950.784 (aprox. 673 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (686 MB) y Q4_K_M (404 MB); torre de visión en BF16 (`mmproj-GravityOCR-KO-BF16.gguf`) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | MIT, sin condiciones adicionales (uso comercial permitido) |
| Formato de pesos | GGUF (para llama.cpp); requiere archivo `mmproj` aparte para la visión |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Trillion Labs orientado a OCR y comprensión de documentos. La parte de lenguaje es un transformer de 16 capas (`block_count=16`), y la entrada visual se procesa mediante una torre de visión que en la distribución GGUF se entrega como proyector multimodal independiente en BF16. El checkpoint original incorpora una capa MTP (`num_nextn_predict_layers: 1`), que no se exporta al convertir a GGUF y que BatiAI anula en el metadato durante la cuantización para evitar fallos de carga en llama.cpp.

El checkpoint original incluye además `block_diffusion.json` y una ruta de decodificación auto-especulativa, ninguna de las cuales se convierte a GGUF: las versiones publicadas por BatiAI son exclusivamente autorregresivas. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La evaluación publicada por BatiAI se realizó sobre 20 documentos sintéticos coreanos de un conjunto propio, con una métrica CER aproximada basada en similitud (`difflib`), no en distancia de edición estricta.

## Capacidades

- Extracción de texto de imágenes de documentos en coreano, con salida verificada en 20/20 documentos del conjunto de evaluación de BatiAI.
- Comprensión de estructura de documentos: el modelo genera tablas en HTML (`<table>`, `<thead>`, `<tbody>`, `<tr>`, `<td>`), como muestra el ejemplo capturado en la model card.
- Procesamiento de imagen a texto (`image-text-to-text`): acepta una imagen y un prompt de texto y devuelve la transcripción o estructura.
- Soporte bilingüe declarado coreano-inglés.
- Conversacional según los tags del repositorio, aunque el uso previsto es el parseo de documentos con un prompt fijo.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de modo de razonamiento extendido, audio ni otras modalidades más allá de imagen y texto.
- Sin soporte de decodificación especulativa ni block diffusion en la versión GGUF.

## Casos de uso

- Digitalización de facturas y albaranes en coreano: el modelo recibe la imagen del documento y devuelve el contenido estructurado en HTML, incluidas las tablas de líneas de pedido, lo que permite postprocesar y volcar los datos a un ERP. Es adecuado por su tamaño reducido y su manejo explícito de tablas.
- Extracción de tablas de informes y hojas de cálculo escaneadas: la salida en `<table>` facilita el parseo posterior con un parser HTML y la conversión a CSV o JSON sin necesidad de un modelo mayor.
- Procesamiento por lotes en servidores sin GPU: con Q4_K_M (404 MB) y la torre de visión en BF16, el modelo se ejecuta en CPU con llama.cpp; BatiAI midió 147,4 tok/s en generación con `llama-bench` sobre 2× Intel Xeon Gold 6442Y sin offload a GPU.
- OCR en dispositivos con memoria limitada: el tamaño de 404 MB permite integrar el modelo en aplicaciones de escritorio o entornos con pocos recursos, donde un modelo de 3B no cabría con holgura.
- Indexación y búsqueda documental: extraer el texto de un archivo de documentos coreanos para alimentar un índice de búsqueda o un sistema RAG, usando el prompt fijo `"document parsing."` y temperatura 0 para salidas deterministas.
- Validación de calidad de digitalización: comparar la salida del modelo con el texto de referencia para detectar documentos mal escaneados o con estructura anómala, aprovechando que la cuantización Q4_K_M mantiene la misma precisión que Q8_0 en el conjunto evaluado.
- Preprocesado en pipelines de accesibilidad: convertir imágenes de documentos en texto legible para lectores de pantalla en coreano.

## Benchmarks y rendimiento

Datos publicados por BatiAI sobre 20 documentos del conjunto de evaluación coreano propio (CER aproximada por similitud con `difflib`):

| Cuantizacion | Tamano | Documentos leidos | Salida en coreano | CER medio | Generacion (tg16) |
|---|---|---|---|---|---|
| Q8_0 | 686 MB | 20/20 | 20/20 | 0.394 | 226,3 tok/s |
| Q4_K_M | 404 MB | 20/20 | 20/20 | 0.394 | 147,4 tok/s |

Referencia comparativa del mismo conjunto, según BatiAI: su modelo propio `batisee` (3B) obtiene CER 0.349 en Q4 y su versión v2 obtiene 0.245. Las velocidades se midieron con `llama-bench -ngl 0 -n 16 -r 1` en 2× Intel Xeon Gold 6442Y, solo CPU y sin offload a GPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo está pensado para CPU. En Q4_K_M los pesos de lenguaje ocupan 404 MB y en Q8_0, 686 MB, a los que se suma el proyector multimodal en BF16.
- GPU recomendadas: no disponibles; BatiAI no publica mediciones con GPU. Cualquier GPU con soporte de llama.cpp y memoria suficiente para los pesos más el `mmproj` debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB de pesos), aunque no hay cifras de rendimiento publicadas en esas plataformas.
- Despliegue: llama.cpp mediante `llama-mtmd-cli`, con los ficheros `GravityOCR-KO-Q4_K_M.gguf` (o Q8_0) y `mmproj-GravityOCR-KO-BF16.gguf`. No es compatible con Ollama, cuyo motor no reconoce esta arquitectura.
- Latencia y throughput: 226,3 tok/s (Q8_0) y 147,4 tok/s (Q4_K_M) en generación, medidos en CPU x86 con 2× Intel Xeon Gold 6442Y. No hay datos de Apple Silicon publicados.
- El prompt debe ser exactamente `"document parsing."` con temperatura 0 y hasta 1024 tokens de salida; otras formulaciones degradan el resultado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (conjunto BatiAI) | Licencia | Formato |
|---|---|---|---|---|---|
| GravityOCR-KO-GGUF (Q4_K_M) | 673 M | No disponible | 0.394 | MIT | GGUF |
| batisee (Q4) | 3B (según BatiAI) | No disponible | 0.349 | No disponible | GGUF |
| batisee v2 | No disponible | No disponible | 0.245 | No disponible | No disponible |

La comparación se limita a los modelos de la propia línea de BatiAI citados en la model card; no se dispone de datos de otros modelos de OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo autorregresivo: las rutas de block diffusion y decodificación auto-especulativa del checkpoint original no se convierten a GGUF, por lo que se pierden las aceleraciones del modelo base.
- Sin soporte en Ollama: el motor no reconoce esta arquitectura; la única vía es llama.cpp.
- El prompt es fijo (`"document parsing."`); otras formulaciones degradan la salida, lo que limita la flexibilidad en producción.
- El conjunto de evaluación es sintético y de solo 20 documentos coreanos; la CER es una aproximación por similitud, no una distancia de edición estricta, y no sirve para comparar con OCR comercial.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- No hay datos publicados sobre sesgos, tasa de alucinación ni robustez ante documentos degradados, rotados o con tipografías poco habituales.
- Longitud de contexto no disponible; documentos muy largos pueden requerir segmentación previa.
- La licencia MIT no impone restricciones adicionales, pero conviene verificar la licencia del modelo base original de Trillion Labs antes de un despliegue comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/batiai/GravityOCR-KO-GGUF
- Modelo base: https://huggingface.co/trillionlabs/GravityOCR-KO
- BatiAI: https://bati.ai
- BatiFlow: https://flow.bati.ai
- Línea completa de modelos BatiAI: https://huggingface.co/batiai
