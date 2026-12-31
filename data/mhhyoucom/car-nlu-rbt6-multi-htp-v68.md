# mhhyoucom/car-nlu-rbt6-multi-htp-v68

## Resumen
`mhhyoucom/car-nlu-rbt6-multi-htp-v68` es un modelo de compresión del lenguaje natural (NLU) en chino para asistentes de voz en vehículo, desarrollado por 李一航 (Jason) Li, Yihang (`@mhhyoucom`). Resuelve un problema concreto: la detección simultánea de múltiples intenciones y el etiquetado de slots en una sola pasada, de modo que una única frase del conductor pueda activar a la vez navegación, ventanilla y música.

Se construye sobre el backbone `hfl/rbt6`, un RoBERTa chino de 6 capas y 59,76 millones de parámetros, al que se añaden dos cabezas: una cabeza de intención con activación sigmoide (clasificación multi-etiqueta sobre 8 intenciones) y una cabeza de slots a nivel de token con 17 etiquetas BIO. La longitud de entrada es de 64 caracteres, tokenizados a nivel de carácter.

Su relevancia radica en el despliegue: el modelo se exporta a ONNX estático, se cuantiza a W8A16 (pesos INT8, activaciones INT16) con QAIRT/QNN 2.44 y se compila para la NPU Qualcomm Hexagon HTP v68, generando un contexto de 72,5 MiB (76,0 MB). Según el autor, la inferencia en dispositivo promedia 2,87 ms por enunciado en Snapdragon 888.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (BertModel de 6 capas, hidden 768, 12 cabezas, intermediate 3072, vocab 21.128) con cabeza de intención CLS y cabeza de slots por token |
| Parametros totales | 59.759.641 (~59,76 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 caracteres de entrada en ONNX estático / HTP (forma `[1, 64]`); `max_position_embeddings` del backbone: 512 |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones INT16) vía QAIRT/QNN 2.44; incluye además ONNX estático en FP32 y pesos PyTorch en safetensors |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX estático FP32, contexto HTP v68 W8A16 (binario QNN) y librería de modelo QNN aarch64 |

## Arquitectura y entrenamiento
La arquitectura parte de `hfl/rbt6`: un RoBERTa chino de 6 capas, 768 de dimensión oculta, 12 cabezas de atención, 3.072 de dimensión intermedia y vocabulario de 21.128 tokens. La tokenización es a nivel de carácter (`BertTokenizerFast` con `is_split_into_words=True`). La salida `last_hidden_state` de forma `[1, 64, 768]` alimenta dos cabezas lineales independientes: el token CLS pasa por una capa `Linear(768→8)` que produce 8 logits de intención interpretados con sigmoide (multi-etiqueta), y la secuencia completa pasa por una capa `Linear(768→17)` que produce 17 etiquetas BIO de slot por token.

El entrenamiento utiliza una pérdida combinada de BCEWithLogits para las intenciones y cross-entropy con `ignore_index=-10` para los slots. El corpus fue reescrito con cobertura equilibrada de intenciones simples, más enunciados generados de 2 y 3 intenciones conectados con conjunciones naturales en chino. No se indican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de despliegue incluye exportación a ONNX estático, calibración para cuantización, conversión a W8A16 con QAIRT/QNN y compilación a librería QNN aarch64, que en dispositivo se transforma en un contexto HTP v68 de 72,5 MiB. El repositorio incluye scripts de entrenamiento, evaluación, exportación, generador de calibración, configuración de cuantización y el código fuente del servidor HTTP en C++ con soporte de salidas QNN de 8 y 16 bits.

## Capacidades
- Clasificación de intención multi-etiqueta con 8 intenciones (salida sigmoide), permitiendo hasta 3 intenciones simultáneas en un mismo enunciado.
- Etiquetado de slots BIO por carácter con 17 etiquetas.
- Modelado conjunto de intención y slot en una única pasada de inferencia.
- Reconocimiento de enunciados compuestos unidos por conjunciones chinas naturales.
- Extracción de representaciones (`feature-extraction`) con el backbone `hfl/rbt6`.
- Ejecución nativa en NPU Hexagon HTP v68 mediante contexto QNN W8A16.
- Servidor HTTP en dispositivo con página web de depuración embebida, incluido en el repositorio.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso
- Control por voz del habitáculo: el modelo clasifica intenciones como navegación, ventanilla o música en una sola pasada y permite que una frase active varias a la vez, lo que encaja con comandos del tipo "abre la ventanilla y pon música".
- Extracción de entidades para el sistema de infoentretenimiento: la cabeza de slots etiqueta por carácter los valores concretos (destino, nivel de temperatura, título de canción) con 17 etiquetas BIO, sirviendo de entrada directa a la capa de ejecución de acciones.
- Enrutado de peticiones en asistentes embebidos con latencia crítica: los 2,87 ms de media por enunciado en HTP v68 permiten encadenar NLU y ejecución sin introducir retardo perceptible en el diálogo.
- Clasificación multi-intención en placas con recursos restringidos: el contexto HTP ocupa 72,5 MiB y el proceso ronda los 86 MB de RSS sin swap, adecuado para sistemas Android con memoria ajustada.
- Evaluación de regresiones de NLU: el repositorio incluye un banco de 1.674 casos (1.118 de intención única y 556 multi-intención) para validar cambios de modelo o de cuantización antes de publicar.
- Prototipado de asistentes de voz sobre Snapdragon: el servidor HTTP en C++ y la página de depuración permiten consultar el modelo desde herramientas externas durante el desarrollo de la aplicación de voz.
- Investigación en destilación y cuantización para NPU: los scripts de exportación ONNX, calibración y cuantización QNN documentan una receta reproducible de paso de un transformer BERT a W8A16 en HTP.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre el banco de estabilidad de 1.674 casos, medidos en la API HTTP del dispositivo con HTP v68 W8A16:

| Metrica | Todos (1.674) | Intencion unica (1.118) | Multi-intencion (556) | Legacy unica (96) | Legacy multi (52) |
|---|---:|---:|---:|---:|---:|
| Exactitud del conjunto de intenciones | 99,8% | 99,8% | 99,6% | 100,0% | 100,0% |
| Micro-F1 de intenciones | 0,999 | 0,998 | 0,999 | 1,000 | 1,000 |
| Coincidencia exacta de slots | 99,8% | 99,9% | 99,6% | 100,0% | 100,0% |
| Exactitud por token de slot | 99,97% | 99,98% | 99,97% | 100,0% | 100,0% |

Métricas de ejecución en HTP v68 (Snapdragon 888): 2,87 ms de media por enunciado, mediana de 2,85 ms y máximo de 4,64 ms, con un proceso de ~86 MB de RSS y ~82,5 MB de PSS sin swap y 4 hilos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 0,7 GB, lo que corresponde aproximadamente a los ~60 M de parámetros en FP32 (unos 239 MB) más los artefactos ONNX y QNN; en W8A16 el contexto HTP ocupa 72,5 MiB (76,0 MB).
- GPU recomendadas: el artefacto principal es un contexto QNN para Hexagon HTP v68; no se documentan requisitos de GPU de escritorio. En hardware de propósito general se puede ejecutar la versión ONNX o PyTorch en GPU (por ejemplo, RTX 4090) sin cifras publicadas de rendimiento.
- Cabe en GPU de consumo: sí, tanto el modelo en FP32 como el ONNX estático son ligeros (del orden de 240 MB en FP32); no hay mediciones de latencia en estas tarjetas dentro de la información disponible.
- Opciones de despliegue: contexto QNN/HTP v68 en dispositivo (aarch64) con servidor HTTP en C++; ONNX Runtime para el modelo exportado en FP32; PyTorch/Transformers para el uso con la librería estándar; vLLM, llama.cpp, Ollama y TGI no están documentados y no son el destino previsto (es un modelo encoder de clasificación, no de generación).
- Latencia y throughput estimados: 2,87 ms de media por enunciado (máximo 4,64 ms) en HTP v68 con Snapdragon 888; no se publica throughput en lote ni latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mhhyoucom/car-nlu-rbt6-multi-htp-v68` | 59,76 M | 64 caracteres (entrada ONNX/HTP) | 99,8% exactitud de conjunto de intenciones y 99,8% slot exacto en 1.674 casos; 2,87 ms en HTP v68 | Apache-2.0 | Hugging Face, con artefactos QNN/HTP v68 y código de servidor |
| `mhhyoucom/car-nlu-htp-v68` (hermano, intención única) | 3,19 M | No disponible | No disponible; el autor describe el rbt6 como "mucho más robusto" en comandos largos y composicionales | No disponible en la información proporcionada | Hugging Face |
| `hfl/rbt6` (backbone base) | 59,76 M | 512 posiciones (max_position_embeddings) | No disponible | No disponible en la información proporcionada | Hugging Face |

No se han identificado en la información disponible otros modelos comparables de NLU en chino para automoción con despliegue en HTP v68.

## Limitaciones y advertencias
- Alcance idiomático restringido: el modelo solo cubre chino (`zh`) y tokeniza a nivel de carácter; no hay evidencia de robustez en otros idiomas.
- Ventana de entrada muy corta: 64 caracteres en la forma estática ONNX/HTP; enunciados más largos deben truncarse, con la pérdida de intenciones o slots que ello implica.
- Cabeza de intención cerrada: las 8 intenciones y las 17 etiquetas BIO son fijas al esquema de entrenamiento; cualquier intención o slot nuevo requiere reentrenamiento.
- Riesgo de alucinación de entidades: la cabeza de slots puede etiquetar valores presentes en el texto pero no clasificar la validez semántica del valor; se recomienda validación posterior en la capa de ejecución de acciones.
- Los benchmarks de exactitud provienen del banco interno del autor (1.674 casos, con casos generados y un subconjunto "legacy" de 148 casos); no hay evaluación independiente ni métricas estándar publicadas, por lo que las cifras deben interpretarse con cautela.
- La cuantización W8A16 se eligió porque HTP v68 no soporta FP16 y las activaciones INT8 mostraban una brecha de exactitud; los resultados de exactitud están medidos en esa configuración concreta y no son extrapolables a otros formatos sin validación.
- Las mediciones de latencia y memoria se refieren a un dispositivo concreto (Snapdragon 888, 4 hilos) y no se publican cifras para otras plataformas.
- Licencia Apache-2.0: permite uso comercial, pero conviene comprobar la licencia y las condiciones del modelo base `hfl/rbt6` antes de redistribuir, ya que en la información disponible no se detalla su licencia.
- El repositorio incluye código de servidor HTTP en C++ y scripts de compilación; su uso en producción exige revisión de seguridad propia del integrador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mhhyoucom/car-nlu-rbt6-multi-htp-v68
- Modelo hermano (intención única, ultra pequeño): https://huggingface.co/mhhyoucom/car-nlu-htp-v68
- Colección "Automotive On-Device NLU": https://huggingface.co/collections/mhhyoucom/automotive-on-device-nlu-6b34c0732a78f427c9606dde
- Modelo base `hfl/rbt6`: https://huggingface.co/hfl/rbt6
- Perfil del autor: https://huggingface.co/mhhyoucom
- Contacto: mhhyoucom@gmail.com
