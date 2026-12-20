# justinchuby/onnx-genai-example-prot-bert

## Resumen

`justinchuby/onnx-genai-example-prot-bert` es un paquete ONNX de ejemplo generado por la herramienta Mobius a partir del modelo `Rostlab/prot_bert` en una revisión inmutable concreta. Este repositorio no es un modelo independiente para tareas de procesamiento del lenguaje, sino un artefacto de prueba diseñado para validar el runtime experimental `onnx-genai` (ONNX Runtime para aplicaciones de IA generativa). Incluye el grafo ONNX, los pesos en formato de datos externos, los ficheros de tokenización, así como ficheros de metadatos de inferencia (`inference_metadata.yaml`, `graph_report.json`, `performance.json`, `provenance.json`) y evidencia de ejecución (`request.json`, `output.json`).

El modelo original `prot_bert` es un modelo de lenguaje preentrenado sobre secuencias de proteínas, pero este paquete no ofrece documentación sobre su arquitectura, número de parámetros ni contexto. Su relevancia radica en ser un caso de uso de referencia para desarrolladores que quieran integrar el runtime ONNX GenAI en sus pipelines, especialmente en el ámbito de la inferencia de embeddings de proteínas. Al ser un ejemplo con pesos reales, permite comprobar la carga y ejecución del modelo dentro del ecosistema ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de ProtBERT, modelo tipo BERT para proteínas) |
| Parametros totales | No disponible |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de secuencias de proteínas) |
| Licencia | other |
| Formato de pesos | ONNX (grafo y pesos externos) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo. Se sabe que es una conversión a ONNX del modelo `Rostlab/prot_bert`, que originalmente está basado en la arquitectura BERT de Google. El paquete contiene el grafo ONNX y los pesos en formato de datos externos, listos para ser cargados con ONNX Runtime. No se dispone de datos sobre el entrenamiento, el número de tokens utilizados ni el tipo de ajuste (preentrenamiento, fine-tuning, etc.). El propósito del paquete es demostrar el flujo de trabajo de `onnx-genai`, un runtime prototipo para aplicaciones de IA generativa sobre ONNX, y validar los metadatos de inferencia necesarios para su ejecución.

## Capacidades

- Generación de embeddings de secuencias de proteínas: el modelo original `ProtBERT` está diseñado para producir representaciones vectoriales de secuencias de aminoácidos, útiles para tareas de predicción de estructura, función o interacción de proteínas.
- Ejecución en ONNX Runtime: el paquete es compatible con el runtime ONNX y puede ejecutarse con `CPUExecutionProvider` (según el smoke test incluido). También es probable que funcione con proveedores GPU, aunque no se especifica.
- Integración con el runtime `onnx-genai`: está pensado para probar la carga de modelos ONNX con metadatos de inferencia, incluyendo ficheros de configuración (`inference_metadata.yaml`) y gráficos de ejecución.
- Soporte de tokenización: incluye los recursos completos del tokenizador del modelo original, aunque no se especifica el tipo de tokenizador.
- No se mencionan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling. Es un modelo de embeddings de secuencias.

## Casos de uso

- **Validación de runtime ONNX GenAI**: el caso de uso principal es probar la integración de un modelo ONNX con el runtime experimental `onnx-genai`. Los desarrolladores pueden usar este paquete para verificar que el runtime carga correctamente el grafo, ejecuta la inferencia y genera los metadatos de rendimiento.
- **Pruebas de integración en pipelines de bioinformática**: al ser un modelo de embeddings de proteínas, puede integrarse en pipelines de análisis de secuencias proteicas para extraer características vectoriales. Sin embargo, al ser un ejemplo de prueba, no se recomienda su uso en producción.
- **Benchmarking de rendimiento ONNX**: los ficheros `performance.json` y `graph_report.json` permiten evaluar tiempos de ejecución y uso de recursos del modelo en diferentes configuraciones de hardware.
- **Desarrollo de aplicaciones de análisis de proteínas**: aunque es un ejemplo, puede servir como punto de partida para construir un servicio de inferencia de embeddings de proteínas usando ONNX Runtime, siempre que se utilicen los pesos originales de `ProtBERT` en lugar de este paquete.
- **Formación en despliegue de modelos ONNX**: para desarrolladores que aprenden a convertir modelos de PyTorch/TensorFlow a ONNX y a desplegarlos con ONNX Runtime, este repositorio ofrece un ejemplo completo con pesos y metadatos.
- **Investigación en inferencia de secuencias biológicas**: el modelo puede utilizarse en entornos de investigación para experimentar con representaciones de proteínas, aunque se debe tener en cuenta la licencia y el origen de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene un fichero `performance.json` que podría incluir métricas de ejecución, pero no se proporciona su contenido en la información analizada.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El modelo original `ProtBERT` tiene alrededor de 12 millones de parámetros, pero no se confirma el tamaño en este paquete. En el smoke test se usa `CPUExecutionProvider`, lo que indica que puede ejecutarse sin GPU.
- **GPU recomendadas**: no se especifica. Dado que es un modelo de tipo BERT pequeño, podría caber en GPUs de gama media como RTX 3060 o superiores, pero sin datos concretos.
- **Compatibilidad con GPU consumer**: probablemente sí, pero no se confirma.
- **Opciones de despliegue**: el paquete está diseñado para ONNX Runtime (`onnxruntime`), y el ejemplo usa `CPUExecutionProvider`. Se puede usar con otros proveedores (CUDA, TensorRT) si se configuran.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. El paquete es un ejemplo técnico de conversión a ONNX, no un modelo de propósito general. Se podría comparar con el modelo original `ProtBERT` de Rostlab, pero no se ofrecen datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- **Uso de ejemplo**: este repositorio es un artefacto de prueba para el runtime ONNX GenAI, no un modelo listo para producción.
- **Licencia**: la licencia es `other`, y la model card original no declara la licencia del modelo fuente. Se debe revisar la licencia de `ProtBERT` antes de cualquier uso comercial.
- **Datos de entrenamiento**: no se proporcionan detalles sobre el conjunto de datos de entrenamiento, por lo que se desconocen posibles sesgos o limitaciones.
- **Idiomas**: no es un modelo de lenguaje natural, sino de secuencias de proteínas. No soporta generación de texto en idiomas humanos.
- **Riesgo de alucinación**: no aplica, ya que no genera texto, solo embeddings.
- **Contexto**: no se indica la longitud de contexto máxima, lo que limita el uso en secuencias de proteínas largas.
- **Reproducibilidad**: el paquete está vinculado a una revisión inmutable del modelo original, lo que garantiza la reproducibilidad, pero no se detalla la versión del runtime ONNX GenAI utilizada.

## Enlaces

- [Hugging Face - justinchuby/onnx-genai-example-prot-bert](https://huggingface.co/justinchuby/onnx-genai-example-prot-bert)
- [GitHub - justinchuby/onnx-genai](https://github.com/justinchuby/onnx-genai)
- [Ejemplos de onnx-genai en GitHub](https://github.com/justinchuby/onnx-genai/tree/main/examples)
- [Colección de ejemplos de metadatos de inferencia ONNX GenAI](https://huggingface.co/collections/justinchuby/onnx-genai-inference-metadata-examples)
- [Registro externo del modelo (free2aitools.com)](https://free2aitools.com/model/justinchuby/onnx-genai-example-gemma4-e2b) (no relacionado directamente, pero parte de la colección)## Resumen

`justinchuby/onnx-genai-example-prot-bert` es un paquete ONNX con pesos reales generado por la herramienta Mobius a partir del modelo `Rostlab/prot_bert` en una revisión inmutable concreta. No se trata de un modelo para uso directo en producción, sino de un artefacto de ejemplo diseñado para validar el runtime experimental `onnx-genai` (ONNX Runtime) en tareas de inferencia sobre secuencias de proteínas. El repositorio incluye el grafo ONNX, los pesos en formato de datos externos, el tokenizador completo, y un conjunto de ficheros de metadatos y evidencia de ejecución (`inference_metadata.yaml`, `request.json`, `output.json`, `performance.json`, etc.) que permiten verificar el flujo completo de carga, inferencia y medición de rendimiento dentro del ecosistema ONNX.

El modelo original `ProtBERT` es un transformer tipo BERT preentrenado para representaciones de secuencias de aminoácidos. Este paquete no documenta la arquitectura interna, el número de parámetros ni el contexto de entrenamiento, por lo que la información técnica se limita a lo que se puede inferir de la conversión a ONNX. Su relevancia radica en que sirve como caso de prueba para desarrolladores que necesitan integrar modelos de embeddings de proteínas en pipelines de ONNX Runtime y evaluar la compatibilidad del runtime con metadatos de inferencia.
