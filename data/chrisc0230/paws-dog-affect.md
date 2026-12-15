# chrisc0230/paws-dog-affect

## Resumen

PAWS (Pet Affect Watch System) es un clasificador de imágenes basado en ONNX, desarrollado por el usuario chrisc0230, que predice el estado emocional o conductual de un perro a partir de una fotografía. El modelo se enmarca en la categoría de clasificación de imágenes de comportamiento animal y se distribuye con el pipeline `image-classification` de Hugging Face.

La salida cubre 14 clases discretas: happy, relaxed, excited, begging, playful, curious, alert, anxious, fearful, angry, sad, bored, tired y sleepy. El autor reporta una accuracy de 0,639 y un macro-F1 de 0,680 sobre el conjunto de test, lo que sitúa al modelo en un rango de rendimiento moderado para una tarea subjetiva y de anotación difícil.

El interés práctico del modelo reside en su formato ONNX, pensado explícitamente para inferencia en navegador según la model card, y en su licencia MIT, que permite uso comercial sin restricciones significativas. El repositorio ocupa 0,8 GB. La información pública disponible es escasa: no se detallan la arquitectura base, el tamaño del dataset de entrenamiento ni los parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo exportado a ONNX; arquitectura base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo original ni el procedimiento de entrenamiento. Se trata de un clasificador de imágenes exportado a formato ONNX, con 14 clases de salida correspondientes a estados emocionales o conductuales caninos. El autor indica que el archivo `metadata.json` del repositorio contiene la información de entrada, normalización, temperatura de calibración y umbrales, pero esos valores no están recogidos en la información disponible.

No se dispone de datos sobre el número de imágenes de entrenamiento, la composición del dataset, si hubo aumento de datos, ni sobre técnicas de ajuste como fine-tuning supervisado, destilación o calibración de probabilidades más allá de la mención a una temperatura de calibración. Tampoco se documenta el backbone (por ejemplo, ResNet, EfficientNet o ViT) ni si el modelo se entrenó desde cero o a partir de un checkpoint preentrenado.

## Capacidades

- Clasificación de imágenes de perros en 14 clases de estado emocional o conductual.
- Inferencia en navegador mediante ONNX Runtime Web, según indica la model card.
- Salida de probabilidades por clase, potencialmente calibradas mediante la temperatura mencionada en `metadata.json`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.
- No se documenta detección de múltiples perros ni localización de regiones en la imagen.

## Casos de uso

- Aplicación web para dueños de perros: el modelo puede ejecutarse en el navegador vía ONNX Runtime Web para mostrar una etiqueta de estado emocional a partir de una foto subida por el usuario, sin enviar imágenes a un servidor.
- Monitorización en guarderías o residencias caninas: integrado en una cámara o pipeline de captura periódica, permite registrar la distribución de estados a lo largo del día y detectar patrones de ansiedad o miedo.
- Filtrado y etiquetado de datasets de imágenes caninas: el modelo puede preetiquetar grandes colecciones de fotos para acelerar la anotación humana posterior.
- Investigación en comportamiento animal: como herramienta de cribado para clasificar grandes volúmenes de imágenes antes de un análisis manual más fino.
- Integración en apps de adopción o refugios: para añadir una etiqueta descriptiva del estado del animal en fichas de adopción a partir de fotos recientes.
- Sistemas de alerta temprana en entornos domésticos: combinado con una cámara fija, puede señalizar de forma aproximada estados de ansiedad o miedo para que el cuidador revise la situación.
- Módulo de demostración educativa: por su formato ONNX y licencia MIT, es adecuado para talleres o tutoriales sobre despliegue de modelos de visión en el navegador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,639 |
| Macro-F1 (test) | 0,680 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible. Tampoco se detalla el tamaño ni la composición del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, por lo que el modelo cabe holgadamente en GPUs de consumo y probablemente en memoria de dispositivos móviles.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 2 GB de VRAM debería ser suficiente, y también es viable la ejecución en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna (RTX 3060 o superior) y en GPUs integradas para inferencia puntual.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), y conversión a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de emociones caninas ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,639 y macro-F1 de 0,680 indican una fiabilidad limitada, especialmente en clases minoritarias o visualmente ambiguas.
- Subjetividad de las etiquetas: los estados emocionales caninos son difíciles de anotar de forma consistente, lo que introduce ruido en las etiquetas y en las predicciones.
- Riesgo de alucinación de etiquetas: el modelo siempre asigna una de las 14 clases, incluso ante imágenes que no contienen perros o en condiciones de poca luz.
- Sesgos desconocidos: no se documenta la distribución del dataset de entrenamiento (razas, ángulos, iluminación, fondos), por lo que el sesgo por raza o contexto es un riesgo no cuantificado.
- Sin información sobre umbrales: aunque la model card menciona umbrales en `metadata.json`, no se detallan, lo que dificulta calibrar decisiones en producción.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, pero no ofrece garantías ni soporte.
- Documentación insuficiente: la ausencia de arquitectura, dataset y parámetros dificulta la reproducibilidad y la evaluación independiente.
- No apta para diagnóstico veterinario: las predicciones no deben usarse como sustituto de evaluación profesional del comportamiento animal.

## Enlaces

- Hugging Face: https://huggingface.co/chrisc0230/paws-dog-affect
