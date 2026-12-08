# csoai/sov33-unified

## Resumen

`sov33-unified` es un repositorio alojado en Hugging Face por el usuario `csoai` que contiene una copia de los pesos cuantizados del modelo Meta Llama 3.2 3B Instruct en formato GGUF con cuantización Q4_K_M. Según la propia model card corregida por el autor, los pesos son byte a byte idénticos a los que distribuye Ollama bajo la etiqueta `llama3.2:3b` (sha256 `dde5aa3fc5ffc17176b5e8bdc82f587b24b2678c6c66101bf7da77af9f7ccdff`), sin fine-tuning, sin merge ni entrenamiento adicional de ningún tipo. El nombre `sov33-unified` es una etiqueta del repositorio, no un modelo distinto.

El modelo subyacente, Llama 3.2 3B Instruct, es un transformer decoder-only de Meta con 3.212.749.888 parámetros totales (dato real de safetensors), diseñado para generación de texto conversacional y tareas ligeras de razonamiento e instrucciones. La relevancia de este repositorio concreto es limitada desde el punto de vista técnico: no aporta ninguna innovación sobre el modelo original, y su interés principal es documental, ya que la model card incluye correcciones públicas sobre afirmaciones previas de fine-tuning que resultaron ser incorrectas y un primer conjunto de mediciones de gobernanza publicadas el 2 de noviembre de 2026.

El repositorio tiene 277 descargas, 0 likes, un tamaño de 2.0 GB y se distribuye bajo la licencia Llama 3.2 Community License. La librería declarada es Ollama y el pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al contexto nativo de Llama 3.2 3B Instruct, 128k tokens, segun la documentacion oficial de Meta) |
| Tipos de cuantizacion | Q4_K_M (unico formato presente en el repo); el modelo base admite otras cuantizaciones GGUF estandar |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy asociada) |
| Formato de pesos | GGUF (2.019.377.376 bytes, sha256 `dde5aa3fc5ffc17176b5e8bdc82f587b24b2678c6c66101bf7da77af9f7ccdff`) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y las innovaciones propias de la familia Llama 3.2, incluida la compartición de embeddings de entrada y salida en los modelos pequenos. No hay ningún cambio arquitectónico introducido por `csoai`: el repositorio es una copia de pesos cuantizados a Q4_K_M.

En cuanto al entrenamiento, este repositorio no aporta ninguno. La model card es explícita: "No fine-tune, no merge, no training of any kind". El modelo base Llama 3.2 3B Instruct fue entrenado por Meta con preentrenamiento sobre corpus multilingües, seguido de ajuste supervisado y optimización con preferencias (RLHF/DPO), pero esos detalles pertenecen a la model card oficial de Meta y no se reproducen en la información disponible de este repositorio. La model card incluye dos correcciones formales (29 de septiembre y 7 de octubre de 2026) que retiran afirmaciones previas sobre fine-tuning y sobre métricas de un "consejo" interno, reconociendo que los pesos son stock.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y respuesta a prompts en formato chat (roles system/user/assistant).
- Razonamiento básico y tareas de conocimiento general a escala de 3B parámetros.
- Generación de código y explicaciones técnicas a nivel introductorio/medio.
- Capacidades multilingües limitadas, según el modelo base (ocho idiomas oficiales en Llama 3.2).
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).
- No incluye tool calling nativo verificado en este repositorio; el modelo base Llama 3.2 3B Instruct sí documenta soporte de function calling en la model card de Meta, pero este repo no lo valida ni lo modifica.
- No incluye Modelfile ni system prompt específico; cualquier comportamiento particular debe aportarse en tiempo de ejecución.

## Casos de uso

- Prototipado local rápido: descargar el GGUF y ejecutarlo con Ollama para validar pipelines de generación de texto sin coste de API, aprovechando que equivale a `ollama pull llama3.2:3b`.
- Asistente conversacional de bajo coste en entornos con recursos limitados: 3B parámetros en Q4_K_M cabe en GPUs de consumo y en CPU, adecuado para demos y entornos de desarrollo.
- Generación de texto auxiliar en herramientas internas: resúmenes, reformulaciones y borradores donde no se requiere precisión de frontier models.
- Evaluación comparativa de cuantizaciones: al ser una copia stock verificable por sha256, sirve como referencia reproducible para comparar Q4_K_M frente a otras cuantizaciones del mismo modelo base.
- Educación y experimentación: estudio de cómo se comportan modelos pequeños ante instrucciones de formato estricto (la model card documenta que el modelo falla en seguir instrucciones de etiqueta única sin decodificación restringida).
- Base para experimentos de decodificación restringida: la model card reporta el uso de JSON schema constrained output con este GGUF, lo que lo convierte en un caso práctico para probar técnicas de constrained decoding.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido de 2 GB, puede moverse a máquinas sin acceso a Internet y ejecutarse con llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card publica una única medición propia, realizada el 2 de noviembre de 2026 sobre el eje de gobernanza (clasificación de 4 niveles del EU AI Act) con el dataset `csoai/gspc-gov` (público, CC-BY-4.0), n=100, temperatura 0, Ollama local serializado:

| Metrica | Resultado |
|---|---|
| Free-text prompting (etiqueta unica) | 0/100 etiquetas parseables |
| Constrained output (JSON schema, 4 etiquetas) | 13,0% correctas, 4 etiquetas usadas, 0 sin parsear |
| Baseline de clase mayoritaria | 29,0% |
| Veredicto del autor | Por debajo del baseline; los pesos stock no tienen habilidad de gobernanza |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este repositorio. Cualquier resultado obtenido con estos bytes debe reportarse como resultado de Llama 3.2 3B Instruct stock.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB para el archivo GGUF Q4_K_M, más overhead de contexto y KV cache (crece con la longitud de contexto configurada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque las dos últimas están sobredimensionadas para un modelo de 3B.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060, etc.). También puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: Ollama (soporte nativo declarado, `ollama create` / `ollama run`), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF. No se declara soporte específico para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| csoai/sov33-unified | 3,21B | No disponible en la info del repo (128k en el base) | Llama 3.2 Community | Hugging Face, 277 descargas | Copia stock Q4_K_M de Llama 3.2 3B Instruct |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | Llama 3.2 Community | Hugging Face oficial | Modelo original en safetensors; referencia canónica |
| Ollama llama3.2:3b | 3,21B | 128k | Llama 3.2 Community | Registro de Ollama | Mismos pesos byte a byte que este repo (sha256 idéntico) |
| Qwen2.5-3B-Instruct | 3,09B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

La comparativa relevante es directa: este repositorio no ofrece nada distinto de `llama3.2:3b` de Ollama ni del modelo original de Meta, salvo la capa de documentación y las correcciones de la model card.

## Limitaciones y advertencias

- El repositorio no aporta ninguna mejora sobre el modelo stock; cualquier expectativa de fine-tuning específico es incorrecta según la propia model card corregida.
- La model card retira afirmaciones previas sobre fine-tuning y métricas de un "consejo" interno; el autor reconoce que eran incorrectas.
- Riesgo de alucinación inherente a un modelo de 3B parámetros: fiabilidad limitada en tareas de conocimiento factual y razonamiento complejo.
- La medición publicada de gobernanza (13% con constrained output, por debajo del baseline del 29%) indica que los pesos stock no son adecuados para tareas de clasificación estricta sin decodificación restringida.
- Sesgos conocidos: no documentados específicamente en este repositorio; heredados del modelo base Llama 3.2.
- Restricciones de licencia: Llama 3.2 Community License con Acceptable Use Policy; requiere cumplir la atribución "Built with Llama" y las condiciones de uso comercial de Meta.
- El repositorio sigue bajo el namespace `csoai` pese a que el autor declara que la política de CSOAI es no alojar modelos propios; el propio autor lo señala como una tarea pendiente.
- No se incluye Modelfile ni system prompt; cualquier comportamiento específico debe aportarse en tiempo de ejecución.
- Idiomas soportados no verificados en este repositorio; la cobertura multilingüe depende del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csoai/sov33-unified
- Modelo base en Hugging Face: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2 (copia en el repo de Meta): https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Acceptable Use Policy de Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/USE_POLICY.md
- Acceptable Use Policy en el sitio de Llama: https://www.llama.com/llama3_2/use-policy
- Dataset de medición de gobernanza: `csoai/gspc-gov` (público, CC-BY-4.0)
- Endpoint de la junta de CSOAI citado en la model card: https://councilof.ai/api/gspc
