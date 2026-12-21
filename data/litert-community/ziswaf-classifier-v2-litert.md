# litert-community/ziswaf-classifier-v2-litert

## Resumen

`litert-community/ziswaf-classifier-v2-litert` es la version convertida a LiteRT (formato `.tflite`) de un clasificador multitarea de contabilidad sharia desarrollado por `ridloabelian`. El modelo original parte de un encoder `intfloat/multilingual-e5-small` de 117,5 millones de parametros y predice simultaneamente tres tareas: 10 cuentas de fondos segun las normas PSAK 412/409, 4 direcciones de flujo de caja y una clasificacion binaria de escalado de revision de gobernanza sharia.

La relevancia de esta version radica en su empaquetado para ejecucion en dispositivo (on-device) mediante LiteRT, el runtime de Google para inferencia local (sucesor de TensorFlow Lite). Esto permite integrar el clasificador en aplicaciones moviles Android de Nazhir Wakaf y LAZ (instituciones de gestion de zakat) sin conexion a red ni envio de datos a servidores, lo que encaja con los requisitos de privacidad y operacion offline de este tipo de entidades.

El repositorio ocupa 0,7 GB e incluye tres variantes de cuantizacion (FP32, weight-only INT8 y dynamic INT8) con metricas de paridad verificadas frente a PyTorch FP32 y ONNX INT8. La licencia es MIT y los idiomas declarados son indonesio, ingles y arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (base: `intfloat/multilingual-e5-small`) |
| Parametros totales | 117,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens (longitud de secuencia usada en la conversion) |
| Tipos de cuantizacion | FP32, weight-only INT8, dynamic INT8 |
| Idiomas soportados | indonesio (id), ingles (en), arabe (ar) |
| Licencia | MIT |
| Formato de pesos | LiteRT `.tflite` (variantes fp32, wo_int8, dyn_int8) |

## Arquitectura y entrenamiento

El modelo es un clasificador multitarea basado en un encoder transformer `intfloat/multilingual-e5-small` de 117,5 M de parametros. Sobre ese backbone se anaden cabeceras de clasificacion para tres tareas: clasificacion de 10 cuentas de fondos conforme a PSAK 412/409, clasificacion de 4 direcciones de flujo de caja y una tarea binaria de escalado de revision de gobernanza sharia.

El entrenamiento se realizo sobre datos sinteticos y estandares publicos indonesios de ZISWAF (`ridloabelian/indonesian-ziswaf-standards`), segun la model card libres de informacion personal identificable (PII). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta version es la conversion a LiteRT mediante `litert-torch` y `ai-edge-quantizer`, con verificacion de paridad numerica frente al modelo original: coseno minimo de 1,0 frente a PyTorch FP32 en la variante FP32, y valores superiores a 0,99 en las variantes cuantizadas frente a ONNX INT8.

## Capacidades

- Clasificacion de texto multitarea: 10 cuentas de fondos PSAK 412/409, 4 direcciones de flujo de caja y revision binaria de escalado de gobernanza sharia.
- Clasificacion multilingue en indonesio, ingles y arabe (Macro F1 de 1,0000 en la evaluacion multilingue de 10 clases).
- Ejecucion on-device en Android mediante LiteRT, sin dependencia de servidor.
- Robustez ante ruido: Macro F1 de 0,9838 en mutaciones ruidosas de banco.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision: es un clasificador puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion automatica de transacciones en aplicaciones de Nazhir Wakaf: la app envia el texto de la transaccion al `.tflite` local y obtiene la cuenta PSAK 412/409 correspondiente sin conexion, gracias a la inferencia on-device de LiteRT.
- Registro de flujo de caja en LAZ: el modelo determina la direccion de flujo (4 clases) de cada movimiento, permitiendo conciliacion contable en tiempo real en dispositivos Android de campo.
- Revision de gobernanza sharia: la salida binaria de escalado permite marcar transacciones que requieren revision humana por parte del comite sharia, con F1 de 1,0000 en la evaluacion publicada.
- Operacion offline en zonas de baja conectividad: al ejecutarse en el dispositivo con LiteRT, el clasificador funciona sin red, adecuado para recaudacion de zakat en areas rurales.
- Cumplimiento de privacidad: al no enviar datos a servidores, el modelo evita exponer informacion financiera de donantes, alineado con la ausencia de PII en los datos de entrenamiento.
- Integracion en pipelines de auditoria: las tres salidas permiten generar etiquetas estructuradas para revision contable posterior, con latencias de 96 a 835 ms segun la variante.

## Benchmarks y rendimiento

Metricas de evaluacion publicadas en la model card (upstream):

| Metrica | Valor |
|---|---|
| Zero-shot held-out 80, Macro F1 | 0,9875 |
| Mutaciones ruidosas de banco, 10 clases, Macro F1 | 0,9838 |
| Multilingue ID/EN/AR, 10 clases, Macro F1 | 1,0000 |
| Revision de escalado sharia y gobernanza, F1 | 1,0000 |

Paridad y latencia de las variantes LiteRT (CPU, seq=160):

| Variante | Tamano (MB) | Latencia CPU | Coseno min vs PyTorch FP32 | Coseno min vs ONNX INT8 |
|---|---:|---:|---:|---:|
| FP32 | 448,519 | 115,59 ms | 1,0 | 0,99358 |
| Weight-only INT8 | 116,45 | 834,74 ms | 0,999956 | 0,993241 |
| Dynamic INT8 | 116,384 | 96,24 ms | 0,999819 | 0,99248 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un clasificador de dominio especifico.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia on-device; el tamano en disco es de 448,5 MB (FP32) o 116,4 MB (INT8).
- GPU recomendadas: no disponible; el modelo esta orientado a CPU en dispositivos moviles Android mediante LiteRT.
- Cabe en cualquier dispositivo Android moderno: la variante dynamic INT8 ocupa 116,4 MB y tarda 96,24 ms por inferencia en CPU con secuencia de 160 tokens.
- Opciones de despliegue: LiteRT (`.tflite`) en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: 96,24 ms (dynamic INT8), 115,59 ms (FP32) y 834,74 ms (weight-only INT8) por inferencia en CPU con seq=160. La variante weight-only INT8 es notablemente mas lenta que dynamic INT8 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ziswaf-classifier-v2-litert (este) | 117,5 M | 160 tokens | Clasificacion contable sharia multitarea | MIT | LiteRT `.tflite` |
| ridloabelian/ziswaf-classifier-v2-onnx | 117,5 M | no disponible | Igual (modelo base) | no disponible | ONNX |
| intfloat/multilingual-e5-small | 117,5 M | no disponible | Embeddings multilingues | MIT | safetensors |

No se dispone de otros clasificadores LiteRT equivalentes de dominio ZISWAF en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica cuentas PSAK 412/409, direcciones de flujo y escalado de gobernanza; no es un modelo de proposito general.
- Longitud de contexto limitada a 160 tokens en la conversion, lo que restringe textos largos.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de clasificacion erronea en entradas fuera de distribucion.
- Los datos de entrenamiento son sinteticos y estandares publicos indonesios; el rendimiento fuera del contexto regulatorio indonesio no esta validado.
- La evaluacion multilingue reporta F1 de 1,0000, cifra que conviene tratar con cautela por posible sobreajuste al conjunto de evaluacion.
- La variante weight-only INT8 es mas lenta que FP32 y dynamic INT8 en CPU (834,74 ms), por lo que no es recomendable para despliegue en movil.
- Uso comercial permitido por licencia MIT, pero la idoneidad regulatoria del modelo para decisiones contables reales debe validarse con revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/ziswaf-classifier-v2-litert
- Modelo base ONNX: https://huggingface.co/ridloabelian/ziswaf-classifier-v2-onnx
- Dataset de referencia: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- Repositorio LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM Overview: https://developers.google.com/edge/litert-lm/overview
- LiteRT Community en Hugging Face: https://huggingface.co/litert-community
