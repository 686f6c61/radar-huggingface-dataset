# divinetribe/mobius-1-MLX-bf16

## Resumen

MOBIUS-1 (30B) en formato MLX BF16 es una conversión a Apple Silicon del modelo multimodal vllm-sr/mobius-1 del MOBIUS Team, publicada por divinetribe. Es un "modelo de decisión" orientado a zero-shot classification: recibe un texto, una imagen, un PDF o un vídeo y responde a múltiples preguntas sobre esa entrada devolviendo, para cada una, una respuesta estructurada con su probabilidad asociada.

La relevancia de esta publicación radica en que permite ejecutar los pesos íntegros en 16 bits del modelo original (sin cuantización) en macOS con MLX, sin necesidad de PyTorch ni de parches, algo que el código original de PyTorch no permite tal cual en GPU de Apple (solicita float64 y falla al arrancar). El runner introduce un ajuste en la parte de visión: ejecuta las operaciones visuales en FP32 a partir de los mismos pesos de 16 bits y desactiva el formato TF32 de MLX en chips M5, lo que reduce la divergencia frente a FP32 del 21 % al 0,01 %.

El modelo emplea un pipeline de clasificación zero-shot multimodal con nueve tipos de pregunta (Choice, Yes/No, Score, Extract, Span, Verify, Relation, Box y Track) y está pensado para tareas de enrutamiento, extracción y verificación con probabilidades calibradas. El repositorio ocupa 60,3 GB y requiere unos 63 GB de memoria libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (texto + visión); detalles internos no disponibles |
| Parametros totales | Referenciado como 30B en la model card; alcance sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (esta build); existe una build MLX 4-bit de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna aparte de describirlo como modelo multimodal con capacidades de visión y clasificación zero-shot. La model card especifica que el modelo lee una entrada (texto, imagen, PDF o vídeo) una sola vez y responde a todas las preguntas planteadas sobre ella, ocho de las cuales son tipos de pregunta estructurados: Choice, Yes/No (etiquetada como "noul"), Score, Extract, Span, Verify, Relation y Box, además de Track para vídeo. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si se empleó RLHF o DPO.

La innovación destacable de esta build concreta está en el port a MLX: la parte de visión es sensible al redondeo, y en matemática de 16 bits las características se desplazaban un 21 % respecto a una ejecución en FP32 (tanto en PyTorch como en MLX). El runner ejecuta esa parte en FP32 usando los mismos pesos de 16 bits y desactiva el formato TF32 de MLX en chips M5, reduciendo la diferencia a 0,01 %; la parte de texto se ejecuta en BF16. Los cambios se localizan en `__init__.py`, `model.py` y `vision.py` de `mobius_mlx/`.

## Capacidades

- Clasificación zero-shot de texto con probabilidades por etiqueta.
- Nueve tipos de pregunta estructurados: Choice, Yes/No ("noul"), Score, Extract, Span, Verify, Relation, Box y Track.
- Comprensión multimodal: texto, imágenes, PDF y vídeo.
- Extracción de información (tipos Extract y Span) y verificación de afirmaciones ("Verify").
- Localización y seguimiento visual: cajas ("Box") y seguimiento en vídeo ("Track").
- Gestión de múltiples preguntas independientes sobre una misma entrada en una sola pasada.
- Salida con probabilidad calibrada para cada respuesta (por ejemplo, 99,5 % o 95,5 % en el ejemplo de la model card).
- Enrutamiento de casos (por ejemplo, asignar un ticket de soporte a un equipo concreto).

## Casos de uso

- Enrutamiento de tickets de soporte: se define una pregunta de tipo Choice con criterios por equipo (por ejemplo, devoluciones frente a facturación) y el modelo devuelve la etiqueta más probable con su probabilidad; sirve para triar automáticamente antes de que intervenga un agente humano.
- Clasificación de documentos PDF con pregunta dual: extraer campos de facturas (tipo Extract/Span) y verificar su coherencia (tipo Verify) en una sola pasada, como demuestra el ejemplo de la model card con una factura en 5,5 s y dos preguntas en un M5 Max.
- Localización de objetos en imágenes: preguntas de tipo Box para devolver recuadros sobre elementos concretos de una foto, útil en inspección visual o etiquetado asistido.
- Análisis y seguimiento de vídeo: preguntas de tipo Track combinadas con preguntas de presencia (Yes/No) para detectar y seguir objetos a lo largo de un vídeo; el ejemplo de la model card localiza un ciervo en 14 momentos.
- Detección de estado emocional o intención en mensajes: pregunta de tipo Yes/No con probabilidad (el ejemplo de la model card detecta "upset" con 95,5 %) para priorizar conversaciones.
- Evaluación de afinidad o puntuación: preguntas de tipo Score para asignar una puntuación cuantitativa a una entrada según un criterio dado.
- Agente de decisión en pipelines locales de Apple Silicon: integrar el modelo como componente de clasificación/extracción en un flujo de datos en un Mac con 128 GB, sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card aporta únicamente una comparación de fidelidad del port MLX frente al modelo original, en 46 ítems de prueba (texto, foto, PDF y vídeo):

| Comparado con | Respuesta identica | Diferencia media de probabilidad | Diferencia maxima |
|---|---:|---:|---:|
| Original en BF16 | 46 / 46 | 0,0006 | 0,0051 |
| Original con visión en FP32 | 45 / 46 | 0,0004 | 0,0031 |

Un fallo de los 46 corresponde a un empate (azul frente a negro, ~47 % cada uno) en el que el original también cambia de respuesta. En vídeo, sobre si el ciervo es visible, 13 de 14 momentos coinciden con el original BF16 y 14 de 14 con el de visión FP32. La propia model card advierte de que se trata de una prueba pequeña del port, no un benchmark del modelo.

Datos de rendimiento y memoria (M5 Max, 128 GB, ejecuciones individuales):

| Metrica | Valor |
|---|---:|
| Peso en disco | 60,3 GB |
| Memoria pico | 62,7 GB |
| Texto corto, 2 a 5 preguntas, en caliente | 0,5 a 0,6 s |
| Foto, 7 preguntas | 9,2 s |
| Factura PDF, 2 preguntas | 5,5 s |
| Video, 3 preguntas con Track | 44 s |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 63 GB de memoria libre; un Mac de 64 GB no es suficiente.
- GPU/plataforma: Apple Silicon con MLX (probado en M5 Max con 128 GB).
- No cabe en tarjetas consumer de gama actual con menos memoria (por debajo de 64 GB no hay margen); el equipo del autor recomienda la build MLX 4-bit de Xylolabs para memoria más reducida.
- Opciones de despliegue: biblioteca MLX (`mlx>=0.33`, `safetensors>=0.8`, `tokenizers<1`, `numpy`, `pillow`, `jinja2>=3.1`, `huggingface_hub`), más `pypdfium2==5.16.0` y `opencv-python-headless` solo para PDF y vídeo. No hay soporte indicado de vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia: 0,5 a 0,6 s para texto corto en caliente, 5,5 s para PDF con 2 preguntas, 9,2 s para foto con 7 preguntas y 44 s para vídeo con 3 preguntas y Track (M5 Max, 128 GB); el original en PyTorch rinde cerca de lo mismo o algo más rápido, pero requiere un parche para funcionar en la GPU de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad/notas |
|---|---|---|---|---|---|
| divinetribe/mobius-1-MLX-bf16 | 30B (sin verificar) | No disponible | MLX safetensors BF16 | Apache-2.0 | Requiere ~63 GB; port MLX sin cuantizar |
| Xylolabs/mobius-1-MLX-4bit | No disponible | No disponible | MLX safetensors 4-bit | No disponible | Build 4-bit del autor original del port; para memoria menor |
| vllm-sr/mobius-1 (original) | 30B (sin verificar) | No disponible | PyTorch 16 bits | Apache-2.0 | El código original falla en GPU de Apple sin parche (usa float64) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo está pensado para ejecución en Apple Silicon con MLX; no hay procedimientos de despliegue indicados para CUDA ni para motores de servicio estándar.
- Requiere unos 63 GB de memoria libre, lo que excluye Macs de 64 GB y cualquier GPU con menos memoria unificada o dedicada.
- La comparación frente al original es una prueba pequeña de port (46 ítems) y no un benchmark; el autor lo advierte explícitamente.
- La parte de visión es sensible al redondeo: en matemática de 16 bits se desvía un 21 % respecto a FP32, por lo que modificar el runner o cuantizar la visión puede degradar la calidad.
- Algunas respuestas presentan empates (por ejemplo, 47 % frente a 47 % en una pregunta de color), lo que evidencia falta de discriminación cuando las clases son próximas.
- No se han publicado datos de sesgos, alucinación, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su comportamiento en producción.
- El alcance de parámetros (30B) no está verificado según la nota del repositorio.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene atenerse a los avisos del modelo y al NOTICE de los cambios del port.
- La model card no detalla las limitaciones de los tipos de pregunta ni el comportamiento fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/mobius-1-MLX-bf16
- Modelo original: https://huggingface.co/vllm-sr/mobius-1
- Build MLX 4-bit de Xylolabs: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit
