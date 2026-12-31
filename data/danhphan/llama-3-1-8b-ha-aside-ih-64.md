# DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-64

## Resumen

Llama 3.1 8B HA-ASIDE IH-64 es un checkpoint intermedio de investigación publicado por el usuario DanhPhan, obtenido mediante fine-tuning supervisado a partir del modelo base meta-llama/Llama-3.1-8B. Su propósito no es ser un modelo de propósito general, sino servir como pieza de un estudio controlado sobre codificación de roles en la tarea de jerarquía de instrucciones (instruction hierarchy, IH). Forma parte de un conjunto de cuatro armas experimentales que comparan distintas formas de tratar la entrada del usuario y los datos con el mismo presupuesto de entrenamiento.

El checkpoint corresponde al paso 64, fijado de forma idéntica en todas las variantes para garantizar reproducibilidad. El entrenamiento se realizó sobre un subconjunto de 1.024 ejemplos, en la época 1 de 3, con batch efectivo de 16 y tasa de aprendizaje de 1e-5, calculando la pérdida únicamente sobre los objetivos del asistente. Se trata, por tanto, de un artefacto de investigación que ni incluye el corpus de entrenamientoo ni el estado del optimizador.

Su relevancia actual es metodológica: permite estudiar cómo emergen comportamientos dependientes de rol y de jerarquía de instrucciones con presupuestos de entrenamiento idénticos, comparando la primera época con el checkpoint de la segunda época (IH-128). La arquitectura subyacente es la de Llama 3.1 8B, un transformer decoder-only con 8.000 millones de parámetros y ventana de contexto de 128.000 tokens en su versión original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con mecanismos opcionales de codificación de rol HA-ASIDE o ISE según la variante |
| Parametros totales | 8.000 millones (heredados del modelo base; no se detalle en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (el base Llama 3.1 8B soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | No disponible explícitamente; se cita SHA256SUMS y architecture.json para verificación, y segment_embeddings.pt para la variante ISE |

## Arquitectura y entrenamiento

El modelo se deriva de meta-llama/Llama-3.1-8B, es decir, un transformer decoder-only estándar de 8.000 millones de parámetros. Sin embargo, el checkpoint pertenece a una de cuatro ramas de un estudio sobre jerarquía de instrucciones: HA-ASIDE USER ON, HA-ASIDE USER OFF, ISE four-role y Vanilla (causal LM estándar). Cada carpeta corresponde a un modelo distinto ajustado desde el mismo base. Las variantes HA-ASIDE aplican rotaciones específicas sobre los embeddings de entrada (ángulo π/8 para USER con USER ON, ángulo 0 con USER OFF, y ángulo π/2 para DATA) mediante un wrapper que conoce el rol; la variante ISE utiliza embeddings de segmento aprendidos para cuatro roles y requiere segment_embeddings.pt. El mecanismo RGAG está deshabilitado en este release. La variante cargada en este repositorio (según el identificador IH-64) corresponde al paso 64 de este esquema de entrenamiento.

El proceso de ajuste es de fine-tuning supervisado con pérdida restringida a los tokens objetivo del asistente. No se documenta RLHF ni DPO en la información disponible. El conjunto de entrenamiento es un subconjunto de 1.024 ejemplos utilizados durante 3 épocas, con batch efectivo de 16 y learning rate 1e-5; el paso 64 corresponde al final de la primera época. La model card advierte explícitamente de que las cohortes de desarrollo son pequeñas y las diferencias observadas son inciertas, y recomienda evaluar por separado la utilidad de la tarea y el cumplimiento de instrucciones antes de cualquier despliegue. Para reproducir la inferencia es imprescindible usar el tokenizer del modelo base en la revisión fijada en architecture.json y, en las variantes HA-ASIDE o ISE, aplicar el wrapper de rol correspondiente; cargar únicamente la red base omitiría los mecanismos de rol.

## Capacidades

- Generación de texto autoregresiva heredada de Llama 3.1 8B (razonamiento, redacción, código y matemáticas a nivel generalista).
- Capacidad específica de investigación: cumplimiento de instrucciones dependiente de jerarquía y de rol, comparando cuatro esquemas de codificación de entrada.
- Soporte de tool calling y function calling: no documentado en la model card; se heredaría, en su caso, del base, pero no se garantiza tras el fine-tuning.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está orientado a un estudio controlado sobre conflicto de instrucciones, no a uso agéntico.
- Capacidades multilingües: no disponibles (no se declaran idiomas; el base soporta 8 idiomas oficiales, pero no hay evidencia de la preservación de esa capacidad en el checkpoint).
- Capacidades especiales: codificación de roles mediante rotaciones en embeddings (HA-ASIDE) o segment embeddings aprendidos (ISE), con wrapper obligatorio; mecanismo RGAG deshabilitado en este release.

## Casos de uso

- Estudio de jerarquía de instrucciones en laboratorio: comparar el comportamiento del arm USER ON frente a USER OFF y a Vanilla sobre conjuntos de evaluación de conflictos entre instrucciones del sistema, del usuario y de datos. Es el caso de uso principal para el que se publica este checkpoint.
- Reproducción de experimentos de codificación de rol: usar el step 64 como punto de partida y compararlo con el checkpoint de la segunda época (IH-128) para medir el surgimiento de comportamientos dependientes de rol con presupuestos de entrenamiento iguales.
- Evaluación de robustez frente a prompt injection: en entornos de investigación con datos controlados, medir si las rotaciones HA-ASIDE o los segment embeddings ISE reducen el seguimiento de instrucciones no autorizadas procedentes de contenidos de datos (rol DATA).
- Análisis de sensibilidad al tokenizer y a la revisión del base: validar que los resultados del estudio son reproducibles fijando la revisión del tokenizer indicada en architecture.json y verificando SHA256SUMS.
- Docencia e investigación académica sobre fine-tuning controlado: usar el diseño de 4 brazos como plantilla metodológica para estudios de ablación con presupuesto de entrenamiento fijo (batch efectivo 16, LR 1e-5, 3 épocas, subconjunto de 1.024 ejemplos).
- Auditoría de artefactos de investigación: comprobar las diferencias entre pesos exportados, hashes de configuración y estado del desarrollo (los pesos USER ON se validaron contra el registro del step 64, el resto usa hashes de exportación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cohortes de desarrollo son pequeñas y que las diferencias obtenidas son inciertas, sin ofrecer cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un transformer de 8.000 millones de parámetros, las estimaciones orientativas serían aproximadamente 16 GB en BF16/FP16, entre 8 y 10 GB en cuantización de 8 bits y alrededor de 5 a 6 GB en cuantización de 4 bits, asumiendo overhead de contexto moderado.
- GPU recomendadas: no indicadas por el autor. Por tamaño del base serían adecuadas A100 40/80 GB, H100 y L40S para inferencia en BF16 con contexto largo; GPUs de 24 GB (RTX 3090/4090/A5000) para BF16 con contexto moderado.
- Viabilidad en GPU de consumo: sí, previsiblemente en GPUs con 24 GB o más en BF16 y en GPUs de 8 a 16 GB con cuantización de 8 o 4 bits, siempre que se añada el wrapper de rol (HA-ASIDE) o los segment_embeddings.pt (ISE, que se cargan en CPU con torch.load usando weights_only=True).
- Opciones de despliegue: no documentadas por el autor. La variante Vanilla es desplegable con pipelines estándar (vLLM, llama.cpp, Ollama, TGI); las variantes HA-ASIDE e ISE requieren un wrapper de rol personalizado que aplique las rotaciones o los segment embeddings antes de la inferencia, por lo que no funcionan en servidores estándar sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.1 8B HA-ASIDE IH-64 (este) | 8B | No disponible (base: 128k) | Checkpoint intermedio de investigación sobre jerarquía de instrucciones, paso 64 | Llama 3.1 Community License | Hugging Face: DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-64 |
| Llama 3.1 8B base (meta-llama/Llama-3.1-8B) | 8B | 128.000 tokens | Modelo generalista de propósito general | Llama 3.1 Community License | Hugging Face: meta-llama/Llama-3.1-8B |
| Llama 3.1 8B HA-ASIDE IH-128 (mismo autor) | 8B | No disponible (base: 128k) | Checkpoint de la segunda época del mismo estudio | Llama 3.1 Community License | Hugging Face: DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-128 |
| Otras variantes del estudio (ha_user_on, ha_user_off, ise_4role, vanilla) | 8B | No disponible (base: 128k) | Brazos de control del mismo experimento | Llama 3.1 Community License | Carpetas dentro del mismo repositorio |

No se dispone de comparativas con otros modelos de 8B orientados a seguridad de instrucciones porque no se citan alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo hereda los del base Llama 3.1 8B, pero el fine-tuning corto sobre 1.024 ejemplos puede introducir sesgos de dominio no caracterizados.
- Riesgo de alucinación: no evaluado en la model card. Al ser un fine-tuning sobre un subconjunto pequeño, el riesgo de degradación en tareas generales es relevante y no está cuantificado.
- Limitaciones de contexto e idioma: la model card no especifica idiomas ni longitud de contexto efectiva tras el fine-tuning; no hay evidencia de que se preserve el soporte multilingüe del base.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy de Meta. El uso comercial está permitido bajo los términos de dicha licencia, con las obligaciones de atribución y las restricciones de la política de uso aceptable.
- Caveats para producción: el autor advierte explícitamente de que son checkpoints intermedios de investigación, que las cohortes de desarrollo son pequeñas y las diferencias inciertas, y que debe evaluarse por separado la utilidad de la tarea y el cumplimiento de instrucciones antes de desplegar. No se incluye corpus de entrenamiento ni estado del optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- Dependencia de un wrapper de rol: las variantes HA-ASIDE e ISE no son cargables como un causal LM estándar; cargar solo la red base omite los mecanismos de rol y produce resultados inválidos para el estudio. La variante ISE necesita además segment_embeddings.pt cargado en CPU con torch.load(weights_only=True) y el tokenizer de la revisión fijada en architecture.json.
- Verificación de integridad: solo los pesos USER ON se validaron contra el registro del step 64; el resto de armas usan hashes de exportación. SHA256SUMS cubre únicamente los ficheros de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-64
- Checkpoint de la segunda época (IH-128): https://huggingface.co/DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-128
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Acceptable Use Policy de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
