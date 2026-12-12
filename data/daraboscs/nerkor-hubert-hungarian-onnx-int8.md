# daraboscs/nerkor-hubert-hungarian-onnx-int8

## Resumen

Nerkor-huBERT Hungarian NER – ONNX int8 es una exportación cuantizada a 8 bits del modelo `NYTK/named-entity-recognition-nerkor-hubert-hungarian`, un sistema de reconocimiento de entidades nombradas (NER) para húngaro desarrollado por el Centro de Investigación Lingüística de Hungría (NYTK). El modelo original parte de `SZTAKI-HLT/hubert-base-cc`, un checkpoint HuBERT adaptado al húngaro, y se afina para la tarea de token classification sobre el corpus NerKor. Esta versión, publicada por el desarrollador independiente Csaba Darabos, no reentrena los pesos: únicamente los repaqueta en formato ONNX con cuantización dinámica int8 para poder ejecutarse con ONNX Runtime sin dependencia de PyTorch.

El interés práctico del modelo reside en su tamaño reducido (aproximadamente 111 MB para el grafo int8) y en su capacidad de ejecutarse tanto en escritorio como en el navegador, lo que lo hace idóneo para tareas de anonimización de documentos que deben realizarse de forma local, sin enviar datos a servidores externos. Se emplea como segundo reconocedor dentro del proyecto Anonimizáló, una herramienta de anonimización de documentos en húngaro.

La arquitectura es un transformer encoder tipo BERT/HuBERT con 12 capas y representaciones de 768 dimensiones (arquitectura base estándar), aunque la model card no detalla el número exacto de parámetros. El modelo está especializado exclusivamente en húngaro y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT/HuBERT (base_model: SZTAKI-HLT/hubert-base-cc) |
| Parametros totales | no disponible (arquitectura base HuBERT, ~110M estimados por el tamano del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 dinamica (ONNX) |
| Idiomas soportados | hungaro (hu) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, ~111 MB) |
| Tarea | Token classification (NER) |
| Etiquetas | B-PER, I-PER, B-ORG, I-ORG, B-LOC, I-LOC, B-MISC, I-MISC, O |
| Tamano del repo | 0.1 GB |
| SHA-256 del modelo | `1b92282718489d4645b7445cb076358d41a1955f0347b2bd9a0fdf73385761e5` |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer de la familia HuBERT adaptado al húngaro (`SZTAKI-HLT/hubert-base-cc`) y afinado para reconocimiento de entidades nombradas sobre el corpus NerKor por NYTK. La tarea es token classification con esquema BIO sobre cuatro categorías de entidad: persona (PER), organización (ORG), localización (LOC) y miscelánea (MISC). Esta exportación concreta no modifica los pesos ni el entrenamiento: solo aplica cuantización dinámica int8 al grafo y lo serializa en formato ONNX, junto con el tokenizador original (`tokenizer.json`, `vocab.txt`, `tokenizer_config.json`, `special_tokens_map.json`) y el `config.json` con el mapa de etiquetas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset NerKor ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a tareas de token classification). La cuantización dinámica int8 introduce pequeñas variaciones en las puntuaciones respecto al modelo float32 original, tal como advierte el autor, por lo que se recomienda evaluar sobre datos propios antes de confiar en los resultados en producción.

## Capacidades

- Reconocimiento de entidades nombradas en húngaro: personas, organizaciones, localizaciones y miscelánea.
- Token classification con esquema BIO (9 etiquetas en total).
- Ejecución mediante ONNX Runtime en escritorio y en navegador, sin PyTorch.
- Inferencia local: el modelo no envía datos a ningún servicio externo.
- Integración en pipelines de anonimización de documentos (caso de uso principal declarado).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- No dispone de capacidades multimodales (visión, audio) ni modo thinking.
- Monolingüe: únicamente húngaro.

## Casos de uso

- Anonimización de documentos legales o médicos en húngaro: el modelo detecta nombres de personas, organizaciones y localizaciones para sustituirlos o enmascararlos antes de compartir el documento, ejecutándose localmente sin exponer datos sensibles.
- Procesamiento de PDF en el navegador: al ser un grafo ONNX int8 de ~111 MB, puede cargarse en un cliente web y ejecutar la detección de entidades sin backend, como hace la herramienta online del autor (que usa la versión float32).
- Extracción de entidades para bases de datos documentales: indexar documentos húngaros etiquetando automáticamente personas y organizaciones para facilitar búsquedas posteriores.
- Preprocesado en pipelines de NLP en húngaro: usar las entidades detectadas como entrada para tareas posteriores de resolución de entidades, grafo de conocimiento o resumen.
- Cumplimiento de RGPD en tratamiento de textos: detección de datos personales en corpus húngaros antes de almacenamiento o análisis, con inferencia en infraestructura propia.
- Despliegue en entornos con recursos limitados: al no requerir GPU ni PyTorch, puede ejecutarse en CPUs modestas o en dispositivos edge para tareas de etiquetado por lotes.
- Herramientas de escritorio offline: integrarse en aplicaciones de escritorio que necesiten anonimización sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de F1, precisión o recall sobre NerKor ni comparaciones con el modelo float32 original.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues; el modelo está pensado para CPU mediante ONNX Runtime. El grafo int8 ocupa ~111 MB en disco y una huella de memoria en RAM del orden de unos cientos de MB durante la inferencia.
- GPU: no requiere GPU. Puede ejecutarse en cualquier CPU moderna; en GPU solo si se configura ONNX Runtime con el proveedor CUDA, sin datos de rendimiento publicados.
- Cabe en cualquier equipo consumer: portátiles, navegadores y dispositivos edge, dado su tamaño reducido.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/Web), sin necesidad de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ONNX de token classification).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| daraboscs/nerkor-hubert-hungarian-onnx-int8 | no disponible (~110M est.) | no disponible | NER húngaro | Apache-2.0 | ONNX int8 |
| NYTK/named-entity-recognition-nerkor-hubert-hungarian | no disponible (~110M est.) | no disponible | NER húngaro | Apache-2.0 | PyTorch (safetensors/bin) |
| SZTAKI-HLT/hubert-base-cc | no disponible (~110M est.) | no disponible | Modelo base húngaro | no disponible | PyTorch |

La alternativa directa es el modelo original de NYTK en float32, con mayor precisión potencial pero mayor tamaño y dependencia de PyTorch. El modelo base huBERT húngaro no está especializado en NER. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- La cuantización int8 altera ligeramente las puntuaciones respecto al modelo float32; el autor recomienda evaluar sobre datos propios antes de usarlo en producción.
- Solo soporta húngaro; no es utilizable en otros idiomas.
- Es un modelo discriminativo de etiquetado, no generativo: no puede redactar, resumir ni responder preguntas.
- No se han publicado métricas de rendimiento (F1, precisión, recall) en la información disponible, lo que dificulta estimar su calidad real.
- Riesgo de errores en entidades ambiguas o poco frecuentes inherente a los modelos NER; no se documentan sesgos específicos.
- La licencia Apache-2.0 permite uso comercial, pero el crédito del modelo corresponde a NYTK; esta versión solo repaqueta los pesos.
- El repositorio tiene muy poca adopción (25 descargas, 0 likes), lo que reduce la validación comunitaria.
- No se especifica la longitud máxima de secuencia soportada, dato relevante para documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daraboscs/nerkor-hubert-hungarian-onnx-int8
- Modelo base original: https://huggingface.co/NYTK/named-entity-recognition-nerkor-hubert-hungarian
- Modelo huBERT húngaro: https://huggingface.co/SZTAKI-HLT/hubert-base-cc
- Proyecto Anonimizáló (GitHub): https://github.com/Csab-AI/anonimizalo
- Anonimizador de PDF online (inglés): https://www.daraboscsaba.com/en/tools/document-anonymizer/
- Anonimizador de PDF online (húngaro): https://www.daraboscsaba.com/anonimizalo/
- Perfil del autor: https://www.linkedin.com/in/darabos-csaba
- Web del autor: https://www.daraboscsaba.com
