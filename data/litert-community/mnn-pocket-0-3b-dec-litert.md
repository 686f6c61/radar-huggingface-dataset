# litert-community/MNN-Pocket-0.3B-Dec-LiteRT

## Resumen

MNN-Pocket-0.3B-Dec-LiteRT es un modelo de decisión y clasificación de texto de 0,3 mil millones de parámetros, base Qwen3, convertido a LiteRT para su ejecución en dispositivos Android. Lo publica la comunidad litert-community a partir del modelo original taobao-mnn/MNN-Pocket-0.3B-Dec, un modelo que no genera texto: recibe un estado y una serie de preguntas tipadas (`choice`, `noul`, `score`) y devuelve la probabilidad de cada opción candidata en un único pase forward.

Su relevancia radica en la combinación de tamaño reducido, cuantización a float16 y soporte nativo de aceleración por NPU, tanto Qualcomm SM8850 (Galaxy S26) como Google Tensor G6 (Pixel 11 Pro). En la NPU del Galaxy S26 en modo Burst, el ejemplo de la model card original consume una mediana de 11,3 ms, lo que lo sitúa como candidato para clasificación determinista de baja latencia completamente on-device.

La conversión se realizó con litert-torch 0.10.0 para LiteRT 2.3.0. El modelo no está pensado como chat, sino como componente de clasificación y decisión en apps móviles.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con adaptador LoRA plegado en pesos; capa linear almacenada en float16 |
| Parámetros totales | 0,3 B (aproximadamente 300 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 2.048 tokens en los grafos LiteRT; límite del modelo original 32.768 tokens |
| Tipos de cuantización | Float16 en pesos lineales; almacenamiento GGUF no aplicable |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite/LiteRT (.tflite); ocho grafos para 64, 96, 128, 256, 512, 768, 1.024 y 2.048 tokens; variantes adicionales para NPU Qualcomm SM8850, Qualcomm genérica y Google Tensor G6 |

## Arquitectura y entrenamiento

El modelo base es MNN-Pocket-0.3B-Dec, derivado de MNN-Pocket-0.3B. En esta conversión el adaptador LoRA se ha plegado en los pesos y las capas lineales se almacenan en float16. Cada grafo LiteRT recibe los embeddings de los tokens de la petición, las tablas rotativas (RoPE) y la máscara de atención, y devuelve los estados ocultos tras la normalización final. La cabeza de decisión y la temperatura viven en el host Python (`host/`), que reconstruye la petición, elige el grafo más pequeño que la contiene y calcula las probabilidades por opción.

No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, composición ni técnicas de alineación (RLHF/DPO) en la información proporcionada. El modelo base no es generativo: no produce texto libre y su uso se limita a selección y scoring entre candidatos definidos por el desarrollador. Los grafos para NPU se ofrecen en dos formas: compilados a priori para el chip SM8850 de Qualcomm (Galaxy S26) y compilados en el dispositivo en la primera carga para el Tensor G6 de Google (Pixel 11 Pro), este último solo para 64 a 256 tokens.

## Capacidades

- Clasificación de texto en una sola pasada forward, devolviendo la probabilidad de cada opción candidata.
- Preguntas tipadas: tipo `choice` (selección entre opciones con criterios), `noul` y `score` (puntuación numérica).
- Decisión condicionada por un estado (`state`) más preguntas y criterios textuales definidos por el desarrollador.
- Ejecución completamente on-device en Android mediante LiteRT, con delegados de CPU, GPU y NPU.
- Soporte multilingüe limitado a inglés y chino.
- No es un modelo de chat ni de generación de texto libre.
- No tiene soporte documentado de tool calling, function calling ni agentes.
- No se mencionan capacidades de visión, audio, thinking mode ni decodificación especulativa.

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente como estado y un conjunto de departamentos como opciones (`choice`), el modelo devuelve probabilidades por cada departamento en una única pasada, permitiendo despachar el ticket al equipo adecuado sin invocar un LLM generativo.
- Moderación determinista en el dispositivo: definir categorías de contenido y usar el modelo como clasificador binario o multiclase cuyas probabilidades quedan registradas y son auditables.
- Extracción de etiquetas estructuradas: usar preguntas de tipo `score` para obtener intensidades numéricas (sentimiento, urgencia) sin salida libre del modelo.
- Componente de decisión en pipelines de agentes: integrarlo como cabeza de clasificación que decide qué herramienta o siguiente paso aplicar, dado que el modelo es determinista y de baja latencia.
- Clasificación offline en Android sin conectividad: los grafos NPU Qualcomm y Tensor permiten ejecutar la decisión completa en el móvil con latencias del orden de milisegundos en la NPU del Galaxy S26.
- Filtrado previo de lotes de clases: combinarlo como etapa de triaje dentro de un sistema LLM más grande para descartar o priorizar entradas antes de llamadas a modelos mayores, reduciendo coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta fidelidad numérica respecto al modelo original:

| Escenario | Modelo original float32 CPU | Adaptación CPU | Adaptación Metal float32 |
|---|---:|---:|---:|
| Probabilidad opción `returns` | 0,86392 | 0,86379 | 0,86379 |
| Probabilidad opción `billing` | 0,13608 | 0,13621 | 0,13621 |

En la NPU del Galaxy S26 (SM8850), modo Burst, el ejemplo de la model card original tarda una mediana de 11,3 ms (medición del 7 de noviembre de 2026). En los tests de fidelidad con 2.409 preguntas (2.000 del split de test de LLaMA/typed-decisions, 402 de las peticiones de litert-community/Kev-0.8B-LiteRT y 7 de los ejemplos), la coincidencia de ganador entre modelo original y conversión se degrada en empates cercanos y con precisión FP16: con preguntas cuyo margen entre las dos opciones top es mayor que 0,02, el ganador cambió en hasta 5 de 305 preguntas en el Galaxy S26, 1 de 305 en el Pixel 11 Pro y 9 de 2.314 en Metal a precisión por defecto; la mayor desviación de probabilidad fue de 0,068, 0,029 y 0,058 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en float16 con cifras de 0,3 B, lo que supone una huella muy reducida en memoria; el repositorio completo ocupa 14,0 GB incluyendo todos los grafos y variantes NPU.
- Ficheros NPU (Qualcomm SM8850, Qualcomm genérica y Tensor) suman 10,0 GB y no son usados por el host Python.
- GPU de escritorio recomendadas: cualquiera compatible con LiteRT/GPU (Metal en Mac); la model card NO documenta A100, H100 ni RTX 4090.
- En consumer GPU, la ejecución con el host Python funciona en Mac con backend Metal y en CPU; en Android, GPU vía delegado GPU de LiteRT.
- Precisión FP32 obligatoria en GPU: el host aplica `GpuOptions(enforce_f32=True)`; en Android `CompiledModel.GpuOptions.Precision.FP32` en Kotlin o `kLiteRtDelegatePrecisionFp32` en C. Sin este ajuste, la precisión por defecto es FP16 y altera las respuestas.
- Opciones de despliegue: LiteRT (runtime principal), host Python incluido en `host/` para CPU/GPU, NPU Qualcomm SM8850, NPU Qualcomm genérica con compilación en dispositivo y NPU Google Tensor G6 (solo grafos 64 a 256).
- Requisitos de Python: 3.12 a 3.14 para el host.
- Latencia: mediana de 11,3 ms en NPU SM8850 Burst en el ejemplo de la model card. No hay datos de throughput para GPU o CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-Dec-LiteRT (este) | 0,3 B | 2.048 tok en LiteRT (32.768 en original) | Decisión/clasificación, LiteRT, NPU Android | Apache 2.0 | Hugging Face, repo litert-community |
| MNN-Pocket-0.3B-Dec | 0,3 B | 32.768 tok | Decisión/clasificación original | no disponible | Hugging Face, repo taobao-mnn |
| MNN-Pocket-0.3B | 0,3 B | no disponible | Base Qwen3 | no disponible | Hugging Face, repo taobao-mnn |
| Kev-0.8B-LiteRT | 0,8 B | no disponible | LiteRT | no disponible | Hugging Face, repo litert-community |

## Limitaciones y advertencias

- No es un modelo de chat ni de generación libre: cualquier uso fuera de sus esquemas tipados (`choice`, `noul`, `score`) no es soportado.
- Límite de contexto en LiteRT de 2.048 tokens; peticiones mayores lanzan `ValueError` y el host nunca las trunca. El modelo original soporta 32.768.
- Solo inglés y chino como idiomas soportados.
- La precisión FP16 en GPU altera respuestas respecto al float32 de referencia; con preguntas cercanas (margen menor que 0,02 entre dos opciones top), el ganador puede cambiar.
- En el Pixel 11 Pro, el grafo Tensor solo cubre hasta 256 tokens; peticiones mayores requieren CPU, GPU u otro despliegue.
- La precisión de la NPU Qualcomm genérica ha sido probada solo en SM8850.
- La distribución completa del repositorio (14,0 GB) incluye artefactos NPU no usados en CPU/GPU; el usuario debe excluir `*_npu*` y `*_tensor*` si no los necesita.
- No hay datos publicados sobre sesgos; al heredar de un modelo base Qwen3 y ajustarse con LoRA, cabe esperar los sesgos del backbone preentrenado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber clasificaciones erróneas en opciones muy cercanas o fuera de dominio.
- Licencia Apache 2.0 favorable a uso comercial; revisar términos heredados del modelo base si aplican.
- Verificar que la app Android fije la precisión en FP32 antes de usar el backend GPU en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MNN-Pocket-0.3B-Dec-LiteRT
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Dec
- Modelo predecesor: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Dataset de evaluación de referencia: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Conversión LiteRT relacionada: https://huggingface.co/litert-community/Kev-0.8B-LiteRT
