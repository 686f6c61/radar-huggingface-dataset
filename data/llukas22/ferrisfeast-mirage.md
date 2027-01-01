# LLukas22/ferrisfeast-mirage

## Resumen

FerrisFeast Mirage es un ajuste fino mediante LoRA del modelo multimodal Cactus Mirage, desarrollado por LLukas22 sobre la base de Cactus-Compute. Su tarea es identificar los alimentos presentes en una foto de una comida y devolver sus nombres en alemán, junto con una estimación aproximada del peso en gramos. Está pensado para ejecutarse en el navegador a través del motor WebAssembly de Cactus, lo que lo convierte en una opción orientada a dispositivos locales.

El modelo parte del Cactus Mirage original y añade un adaptador LoRA de rango 32 fusionado en el decodificador; el codificador visual, la detección de cajas y el lector de texto permanecen sin cambios. La versión actual no se entrenó con tablas nutricionales, a diferencia de la anterior, por lo que no debe emplearse para etiquetado nutricional. Su relevancia radica en el despliegue en el navegador con un tamaño muy reducido y en su especialización en alimentos en alemán, aunque con un rendimiento limitado que exige validación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto derivado de Cactus Mirage (decodificador con LoRA de rango 32 fusionado); codificador visual, detección de cajas y lector de texto sin cambios |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuye un archivo `mirage.cact` de 22 MB para el motor Cactus |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | `mirage.cact` (formato del motor Cactus) y `mirage_ferrisfeast_lora.safetensors` (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Cactus Mirage con rango 32 y alfa 64, fusionado en el decodificador y reexportado con `cactus-compute` 4.4.1. Los componentes de visión, detección de cajas y lectura de texto del modelo base se mantienen intactos. El resultado se distribuye como un archivo `mirage.cact` de 22 MB para ejecución en el motor Cactus, además del adaptador LoRA en safetensors.

El entrenamiento utilizó el conjunto de datos LLukas22/ferrisfeast-mirage-data, con 26.944 fotos de entrenamiento, 583 de validación y 883 de test. Se realizaron 4 épocas con tamaño de lote 16 y tasa de aprendizaje 2e-4. Se eligió la época 4 por su mejor desempeño en el nombrado de alimentos en validación, aunque la pérdida de validación fue mínima tras la época 2. No se emplearon fotos de usuarios de FerrisFeast.

## Capacidades

- Identificación de alimentos en imágenes de comidas con nombres en alemán.
- Detección de alimentos en platos y fotos de recetas.
- Generación de descripciones de ingredientes típicos de platos mixtos (receta habitual, no lo que aparece literalmente en la foto).
- Estimación aproximada del peso en gramos de los alimentos identificados.
- Ejecución en navegador mediante WebAssembly con el motor Cactus.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de alemán como único idioma declarado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Registro dietético en el navegador: el usuario fotografía su plato y el modelo propone nombres en alemán y gramos aproximados; al ejecutarse en WebAssembly, los datos no salen del dispositivo, lo que encaja con aplicaciones de privacidad.
- Aplicaciones de seguimiento de comidas en dispositivos locales: el tamaño de 22 MB permite integrarlo en apps web sin backend, aunque el usuario debe corregir los resultados por la baja precisión.
- Estimación rápida de porciones en cantinas y comedores: entrenado con fotos de Nutrition5k y Flavoria, puede dar una primera aproximación de alimentos y pesos en entornos de restauración colectiva.
- Clasificación de fotos de recetas: para imágenes de recetas (FoodSeg103) el modelo alcanza un F1 de 37,2 %, útil como etiquetado preliminar que luego se revisa.
- Herramientas educativas de nutrición en alemán: puede servir para mostrar alimentos reconocidos y fomentar la corrección manual, con la advertencia de que no debe usarse para etiquetado nutricional.
- Prototipado de asistentes de cocina multilingües con foco en alemán: como base para experimentos de visión en el navegador con el motor Cactus.

## Benchmarks y rendimiento

Evaluación con F1 de nombres de alimentos en 883 fotos retenidas (un nombre solo cuenta si coincide exactamente con el nombre alemán esperado):

| Conjunto de fotos | Versión anterior | Esta versión |
|---|---|---|
| Fotos de móvil de comidas (244) | 5,5 % | 19,3 % |
| Platos de cantina, Nutrition5k (285) | 5,2 % | 25,5 % |
| Platos de cantina, Flavoria (301) | 10,9 % | 24,1 % |
| Fotos de recetas, FoodSeg103 (53) | 29,5 % | 37,2 % |
| **Total** | **9,6 %** | **24,4 %** |

Para los gramos, en alimentos correctamente nombrados y pesados (551), el error mediano es del 50 %; responder siempre con el peso habitual del alimento daría un error del 33 %. La versión anterior no proporcionaba pesos.

## Requisitos de hardware

- El archivo `mirage.cact` ocupa 22 MB, lo que sugiere requisitos de memoria muy bajos, aunque no se publican cifras de VRAM.
- Ejecución prevista en navegador mediante WebAssembly con el motor Cactus, sin GPU dedicada necesaria según la información disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- Opciones de despliegue: motor Cactus (formato `mirage.cact`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FerrisFeast Mirage | No disponible | No disponible | F1 global 24,4 % en nombres de alimentos | Apache-2.0 | Hugging Face, motor Cactus |
| Cactus Mirage (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Versión anterior de FerrisFeast Mirage | No disponible | No disponible | F1 global 9,6 % | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (visión para estimación de porciones en alemán) en la información proporcionada.

## Limitaciones y advertencias

- Alrededor de cuatro de cada cinco alimentos en fotos de móvil se pierden o se nombran de forma distinta; el pan se nombra con demasiada frecuencia.
- La estimación de gramos es débil (error mediano del 50 %) y todos los pesos provienen de dos cantinas; no hay datos sobre fotos de móvil.
- El campo `ingredients` refleja la receta habitual del plato, no lo que aparece en la foto.
- Los platos suizos y occidentales dominan los datos; los platos asiáticos, turcos y árabes son raros.
- Esta versión no se entrenó con tablas nutricionales y no debe usarse para etiquetado nutricional.
- Debe permitirse al usuario comprobar y corregir el resultado, ya que el modelo se equivoca a menudo.
- Sesgos conocidos adicionales no documentados; riesgo de alucinación en nombres de alimentos y pesos.
- La licencia Apache-2.0 permite uso comercial, pero el rendimiento limitado desaconseja su uso sin validación humana en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LLukas22/ferrisfeast-mirage
- Modelo base Cactus Mirage: https://huggingface.co/Cactus-Compute/mirage
- Conjunto de datos: https://huggingface.co/datasets/LLukas22/ferrisfeast-mirage-data
