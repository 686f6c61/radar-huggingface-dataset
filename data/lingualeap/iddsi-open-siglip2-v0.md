# lingualeap/iddsi-open-siglip2-v0

## Resumen

IDDSI-Open SigLIP2 v0 es un proyecto de investigación de `lingualeap` que explora hasta qué punto es posible inferir un nivel de textura IDDSI (escala L3–L7, de alimentos líquidos/triturados a regulares) a partir de una única fotografía de comida. Se construye sobre el backbone `google/siglip2-base-patch16-224` y añade una cabeza ordinal CORAL monótona con abstención calibrada, de modo que el modelo emite `unclear — perform physical test` cuando la confianza cae por debajo de un umbral calibrado en lugar de forzar una predicción.

El punto clave es que **los pesos del modelo no se publican**: el repositorio contiene código de entrenamiento y evaluación, resultados registrados, el grader de flow-test y un hallazgo negativo medido, pero no los checkpoints ni el dataset de imágenes. La razón declarada es que la cabeza de clasificación no supera las puertas de seguridad pre-registradas del propio proyecto. El proyecto se posiciona explícitamente como research preview y culinary-education, no como dispositivo médico ni clasificador de seguridad para deglución.

Es relevante ahora porque documenta con rigor un resultado negativo en la intersección entre visión por computador y dietas de textura modificada, un área donde la literatura tiende a asumir que la fotografía es suficiente. La escala IDDSI se define mediante pruebas físicas (presión con tenedor, inclinación de cuchara, test de flujo con jeringa de 10 ml / 10 s), y este trabajo mide cuánto de esa información es realmente recuperable de forma visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP-2 (backbone `google/siglip2-base-patch16-224`) con cabeza ordinal CORAL monótona y abstención calibrada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos no se distribuyen) |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-224`, un backbone de visión-lenguaje con parches de 16x16 y resolución de entrada 224x224. Sobre él se añade una cabeza de clasificación ordinal CORAL, que modela los niveles L3–L7 como una escala ordenada en lugar de clases independientes: la decodificación usa la regla de rango ordinal `level = #{k : P(y>k) > 0.5}` en vez de `argmax`. Además, incorpora abstención selectiva calibrada: cuando la confianza queda por debajo de un umbral calibrado, el modelo devuelve `unclear — perform physical test` y nunca sustituye una abstención por un veredicto.

El corpus de entrenamiento es exclusivamente fotografía de comida, recolectada para esta tarea; no es un reconocedor general de alimentos y no tiene clases de ingredientes, cocinas ni platos. El dataset de imágenes no se publica por motivos de licencia. No se dispone en la información proporcionada de detalles sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO (en un modelo de clasificación de imagen estos mecanismos no aplican de forma estándar). El proyecto menciona cinco versiones de release y un conjunto de puertas de seguridad pre-registradas que la cabeza no supera.

## Capacidades

- Clasificación de imagen de comida en niveles de textura IDDSI L3–L7 (liquidised/mashed, pureed, minced and moist, soft and bite-sized, regular).
- Clasificación ordinal con regla de decodificación CORAL basada en probabilidades acumuladas `P(y>k)`.
- Abstención calibrada: emite `unclear — perform physical test` cuando la confianza es insuficiente.
- Salida de distribución de probabilidad sobre L3–L7 más la opción `unclear`.
- Entrada: una fotografía RGB de comida, preprocesada a 224x224 por el preprocesador de SigLIP-2.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (solo inglés en la metadata).
- No es un reconocedor general de alimentos: no identifica ingredientes, cocinas ni platos.

## Casos de uso

- Investigación en clasificación de textura IDDSI: el repositorio sirve como base reproducible (código de entrenamiento y evaluación, resultados registrados) para estudiar cuánta señal de textura recupera la visión, y para comparar arquitecturas de cabeza ordinal frente a clasificación estándar.
- Educación culinaria: como herramienta de apoyo formativo para que estudiantes de cocina o cuidadores practiquen la asociación entre apariencia de un alimento y su nivel IDDSI, siempre con confirmación mediante la prueba física aplicable.
- Desarrollo de sistemas de abstención selectiva: el patrón de cabeza CORAL más umbral calibrado de abstención es reutilizable en otros dominios de clasificación ordinal con riesgo (triaje visual, control de calidad), donde conviene decir "no lo sé" en lugar de errar.
- Evaluación de sesgos de modalidad: el hallazgo negativo documentado permite justificar por qué un pipeline de dietas de textura modificada no debe basarse solo en fotografía y necesita el test físico de flujo o presión.
- Benchmark de referencia para nuevos modelos de textura alimentaria: los resultados registrados en `results/` y el grader de flow-test en `flowtest/` pueden usarse como línea base metodológica en publicaciones del área.
- Diseño de sistemas de seguridad con puertas pre-registradas: el proyecto ilustra cómo definir gates de seguridad antes de entrenar y retener pesos cuando no se superan, un patrón aplicable a otros modelos de riesgo sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados de evaluación registrados en `results/` y un hallazgo negativo medido a lo largo de cinco versiones de release, pero no se incluyen cifras concretas (accuracy, F1, AUC, tasas de abstención) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se distribuyen, por lo que no hay estimación publicada).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; como referencia, el backbone SigLIP-2 base (patch16-224) es un modelo de visión de tamaño base, pero no se confirma requisito de memoria en la información proporcionada.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y `endpoints_compatible`; no se detallan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingualeap/iddsi-open-siglip2-v0 | no disponible | imagen 224x224 RGB | no disponible (hallazgo negativo documentado) | apache-2.0 | código y resultados; pesos retenidos |
| google/siglip2-base-patch16-224 | no disponible | imagen 224x224 RGB | no disponible | no disponible en la información | pesos públicos en Hugging Face |
| Clasificadores de textura alimentaria genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría. La única referencia directa es el modelo base SigLIP-2, del que este proyecto hereda el backbone.

## Limitaciones y advertencias

- **No es un clasificador de seguridad para deglución**: no emite veredictos safe/unsafe, no está validado para evaluar deglución, riesgo de aspiración, atragantamiento ni idoneidad para ninguna persona. No es un dispositivo médico y no debe usarse como tal.
- **Pesos retenidos**: los checkpoints no se publican porque la cabeza de clasificación no supera las puertas de seguridad pre-registradas del proyecto. Lo que se distribuye es código, resultados de evaluación, el grader de flow-test y el hallazgo negativo.
- **Dataset retenido**: el corpus de imágenes no se publica por restricciones de licencia.
- **Sin validación clínica**: el proyecto declara que nunca existió un conjunto de etiquetas validado por clínicos.
- **Alcance muy estrecho**: solo cubre niveles L3–L7 (extremo sólido); el extremo L0–L4 de líquidos espesados se evalúa con el test de flujo con jeringa, no por apariencia. No reconoce ingredientes, cocinas ni platos.
- **Idioma**: metadata solo en inglés.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de que una predicción de nivel se interprete erróneamente como confirmación de textura; la abstención calibrada mitiga parcialmente este riesgo.
- **Uso permitido**: solo investigación y educación culinaria, siempre con confirmación mediante la prueba física aplicable.
- **Licencia**: Apache-2.0 para el código; el uso comercial de los pesos no es aplicable al no estar distribuidos.

## Enlaces

- Hugging Face: https://huggingface.co/lingualeap/iddsi-open-siglip2-v0
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Paper CORAL (referencia arXiv): https://arxiv.org/abs/1712.04577
- Paper SigLIP-2 (referencia arXiv): https://arxiv.org/abs/2407.01032
