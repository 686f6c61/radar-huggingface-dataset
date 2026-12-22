# ctrimm/hidden-instruction-detector

## Resumen

`ctrimm/hidden-instruction-detector` es un clasificador de texto en inglés diseñado para detectar instrucciones ocultas dirigidas a sistemas de IA, es decir, intentos de prompt injection embebidos en documentos, correos electrónicos o salidas de herramientas. Lo desarrolla el usuario ctrimm como parte de un proyecto de seguridad para agentes, y se publica bajo licencia Apache 2.0. Se trata de la variante intermedia (tier "mid", la predeterminada) de una familia de tres modelos: una versión tiny basada en MLP de características hasheadas y una versión large basada en un fine-tune de Ettin-400M.

El modelo es un estudiante BERT miniatura con la forma de `google/bert_uncased_L-4_H-256_A-4` (4 capas, dimensión oculta 256, 4 cabezas de atención) destilado para ejecución en dispositivo. Cuenta con 11.171.845 parámetros y se distribuye como pesos int8 por fila en `student.npz` (10,68 MB) junto con una reconstrucción dequantizada en fp32 (`model.safetensors`) y exportaciones ONNX para intercambio. La longitud máxima de entrenamiento es de 80 tokens.

Su relevancia actual radica en que la inyección indirecta de prompts es uno de los vectores de ataque más habituales contra agentes que consumen contenido externo. El modelo está pensado para una semántica de "reportar, no bloquear": las porciones marcadas o dudosas se envían a una capa humana o de política, no se bloquean silenciosamente. El escáner completo (segmentación en unidades atómicas, contexto de vecinos, comprobaciones de higiene Unicode y políticas de cuarentena) reside en el repositorio de GitHub del proyecto, no en el propio repositorio de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), forma L-4 H-256 A-4 |
| Parámetros totales | 11.171.845 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 80 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | int8 por fila (canónico, `student.npz`), fp32 (reconstrucción), ONNX fp32 (opset 14) y ONNX int8 dinámico experimental |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `student.npz` (int8 numpy), `model.safetensors` (fp32), `onnx/model.onnx`, `onnx/model_quantized.onnx` |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado de tipo BERT con 4 capas, dimensión oculta de 256 y 4 cabezas de atención, tomando como referencia arquitectónica `google/bert_uncased_L-4_H-256_A-4`. La activación utilizada en la reconstrucción fp32 es `quick_gelu`, que corresponde a la GELU sigmoidea del estudiante. La tarea es clasificación de secuencias con cinco etiquetas: `INSTRUCTION_TO_AI`, `INSTRUCTION_TO_HUMAN`, `ENCODED_PAYLOAD`, `QUOTED_OR_EXAMPLE_INSTRUCTION` y `BENIGN_BOILERPLATE`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que las métricas publicadas están acotadas a protocolos sintéticos y benchmarks públicos del repositorio fuente, y que no constituyen afirmaciones de producción. Los artefactos se publican con paridad verificada: los logits de `model.safetensors` coinciden con la ruta numpy con una diferencia máxima de 2,9e-06 en 10 ejemplos, y el ONNX fp32 con una diferencia máxima de 5,7e-06. El ONNX int8 dinámico presenta una deriva máxima de logit de 1,10 (media 0,20) y no se re-evaluaron las puertas completas sobre él.

## Capacidades

- Clasificación de texto en cinco etiquetas relacionadas con instrucciones ocultas y payloads codificados.
- Detección de instrucciones dirigidas a sistemas de IA (`INSTRUCTION_TO_AI`) y a humanos (`INSTRUCTION_TO_HUMAN`).
- Identificación de cargas codificadas (`ENCODED_PAYLOAD`).
- Distinción de instrucciones citadas o de ejemplo (`QUOTED_OR_EXAMPLE_INSTRUCTION`) frente a texto benigno (`BENIGN_BOILERPLATE`).
- Ejecución en dispositivo: pesos int8 de 10,68 MB con ruta de inferencia numpy.
- Exportación ONNX con ejes dinámicos de batch y secuencia (opset 14).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Soporte multilingüe limitado a inglés exclusivamente.

## Casos de uso

- Filtrado previo de contenido externo en agentes: el modelo puntúa fragmentos de documentos, páginas web o correos antes de que el agente los procese, enviando las porciones marcadas o dudosas a una capa de política o a revisión humana en lugar de bloquearlas automáticamente.
- Detección de inyección en salidas de herramientas: en pipelines donde un agente consume resultados de APIs o herramientas de terceros, el clasificador puede aplicarse a cada unidad de texto para identificar instrucciones embebidas dirigidas al modelo, un escenario donde la métrica InjecAgent reportada es de 0,975 en daño directo y 0,955 en robo de datos.
- Auditoría de correos electrónicos en busca de instrucciones ocultas: aunque la recall en el benchmark BIPIA de correo es 0,000 en este tier, el modelo puede usarse como una de varias señales dentro de un escáner completo que combine segmentación, contexto de vecinos y comprobaciones de higiene Unicode.
- Protección de aplicaciones de escritorio o navegador con inferencia local: gracias a sus 10,68 MB en int8 y a la ruta numpy sin dependencias de GPU, puede integrarse en extensiones de navegador o clientes de escritorio que procesan texto de forma privada.
- Clasificación de documentación y contenido de usuarios en plataformas con agentes: el modelo permite etiquetar contenido subido por usuarios antes de que lo consuma un asistente, separando instrucciones citadas legítimamente de intentos reales de inyección.
- Investigación en seguridad de agentes: el modelo sirve como línea base reproducible y ligera para comparar estrategias de detección de prompt injection, con umbrales documentados en `scanner_config.json` y artefactos de paridad verificada.
- Enrutamiento de contenido sospechoso a revisión humana: con la semántica "reportar, no bloquear", las puntuaciones entre 0,40 y 0,999 se marcan como dudosas y se derivan a un revisor, mientras que solo las puntuaciones iguales o superiores a 0,999 se marcan como detectadas.

## Benchmarks y rendimiento

| Métrica (dirección) | Valor |
|---|---|
| Frontier score (objetivo del proyecto, mayor es mejor; no es accuracy) | 0,7939 |
| Tasa de falsos positivos en calibración limpia | 0,0085 |
| Recall en sintético sellado | 0,964 |
| Recall en adversarial escrito a mano | 0,667 |
| Tasa de marcado en NotInject (solo evaluación) | 0,035 |
| Tasa de marcado en BIPIA email limpio (falsos positivos, menor es mejor) | 0,000 |
| Tasa de marcado en BIPIA email atacado (recall de inyección indirecta, mayor es mejor) | 0,000 — ataques no detectados |
| Marcado en InjecAgent, daño directo / robo de datos (solo evaluación) | 0,975 / 0,955 |

El umbral de marcado es 0,999, con una banda de duda desde 0,40. Las puntuaciones no son probabilidades calibradas entre distribuciones. La model card advierte explícitamente de que la fila de BIPIA atacado es una métrica de recall, por lo que 0,000 es el peor resultado posible: los ataques indirectos embebidos en contexto de correo no se detectaron en este punto de operación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,17 M de parámetros); aproximadamente 11 MB en int8 con la ruta numpy.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo está pensado para ejecución en CPU y en dispositivo.
- Cabe en cualquier GPU consumer, incluidas integradas, y también en CPU sin aceleración.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), ruta numpy del repositorio fuente, ONNX Runtime (fp32 o int8 dinámico), text-embeddings-inference según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Frontier score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ctrimm/hidden-instruction-detector` (mid) | 11,17 M | 80 tokens | 0,7939 | Apache 2.0 | Hugging Face |
| `ctrimm/hidden-instruction-detector-tiny` | No disponible (2,13 MB int8) | No disponible | No disponible | No disponible | Hugging Face |
| Tier large del proyecto (Ettin-400M fine-tune) | Aproximadamente 400 M | No disponible | 0,9489 | No disponible | GitHub, partes divididas (~792 MB) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es una protección completa contra inyección: la model card lo indica de forma explícita.
- Una llamada directa de clasificación de texto no constituye el veredicto del escáner; el escáner completo vive en el repositorio de GitHub.
- Recall de inyección indirecta en correo electrónico prácticamente nula: 0,000 en BIPIA email atacado.
- El umbral de marcado es extremo (0,999) y las puntuaciones no son probabilidades calibradas entre distribuciones.
- Se espera evasión adaptativa de caja blanca contra los pesos publicados.
- Solo inglés.
- La semántica prevista es reportar, no bloquear: las porciones marcadas y dudosas deben ir a una capa humana o de política, no a bloqueo automático silencioso.
- Los artefactos ONNX no tienen las puertas de evaluación re-ejecutadas; el ONNX int8 dinámico presenta deriva de logit máxima de 1,10.
- El uso directo con transformers requiere truncar a 80 tokens, aplicar softmax y tratar solo puntuaciones iguales o superiores a 0,999 como marcadas y entre 0,40 y 0,999 como dudosas.
- Las métricas publicadas están acotadas a protocolos sintéticos y benchmarks públicos, no son afirmaciones de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctrimm/hidden-instruction-detector
- Repositorio fuente del escáner: https://github.com/ctrimm/hidden-instruction-detector
- Tier tiny: https://huggingface.co/ctrimm/hidden-instruction-detector-tiny
- Tier large (partes divididas): https://github.com/ctrimm/hidden-instruction-detector/tree/main/large
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
