# FrancescoCelino/shroud-2

## Resumen

Shroud 2 es una exportación ONNX del modelo de reconocimiento de entidades nombradas (NER) `fastino/gliner2.5-multi-v1`, publicada por el desarrollador independiente FrancescoCelino. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión orientada a producción que elimina por completo la dependencia de PyTorch y de la librería `transformers`, permitiendo ejecutar la inferencia únicamente con `onnxruntime` y NumPy sobre CPU. Está pensada para detección de información personal identificable (PII) y extracción de entidades en entornos macOS y Windows sin aceleración por GPU.

El modelo conserva el codificador multilingüe de GLiNER 2.5 (basado en `microsoft/mdeberta-v3-base`) cuantizado a INT8 en modo weight-only (W8A32), junto con una cabeza de fronteras de entidades (`boundary_head`) podada y exportada a formato NumPy sin pickle. El resultado es un artefacto de unos 0,3 GB que cabe holgadamente en memoria de un portátil convencional y que mantiene el paradigma zero-shot de GLiNER: las entidades se especifican en tiempo de inferencia mediante etiquetas en lenguaje natural, sin necesidad de reentrenar.

Su relevancia actual radica en el despliegue ligero y multiplataforma de NER y redacción de PII en pipelines locales, con requisitos de memoria muy bajos (por debajo de 1 GB de RSS con `batch_size=1`) y licencia Apache-2.0 que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) + cabeza de fronteras de entidades tipo GLiNER, exportado a ONNX opset 17 |
| Parametros totales | No disponible (el codificador se distribuye cuantizado; la cabeza de fronteras tiene 1.155.394 parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el export usa dimensiones dinamicas `[batch, seq_len]`) |
| Tipos de cuantizacion | INT8 weight-only W8A32 (`MatMulNBits`, bits=8, block_size=32, asimetrico, accuracy_level=1); embeddings de palabra INT8 simetricos por fila; cabeza en FP16 (almacenamiento) con computo FP32 |
| Idiomas soportados | Multilingue; verificado en ingles, italiano, aleman, frances y espanol |
| Licencia | Apache-2.0 (modelo base GLiNER 2.5); codificador mDeBERTa-v3-base bajo MIT |
| Formato de pesos | ONNX (`encoder_w8.onnx` + datos externos `encoder_w8.onnx_data`) y NumPy `.npz` (`boundary_head_fp16.npz`) |

## Arquitectura y entrenamiento

Shroud 2 no introduce entrenamiento propio: hereda los pesos de `fastino/gliner2.5-multi-v1` en el commit `7b005274e82da37dcf1f5fd9d6a2ef413c6a004c`. La arquitectura subyacente es un codificador Transformer mDeBERTa-v3-base (MIT) sobre el que GLiNER 2.5 monta una cabeza de detección de entidades que opera con etiquetas en lenguaje natural, lo que habilita la extracción zero-shot de tipos de entidad definidos por el usuario. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset original en la documentación proporcionada.

La modificación principal de esta ficha es la conversión a ONNX: el codificador se exporta con operaciones dinámicas de batch y longitud de secuencia (opset 17) y se cuantiza con `MatMulNBits` en INT8 asimétrico por bloques de 32, mientras que los embeddings de palabra se almacenan en INT8 simétrico por fila tras la operación `Gather`. La cabeza de fronteras se poda a 70 tensores del pool `shared` y se serializa en `.npz` sin pickle, con almacenamiento FP16 y cómputo FP32. Las cabezas de clasificación, registro y relación no utilizadas se eliminan. El resultado es un artefacto sin dependencia de PyTorch ni de `transformers`.

## Capacidades

- Reconocimiento de entidades nombradas (NER) zero-shot mediante etiquetas en lenguaje natural especificadas en inferencia.
- Detección de información personal identificable (PII) para tareas de redacción y anonimización.
- Clasificación de tokens (`token-classification`) sobre texto multilingüe.
- Soporte multilingüe verificado en inglés, italiano, alemán, francés y español.
- Ejecución en CPU pura a través de `onnxruntime` con `CPUExecutionProvider`, sin GPU.
- Inferencia por fragmentos (chunking) con `batch_size=1` para acotar el uso de memoria.
- No soporta tool calling, function calling, agentes ni modos de razonamiento extendido: es un modelo discriminativo de etiquetado de tokens, no generativo.

## Casos de uso

- Redacción de PII en aplicaciones locales: el modelo detecta nombres, direcciones o identificadores definidos como etiquetas y permite enmascararlos antes de registrar textos, sin enviar datos a servicios externos y con memoria por debajo de 1 GB.
- Cumplimiento de protección de datos en escritorios corporativos: integración en herramientas de ofimática o correo en Windows y macOS para marcar datos personales en documentos antes de compartirlos, aprovechando la ausencia de dependencias pesadas.
- Preprocesado de datasets para entrenamiento: extracción de entidades en corpus multilingües (EN, IT, DE, FR, ES) para anonimizar o estructurar conjuntos de datos antes de usarlos en otros pipelines.
- Enriquecimiento de registros en backend sin GPU: etiquetado de entidades en flujos de ingestión de documentos donde no hay aceleradores disponibles, usando `onnxruntime` sobre CPU y procesando por fragmentos.
- Detección de entidades configurable por dominio: al ser zero-shot, el equipo puede definir etiquetas específicas (por ejemplo, números de contrato o códigos internos) sin reentrenar el modelo.
- Filtrado y moderación de contenido en aplicaciones de escritorio: identificación de menciones a personas u organizaciones en texto libre para aplicar reglas de negocio locales.
- Prototipado rápido de NER multilingüe: validación de ideas con un artefacto de 0,3 GB y licencia Apache-2.0 antes de invertir en un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU (`CPUExecutionProvider`).
- Memoria RAM: el autor indica mantener el RSS pico por debajo de 1,0 GB ejecutando el chunking con `batch_size = 1`.
- GPU recomendadas: no aplica; no se documenta soporte de GPU en esta exportación.
- Cabe en hardware de consumo: sí, en cualquier portátil o equipo de sobremesa convencional con algo más de 1 GB de RAM libre; no requiere GPU.
- Opciones de despliegue: `onnxruntime == 1.32.0` (versión fijada por el autor) junto con `numpy` y `tokenizers`; no se contempla vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shroud 2 (esta ficha) | No disponible (cabeza de 1.155.394) | No disponible | ONNX INT8 + NumPy | Apache-2.0 | Export CPU-only sin PyTorch, multilingüe, NER/PII zero-shot |
| fastino/gliner2.5-multi-v1 | No disponible | No disponible | Pesos originales (formato no detallado) | Apache-2.0 | Modelo base; requiere el stack original de GLiNER |
| microsoft/mdeberta-v3-base | No disponible | No disponible | Safetensors/PyTorch | MIT | Codificador subyacente; no es un modelo NER por sí mismo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado de tokens: no genera texto ni razona de forma multi-paso, por lo que no debe emplearse como asistente conversacional.
- No se han publicado métricas de calidad (F1, precisión, recall) para esta exportación cuantizada; la cuantización INT8 puede degradar ligeramente la precisión respecto al modelo original y conviene validarla en el dominio de uso.
- La cabeza de fronteras está podada y las cabezas de clasificación, registro y relación se han eliminado, de modo que funcionalidades del GLiNER original distintas de la extracción de entidades no están disponibles.
- El soporte multilingüe está verificado solo en cinco idiomas (EN, IT, DE, FR, ES); el comportamiento en otras lenguas no está documentado.
- La versión de `onnxruntime` está fijada a 1.32.0; otras versiones pueden no ser compatibles con el grafo exportado.
- Riesgo de sesgos y alucinaciones heredado del modelo base y de sus datos de entrenamiento, no documentado en la información disponible.
- Licencia Apache-2.0 con componente MIT (mDeBERTa); para uso comercial conviene revisar el fichero `NOTICE` y conservar los avisos de atribución.
- El rendimiento en producción depende del chunking con `batch_size=1`; procesar lotes mayores puede elevar el consumo de memoria por encima del objetivo de 1 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrancescoCelino/shroud-2
- Modelo base GLiNER 2.5: https://huggingface.co/fastino/gliner2.5-multi-v1
- Codificador mDeBERTa-v3-base: https://huggingface.co/microsoft/mdeberta-v3-base
