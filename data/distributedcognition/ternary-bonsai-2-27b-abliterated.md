# distributedcognition/Ternary-Bonsai-2-27B-abliterated

## Resumen

Ternary-Bonsai-2-27B-abliterated es una variante "abliterated" (sin censura) del modelo Ternary-Bonsai-2-27B, un modelo de lenguaje de aproximadamente 26.900 millones de parametros desarrollado originalmente por prism-ml y redistribuido por el usuario distributedcognition. La caracteristica principal del modelo es el uso de pesos ternarios (valores -1, 0 y +1), una tecnica de cuantizacion extrema que reduce drasticamente el espacio de almacenamiento y el coste computacional en inferencia a costa de cierta perdida de precision. El nombre "Bonsai" y la referencia a "qwen3.8" en los tags sugieren una base derivada de la familia Qwen3.

La version abliterated elimina los mecanismos de rechazo del modelo original mediante la tecnica de abliteration, que identifica y suprime la direccion del espacio de activaciones asociada al comportamiento de negativa. El resultado es un modelo que responde a practicamente cualquier peticion sin filtros de seguridad incorporados, lo que lo hace adecuado para investigacion sobre alineamiento, red teaming y estudios de seguridad, pero problematico para despliegues en produccion orientados al publico general.

El modelo se distribuye exclusivamente en formato GGUF (19,4 GB de repositorio) bajo licencia Apache 2.0, con acceso restringido que requiere aceptar condiciones en Hugging Face. Su relevancia actual radica en que combina tres tendencias recientes: cuantizacion ternaria para eficiencia extrema, modelos sin censura para investigacion de seguridad y el ecosistema GGUF para inferencia local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags "qwen3.8") |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (pesos en {-1, 0, +1}); empaquetado GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de aproximadamente 26,9 mil millones de parametros, presumiblemente derivado de la familia Qwen3 segun los tags del repositorio ("qwen3.8"). La innovacion central es la cuantizacion ternaria: los pesos se restringen a tres valores discretos (-1, 0, +1), lo que reduce el coste de almacenamiento a aproximadamente 2 bits por peso en lugar de 16 bits en FP16. Esto explica que un modelo de 27B ocupe solo 19,4 GB en el repositorio, frente a los ~54 GB que ocuparia en FP16.

El proceso de abliteration consiste en calcular la direccion media de las activaciones en las capas que producen el comportamiento de rechazo (habitualmente identificado mediante pares de prompts maliciosos y benignos), y restar esa direccion de los pesos o de las activaciones durante la inferencia. Esto elimina la tendencia del modelo a negarse a responder sin necesidad de reentrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Razonamiento y respuesta a instrucciones sin filtros de rechazo incorporados (efecto de la abliteration).
- Generacion de codigo y matematicas, heredadas presumiblemente de la base Qwen3 (no confirmado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un LLM sin mecanismos de rechazo, comparando sus salidas con las del modelo base para analizar que comportamientos quedan suprimidos por el alineamiento y como se distribuyen en el espacio de activaciones.
- Red teaming y evaluacion de robustez: util para generar ataques adversariales y prompts maliciosos que luego se prueban contra modelos alineados, aprovechando que este modelo no bloquea la generacion de contenido sensible.
- Inferencia local en hardware de consumo: gracias a los pesos ternarios (~19,4 GB en GGUF), el modelo puede ejecutarse en GPUs con 24 GB de VRAM como la RTX 4090, o incluso en configuraciones con menos memoria mediante offloading parcial a CPU con llama.cpp.
- Experimentacion con cuantizacion ternaria: sirve como banco de pruebas para medir la degradacion de calidad frente al modelo en FP16 y para validar kernels de inferencia ternaria en entornos de investigacion.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas tipicas de modelos alineados, en contextos donde el operador asume la responsabilidad del contenido.
- Fine-tuning posterior sobre dominios especializados: al estar bajo Apache 2.0 y en formato GGUF, puede servir de base para experimentos de ajuste en tareas donde se requiera un modelo sin sesgo de rechazo, aunque el fine-tuning sobre GGUF requiere conversion previa a safetensors.
- Analisis de sesgos y toxicidad: estudiar que tipo de contenido emerge cuando se eliminan las barreras de seguridad, como insumo para disenar mejores filtros en sistemas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,4 GB para los pesos en formato ternario GGUF; el overhead de contexto y cache KV anade varios GB adicionales segun la longitud de contexto configurada.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en una sola GPU; A100 40/80 GB y H100 para despliegues con contexto largo o batched inference.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 3090, 4090, 5090). En GPUs de 16 GB requeriria offloading parcial a CPU.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF ternario; vLLM y TGI no soportan de forma estandar kernels ternarios, por lo que su uso requeriria validacion previa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-abliterated | ~26,9B | no disponible | Ternaria (GGUF) | Apache 2.0 | Gated en HF |
| Ternary-Bonsai-2-27B (base) | ~26,9B | no disponible | Ternaria (GGUF) | Apache 2.0 | Publico en HF |
| Qwen3-32B (referencia de familia) | 32,8B | no disponible | FP16/BF16, GPTQ, AWQ, GGUF | Apache 2.0 | Publico en HF |

La comparativa con modelos de la misma categoria es limitada porque los modelos ternarios de esta escala son poco comunes; la mayoria de alternativas con cuantizacion agresiva usan 4 bits (Q4_K_M) en lugar de 2 bits ternarios. El modelo base sin abliteration es la referencia mas directa para medir el efecto de la eliminacion de rechazos.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: la abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o toxico sin advertencia. No es apto para despliegues orientados al publico sin una capa externa de moderacion.
- Degradacion por cuantizacion ternaria: la restriccion de pesos a tres valores introduce perdida de precision frente al modelo en FP16; se espera un deterioro en tareas de razonamiento complejo, matematicas y codigo, aunque no se han publicado mediciones concretas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsiblemente elevado en un modelo de 27B con cuantizacion extrema.
- Idiomas no declarados: el repositorio no especifica que idiomas soporta; el rendimiento en castellano es incierto y requiere evaluacion empirica.
- Longitud de contexto desconocida: no se indica la ventana de contexto, lo que impide planificar casos de uso que requieran contextos largos.
- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad y a la integracion en pipelines automatizados.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el operador asume toda la responsabilidad legal sobre el contenido generado, especialmente critico dado el caracter sin censura del modelo.
- Procedencia y mantenimiento: el autor es un usuario individual (distributedcognition) que redistribuye un modelo de terceros (prism-ml); no hay garantias de soporte, actualizaciones ni documentacion tecnica detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/distributedcognition/Ternary-Bonsai-2-27B-abliterated
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
