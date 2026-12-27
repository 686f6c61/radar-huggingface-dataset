# Aishaaaaaahdiei3u/multilingual-stars-evaluation

## Resumen

`Aishaaaaaahdiei3u/multilingual-stars-evaluation` es un espacio de evaluación publicado en Hugging Face que contiene una versión ONNX del modelo de clasificación de sentimiento `nlptown/bert-base-multilingual-uncased-sentiment` y un cuaderno de pruebas con seis ejemplos en inglés y árabe. No se ha entrenado ni ajustado ningún peso: el autor descarga la conversión ONNX ya existente de Xenova y la ejecuta para predecir un número de estrellas del 1 al 5.

El interés del artefacto es metodológico más que de rendimiento. Las pruebas muestran que el modelo asigna 4 estrellas a la frase árabe «الطعام لذيذ» (comida deliciosa, positivo) y 3 estrellas a «الطعام سيئ» (comida mala), y que otorga 4 estrellas a «الخدمة سيئة» (servicio malo). Es decir, el clasificador reproduce predicciones incoherentes en árabe, lo que evidencia que la etiqueta `multilingual` del modelo base no garantiza un comportamiento fiable fuera del inglés.

Se trata, por tanto, de un recurso de auditoría que documenta un fallo concreto de un clasificador de sentimiento multilingüe en un contexto de bajo perfil técnico (0 descargas, 0 likes, creado y actualizado en el mismo segundo del 27 de diciembre de 2026). No incluye métricas agregadas, particiones de validación ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (modelo base `nlptown/bert-base-multilingual-uncased-sentiment`); artefacto exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es un BERT multilingüe de la familia base, del orden de centenares de millones de parametros; cifra exacta no confirmada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato ONNX, sin cuantizacion declarada) |
| Idiomas soportados | Declarados: arabe (`ar`) e ingles (`en`); el modelo base se anuncia como multilingue |
| Licencia | No disponible |
| Formato de pesos | ONNX (procedente de la conversion de Xenova) |

## Arquitectura y entrenamiento

El artefacto no contiene entrenamiento propio. Reutiliza la conversión ONNX de Xenova del modelo `bert-base-multilingual-uncased-sentiment` de nlptown, un encoder basado en BERT con tokenizador multilingüe sin distinción de mayúsculas y una cabeza de clasificación de 5 clases que corresponden a puntuaciones de 1 a 5 estrellas. La inferencia se realiza sobre el grafo ONNX sin modificar pesos ni vocabulario.

No se declaran datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO. El cuaderno de evaluación ejecuta seis consultas estáticas en inglés y árabe y compara el número de estrellas esperada con la predicha; el autor advierte explícitamente de que no debe inferirse precisión alguna a partir de esos ejemplos. No hay innovaciones técnicas en el espacio más allá de la propia exportación a ONNX y del protocolo de prueba.

## Capacidades

- Clasificación de texto con salida numérica de 1 a 5 estrellas (regresión ordinal discretizada en 5 clases).
- Inferencia en inglés y, según la etiqueta del autor, en árabe; en las pruebas publicadas el comportamiento en árabe es incoherente.
- Ejecución mediante ONNX, apta para runtimes ligeros como ONNX Runtime o Transformers.js.
- No hay soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No hay etiquetas think en la model card.
- Longitud máxima de secuencia y comportamiento con textos largos: no disponible.

## Casos de uso

- Auditoría de calidad de clasificadores multilingües: el cuaderno sirve como plantilla mínima para probar frases con polaridad conocida en varios idiomas y detectar degradaciones por idioma.
- Validación de conversiones ONNX: permite comprobar que la exportación de Xenova reproduce la salida esperada en inglés antes de integrar el grafo en producción.
- Prueba de humo en pipelines de CI de clasificación de sentimiento: las seis frases funcionan como casos de regresión literales (dos positivas y dos negativas en árabe, dos en inglés).
- Documentación de limitaciones documentales: la ficha y el cuaderno sirven para justificar la exclusión del modelo base en tareas árabes hasta disponer de datos de ajuste específicos.
- Demostración educativa de evaluación no representativa: ilustra por qué un conjunto de seis ejemplos no basta para estimar precisión y por qué hay que muestrear por idioma y polaridad.
- Punto de partida para ajuste fino: el modelo base subyacente puede adaptarse con datos etiquetados por idioma antes de exportar de nuevo a ONNX, aunque este repositorio no incluye ese proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los seis ejemplos de la model card no constituyen una medición de precisión y el propio autor lo advierte.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un encoder BERT en ONNX sin cuantizar, la huella típica de los pesos de la familia base está en el rango de cientos de megabytes, pero la cifra exacta no está declarada.
- GPU recomendadas: no disponible; el artefacto está pensado para inferencia en CPU vía ONNX.
- GPU de consumo: cabe en GPU de consumo por tamaño de modelo, pero no hay datos de latencia ni mediciones declaradas.
- Opciones de despliegue: ONNX Runtime, Transformers.js y cualquier runtime compatible con ONNX; no se mencionan vLLM, TGI, llama.cpp ni Ollama (no aplicables a un encoder ONNX de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Aishaaaaaahdiei3u/multilingual-stars-evaluation` | Artefacto ONNX de evaluación sobre BERT | No disponible | No disponible | ar, en (declarados) | No disponible | HF, 0 descargas |
| `nlptown/bert-base-multilingual-uncased-sentiment` | BERT encoder, 5 clases de estrellas | No disponible | No disponible | Multilingüe | No disponible en esta ficha | HF (modelo base) |
| `Xenova/bert-base-multilingual-uncased-sentiment` | Conversión ONNX del anterior | No disponible | No disponible | Multilingüe | No disponible en esta ficha | HF |

No hay datos de rendimiento publicados para ninguna de las alternativas dentro de la información disponible, por lo que no se compara precisión.

## Limitaciones y advertencias

- Las pruebas del autor muestran incoherencias claras en árabe: «الطعام سيئ» (comida mala) obtiene 3 estrellas y «الخدمة سيئة» (servicio malo) obtiene 4 estrellas.
- El modelo base es «uncased» y fue entrenado principalmente con reseñas, por lo que la etiqueta multilingüe no implica equivalencia de calidad entre idiomas.
- La licencia no está declarada, lo que impide determinar condiciones de uso comercial sin consultar la del modelo base y la de la conversión de Xenova.
- El repositorio tiene 0 descargas y 0 likes y se creó y actualizó en el mismo instante, señal de que no ha sido revisado ni validado por terceros.
- No hay datos de sesgo, toxicidad ni robustez frente a entradas adversas.
- Riesgo de alucinación no aplicable en sentido generativo (salida limitada a una clase ordinal), pero sí de falsos positivos y negativos silenciosos en la predicción de estrellas.
- No se declaran límites de longitud de secuencia ni comportamiento ante truncamiento.
- En producción, cualquier uso de la clasificación de sentimiento en árabe requeriría evaluación sobre un conjunto etiquetado y, previsiblemente, ajuste fino adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/multilingual-stars-evaluation
- Modelo base: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Conversión ONNX citada por el autor: https://huggingface.co/Xenova/bert-base-multilingual-uncased-sentiment
