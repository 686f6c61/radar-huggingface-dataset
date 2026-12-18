# billytesterman/d1-3B-dcide-ONNX

## Resumen

d1-3B-dcide-ONNX es una exportación a ONNX del modelo LiquidAI/d1-3B (revisión `05b80faf55536582ad5ffb2da7456f6a653acf71`), realizada por el usuario billytesterman para el runtime dcide. Se trata de un modelo de decisión ("decision model", estilo system-one) construido sobre LFM2.5-VL-3B que responde preguntas tipadas (sí/no con `noul`, `choice`, `score`) sobre texto, JSON e imágenes en un único forward pass, sin generar tokens: la respuesta es un softmax sobre los tokens de opción en la posición de respuesta.

La relevancia práctica de esta exportación es la eficiencia: al eliminar la generación autoregresiva, el coste de inferencia se reduce a una pasada del decoder y una del codificador de visión. El repositorio incluye grafos cuantizados (q4/q4f16 para el decoder, q8 para el encoder de visión SigLIP2 y su proyector) y un grafo de decoder que permite empaquetar varias preguntas tras un mismo estado en una sola pasada, con paridad verificada frente al runner original en PyTorch float32.

El modelo base está licenciado bajo LFM Open License v1.0, con umbral de uso comercial, y esta exportación se declara como obra derivada sin reentrenamiento de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM2.5-VL-3B) con encoder de visión SigLIP2 y proyector; grafo de decisión system-one |
| Parametros totales | 3B (según nombre del modelo base; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decoder q4 (MLP gate/up en 4 bits, resto de MatMul, LM head y embeddings en 8 bits, MatMulNBits/GatherBlockQuantized con bloque 32); decoder q4f16 con activaciones float16; vision encoder q8 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`), con umbral de uso comercial |
| Formato de pesos | ONNX (`decoder_q4.onnx`, `decoder_q4f16.onnx`, `vision_encoder_q8.onnx` con ficheros `_data` asociados) |

## Arquitectura y entrenamiento

El modelo base d1-3B es un modelo de decisión sobre LFM2.5-VL-3B: en lugar de generar texto token a token, recibe un estado (texto, JSON o imagen) y una o varias preguntas tipadas, y devuelve la distribución softmax sobre los tokens de opción en las posiciones de respuesta (`slot_positions`). El grafo del decoder acepta `input_ids`, `attention_mask`, `question_ids` (con -1 en el estado y k en la k-ésima pregunta empaquetada), `image_features` (filas float de dimensión 2048, una por token `<image>`) y `slot_positions`, y produce `logits` de forma `[S, 128000]`. Las posiciones se calculan dentro del grafo y las convoluciones cortas continúan desde los últimos tokens del estado, de modo que cada pregunta empaquetada obtiene los mismos logits que obtendría por separado.

El codificador de visión es SigLIP2 más el proyector, en cuantización 8 bits, tomado de la conversión de onnx-community. Procesa una tesela de imagen por llamada (`pixel_values [1, P, 768]`, `pixel_attention_mask [1, P]`, `spatial_shapes [1, 2]`) y las teselas se construyen igual que con el `Lfm2VlImageProcessor` de transformers. No se han publicado en la información disponible datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones de entrenamiento del modelo base. La exportación no reentrena pesos: solo cambia el grafo del decoder, cuantiza y añade claves `d1_` a `config.json`.

## Capacidades

- Respuesta a preguntas tipadas sobre texto, JSON e imágenes en un solo forward pass: `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación).
- Empaquetado de varias preguntas tras un mismo estado en una única pasada, con posiciones y convoluciones cortas calculadas por pregunta.
- Procesamiento de imágenes por teselas (una tesela por llamada al encoder de visión) más miniatura, según el esquema de `Lfm2VlImageProcessor`.
- Soporte de JSON con hasta 30 opciones en los casos de paridad documentados.
- Inferencia en CPU, CUDA y WebGPU a través del runtime dcide (`dcide --model d1-3B`).
- No genera texto libre: la salida son logits sobre tokens de opción, no una secuencia generada.
- Soporte de tool calling, agentes, razonamiento multi-paso, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de texto en producción: el modelo evalúa una pregunta `choice` sobre un texto de entrada y devuelve la distribución sobre las opciones en una sola pasada, lo que permite clasificar tickets, correos o reseñas con latencia de un forward pass en lugar de una generación completa.
- Enrutamiento y filtrado de JSON: con preguntas `noul` o `choice` sobre documentos JSON (hasta 30 opciones en los casos de paridad), se puede decidir si un registro cumple una condición o a qué categoría pertenece sin generar texto.
- Verificación visual binaria: preguntas `noul` sobre imágenes procesadas por teselas permiten comprobar presencia de objetos, cumplimiento de requisitos visuales o validez de capturas en pipelines de control de calidad.
- Puntuación de candidatos: la modalidad `score` sirve para ordenar respuestas, documentos o imágenes según un criterio, integrándose como etapa de reranking en un pipeline de búsqueda o recomendación.
- Despliegue en navegador o en equipos sin GPU: el grafo q4 con el runtime dcide sobre WebGPU o CPU permite ejecutar el modelo de decisión en cliente, útil para moderación o clasificación local sin enviar datos a un servidor.
- Evaluación por lotes de preguntas sobre un mismo estado: al empaquetar varias preguntas tras un estado común en una sola pasada, se pueden aplicar múltiples criterios (varias preguntas `noul` y `choice`) a un mismo documento o imagen con un coste de decoder compartido.
- Servicio de decisión en CUDA: el grafo q4f16 con activaciones float16 está pensado para CUDA, adecuado para servir clasificación multimodal de baja latencia en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo documenta pruebas de paridad entre el `system_one` de d1-3B en PyTorch float32 y los grafos q4 exportados, sobre 9 preguntas:

| Caso | Diferencia máxima de probabilidad | Respuestas cambiadas |
|---|---|---|
| Texto y JSON (6 preguntas) | 0,024 | 0 |
| Imagen leída entera (2 preguntas) | 0,003 | 0 |
| Imagen en teselas (1 pregunta) | 0,078 | 0 |

Además, antes de la exportación, las log-probabilidades del módulo exportado coincidían con el runner de árbol de d1-3B con un error de 6e-6, y el constructor de prompts y el teselado en Go de dcide reproducen exactamente los token ids y los píxeles de tesela de la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: decoder q4 2,6 GB; decoder q4f16 2,0 GB; vision encoder q8 0,5 GB. El total del repositorio es de 5,4 GB, pero la inferencia usa un decoder y el encoder de visión.
- GPU recomendadas: el grafo q4f16 está destinado a CUDA; el grafo q4 sirve para CPU y WebGPU. No se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño de pesos (2,0-2,6 GB de decoder más 0,5 GB de encoder), aunque no se documentan GPUs concretas probadas.
- Opciones de despliegue: runtime dcide en CPU, CUDA y WebGPU (`dcide --model d1-3B`); los ficheros son ONNX estándar, por lo que son compatibles con runtimes ONNX, aunque la información solo documenta dcide.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| billytesterman/d1-3B-dcide-ONNX | 3B | No disponible | ONNX (q4/q4f16/q8) | LFM Open License v1.0 | Exportación para dcide, modelo de decisión |
| LiquidAI/d1-3B | 3B | No disponible | Pesos originales (no disponible el detalle) | LFM Open License v1.0 | Modelo base, runner `system_one` en PyTorch |
| LiquidAI/d1-2B-ONNX | 2B | No disponible | ONNX | LFM Open License v1.0 (según modelo base) | Exportación oficial de LiquidAI del modelo de 2B; referencia de layout y cuantización |
| onnx-community/d1-3B-ONNX | 3B | No disponible | ONNX | Según modelo base | Conversión de onnx-community; de aquí procede el vision encoder q8 |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce logits sobre tokens de opción; no sirve para generación de texto libre ni conversación abierta.
- La cuantización introduce desviaciones frente a float32: hasta 0,078 de diferencia máxima de probabilidad en el caso de imagen en teselas, sin cambios de respuesta en los 9 casos de paridad documentados, pero sin garantía fuera de esos casos.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero la distribución sobre opciones puede ser errónea o poco calibrada; no se documentan métricas de calibración.
- Limitaciones de contexto e idioma: no disponibles; el modelo no declara idiomas soportados.
- Restricciones de licencia: LFM Open License v1.0 con umbral de uso comercial; es una obra derivada de Liquid AI, Inc. y no está afiliada a Liquid AI.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es una exportación de terceros, no oficial, por lo que la validación en producción corre a cargo del usuario.
- El grafo de decoder espera el layout específico de dcide (`question_ids`, `slot_positions`, `image_features` de dimensión 2048); no es un ONNX estándar de transformers sin adaptación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billytesterman/d1-3B-dcide-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Exportación oficial de referencia: https://huggingface.co/LiquidAI/d1-2B-ONNX
- Conversión de onnx-community: https://huggingface.co/onnx-community/d1-3B-ONNX
- Runtime dcide: https://github.com/xen0bit/dcide
