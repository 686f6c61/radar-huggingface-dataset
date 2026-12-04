# marinettet67/snap2recipe-app

## Resumen

Snap2Recipe es una aplicación de demostración publicada en Hugging Face por el usuario marinettet67 que combina tres modelos ONNX cuantizados a int8 para resolver una tarea de visión y generación de lenguaje: a partir de una fotografía de un plato, clasificar el tipo de comida, predecir los ingredientes presentes y generar una receta de texto. El paquete incluye la demo en Gradio y los pesos, y está etiquetado como proyecto de fin de curso (capstone) de un curso de deep learning (DL 20261).

No se trata de un modelo de lenguaje de propósito general, sino de un pipeline de tres componentes: un clasificador CNN entrenado sobre Food-101, un modelo multi-etiqueta de ingredientes con cabeza word2vec y un decodificador Transformer de recetas. Todo el conjunto se distribuye en formato ONNX con cuantización int8, lo que reduce el peso del repositorio a aproximadamente 0,1 GB y permite ejecución en CPU.

La relevancia es acotada: es un artefacto educativo y una demo funcional, no un modelo evaluado ni listo para producción. No hay resultados de benchmarks, ni información sobre el dataset de recetas, ni sobre el proceso de entrenamiento más allá de la mención al curso. La licencia es MIT, lo que facilita su reutilización con fines de aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: CNN (clasificador de platos), modelo multi-etiqueta con cabeza word2vec (ingredientes) y Transformer decoder (recetas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El sistema se compone de tres etapas encadenadas. La primera es un clasificador CNN de platos entrenado sobre Food-101, un dataset estándar de 101 categorías de comida con 1.000 imágenes por clase. La segunda es un modelo multi-etiqueta que predice ingredientes y que incorpora una cabeza basada en word2vec, presumiblemente para explotar similitudes semánticas entre ingredientes. La tercera es un decodificador Transformer que genera el texto de la receta a partir de la representación de ingredientes y plato.

No se especifican en la información disponible el número de parámetros de cada componente, el volumen de tokens de entrenamiento del decodificador, la composición del corpus de recetas, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detalla la estrategia de cuantización int8 (post-training quantization estática o dinámica) ni las métricas de degradación asociadas. La innovación técnica destacable es la integración de tres modelos heterogéneos en un único pipeline ONNX ligero y ejecutable en CPU.

## Capacidades

- Clasificación de imágenes de platos en 101 categorías de Food-101.
- Predicción multi-etiqueta de ingredientes a partir de la imagen.
- Generación de texto de recetas condicionada por plato e ingredientes.
- Ejecución en CPU gracias a la cuantización int8 de los pesos ONNX.
- Interfaz de demostración en Gradio para subir una imagen y obtener la receta.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo thinking, visión adicional, audio ni otras modalidades.

## Casos de uso

- Demostración educativa en cursos de deep learning: el pipeline ilustra la composición de visión por computador y generación de lenguaje en una sola aplicación, con código y pesos incluidos para que los alumnos lo repliquen.
- Prototipo de aplicación culinaria: un usuario sube una foto de un plato y recibe una receta aproximada, útil para validar la experiencia de usuario antes de invertir en un modelo mayor.
- Generación de borradores de recetas para blogs de cocina: el decodificador produce un texto inicial que un editor humano revisa y corrige, reduciendo el tiempo de redacción.
- Etiquetado asistido de imágenes de comida: el clasificador Food-101 y el modelo de ingredientes pueden preetiquetar lotes de fotos en un dataset culinario propio, con revisión manual posterior.
- Base para experimentos de cuantización: sirve como caso práctico para medir la pérdida de precisión al pasar los tres modelos a int8 y comparar con las versiones en punto flotante.
- Integración en una app móvil o web ligera: al pesar unos 0,1 GB y ejecutarse en ONNX Runtime, puede desplegarse en entornos sin GPU para demos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; los modelos son ONNX int8 y están pensados para ejecución en CPU.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU consumer: sí, cualquier GPU con soporte ONNX Runtime podría ejecutarlo, aunque no se especifica.
- Opciones de despliegue: ONNX Runtime y la aplicación Gradio incluida (`python app.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snap2Recipe (este) | no disponible | no disponible | Clasificacion de platos + ingredientes + receta | MIT | Hugging Face, 0 descargas |
| CLIP (OpenAI) | ~150M (ViT-B/32) | 77 tokens de texto | Vision-lenguaje general | MIT | Amplia |
| BLIP-2 | miles de millones | no disponible | Image captioning y VQA | Licencia variable | Hugging Face |
| Food-101 baselines | variable | no aplica | Clasificacion de comida | Variable | Papers with code |

La comparación es orientativa: Snap2Recipe no es un modelo de lenguaje general ni un modelo visión-lenguaje entrenado a gran escala, sino un pipeline específico de tres etapas. CLIP y BLIP-2 resuelven tareas relacionadas pero con arquitecturas y volúmenes de entrenamiento muy distintos, por lo que la comparación directa de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni métricas de calidad publicadas; se desconoce la precisión real del clasificador, del modelo de ingredientes y del decodificador.
- El clasificador está limitado a las 101 categorías de Food-101; platos fuera de ese conjunto se etiquetarán de forma incorrecta.
- El decodificador de recetas puede generar instrucciones culinarias plausibles pero incorrectas (alucinaciones), con riesgo para la seguridad alimentaria si se siguen sin revisión.
- No se documentan sesgos conocidos, pero el dataset Food-101 tiene una distribución geográfica y cultural sesgada hacia cocina occidental.
- No se especifican los idiomas soportados; la generación de recetas probablemente esté limitada al idioma del corpus de entrenamiento, no indicado.
- La licencia MIT permite uso comercial, pero al ser un proyecto de curso sin validación, no se recomienda su uso en producción sin una evaluación propia.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de mantenimiento; el soporte de la comunidad es inexistente.
- No se detalla la estrategia de cuantización ni la degradación de precisión asociada al int8.

## Enlaces

- Hugging Face: https://huggingface.co/marinettet67/snap2recipe-app
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
