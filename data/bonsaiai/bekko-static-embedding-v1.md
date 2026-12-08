# bonsaiai/bekko-static-embedding-v1

## Resumen

bekko-static-embedding-v1 es un modelo de embeddings estáticos (static embeddings) derivado de hotchpotch/bekko-static-embedding-v1, publicado por el usuario bonsaiai. No se trata de un transformer generativo, sino de una tabla de embeddings de palabras o subpalabras que produce vectores de 1024 dimensiones (o los primeros 512, hasta 32 dimensiones) para tareas de recuperación y búsqueda semántica. Su ventaja principal es la velocidad: según la model card, es aproximadamente 100 veces más rápido que un transformer pequeño al ejecutarse en CPU, a costa de una precisión menor.

La relevancia de este repositorio concreto es que contiene una conversión cuantizada del modelo original para ejecutarse en NPUs (unidades de procesamiento neuronal) mediante la librería bonsaiai. No es compatible con transformers, llama.cpp ni ONNX: los ficheros solo funcionan con el runtime bonsaiai, y el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers. El repositorio ocupa 0,4 GB e incluye la tabla de embeddings estáticos y el tokenizador.

El modelo cubre 40 idiomas según la model card del autor original y se distribuye bajo licencia MIT. Está pensado para escenarios donde la latencia y el coste computacional importan más que la calidad máxima de recuperación, como búsqueda aproximada en dispositivos con recursos limitados o prefiltering previo a un reranker más costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (tabla de vectores, sin transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados (cuantizacion concreta no especificada) |
| Idiomas soportados | 40 idiomas (segun model card del modelo base) |
| Licencia | MIT |
| Formato de pesos | formato propio de bonsaiai (safetensors en el repo; no compatible con transformers, llama.cpp ni ONNX) |
| Dimension de embedding | 1024 (o primeros 512 hasta 32 dimensiones) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | hotchpotch/bekko-static-embedding-v1 (commit c18167b8f244c1bc6de21ce9b710bac8a29c4615) |

## Arquitectura y entrenamiento

El modelo es una colección de embeddings estáticos: cada token o subpalabra tiene asociado un vector fijo, sin atención ni capas transformer. La representación de una frase se obtiene combinando (presumiblemente promediando) los vectores de sus tokens. Esta arquitectura elimina el coste de inferencia de un transformer, lo que explica la ventaja de velocidad de aproximadamente 100 veces frente a un transformer pequeño en CPU.

El repositorio de bonsaiai no incluye información sobre los datos de entrenamiento, el número de tokens utilizados ni si hubo ajuste fino con RLHF o DPO; esos detalles corresponden al modelo original de hotchpotch, cuya model card no se ha proporcionado en esta información. La conversión realizada por bonsaiai consiste en cuantizar los pesos del modelo original para que se ejecuten en NPUs, manteniendo la misma licencia MIT. El repositorio separa los ficheros en `any/` (tablas de embeddings y tokenizador que lee cualquier NPU) y `original/OWNER/NAME` (ficheros pequeños de configuración y tokenizadores de los repositorios originales, sin sus pesos).

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda por similitud.
- Soporte de 40 idiomas según la model card del modelo base.
- Vectores de 1024 dimensiones, con opción de truncar a los primeros 512 hasta 32 dimensiones para reducir coste.
- Ejecución en NPUs mediante el runtime bonsaiai, con descarga automática de solo la parte que la NPU de la máquina puede ejecutar.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión: es exclusivamente un modelo de extracción de características (feature-extraction).
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Búsqueda semántica de baja latencia en CPU: al ser un modelo estático, permite indexar y consultar grandes colecciones de documentos sin GPU, con una velocidad aproximadamente 100 veces superior a un transformer pequeño, adecuado para motores de búsqueda internos o wikis corporativas.
- Prefiltering antes de un reranker: usar los embeddings estáticos para recuperar un conjunto amplio de candidatos rápidamente y después aplicar un modelo de reranking más costoso solo sobre esos candidatos, reduciendo el coste total del pipeline.
- Deduplicación y clustering de textos: agrupar documentos, tickets o reseñas por similitud semántica en lotes grandes donde el throughput importa más que la precisión fina.
- Clasificación de texto por similitud a prototipos: comparar la representación de un texto con vectores de referencia para etiquetado rápido en entornos con recursos limitados.
- Despliegue en dispositivos con NPU: al estar convertido para el runtime bonsaiai, permite ejecutar la extracción de embeddings en hardware con NPU sin necesidad de convertir el modelo previamente.
- Búsqueda multilingüe aproximada: con 40 idiomas soportados, sirve para recuperación cross-lingual en escenarios donde la latencia es crítica y se tolera menor precisión que un modelo denso.
- Filtrado en tiempo real en aplicaciones de chat o atención al cliente: calcular similitud entre la consulta del usuario y una base de respuestas frecuentes con latencia mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo es aproximadamente 100 veces más rápido que un transformer pequeño en CPU y que es menos preciso, sin cifras concretas de MMLU, MTEB u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el repositorio ocupa 0,4 GB y está pensado para ejecutarse en NPUs y CPU, no en GPU con transformers.
- GPU recomendadas: no disponible; el modelo no está diseñado para GPU ni para runtimes como vLLM o TGI.
- Compatibilidad con GPU de consumo: no aplica; el runtime es bonsaiai sobre NPU.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-chat -m bekko-static-embedding-v1`). No es compatible con transformers, llama.cpp, Ollama, vLLM, TGI ni ONNX.
- Descarga selectiva: bonsaiai descarga solo la parte que la NPU de la máquina ejecuta; también se puede obtener manualmente con `hf download bonsaiai/bekko-static-embedding-v1 --include "amd-xdna2/*"`.
- Latencia y throughput: la model card afirma una velocidad aproximadamente 100 veces superior a un transformer pequeño en CPU, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| bonsaiai/bekko-static-embedding-v1 | Embeddings estaticos cuantizados | 1024 (truncable a 512-32) | 40 | MIT | bonsaiai (NPU) |
| hotchpotch/bekko-static-embedding-v1 | Embeddings estaticos (original) | 1024 (truncable a 512-32) | 40 | MIT | transformers / otros |
| Transformers pequenos de embeddings (p. ej. MiniLM) | Transformer denso | variable | variable | variable | transformers, ONNX, etc. |

La comparación con modelos concretos de la categoría no está disponible en la información proporcionada. Frente al modelo original de hotchpotch, esta versión se diferencia únicamente en la cuantización y el formato para NPU; frente a transformers pequeños de embeddings, la ventaja declarada es la velocidad (unas 100 veces en CPU) a cambio de menor precisión.

## Limitaciones y advertencias

- No es compatible con transformers, llama.cpp ni ONNX; solo funciona con el runtime bonsaiai, lo que limita su integración en pipelines estándar.
- El `config.json` del repositorio es la lista de contenidos de bonsaiai, no una configuración de transformers; no debe interpretarse como tal.
- Menor precisión que un transformer pequeño de embeddings, según la propia model card; no es adecuado para tareas que requieran matices semánticos finos.
- No se documentan sesgos conocidos, pero al ser un modelo multilingüe de 40 idiomas es probable que el rendimiento varíe entre lenguas; no hay datos disponibles al respecto.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero la similitud puede producir recuperaciones irrelevantes en consultas ambiguas.
- Limitaciones de contexto: no disponible; al ser embeddings estáticos, la representación de textos largos puede degradarse.
- Licencia MIT: permite uso comercial, pero el contenido derivado (pesos cuantizados) queda bajo la misma licencia del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/bekko-static-embedding-v1
- Modelo base: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
