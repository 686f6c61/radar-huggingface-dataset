# mradermacher/paladin-4b-v4-GGUF

## Resumen

paladin-4b-v4 es un modelo de lenguaje de aproximadamente 4.022 millones de parametros (4B) orientado al ambito educativo y al turco, construido sobre la arquitectura Qwen3 y publicado por KeremTT. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que distribuye el modelo en multiples formatos de precision para facilitar su ejecucion en hardware de consumo. El modelo original esta disponible en formato transformers y esta etiquetado como un LoRA fusionado (lora-merged), lo que indica que parte de una base Qwen3 sobre la que se ha aplicado un ajuste fino supervisado.

La relevancia de esta ficha reside en que permite desplegar un modelo de 4B especializado en turco e ingles en entornos con recursos limitados, gracias a las cuantizaciones que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16). El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y su tamano compacto lo hace apto para inferencia en GPU de consumo e incluso en CPU.

Al tratarse de una cuantizacion estatica de un modelo base poco documentado, no se dispone de informacion detallada sobre el dataset de entrenamiento, la longitud de contexto efectiva ni los resultados de benchmarks. Esta ficha refleja fielmente esa ausencia de datos, marcando como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del modelo) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base original) |

## Arquitectura y entrenamiento

El modelo base KeremTT/paladin-4b-v4 se presenta como un LoRA fusionado sobre una arquitectura Qwen3, segun los tags de la model card. Esto implica que se toma un modelo Qwen3 preentrenado y se le aplica un ajuste fino mediante LoRA, cuyos pesos se fusionan posteriormente en el modelo final. La orientacion declarada es educativa y bilingue turco-ingles. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La version distribuida por mradermacher es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) generada con herramientas de conversion HF a GGUF. No se han generado cuantizaciones ponderadas ni con imatrix para este modelo, segun indica el propio autor de la cuantizacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco e ingles, segun los tags del modelo (conversational, turkish, education).
- Orientacion educativa: el tag "education" sugiere un ajuste orientado a tareas de aprendizaje y explicacion, aunque no se detallan las capacidades concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a turco e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia educativa en turco: el modelo puede emplearse para responder preguntas y explicar conceptos en turco, aprovechando su ajuste orientado al ambito educativo y su tamano compacto para despliegue en entornos escolares con hardware modesto.
- Tutoria bilingue turco-ingles: al soportar ambos idiomas, puede usarse en plataformas de aprendizaje de idiomas para generar ejercicios, corregir textos o mantener conversaciones de practica.
- Chatbot de atencion al cliente en turco: su tamano de 4B permite ejecutarlo en una unica GPU de consumo o en CPU con cuantizacion Q4_K_M (2,6 GB), lo que lo hace viable para servicios de soporte con presupuesto limitado.
- Prototipado rapido en local: gracias a las cuantizaciones GGUF y su integracion con llama.cpp u Ollama, sirve para experimentar con un modelo turco sin necesidad de infraestructura en la nube.
- Generacion de contenido educativo: redaccion de resumenes, preguntas de examen o material didactico en turco, dado el enfoque declarado del modelo.
- Despliegue en dispositivos con poca VRAM: la cuantizacion Q2_K (1,8 GB) permite ejecutar el modelo en GPUs con 2-4 GB de VRAM o en sistemas embebidos, aunque con perdida de calidad.
- Filtrado y clasificacion de texto en turco: su conocimiento del idioma lo hace util para tareas de preprocesamiento y clasificacion en pipelines de datos turcos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,8 GB
  - Q3_K_S: ~2,0 GB
  - Q3_K_M: ~2,2 GB
  - Q3_K_L: ~2,3 GB
  - IQ4_XS: ~2,4 GB
  - Q4_K_S: ~2,5 GB
  - Q4_K_M: ~2,6 GB
  - Q5_K_S: ~2,9 GB
  - Q5_K_M: ~3,0 GB
  - Q6_K: ~3,4 GB
  - Q8_0: ~4,4 GB
  - f16: ~8,2 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o A100 para formatos superiores. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas para Q4_K_M, y en GPUs de 2-4 GB con Q2_K o Q3.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base original usa transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| paladin-4b-v4 (esta ficha) | ~4B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en turco e ingles, orientacion educativa |
| Qwen3 4B (base) | ~4B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sobre el que se construye; capacidades generales |
| Otros modelos turcos de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con benchmarks frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3 y de un ajuste fino no especificado, pueden heredarse sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se han publicado evaluaciones que lo cuantifiquen.
- Limitaciones de contexto o idioma: el modelo esta orientado a turco e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 y del ajuste LoRA original.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M presentan perdida de calidad segun el propio autor; se recomienda Q4_K_M o superior para uso en produccion. No existen cuantizaciones imatrix para este modelo, lo que puede afectar la calidad en formatos pequenos.
- El modelo base esta poco documentado, lo que dificulta evaluar su idoneidad para tareas criticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/paladin-4b-v4-GGUF
- Modelo base: https://huggingface.co/KeremTT/paladin-4b-v4
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#paladin-4b-v4-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
