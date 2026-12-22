# BBuSang/koelectra-small-ko-spam-sms-coreml

## Resumen

KoELECTRA-small 한국어 스팸·스미싱 문자 분류기 (Core ML) es un clasificador binario de texto en coreano que distingue mensajes SMS/MMS legítimos de spam y smishing (phishing por SMS). Lo desarrolla el usuario BBuSang y está pensado para ejecutarse dentro de una extensión de filtrado de mensajes de iOS (ILMessageFilterExtension), por lo que se distribuye en formato Core ML `mlprogram` para iOS 16 o superior.

El modelo parte de `monologg/koelectra-small-v3-discriminator` (KoELECTRA, licencia Apache-2.0 en el repositorio original) y se ha afinado con aproximadamente 29.886 mensajes durante 3 épocas con `max_len` de 128 tokens. Es un modelo pequeño (pesos en fp16, cálculo en fp32, unos 28 MB) que devuelve dos logits por mensaje, donde la probabilidad tras softmax del índice 1 corresponde a spam.

Su relevancia práctica reside en el despliegue en dispositivo: al ser un modelo de clasificación compacto y convertido a Core ML, permite filtrar mensajes localmente en el teléfono sin enviar contenido a servidores externos. Existe una versión ONNX int8 del mismo autor entrenada con los mismos datos y configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA (KoELECTRA-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | pesos en fp16 con cálculo en fp32; existe versión ONNX int8 separada |
| Idiomas soportados | coreano (ko) |
| Licencia | other / unspecified (licencia del modelo base: Apache-2.0) |
| Formato de pesos | Core ML (`SpamClassifier.mlpackage`), mlprogram, iOS 16+ |

## Arquitectura y entrenamiento

El modelo se basa en KoELECTRA-small v3, una arquitectura transformer de tipo ELECTRA (entrenamiento con discriminador que detecta tokens reemplazados en lugar de enmascarados). Sobre ese checkpoint se realizó un ajuste fino de clasificación binaria con unos 29.886 mensajes, 3 épocas y longitud máxima de 128 tokens. Se entrenaron tres semillas (0, 1 y 2) y se seleccionó el mejor modelo únicamente por el conjunto de validación; este repositorio contiene la semilla 1, reentrenada el 2026-12-22 con los mismos datos y configuración que la versión ONNX.

El pipeline de entrada exige una normalización específica antes de la tokenización WordPiece: eliminación de `[Web발신]`, sustitución de URL por `<URL>` y eliminación de números de teléfono, correos, códigos de verificación y secuencias numéricas largas. Esta normalización se distribuye como `normalize.py` y debe replicarse en el cliente (el autor indica que existe una implementación en Swift en un repositorio privado). El umbral por defecto es 0,9655, elegido en validación para mantener una tasa de falsos positivos ≤ 1 % sobre 360 mensajes legítimos.

## Capacidades

- Clasificación binaria de mensajes SMS/MMS en coreano: spam frente a legítimo.
- Detección de smishing (phishing por SMS) como subconjunto del spam.
- Inferencia en dispositivo mediante Core ML, sin dependencia de red.
- Entrada de una sola frase por inferencia, con `input_ids`, `attention_mask` y `token_type_ids` en int32 de forma (1, longitud entre 1 y 128).
- Salida de dos logits en float32; la probabilidad de spam es la posición 1 tras softmax.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Filtrado de SMS en iOS: integrado en una ILMessageFilterExtension, el modelo clasifica cada mensaje entrante en el dispositivo y permite etiquetarlo como spam antes de mostrarlo al usuario, sin salida de datos a servidores.
- Detección de smishing en aplicaciones de mensajería: al estar entrenado con mensajes reales etiquetados, puede señalar enlaces sospechosos y mensajes con códigos de verificación, aunque el autor recomienda combinarlo con confirmación del usuario.
- Moderación de mensajes en plataformas de mensajería empresarial: clasificación previa de mensajes de clientes o proveedores para derivar los sospechosos a revisión humana.
- Enrutado de bandeja de entrada: separar automáticamente mensajes promocionales o fraudulentos de conversaciones personales en aplicaciones de correo o SMS.
- Análisis retrospectivo de historiales: procesar lotes de mensajes almacenados (por ejemplo, exportaciones de SMS) para cuantificar la incidencia de spam y smishing por usuario o periodo.
- Filtro previo en pipelines de atención al cliente: descartar mensajes fraudulentos antes de que lleguen a un sistema de tickets, reduciendo el ruido en la cola de agentes.
- Prototipado de clasificadores de texto coreano: servir como punto de partida para afinar KoELECTRA-small en otras tareas de clasificación de mensajes cortos.

## Benchmarks y rendimiento

Evaluación sobre mensajes no usados en el entrenamiento, con cálculo en fp32:

| Conjunto | Recuperación (recall) | Tasa de falsos positivos |
|---|---|---|
| Validación (val) | 0,990 | 0,83 % |
| Mensajes reales (500) | 0,955 | 1,00 % |
| Teléfono de un usuario (592) | 0,974 | 0,90 % |
| Datos públicos (8.075) | 0,920 | 0,92 % |

En los mismos conjuntos, la versión ONNX obtiene 0,925 / 0,67 % en mensajes reales y 0,914 / 0,74 % en datos públicos: este modelo detecta más spam a costa de algo más de falsos positivos. El autor informa de una velocidad de aproximadamente 2 ms por frase en CPU de Mac; no hay mediciones en teléfono.

## Requisitos de hardware

- Tamaño del modelo: unos 28 MB (pesos fp16, cálculo fp32).
- Inferencia en CPU: aproximadamente 2 ms por frase en CPU de Mac según el autor; no hay datos de latencia en iPhone.
- Diseñado para ejecutarse en dispositivo en iOS 16 o superior mediante Core ML; no requiere GPU dedicada.
- Cabe holgadamente en cualquier iPhone compatible con iOS 16; no se han publicado requisitos de memoria específicos.
- Despliegue: Core ML en iOS; para la variante ONNX, los runtimes habituales de ONNX (no detallados en la información disponible).
- No se dispone de datos de throughput en lote ni de despliegue en servidor con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (KoELECTRA-small Core ML) | no disponible | 128 tokens | Clasificación spam/smishing en coreano | other / unspecified | Core ML |
| `BBuSang/koelectra-small-ko-spam-sms-int8` (ONNX) | no disponible | 128 tokens | Clasificación spam/smishing en coreano | no disponible | ONNX int8 |
| `monologg/koelectra-small-v3-discriminator` | no disponible | no disponible | Modelo base (discriminador ELECTRA) | Apache-2.0 | safetensors / PyTorch |

La comparación con otros clasificadores de spam en coreano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se garantiza una tasa de falsos positivos ≤ 1 %: el conjunto de mensajes legítimos de evaluación es pequeño y la estimación es inestable.
- Alta variabilidad entre ejecuciones: cambiando solo la semilla, la recuperación sobre mensajes reales osciló entre 0,83 y 0,955; este archivo es el seleccionado por validación.
- Los mensajes de evaluación proceden de los teléfonos de unos pocos usuarios, por lo que el rendimiento puede variar con otros usuarios, operadoras o periodos.
- Los spammers que cambien sus plantillas de mensaje pueden degradar la detección; el autor desaconseja usar el modelo como única fuente para bloquear mensajes y recomienda combinarlo con confirmación o reporte del usuario.
- La licencia de parte de los datos de entrenamiento no está verificada, por lo que el uso comercial requiere comprobación; los datos de entrenamiento no son públicos.
- El umbral por defecto (0,9655) está calibrado sobre el conjunto de validación y debe recalibrarse con datos propios en producción.
- La normalización de entrada es obligatoria y debe replicarse exactamente en el cliente; una implementación incorrecta degrada la precisión.
- El modelo solo cubre coreano y mensajes de hasta 128 tokens; no maneja otros idiomas ni tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BBuSang/koelectra-small-ko-spam-sms-coreml
- Versión ONNX int8: https://huggingface.co/BBuSang/koelectra-small-ko-spam-sms-int8
- Modelo base: https://huggingface.co/monologg/koelectra-small-v3-discriminator
