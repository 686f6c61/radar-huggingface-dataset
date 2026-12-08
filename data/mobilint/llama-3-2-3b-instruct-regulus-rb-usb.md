# mobilint/Llama-3.2-3B-Instruct-regulus-rb-usb

## Resumen

Llama-3.2-3B-Instruct-regulus-rb-usb es una compilación del modelo meta-llama/Llama-3.2-3B-Instruct realizada por Mobilint y empaquetada para su despliegue sobre la pila de aceleración de NPU de dicha compañía. No se trata de un modelo entrenado desde cero ni de un ajuste fino: la model card lo declara explícitamente como una relación de cuantización respecto al modelo base de Meta, compilado y optimizado para hardware NPU de Mobilint (Regulus). Por tanto, su interés no reside en nuevas capacidades cognitivas, sino en la posibilidad de ejecutar Llama 3.2 3B Instruct sobre aceleradores específicos con un formato de pesos propietario.

El modelo hereda la arquitectura y el comportamiento del Llama 3.2 3B Instruct original: un transformer decoder-only denso con 3.210 millones de parámetros nominales, ventana de contexto de 128.000 tokens y soporte multilingüe para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés). La compilación de Mobilint conserva la tarea de generación de texto conversacional y el pipeline text-generation, pero sustituye los pesos estándar por artefactos safetensors con código personalizado (custom_code) que requieren la librería `mobilint` para cargarse.

Su relevancia es acotada pero concreta: para equipos que ya operan hardware NPU de Mobilint, este repositorio ofrece un artefacto listo para desplegar sin necesidad de recompilar el grafo del modelo. Para el resto de la comunidad, es un ejemplo de cuantización y compilación específica de hardware, no un sustituto del checkpoint oficial de Meta. El número de descargas (45) y la ausencia de likes reflejan un uso muy nicho dentro del ecosistema Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), compilado para NPU Mobilint |
| Parametros totales | 3.210 millones (modelo base); 394.002.432 tensores reportados en safetensors del repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | Cuantizacion específica de hardware Mobilint (no se documenta el esquema exacto: no disponible) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License (license: other, license_name: llama3.2) |
| Formato de pesos | safetensors con custom_code (librería `mobilint`), empaquetado para NPU Regulus |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA), RoPE y normalización RMSNorm, entrenado por Meta sobre un corpus multilingüe y posteriormente alineado mediante SFT y RLHF/DPO. La model card de este repositorio no aporta detalles adicionales sobre el dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación; esa información debe consultarse en la model card oficial de meta-llama/Llama-3.2-3B-Instruct.

La contribución de Mobilint se sitúa en la fase de despliegue, no en la de entrenamiento. El repositorio contiene pesos compilados y optimizados para la NPU Regulus, con un grafo adaptado al acelerador y un formato de serialización propio que exige la librería `mobilint` para su carga. No se documentan innovaciones de decodificación especulativa, atención lineal ni técnicas de inferencia alternativas; la innovación es la compilación hardware-aware y la cuantización orientada a NPU. El tamaño del repo (6,5 GB) es coherente con pesos en precisión reducida más artefactos de compilación, aunque no se especifica el bit-width exacto.

## Capacidades

- Generación de texto conversacional multi-turno, con el estilo de instrucciones del Llama 3.2 3B Instruct.
- Razonamiento básico y resolución de problemas de complejidad media, limitado por el tamaño de 3B parámetros.
- Generación de código y asistencia de programación a nivel introductorio y de scripts.
- Matemáticas elementales y aritmética, sin garantías en problemas de varios pasos.
- Soporte multilingüe en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Seguimiento de instrucciones y formato de salida estructurado (JSON, listas) heredado del modelo Instruct.
- Tool calling y function calling: no documentado explícitamente en la model card de esta compilación; disponible en el modelo base según la documentación de Meta, pero sujeto a verificación en el entorno Mobilint.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta compilación.
- Capacidades de visión y audio: no disponibles (modelo exclusivamente de texto).
- Modo de razonamiento extendido (etiquetas think): no disponible en la familia Llama 3.2.

## Casos de uso

- Inferencia en edge con NPU Mobilint: despliegue de un asistente conversacional en dispositivos con acelerador Regulus, aprovechando la compilación específica para reducir consumo y latencia frente a ejecución en CPU.
- Asistente de atención al cliente en local: conversaciones multi-turno con contexto de hasta 128.000 tokens para mantener historial de incidencias, adecuado cuando la privacidad exige no enviar datos a la nube.
- Generación de borradores y resúmenes en español: el modelo cubre castellano entre sus idiomas, útil para resumir documentos internos en flujos on-premise sobre hardware Mobilint.
- Prototipado de chatbots embebidos: integración en productos con NPU de bajo consumo donde no es viable una GPU, usando el artefacto ya compilado para evitar trabajo de portabilidad.
- Clasificación y extracción de información estructurada: generación de JSON a partir de texto libre en pipelines de procesamiento documental, con el modelo ejecutándose en el acelerador local.
- Traducción asistida entre los ocho idiomas soportados: traducción de párrafos y corrección de estilo en entornos con requisitos de soberanía de datos.
- Evaluación comparativa de cuantizaciones: uso del artefacto como referencia para medir la pérdida de calidad de la compilación Mobilint frente al checkpoint original de Meta en tareas de generación y seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta compilación de Mobilint. Los resultados del modelo base Llama 3.2 3B Instruct pueden consultarse en la model card oficial de Meta, pero no son directamente extrapolables a esta versión cuantizada y compilada para NPU.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo está compilado para NPU Mobilint (Regulus) y no para GPU. El tamaño del repo (6,5 GB) da una cota superior del espacio de almacenamiento necesario, no de memoria de acelerador.
- GPU recomendadas: no aplicables; el artefacto requiere hardware NPU de Mobilint y la librería `mobilint` para cargarse.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no soportada por este repositorio; para GPU debe usarse el checkpoint original de Meta con vLLM, llama.cpp, Ollama o TGI.
- Opciones de despliegue: pila de aceleración de Mobilint (Regulus) con la librería `mobilint`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo concreto de NPU Regulus y de la configuración de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Llama-3.2-3B-Instruct-regulus-rb-usb | 3,21B (base) | 128k | Llama 3.2 Community | Solo NPU Mobilint | Compilación hardware-específica, cuantización no documentada |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | Llama 3.2 Community | GPU, CPU, múltiples runtimes | Checkpoint oficial, sin compilación específica |
| Qwen2.5-3B-Instruct | 3,09B | 32k (128k en variantes) | Apache 2.0 | GPU, CPU, múltiples runtimes | Alternativa permisiva con buen rendimiento en código y multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | GPU, CPU, múltiples runtimes | Buen razonamiento por tamaño, licencia muy permisiva |

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo solo es funcional sobre NPU Mobilint con la librería `mobilint`; no es portable a GPU ni a runtimes estándar.
- Cuantización no documentada: se desconoce el bit-width y el esquema exacto, por lo que la degradación de calidad frente al modelo base no puede estimarse a priori.
- Sesgos heredados: al derivar de Llama 3.2 3B Instruct, arrastra los sesgos de su corpus de entrenamiento y de su alineación, sin correcciones adicionales por parte de Mobilint.
- Riesgo de alucinación: propio de un modelo de 3B parámetros, especialmente en tareas de conocimiento factual, matemáticas multi-paso y citas de fuentes.
- Limitaciones de contexto: aunque la ventana nominal es de 128.000 tokens, el rendimiento efectivo en contextos muy largos decae y no hay evaluación publicada para esta compilación.
- Cobertura idiomática desigual: el español y el tailandés están soportados oficialmente, pero la calidad relativa frente al inglés no está medida en esta versión.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial a gran escala y obligaciones de atribución; debe revisarse antes de producción.
- Ausencia de benchmarks: no hay datos publicados de rendimiento ni de latencia para esta compilación, lo que dificulta la comparación objetiva.
- Madurez del artefacto: con 45 descargas y sin likes, el soporte comunitario y la validación externa son mínimos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Llama-3.2-3B-Instruct-regulus-rb-usb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE.txt
- Sitio web de Mobilint: https://mobilint.com
