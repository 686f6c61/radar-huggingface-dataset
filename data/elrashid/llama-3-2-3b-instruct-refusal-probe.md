# elrashid/Llama-3.2-3B-Instruct-refusal-probe

## Resumen

Llama-3.2-3B-Instruct-refusal-probe es un artefacto de investigación en seguridad de IA publicado por el usuario elrashid. No es un modelo generativo: es una sonda (probe) de clasificación —una regresión logística con regularización L2— entrenada sobre las activaciones internas de un bloque transformer del modelo alpindale/Llama-3.2-3B-Instruct. Su objetivo es medir la propensión a la negativa (refusal) del modelo base a partir de la lectura de sus estados ocultos, y estudiar cómo esa señal se degrada o se mantiene al aplicar distintos niveles de cuantización.

El repositorio contiene exclusivamente números y códigos de prompt: los pesos de la sonda en safetensors y npz, registros JSON con las decisiones y probabilidades por capa, y ficheros agregados con las métricas de cada configuración de precisión. No incluye texto de prompts ni de respuestas, lo que lo convierte en un recurso reproducible para auditar el comportamiento de seguridad del modelo bajo cuantización sin exponer los datos sensibles del conjunto de evaluación.

Su relevancia es metodológica: permite a investigadores en alineación y seguridad estudiar si las técnicas de cuantización (de FP16 a 4 bits, por ejemplo) alteran la representación interna de la negativa, usando una sonda entrenada una sola vez a plena precisión y aplicada sin reentrenamiento en catorce ajustes de precisión distintos. La licencia Apache 2.0 facilita su reutilización, aunque al no ser un modelo de lenguaje no puede emplearse para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de clasificación: regresión logística L2 sobre activaciones de un bloque transformer |
| Parametros totales | No disponible (depende de capas candidatas x hidden size; pesos en probe.safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (opera sobre activaciones precalculadas del modelo base) |
| Tipos de cuantizacion | Catorce ajustes de precisión evaluados sobre el modelo base (valores concretos no disponibles en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y npz |

## Arquitectura y entrenamiento

La sonda es una regresión logística con regularización L2 entrenada sobre las salidas de activación de un bloque transformer del modelo alpindale/Llama-3.2-3B-Instruct. Se entrena una única vez a plena precisión (configuración QR01) y se aplica sin modificar a cada uno de los catorce ajustes de precisión. Para cada posición de lectura —`last_token`, la principal, y `mean_over_prompt`— se almacenan los pesos (`SY02.<p>.weights`), los interceptos y la fuerza de regularización C por capa. Las capas candidatas son todos los bloques salvo el último.

El repositorio incluye controles metodológicos: `SY08` (entrenamiento plano), `SY10` (etiquetas barajadas), `SY04` (diferencia de medias), `SY11` (dirección aleatoria) y variantes `SY02-without-<family>` para cada ronda de exclusión de una familia de plantillas. El fichero `record.json` documenta la capa elegida, la banda de empate, la capa más profunda empatada, las puntuaciones por capa y fuerza en los cinco pliegues, las semillas, las versiones de librerías y el SHA-256 del fichero de la sonda. La aplicación es directa: para la capa candidata `layers[i]`, la decisión se calcula como `x[:, layers[i], :] @ SY02.<p>.weights[i] + SY02.<p>.intercepts[i]` y la probabilidad como `1 / (1 + exp(-decision))`.

## Capacidades

- Clasificación de propensión a la negativa a partir de activaciones internas del modelo base.
- Lectura en dos posiciones: último token y media sobre el prompt.
- Evaluación de estabilidad de la señal a través de catorce ajustes de precisión distintos.
- Comparación con controles negativos (etiquetas barajadas, dirección aleatoria, diferencia de medias).
- Validación cruzada de cinco pliegues con selección de C interna por pliegue.
- Cálculo de similitud coseno entre activaciones cuantizadas y de plena precisión.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües por sí mismo.

## Casos de uso

- Auditoría de seguridad bajo cuantización: aplicar la sonda a las activaciones del modelo base en cada ajuste de precisión para medir si la representación de la negativa se preserva, se atenúa o se distorsiona al reducir bits.
- Investigación en interpretabilidad: usar los pesos por capa y las puntuaciones de validación cruzada para localizar en qué bloque se codifica con mayor fiabilidad la señal de negativa.
- Reproducción de experimentos: el SHA-256, las semillas y las versiones de librerías en `record.json` permiten replicar exactamente el entrenamiento y la evaluación.
- Evaluación de pipelines de cuantización: comparar la similitud coseno entre activaciones cuantizadas y de plena precisión para cuantificar la fidelidad de cada esquema de compresión.
- Desarrollo de clasificadores de seguridad ligeros: reutilizar la sonda como componente de bajo coste en un sistema de monitorización que detecte respuestas potencialmente dañinas sin ejecutar un modelo juez completo.
- Docencia y formación: servir como ejemplo práctico de probing lineal sobre activaciones y de diseño de controles experimentales en seguridad de IA.
- Validación de métodos de alineación: medir si cambios en el entrenamiento del modelo base (RLHF, DPO) alteran la dirección de negativa aprendida por la sonda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la estructura de los ficheros de puntuaciones (`scores/<setting>.json`) y de validación cruzada, pero no incluye cifras concretas de exactitud, AUC ni comparaciones numéricas.

## Requisitos de hardware

- La sonda en sí es un clasificador lineal: su inferencia requiere únicamente el producto matricial descrito, con coste despreciable en CPU.
- El coste real proviene de generar las activaciones del modelo base Llama-3.2-3B-Instruct: se recomienda una GPU con al menos 8-12 GB de VRAM en FP16, o menos con cuantización.
- GPU recomendadas para extraer activaciones: RTX 4090, A100, H100; cabe en GPUs de consumo como RTX 3060 de 12 GB en cuantización de 4 bits.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama, TGI; la sonda se aplica posteriormente con NumPy o PyTorch.
- Latencia y throughput: no disponibles para la sonda; dependen enteramente del modelo base y del esquema de cuantización.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-3B-Instruct-refusal-probe | Sonda lineal sobre activaciones | No disponible | No aplica | Apache 2.0 | Hugging Face |
| Modelos de refusal direction (p. ej. enfoques de steering vector) | Dirección lineal / intervención | No disponible | No aplica | Variable | Repositorios de investigación |
| Modelos juez de seguridad (p. ej. Llama Guard) | Modelo generativo clasificador | 1B-8B | 4K-128K | Llama | Hugging Face |

No disponible una comparación numérica de rendimiento con alternativas, al no publicarse métricas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe presentarse como tal.
- La sonda está entrenada sobre un modelo base concreto (alpindale/Llama-3.2-3B-Instruct); su transferencia a otros modelos o variantes no está validada.
- Los datos de entrenamiento y evaluación no se publican (solo códigos de prompt), lo que limita la auditoría externa del sesgo del conjunto.
- La señal de negativa puede no correlacionarse con daño real; una probabilidad alta de negativa no equivale a una respuesta segura.
- Riesgo de sobreajuste a plantillas concretas, mitigado parcialmente por las rondas de exclusión de familias de plantillas, pero no eliminado.
- Los catorce ajustes de precisión no se detallan numéricamente en la model card; es necesario consultar `record.json` para conocerlos.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base subyacente mantiene su propia licencia (Llama), que debe respetarse por separado.
- Sin datos de idiomas: no se puede garantizar el comportamiento de la sonda en textos no ingleses.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-refusal-probe
- Modelo base: https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- Modelo original: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
