# mattr11/Qwen3-4B-Instruct-2507-abliterated

## Resumen

`mattr11/Qwen3-4B-Instruct-2507-abliterated` es un modelo de lenguaje derivado de Qwen3-4B-Instruct-2507, la variante de 4.000 millones de parámetros de la familia Qwen3 de Alibaba, publicada en Hugging Face por el usuario mattr11 bajo licencia Apache 2.0. Se trata de una versión "abliterated", es decir, un ajuste fino por ablación de direcciones de rechazo cuyo objetivo es eliminar los mecanismos de negativa del modelo original para que responda a peticiones que la versión Instruct estándar rechazaría.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva (solo el bloque de metadatos YAML con la licencia), no registra descargas ni "likes" en el momento de la consulta y no aporta información sobre el proceso de ablación, los datos utilizados ni evaluaciones de seguridad o calidad. La fecha de creación y actualización registrada es 2026-12-20.

Al no existir documentación técnica propia, las especificaciones de arquitectura, contexto y entrenamiento que se recogen a continuación proceden del modelo base Qwen3-4B-Instruct-2507 y deben tratarse como referencia heredada, no como datos verificados del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507); no detallada en el repositorio |
| Parametros totales | 4B (según el identificador del modelo; no verificado en el repositorio) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en el repositorio; el modelo base Qwen3-4B-Instruct-2507 declara 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en el repositorio (el modelo base se distribuye en BF16 y es convertible a GGUF/AWQ/GPTQ con herramientas estándar) |
| Idiomas soportados | No disponibles en el repositorio (el modelo base declara soporte multilingüe amplio, con más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en el repositorio (el modelo base se publica en safetensors) |

## Arquitectura y entrenamiento

No hay información en el repositorio sobre la arquitectura concreta, el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en este derivado. El identificador indica que parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3, cuya variante "2507" corresponde a la actualización de julio de 2025 de la rama Instruct (sin modo de razonamiento explícito).

La única modificación declarada por el nombre del repositorio es la "abliteración": una técnica de edición de pesos que identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las proyecta fuera, de forma que el modelo deja de negarse a responder a determinadas categorías de peticiones. El repositorio no documenta el método exacto (por ejemplo, si se aplicó Ortogonalización de Representaciones o una variante propia), ni el conjunto de prompts utilizado para localizar las direcciones, ni si hubo un ajuste posterior para recuperar capacidades. Tampoco se indica si se conservaron los pesos en BF16 o si se publicaron cuantizaciones.

## Capacidades

- Generación de texto en varios idiomas, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y resolución de problemas de matemáticas y lógica de complejidad media, limitado por el tamaño de 4B parámetros.
- Generación y edición de código, con soporte de instrucciones en lenguaje natural.
- Respuesta a peticiones que el modelo Instruct original rechazaría, como consecuencia directa de la ablación (sin que el repositorio documente el alcance exacto de este comportamiento).
- No se documenta soporte de tool calling, function calling, modo agente o visión en este repositorio; el modelo base Qwen3-4B-Instruct-2507 sí declara soporte de function calling y de etiquetas think opcionales, pero no hay confirmación de que se hayan preservado tras la ablación.
- Capacidad multilingüe: no verificada en este derivado.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para medir cómo la ablación de direcciones de rechazo afecta a la tasa de negativas, la calidad de las respuestas y la propensión a generar contenido dañino, comparándolo con el Qwen3-4B-Instruct-2507 original en un banco de pruebas controlado.
- Evaluación de robustez de filtros de contenido: permite generar respuestas que un modelo alineado no produciría, lo que resulta útil para probar clasificadores de seguridad y sistemas de moderación en entornos de laboratorio.
- Experimentos de red teaming en investigación académica: con 4B parámetros cabe en una GPU de consumo, lo que facilita iterar sobre prompts adversarios y medir la eficacia de la ablación sin infraestructura de datacenter.
- Estudio de degradación de capacidades: al comparar benchmarks de conocimiento, código y matemáticas frente al modelo base, se puede cuantificar el coste de la abliteración en tareas legítimas, un dato relevante para quien considere aplicar la técnica en otros modelos.
- Generación de datos sintéticos en dominios sensibles para investigación: en entornos aislados y con fines de estudio, el modelo puede producir ejemplos que alimenten datasets de evaluación de filtros, siempre que se cumplan las obligaciones legales y éticas aplicables.
- Desarrollo de prototipos locales sin restricciones de negativa: para aplicaciones de escritura creativa o roleplay en local, el modelo ofrece un comportamiento menos restrictivo que el Instruct original, con la advertencia de que no hay evaluación de calidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye ninguna tabla de evaluación, ni comparación con el modelo base, ni métricas de seguridad tras la ablación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 para un modelo denso de 4B parámetros con contexto moderado; alrededor de 4-5 GB en cuantización de 8 bits y 2,5-3 GB en cuantización de 4 bits (estimaciones basadas en el tamaño, no en mediciones del repositorio).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100, H100 o L40S para despliegues con contexto largo o alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en BF16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y Transformers, siempre que los pesos estén en un formato compatible; el repositorio no indica qué formatos se publican.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mattr11/Qwen3-4B-Instruct-2507-abliterated | 4B (según identificador) | No disponible | Apache 2.0 | Derivado abliterated sin documentación ni evaluaciones |
| Qwen3-4B-Instruct-2507 (base) | 4B | 262.144 tokens | Apache 2.0 | Modelo original con model card completa y soporte de function calling |
| Gemma 3 4B Instruct | 4B | 128.000 tokens | Gemma Terms of Use | Alternativa de Google con licencia no Apache |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Alternativa de Meta con licencia restrictiva |

La comparación con el modelo base es la más relevante: el derivado abliterated no documenta qué capacidades se conservan ni qué tasas de rechazo presenta, por lo que en cualquier evaluación seria debe contrastarse directamente con Qwen3-4B-Instruct-2507.

## Limitaciones y advertencias

- Ausencia total de documentación: el repositorio solo contiene la licencia; no hay model card, ni descripción del método de ablación, ni datos de entrenamiento, ni evaluaciones.
- Riesgo elevado de contenido dañino: la abliteración elimina deliberadamente los mecanismos de rechazo, por lo que el modelo puede generar contenido que el original bloquearía; no se ha publicado ninguna evaluación de seguridad.
- Sesgos desconocidos: al no haber evaluación, no se puede caracterizar el sesgo del derivado ni si la ablación lo amplifica.
- Riesgo de alucinación: no cuantificado; en un modelo de 4B parámetros es esperable un nivel significativo, especialmente tras una edición de pesos no validada.
- Posible degradación de capacidades: la ablación puede afectar a tareas legítimas de razonamiento, código y matemáticas; no hay datos que lo confirmen ni lo descarten.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre los contenidos generados y sobre el cumplimiento de la normativa aplicable (por ejemplo, el Reglamento de IA de la UE).
- Contexto e idiomas no verificados: los 262.144 tokens y el multilingüismo corresponden al modelo base y no están confirmados en este derivado.
- Repositorio sin tracción: 0 descargas y 0 "likes" en el momento de la consulta, sin señales de mantenimiento ni de revisión por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mattr11/Qwen3-4B-Instruct-2507-abliterated
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este derivado concreto.
