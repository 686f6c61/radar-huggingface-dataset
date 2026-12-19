# furiosa-ai/gpt-oss-20b

## Resumen

`furiosa-ai/gpt-oss-20b` es un paquete de ejecución publicado por FuriosaAI que empaqueta el modelo abierto de razonamiento `openai/gpt-oss-20b` junto con un Furiosa Executable Bundle (FXB) precompilado para su acelerador RNGD. No es un modelo nuevo: reproduce los pesos y el comportamiento del original de OpenAI, pero añade artefactos listos para desplegar con la librería `furiosa-llm`, de modo que el usuario no tiene que compilar grafos ni ajustar el particionado del modelo para ese hardware.

El modelo subyacente es un transformer autorregresivo de tipo Mixture-of-Experts (MoE) orientado a baja latencia y uso en dispositivo, con pesos de expertos cuantizados en MXFP4 (8 bits) y el resto de componentes (atención, router y embeddings) en mayor precisión. Emite respuestas en el formato harmony, que separa el razonamiento interno de la respuesta final, y soporta tool calling nativo y control del esfuerzo de razonamiento por petición.

Su relevancia práctica está en que permite servir un modelo de razonamiento de 20 000 millones de parámetros sobre una única tarjeta FuriosaAI RNGD (tensor-parallel de 8 PEs), con API compatible con OpenAI y detección automática del formato de razonamiento, sin necesidad de configurar parsers adicionales. El repositorio ocupa 53,8 GB y acumula 580 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo Mixture-of-Experts (GPT-OSS) |
| Parametros totales | 20 000 millones (según el nombre del modelo; el recuento no está verificado en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (8 bits) en pesos de expertos; atención, router y embeddings en mayor precisión |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors + Furiosa Executable Bundle (FXB) |
| Entrada / salida | Texto / texto |
| Motor de inferencia soportado | Furiosa-LLM |
| Hardware soportado | FuriosaAI RNGD (1 tarjeta, tensor-parallel de 8 PEs) |
| Formato de respuesta | Harmony (razonamiento separado de la respuesta final) |
| Librería | furiosa-llm |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo con capas de mezcla de expertos (MoE). Los pesos de los expertos se almacenan en MXFP4, el mismo formato de cuantización con el que OpenAI distribuye gpt-oss aguas arriba, mientras que la atención, el router y las embeddings permanecen en mayor precisión para preservar la calidad del enrutado y de la representación. El modelo genera primero una cadena de pensamiento y después la respuesta final, codificadas en el formato harmony, que permite a los frameworks separar ambos campos de forma determinista.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones específicas de decodificación especulativa o atención lineal. El único elemento diferencial de este repositorio respecto al modelo base es el empaquetado: un FXB precompilado para RNGD que fija la estrategia de paralelismo (8 PEs en una sola tarjeta) y que Furiosa-LLM detecta automáticamente, incluido el parser del bloque de razonamiento.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito: produce cadena de pensamiento (etiquetas think) y respuesta final por separado.
- Control del esfuerzo de razonamiento por petición mediante `reasoning_effort` con los valores `low`, `medium` y `high`.
- Tool calling / function calling nativo, con parser `openai`, y opciones `tool_choice` (`auto`, `required`, `none` o función concreta).
- Razonamiento multi-paso orientado a agentes, gracias a la combinación de cadena de pensamiento y llamadas a herramientas.
- API compatible con OpenAI (endpoint `/v1/chat/completions`), con soporte de streaming y del campo `reasoning` en respuestas y deltas.
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés.
- No se documentan capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Agentes con herramientas en producción: el modelo decide cuándo invocar una función y encadena varias llamadas en un mismo turno, con `tool_choice` controlable desde el cliente, lo que encaja en asistentes que consultan APIs internas.
- Atención al cliente automatizada: la separación entre razonamiento y respuesta final permite auditar la traza de decisión sin exponerla al usuario, y el formato compatible con OpenAI simplifica la integración con SDKs existentes.
- Asistente de razonamiento en dispositivo: al ser la variante pequeña de gpt-oss y estar cuantizado en MXFP4, está pensado para despliegues de baja latencia sobre una única tarjeta RNGD, útil en entornos con restricciones de espacio o de presupuesto energético.
- Automatización de tareas de análisis con esfuerzo variable: peticiones triviales con `reasoning_effort: low` y consultas complejas con `high`, reduciendo coste computacional en el caso medio.
- Evaluación y benchmarking de hardware FuriosaAI: el FXB precompilado permite medir throughput y latencia de RNGD sin trabajo de compilación previo, útil para equipos que comparan aceleradores.
- Pipelines de CI/CD con verificación de código: el modelo puede generar y revisar fragmentos de código y llamar a herramientas de test mediante function calling, integrándose en flujos automatizados de revisión.
- Prototipado rápido de aplicaciones conversacionales: `furiosa-llm serve` levanta un servidor en el puerto 8000 con API OpenAI-compatible, lo que permite sustituir un endpoint remoto por uno local sin cambiar el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: FuriosaAI RNGD, una única tarjeta, con tensor-parallel de 8 PEs (8 PEs por tarjeta).
- VRAM estimada: no disponible. El repositorio ocupa 53,8 GB, pero ese tamaño incluye los artefactos FXB y no permite inferir la huella de memoria en ejecución.
- GPU consumer: no aplica al paquete FXB; el modelo base `openai/gpt-oss-20b` puede ejecutarse en otras GPUs mediante vLLM, SGLang o Transformers, pero este repositorio no documenta requisitos para esas plataformas.
- Despliegue: `furiosa-llm serve openai/gpt-oss-20b` (puerto 8000 por defecto). Para tool calling, añadir `--enable-auto-tool-choice --tool-call-parser openai`. No se requiere `--reasoning-parser` porque el formato harmony se detecta automáticamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| furiosa-ai/gpt-oss-20b | 20 000 millones (MoE, no verificado) | No disponible | Apache 2.0 | Hugging Face, librería furiosa-llm, hardware RNGD | Paquete FXB precompilado del modelo de OpenAI |
| openai/gpt-oss-20b | 20 000 millones (MoE) | No disponible | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers | Modelo base original; sin artefactos específicos de RNGD |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo está etiquetado solo para inglés; el rendimiento en otros idiomas no está garantizado ni documentado.
- Es un modelo de razonamiento: genera cadenas de pensamiento que consumen tokens y aumentan la latencia, especialmente con `reasoning_effort: high`.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de error ni evaluaciones de fidelidad.
- El campo `reasoning` no forma parte de la especificación de la API de OpenAI: solo aparece en respuestas que contienen razonamiento y acceder a él en otro caso lanza `AttributeError`.
- El paquete está atado al hardware FuriosaAI RNGD y a la librería `furiosa-llm`; para otras plataformas debe usarse el repositorio upstream `openai/gpt-oss-20b`.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de Furiosa-LLM.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- El número de descargas (580) y de likes (0) es bajo, por lo que la validación comunitaria del paquete es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Formato harmony: https://github.com/openai/harmony
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Servidor `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Opciones de `tool_choice`: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html#tool-choice-options
- Verificación de implementaciones gpt-oss (OpenAI Cookbook): https://developers.openai.com/cookbook/articles/gpt-oss/verifying-implementations#chat-completions
