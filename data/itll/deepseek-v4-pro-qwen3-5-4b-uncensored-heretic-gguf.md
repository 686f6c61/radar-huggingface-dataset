# ITLL/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

ITLL/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones GGUF (realizadas por mradermacher) del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, un modelo de 4.326.350.848 parametros (~4,3B) etiquetado como qwen3_5, con rasgos de destilacion de DeepSeek, SFT, MTP (multi-token prediction) y especializacion en matematicas y STEM. La variante "heretic/uncensored/abliterated" indica que se ha aplicado una tecnica de abliteracion para eliminar las capas de rechazo del modelo original, de modo que el modelo responde a peticiones que la version alineada rechazaria.

El repositorio esta orientado a inferencia local: ofrece un abanico amplio de cuantizaciones estaticas (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), ademas de suplementos multimodales mmproj en Q8_0 y f16, lo que sugiere soporte de vision en el modelo base. El modelo declara soporte para seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento y matematicas de ~4,3B en GPU de consumo con cuantizaciones de ~2,7-3,3 GB (Q4_K_S/Q4_K_M/Q5_K_M), con la particularidad de que ha sido "descensurado" respecto al modelo original. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es generica (plantilla estandar de mradermacher), por lo que la mayoria de datos de entrenamiento y rendimiento no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5 segun tags; detalles de capas no disponibles) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags: el modelo se asocia a la familia qwen3_5, con tags que indican destilacion (distillation), SFT (supervised fine-tuning), MTP (multi-token prediction), razonamiento (reasoning) y especializacion en math y stem. El nombre sugiere una destilacion del comportamiento de DeepSeek-V4-Pro sobre una base Qwen3.5 de 4B, pero no se aporta confirmacion tecnica en la model card.

Respecto al proceso de "heretic/uncensored/abliterated", no se describe la metodologia concreta de abliteracion (capas intervenidas, dataset de calibracion, etc.). Tampoco se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La unica informacion operativa del repositorio es que se trata de cuantizaciones estaticas generadas con mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que existen cuantizaciones ponderadas/imatrix en un repositorio hermano (i1-GGUF).

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Razonamiento y modo de pensamiento (tag reasoning; la model card no detalla etiquetas think).
- Matematicas y tareas STEM (tags math y stem).
- Destilacion de capacidades de DeepSeek (tag distillation) sobre base Qwen3.5.
- Multilingue: ingles, chino, coreano, japones, espanol y ruso.
- Multimodalidad probable: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagen en el modelo base.
- Comportamiento "uncensored/abliterated": el modelo no aplica las capas de rechazo tipicas, respondiendo a peticiones que la version alineada bloquearia.
- Compatibilidad con text-generation-inference y endpoints (tags endpoints_compatible y text-generation-inference).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita (el tag reasoning sugiere capacidad de razonamiento, pero no se detalla el soporte de agentes).

## Casos de uso

- Inferencia local en GPU de consumo: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB), el modelo cabe en tarjetas de 4-8 GB de VRAM y permite ejecutar un modelo de razonamiento y matematicas de ~4,3B en portatiles o estaciones de trabajo sin GPU dedicada de datacenter.
- Generacion de codigo y asistencia STEM en entornos aislados: el modelo esta etiquetado para math y stem y puede usarse en pipelines locales para resolver problemas matematicos, explicar derivaciones o asistir en tareas de programacion cientifica sin enviar datos a la nube.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated, es util para estudiar como la eliminacion de capas de rechazo afecta a la utilidad, la toxicidad y la tendencia a la alucinacion, comparando con el modelo base no abliterated.
- Evaluacion de cuantizaciones: el repositorio ofrece 13 cuantizaciones distintas (de Q2_K a f16) mas mmproj, lo que permite medir el impacto de la cuantizacion en tareas de razonamiento matematico y comparar calidad frente a tamano.
- Procesamiento multimodal local (si el mmproj se usa con llama.cpp): descripcion de imagenes, extraccion de texto de capturas o analisis de diagramas tecnicos en entornos sin conexion, aprovechando los ficheros mmproj incluidos.
- Chat multilingue en seis idiomas: atencion al cliente o asistentes internos en espanol, ingles, chino, coreano, japones y ruso, con la ventaja de que el modelo puede desplegarse on-premise bajo licencia Apache 2.0.
- Prototipado rapido con llama.cpp/Ollama: al estar en GGUF, se integra en flujos de desarrollo local sin necesidad de infraestructura de inferencia dedicada, util para validar prompts y flujos conversacionales antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~2,2-2,6 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~2,7-2,9 GB
  - Q5_K_S / Q5_K_M: ~3,2-3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - Suplemento multimodal mmproj: ~0,5 GB (Q8_0) o ~0,8 GB (f16)
- GPU recomendadas: no disponible de forma especifica; por tamano, cualquier GPU consumer con >=6 GB de VRAM puede ejecutar Q4_K_M con contexto moderado; RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070/4090 son adecuadas. Para f16 se recomienda >=12 GB. No se requieren A100/H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB o mas usando cuantizaciones Q4/Q5. En GPUs integradas o CPU, Q2_K/Q3_K son viables con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), text-generation-inference (tag en el repo), transformers con el modelo base en safetensors; vLLM no soporta GGUF de forma nativa, requeriria el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ITLL/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF (13 cuantizaciones + mmproj) | Variante abliterated, 6 idiomas, multimodal probable |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4,3B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base del que derivan estas cuantizaciones |
| Qwen3.5-4B (familia base) | ~4B | no disponible | Apache 2.0 (segun familia Qwen) | safetensors, GGUF comunitario | Modelo original no abliterated, alineado |
| DeepSeek-R1-Distill-Qwen-1.5B / 7B | 1,5B / 7B | 32K-128K segun variante | MIT/Apache 2.0 | safetensors, GGUF | Alternativas de destilacion de razonamiento de DeepSeek sobre Qwen; el de 7B es mas grande, el de 1,5B mas pequeno |

Nota: los datos de contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: al haberse eliminado las capas de rechazo, el modelo puede generar contenido danino, ilegal o sesgado que el modelo original bloquearia. No es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos pequenos destilados tienden a alucinar en tareas de conocimiento factual.
- Sin datos de entrenamiento ni de benchmarks: no es posible verificar la calidad real frente al modelo base ni frente a alternativas.
- Contexto desconocido: no se especifica la longitud de contexto, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.
- La model card es una plantilla generica de mradermacher; no describe el proceso de abliteracion ni las capacidades reales del modelo.
- Multimodalidad inferida por la presencia de mmproj: no se documenta que tareas de vision soporta ni con que calidad.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de uso aceptable de plataformas de despliegue (Hugging Face Inference, APIs gestionadas).
- El nombre del modelo ("DeepSeek-V4-Pro-Qwen3.5-4B") sugiere una destilacion no oficial; no hay confirmacion de que DeepSeek o Alibaba hayan participado en su creacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ITLL/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones ponderadas/imatrix (i1-GGUF): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa responsable de las cuantizaciones: https://www.nethype.de/
