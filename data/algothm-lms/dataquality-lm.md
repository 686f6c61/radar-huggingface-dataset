# Algothm-LMs/Dataquality-lm

## Resumen

Dataquality-lm es un adaptador LoRA (QLoRA) desarrollado por Algothm-LMs que se monta sobre el modelo base Qwen2.5-3B en cuantización de 4 bits (unsloth/Qwen2.5-3B-bnb-4bit). Su funcion no es la generacion de texto libre, sino la extraccion de evidencia estructurada a partir de notas de citas y visitas comerciales: a partir de una nota, el modelo devuelve un JSON con un campo `type` (sales, sample, payment, complaint, failed, empty) y un campo `items` con los campos de reunion relevantes (who, topic, qty, price, outcome, next, when). La puntuacion de calidad de la nota se deriva despues mediante una rubrica Python externa, no la produce el modelo directamente.

El modelo es relevante dentro de un nicho muy concreto: pipelines de control de calidad de datos comerciales, donde se necesita convertir texto libre y desordenado (notas de visitas de comerciales) en registros estructurados y auditables. Al ser un adaptador de rango 16 sobre un modelo de 3B, el coste computacional es bajo y puede ejecutarse en GPU de consumo, lo que facilita su despliegue en entornos de back-office.

El repositorio (0.1 GB) contiene unicamente los pesos del adaptador y los ficheros del tokenizer; el modelo base se descarga por separado. La model card advierte explicitamente de que las metricas reportadas son de validacion y no han sido verificadas de forma independiente, y de que la puntuacion 7/8 corresponde a visitas fallidas y la 9 a notas sin contenido de negocio, por lo que no deben interpretarse como una escala de calidad uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen2 |
| Parametros totales | 3B (modelo base Qwen2.5-3B); adaptador de rango 16, alpha 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq_length configurado en la carga) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | en, hi |
| Licencia | no disponible (remite a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth QLoRA sobre Qwen2.5-3B cuantizado en 4 bits, con rango 16 y alpha 16. La tarea esta formulada como extraccion de informacion con salida JSON estricta: exactamente dos claves (`type` e `items`), con evidencia copiada literalmente de la nota de entrada y un maximo de 12 palabras por item. Los campos comunes de reunion son who, topic, qty, price, outcome, next y when; las visitas fallidas usan reason, next y when, y las notas vacias no llevan items. Los valores ausentes se marcan con `-` y los no aplicables con `n/a` segun la rubrica.

El entrenamiento emplea una instruccion de extraccion completa y una plantilla de prompt concreta (bloques `### Instruction:`, `### Input:` y `### Response:`), y la model card subraya que un prompt de chat generico no es equivalente. El repositorio incluye en el directorio `inference/` la instruccion de entrenamiento, la plantilla exacta, el parser del esquema y la rubrica, necesarios para reproducir el flujo de extraccion y puntuacion. No se publican el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO. No se incluyen notas de clientes ni datasets en el repositorio.

## Capacidades

- Extraccion de informacion estructurada desde notas de citas y visitas comerciales en formato JSON con esquema fijo.
- Clasificacion del tipo de nota: sales, sample, payment, complaint, failed o empty.
- Copia literal de evidencia del texto de entrada (maximo 12 palabras por item) para facilitar la auditoria.
- Manejo de campos de reunion (who, topic, qty, price, outcome, next, when) y de visitas fallidas (reason, next, when).
- Soporte de notas vacias o sin contenido de negocio.
- Capacidades multilingues limitadas a ingles y hindi segun los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Control de calidad de notas comerciales: el modelo extrae la evidencia estructurada de cada nota y una rubrica Python externa calcula la puntuacion de completitud; encaja en un pipeline batch de back-office sobre el CRM.
- Auditoria de visitas fallidas: clasifica las notas como `failed` y extrae reason, next y when, lo que permite medir motivos de visita no realizada y planificar seguimiento.
- Enriquecimiento de CRM: convierte texto libre de comerciales en campos estructurados (producto, cantidad, precio, resultado) para alimentar dashboards y sistemas de reporting.
- Deteccion de notas incompletas: al comparar la evidencia extraida con la rubrica, se identifican visitas con documentacion deficiente y se prioriza la revision humana.
- Clasificacion de interacciones: separa ventas, muestras, pagos y quejas para enrutar cada registro al flujo interno correspondiente.
- Despliegue en GPU de consumo: al ser un adaptador sobre un modelo de 3B en 4 bits, puede ejecutarse en estaciones de trabajo modestas para procesar volumenes medios de notas sin depender de infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 400 notas reales de validacion, con parseo JSON y validacion de evidencia. Son resultados de validacion, no verificados de forma independiente:

| Metrica | Resultado |
|---|---:|
| Puntuacion dentro de 1 punto | 82,75% |
| Puntuacion dentro de 2 puntos | 89,75% |
| Precision del tipo de nota | 87,00% |
| Extracciones validas | 92,00% (368/400) |
| Extracciones invalidas | 32/400 |
| MAE con salidas invalidas penalizadas como 9 | 1,2025 |

Los errores mas frecuentes son evidencia omitida, citas parafraseadas en lugar de copiadas, citas demasiado largas y visitas fallidas clasificadas como reuniones completadas. Las puntuaciones 0 y 6 tienen pocos ejemplos de validacion.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en 4 bits ocupa aproximadamente 2-3 GB; con el adaptador y el contexto de 4096 tokens, el consumo total se situa en torno a 4-6 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; se ha disenado para entornos Unsloth con CUDA.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: la model card indica cargar con `FastLanguageModel.from_pretrained` de Unsloth en un entorno CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dataquality-lm (este) | 3B + LoRA r16 | 4096 | Extraccion JSON de notas comerciales | no disponible | Hugging Face, 57 descargas |
| Qwen2.5-3B (base) | 3B | 32K (segun Qwen2.5) | Generacion general | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| Adaptadores LoRA de extraccion de informacion sobre modelos 3B | variable | variable | Extraccion de entidades/campos | variable | Hugging Face |

La comparacion con alternativas genericas es limitada porque este adaptador esta especializado en un esquema y una rubrica concretos; no se dispone de benchmarks publicados de modelos comparables en esta tarea especifica.

## Limitaciones y advertencias

- Las metricas son de validacion y no han sido verificadas de forma independiente; no deben tratarse como resultados de test.
- La puntuacion es una medida de completitud de la nota derivada de una rubrica, no una prediccion de exito comercial ni de rendimiento de empleados.
- Las puntuaciones 7/8 (visitas fallidas) y 9 (sin contenido de negocio) deben tratarse como casos distintos, no como una escala uniforme.
- Riesgo de errores en evidencia: omision, parafraseo en lugar de copia literal, citas demasiado largas y confusion entre visita fallida y reunion completada.
- Las puntuaciones 0 y 6 tienen pocos ejemplos de validacion, por lo que su fiabilidad es menor.
- Se recomienda revision humana para evidencia invalida y casos de visitas fallidas.
- Idiomas soportados limitados a ingles y hindi; no se garantiza comportamiento en castellano.
- Licencia no disponible: hay que consultar la licencia y terminos del modelo base; la subida no concede derechos adicionales ni anula restricciones upstream.
- Requiere la instruccion de extraccion completa y la plantilla exacta de entrenamiento; un prompt de chat generico no es equivalente.
- No se incluyen notas de clientes ni datasets en el repositorio, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Algothm-LMs/Dataquality-lm
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-3B
