# bellaares/mbti-distilbert-onnx

## Resumen

MBTI DistilBERT (ONNX) es un modelo de clasificación de texto derivado de `distilbert-base-uncased` y ajustado por el usuario bellaares para la predicción de rasgos de personalidad según la tipología MBTI. El modelo fue entrenado en el contexto de un proyecto de curso ("course-project") y está pensado para su uso en "Between the Lines", un sitio web que infiere los cuatro ejes de personalidad (I/E, N/S, T/F, J/P) a partir de texto libre. Se distribuye en formato ONNX y está empaquetado para la librería transformers.js, lo que permite ejecutarlo directamente en el navegador mediante JavaScript.

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas destilado de BERT-base, lo que resulta en un modelo ligero (del orden de 66 millones de parámetros) adecuado para inferencia en el cliente o en entornos con recursos limitados. La cabeza de clasificación emplea una activación sigmoide multi-etiqueta que devuelve una probabilidad independiente para cada uno de los cuatro rasgos (I, N, T, J), en lugar de una única etiqueta de 16 clases.

El modelo es relevante únicamente como ejemplo didáctico de despliegue de clasificadores ligeros en navegador mediante ONNX y transformers.js. El propio autor advierte de que el MBTI es un marco científicamente controvertido y que el modelo no debe emplearse para evaluación psicológica real. No consta licencia declarada ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) con cabeza de clasificación multi-etiqueta sigmoide |
| Parametros totales | Aproximadamente 66 millones (heredados de distilbert-base-uncased; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (cuantización no especificada en la model card) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.1 GB |
| Pipeline | text-classification |
| Modelo base | distilbert-base-uncased |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilación de BERT-base, sobre el que se añade una cabeza de clasificación con cuatro salidas independientes y activación sigmoide. Cada salida representa la probabilidad de que el texto se corresponda con el polo I, N, T o J del indicador MBTI, de modo que la predicción final se compone combinando los umbrales de las cuatro dimensiones.

Según la model card, el ajuste fino se realizó sobre el dataset MBTI de Kaggle, en el que los nombres de los tipos se enmascaran durante el entrenamiento. El autor reporta un macro F1 medio de 0,673 sobre el conjunto de test a nivel de usuario. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no disponibles). Tampoco se especifica la técnica de cuantización aplicada al exportar a ONNX.

## Capacidades

- Clasificación de texto multi-etiqueta: devuelve probabilidades independientes para los rasgos I, N, T y J.
- Inferencia en navegador mediante transformers.js y ONNX Runtime Web.
- Ejecución ligera en entornos con recursos limitados gracias al tamaño reducido del modelo base.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no declaradas (modelo base entrenado principalmente en inglés).

## Casos de uso

- Demo educativa de clasificación de personalidad en el navegador: el modelo puede cargarse con transformers.js y ejecutar inferencia local sin backend, útil para enseñar despliegue de modelos ONNX en el cliente.
- Prototipo de la web "Between the Lines": inferencia de los cuatro ejes MBTI a partir de texto libre introducido por el usuario, con fines de entretenimiento.
- Proyecto de curso y aprendizaje: sirve como ejemplo completo de ajuste fino de DistilBERT, exportación a ONNX y publicación en Hugging Face.
- Análisis de texto con etiquetas ligeras: clasificación rápida de fragmentos cortos cuando solo se necesita una señal aproximada de rasgos de personalidad.
- Integración en aplicaciones web estáticas: al no requerir servidor, puede incorporarse en sitios sin infraestructura de GPU.
- Experimentación con clasificación multi-etiqueta: referencia para comparar estrategias de umbral sobre salidas sigmoides frente a softmax de clase única.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro F1 medio (test, nivel de usuario) | 0,673 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el repositorio completo ocupa 0.1 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en navegadores mediante WebGPU o WASM con transformers.js.
- Opciones de despliegue: transformers.js, ONNX Runtime (Web, CPU o GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| bellaares/mbti-distilbert-onnx | ~66 M | No disponible | Clasificación MBTI multi-etiqueta | No disponible | ONNX |
| distilbert-base-uncased | ~66 M | 512 tokens | Modelo base de propósito general | Apache 2.0 | Safetensors, PyTorch |
| Modelos MBTI basados en BERT en Hugging Face | Variable | Variable | Clasificación MBTI | Variable | Variable |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El MBTI es un marco psicológico científicamente controvertido; el propio autor indica que el modelo no debe usarse para evaluación psicológica.
- Riesgo de alucinación y de clasificaciones erróneas: el macro F1 de 0,673 implica un margen de error considerable.
- No se declara licencia, por lo que el uso comercial queda sin garantías jurídicas claras.
- No se especifican los idiomas soportados; el modelo base está entrenado principalmente en inglés.
- Longitud de contexto no documentada; probablemente limitada a 512 tokens por herencia de DistilBERT.
- Proyecto de curso con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- No apto para producción en casos donde la precisión sea crítica.

## Enlaces

- Hugging Face: https://huggingface.co/bellaares/mbti-distilbert-onnx
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
