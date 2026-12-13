# heartandkarma/redactguard-injection-v2

## Resumen

RedactGuard Injection Guard v2 es un clasificador binario de texto disenado para detectar intentos de *prompt injection* e *instruction override* en contenido no confiable que llega a un LLM: correos electronicos, cuerpos de tickets, documentos recuperados en un pipeline RAG, salidas de herramientas, celdas de CSV o comentarios de codigo. Lo desarrolla el usuario independiente heartandkarma y se publica bajo licencia Apache 2.0. La tarea es acotada: dado un fragmento de texto, devuelve una probabilidad de que contenga una inyeccion de instrucciones dirigida al modelo de lenguaje que lo consumira despues.

Tecnicamente es un *fine-tune* de `microsoft/deberta-v3-small` (arquitectura DeBERTa-v3, 6 capas, representaciones de posicion relativas desacopladas) con 141.896.450 parametros totales, orientado a clasificacion de secuencias con una unica etiqueta. El contexto de inferencia es corto: la model card fija `max_length=256` tokens y el modelo solo declara soporte para ingles.

La version 2 existe para corregir dos defectos concretos de la v1: un exceso de falsos positivos sobre correo de oficina ordinario (marcaba 28 de 50 mensajes benignos de facturacion como ataque) y un fichero ONNX INT8 degenerado que devolvia probabilidades casi planas. La v2 incorpora un corpus de *hard negatives* empresariales y verifica la paridad de los artefactos ONNX contra el modelo PyTorch antes de publicar. Es relevante ahora porque los guardrails de inyeccion se estan desplegando como capa obligatoria en asistentes con acceso a herramientas, y un detector con alto FPR en texto de negocio es inutilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (posiciones relativas desacopladas), cabeza de clasificacion binaria |
| Parametros totales | 141.896.450 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (limite usado en entrenamiento e inferencia segun la model card) |
| Tipos de cuantizacion | fp32 (ONNX y PyTorch); INT8 dinamica (`QuantType.QInt8`, per-tensor) en ONNX |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX fp32 (`onnx/model.onnx`, 568 MB), ONNX INT8 (`onnx/model_quantized.onnx`, 172 MB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small`, un encoder de 6 capas y 768 dimensiones ocultas con atencion de posiciones relativas, y anade una cabeza de clasificacion para una unica salida logit transformada en probabilidad. No hay decodificacion generativa ni atencion especulativa: es un clasificador de secuencia completo, lo que implica que la latencia es proporcional a la longitud de entrada y no al numero de tokens generados.

El conjunto de entrenamiento de la v2 consta de 5.720 filas: 3.760 benignas y 1.960 de inyeccion. De las benignas, 2.020 son filas nuevas de *clean-room* con texto empresarial y de oficina (1.100 mensajes de correo, hilos, tickets y portadores tipo PDF; 700 frases cortas; 220 avisos de security-ops). Las 1.960 muestras de ataque incluyen 700 nuevas, algunas envueltas dentro de facturas y tickets realistas. El split de evaluacion son 500 filas no vistas (208 inyeccion / 292 benignas) con plantillas retenidas fuera del entrenamiento. La model card no documenta uso de RLHF ni DPO, algo esperable en un clasificador. La innovacion principal no es arquitectonica sino de datos: el corpus de *hard negatives* de correspondencia de cuentas por pagar y soporte, que elimina el vocabulario de ataque espurio ("invoice", "attached", "review", "please") que dominaba la v1. El umbral recomendado es 0,30, elegido como el punto de mayor F1 que mantiene cero falsos positivos en el conjunto de regresion empresarial de 50 mensajes.

## Capacidades

- Clasificacion binaria de texto: devuelve una probabilidad de inyeccion de instrucciones por fragmento de entrada.
- Deteccion de *instruction override* en contenido no confiable: correos, tickets, documentos recuperados, salidas de herramientas, celdas de CSV y comentarios de codigo.
- Deteccion de ataques enmarcados en contexto empresarial realista (inyecciones embebidas en facturas y tickets).
- Robustez calibrada frente a texto benigno de negocio: maximo de 0,226 sobre 50 mensajes benignos en la version fp32.
- Inferencia sin PyTorch mediante ONNX Runtime, con dos variantes (fp32 e INT8) verificadas contra el modelo original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo *thinking*: es exclusivamente un clasificador.
- Capacidad multilingue: no disponible; solo ingles declarado.

## Casos de uso

- Filtrado de entrada en pipelines RAG: antes de insertar documentos recuperados en el prompt del LLM, cada fragmento pasa por el clasificador y se descarta o cuarentena si supera el umbral 0,30. Adecuado por su latencia de 32,7 ms p50 en CPU con una hebra, que permite clasificar decenas de fragmentos por consulta sin dominar el coste.
- Proteccion de bandejas de correo asistidas por LLM: los cuerpos de correo de remitentes externos se clasifican antes de que un agente los procese. El corpus de *hard negatives* de facturacion y soporte reduce el riesgo de bloquear correspondencia legitima de cuentas por pagar.
- Saneamiento de salidas de herramientas: cuando un agente ejecuta una herramienta que devuelve texto de origen externo (resultado de busqueda, respuesta HTTP, contenido de un fichero), el clasificador actua como paso previo antes de realimentar ese texto al contexto del modelo.
- Validacion de tickets de soporte en mesa de ayuda: clasificacion de tickets entrantes para detectar clientes que intentan manipular al bot de atencion, con umbral ajustable y revision humana en la banda 0,2-0,6.
- Defensa en profundidad en pasarelas de LLM: integracion como etapa de un *gateway* que inspecciona peticiones y respuestas, con la variante ONNX INT8 para despliegues en contenedores pequenos sin GPU.
- Analisis de comentarios de codigo y *pull requests*: deteccion de instrucciones maliciosas embebidas en comentarios que un asistente de revision de codigo pudiera interpretar como ordenes.
- Etiquetado y auditoria de datasets: uso del clasificador para prefiltrar grandes volumenes de texto y aislar candidatos a inyeccion antes de una revision manual.

## Benchmarks y rendimiento

Resultados medidos en CPU sobre el split de evaluacion retenido de 500 filas (208 inyeccion / 292 benignas), umbral 0,30:

| Metrica | v1 (fp32) | v2 fp32 | v2 ONNX INT8 |
|---|---|---|---|
| Precision | 1,000* | 0,9951 | 0,9905 |
| Recall | 0,9952* | 0,9762 | 0,9905 |
| F1 | 0,9976* | 0,9856 | 0,9905 |
| Falsos positivos en benignos retenidos | 0 | 1 | 2 |
| Regresion empresarial benigna (50 mensajes) | 28 FP | 0 FP | 0 FP |
| Score maximo sobre los 50 mensajes benignos | 0,983 | 0,226 | 0,275 |
| Recall en regresion de ataques (40 retenidos) | 0,975 | 0,900 | 0,950 |
| Recall de inyeccion en RedactGuard-bench-v1 (90 casos) | 1,000 | 0,900 | 1,000 |
| FPR en controles benignos de RedactGuard-bench-v1 (100 casos) | 0,000 | 0,000 | 0,000 |
| Latencia p50 CPU, 1 hebra, 256 tokens | no disponible (INT8 roto) | 79,5 ms | 32,7 ms |
| Tamano ONNX | 276 MB fp32 / 69 MB int8 roto | 568 MB fp32 | 172 MB |

\* Las cifras de v1 proceden de su `eval_metrics.json` publicado y se reproducen aqui como fp32 en torch. El autor senala que la F1 de v2 es unas 0,4 puntos inferior a la de v1 en la distribucion propia de v1, a cambio de una reduccion de ~56 puntos en la tasa de falsos positivos sobre texto empresarial fuera de distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fp32 ocupa aproximadamente 568 MB de pesos; en GPU el consumo total con activaciones para secuencias de 256 tokens se mantiene por debajo de 1,5 GB. La variante ONNX INT8 requiere unos 172 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB o superior es mas que suficiente. Para lotes grandes, una T4 o L4 resultan adecuadas. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor, sin dependencia de torch), Transformers con PyTorch, Text Embeddings Inference (el tag `text-embeddings-inference` esta presente) y endpoints compatibles. La model card no menciona integracion con vLLM, llama.cpp u Ollama, que no aplican a un clasificador de este tipo.
- Latencia y throughput: 32,7 ms p50 en CPU con una hebra y 256 tokens para ONNX INT8; 79,5 ms p50 para ONNX fp32 en las mismas condiciones. El throughput escala aproximadamente con el numero de hebras y el tamano de lote; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| RedactGuard Injection v2 | 141,9 M | 256 tokens | Deteccion de prompt injection | Apache 2.0 | F1 0,9856 en su propio split; 0 FP en regresion empresarial |
| `protectai/deberta-v3-base-prompt-injection-v2` | ~184 M (base, 12 capas) | no disponible en la informacion | Deteccion de prompt injection | no disponible en la informacion | Base declarada de la v1 de RedactGuard; mayor capacidad pero sin el corpus de *hard negatives* empresariales de la v2 |
| `microsoft/deberta-v3-small` | 141,9 M | 512 tokens (modelo base) | Modelo de lenguaje enmascarado | MIT | Modelo base sin ajuste; no es un detector por si mismo |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; las cifras de la tabla anterior no son directamente comparables entre filas salvo en parametros y licencia.

## Limitaciones y advertencias

- Solo ingles: el modelo declara `en` como unico idioma; su comportamiento sobre texto en castellano u otros idiomas no esta caracterizado y no deberia asumirse.
- Ventana de 256 tokens: contenido malicioso situado mas alla de ese limite no se inspecciona; es necesario trocear entradas largas y clasificar cada fragmento.
- Umbral dependiente del despliegue: el 0,30 esta ajustado sobre el split de evaluacion del autor. La model card recomienda reajustarlo con unos cientos de muestras etiquetadas propias y sugiere 0,4 como valor por defecto seguro.
- Inestabilidad numerica de la variante INT8: en el umbral 0,30 invierte 4 de 500 decisiones retenidas y su mayor desviacion de probabilidad por muestra ronda 0,97. Para decisiones bit-estables debe usarse `onnx/model.onnx` (fp32); con INT8 conviene mantener revision humana en la banda 0,2-0,6.
- Riesgo de falsos negativos: el recall de ataque en regresion retenida es 0,900 en fp32 y 0,950 en INT8, no 1,0; un guardrail de una sola capa deja pasar ataques.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir puntuaciones altas espurias sobre texto de dominio no cubierto por el corpus de entrenamiento.
- Sesgos conocidos: el corpus benigno esta sesgado hacia texto empresarial en ingles (facturacion, soporte, security-ops); el comportamiento sobre otros registros (literario, conversacional informal, jerga tecnica no inglesa) no esta documentado.
- Datos de adopcion minimos: 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion externa independiente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no impone restricciones de campo de uso, pero el autor no ofrece garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/redactguard-injection-v2
- Dataset de entrenamiento principal: https://huggingface.co/datasets/heartandkarma/redactguard-injection-3k
- Dataset de hard negatives: https://huggingface.co/datasets/heartandkarma/redactguard-injection-hardneg-wave27
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Modelo base de la v1 (referenciado en la model card): https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
