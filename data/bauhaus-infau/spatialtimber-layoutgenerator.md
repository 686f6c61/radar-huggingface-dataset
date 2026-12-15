# Bauhaus-InfAU/SpatialTimber-LayoutGenerator

## Resumen

SpatialTimber-LayoutGenerator es un adaptador LoRA de generación condicional de imágenes construido sobre FLUX.1-schnell (Black Forest Labs) y entrenado por el grupo Bauhaus-InfAU de la Bauhaus-Universität Weimar junto con la TU Dresden, en el marco del proyecto de investigación SpatialTimber financiado por el programa Zukunft Bau. Su tarea es concreta: dado el contorno de una vivienda (muros exteriores e interiores, entrada y, opcionalmente, puntos de apoyo en la fachada) y el número de dormitorios, devuelve una etiqueta de habitación para cada celda de 0,625 m de la vivienda.

El modelo es el "Final Model v1" (paso de entrenamiento 23.805) del motor SpatialTimber Apartment_Generators 0.5.0 y constituye el paso de generación de layouts de apartamentos dentro del estudio de diseño del proyecto. No es un modelo de lenguaje ni un modelo multimodal generalista: es un modelo de difusión condicionado que pinta un plano de habitaciones en ocho pasos de denoising sobre una rejilla de 64x64 celdas (40x40 m) reescalada a 512x512 píxeles.

Su relevancia radica en que demuestra un uso muy especializado de un modelo de difusión de última generación: en lugar de generar imágenes fotorrealistas, se reutiliza el transformer de FLUX.1-schnell con un adaptador y un codificador numérico para resolver un problema de diseño arquitectónico con restricciones geométricas estrictas (esquinas en rejilla, muros ortogonales, número exacto de dormitorios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el transformer de difusion FLUX.1-schnell (modelo base congelado), con codificador numerico adicional (iCCDM model_y2h, embedding de 128) |
| Parametros totales | 133.851.904 parametros en los pesos aprendidos (`final/weights.pt`, 693 tensores, float32); el codificador de conteo suma 67.328 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la condicion espacial es una rejilla de 64x64 celdas de 0,625 m, equivalente a 40x40 m) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en float32; el motor exige bfloat16 en GPU CUDA) |
| Idiomas soportados | No disponible (el modelo no procesa texto; la entrada numerica es el numero de dormitorios, 0 a 4) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch zip archives (`.pt` con pickle): `final/weights.pt`, `final/initial_adapter.pt`, `count/numeric_initializer.pt`. El adaptador de entrenamiento base se usa en safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo se construye sobre FLUX.1-schnell congelado (transformer, VAE y scheduler; no se usa codificador de texto) y sobre el adaptador de entrenamiento FLUX.1-schnell-training-adapter de ostris, también congelado y activado durante el entrenamiento pero desactivado en inferencia. Los pesos aprendidos en este repositorio son un adaptador LoRA (693 tensores, 133.851.904 parámetros en float32) más un codificador de conteo (`numeric_encoder`, 18 tensores) que traduce el número de dormitorios a una condición de embedding. El codificador de conteo se preentrenó por separado durante 500 épocas (iCCDM `model_y2h`, embedding de 128, 67.328 parámetros).

La entrada visual es una imagen RGB de 64x64 celdas de 0,625 m (40x40 m) ampliada ocho veces a 512x512: exterior en negro, vivienda en blanco, entrada en rojo y puntos de apoyo como marcas azules de 2x2 celdas sobre puntos de rejilla de la fachada. La salida es una imagen de 512x512 que el motor decodifica tomando el color más cercano de las 12 etiquetas permitidas (salón, cocina, baños 1 a 3, dormitorios 1 a 4 ordenados por tamaño, pasillo, trastero y balcón) y aplicando voto mayoritario por bloque de 8x8. El proceso de denoising se completa en ocho pasos.

El motor de inferencia (`spatialtimber_apartments.inference.load_model`) exige un fichero `resources.json` con las rutas al proyecto, a FLUX.1-schnell y al adaptador de entrenamiento, verifica tamaños y sha256 contra un manifiesto antes de tocar la GPU, y comprueba el recuento de parámetros (133.851.904), los hashes de grupo y los hashes congelados. Requiere GPU CUDA con bfloat16; en una NVIDIA RTX PRO 6000 el modelo ocupa unos 25 GB de memoria y tarda unos 52 s en cargarse.

## Capacidades

- Generación condicional de layouts de vivienda: asigna una etiqueta de habitación a cada celda de 0,625 m de la vivienda a partir del contorno y el número de dormitorios.
- Codificación numérica de la condición de conteo (0 a 4 dormitorios) mediante un codificador dedicado preentrenado.
- Respeto de restricciones geométricas: esquinas en rejilla de 0,625 m y muros exclusivamente ortogonales.
- Manejo opcional de puntos de apoyo en la fachada para indicar dónde pueden encontrarse los muros interiores con el perímetro.
- Decodificación a 12 etiquetas de habitación (salón, cocina, baños 1 a 3, dormitorios 1 a 4, pasillo, trastero, balcón) mediante voto mayoritario por bloque de 8x8.
- Inferencia en ocho pasos de denoising sobre el transformer de FLUX.1-schnell.
- No genera muros, puertas, ventanas ni mobiliario: solo etiquetas de habitación por celda.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto.

## Casos de uso

- Generación automática de esquemas de distribución en estudios de arquitectura: el modelo produce en ocho pasos de denoising una propuesta de reparto de habitaciones sobre el contorno real de una vivienda, que el arquitecto puede revisar y refinar antes de dibujar muros y carpinterías.
- Exploración temprana de alternativas de vivienda: variando el número de dormitorios (0 a 4) y los puntos de apoyo en fachada se obtienen distribuciones distintas para el mismo contorno, útil para comparar opciones en fases de anteproyecto.
- Integración en el flujo de diseño del proyecto SpatialTimber: el modelo es el paso de layout de apartamentos del estudio de diseño del proyecto, por lo que encaja directamente en pipelines de investigación que ya usan el motor SpatialTimber Apartment_Generators 0.5.0.
- Docencia e investigación en generación de layouts: al ser un adaptador LoRA sobre FLUX.1-schnell con pesos y manifiesto verificables por sha256, sirve como caso de estudio reproducible de condicionamiento geométrico y numérico en modelos de difusión.
- Validación de requisitos de programa arquitectónico: comprobar si un contorno dado admite el número de dormitorios solicitado con las etiquetas permitidas (baños 1 a 3, dormitorios 1 a 4, salón, cocina, pasillo, trastero, balcón) antes de comprometer una solución.
- Generación de datos sintéticos para entrenar o evaluar otros modelos de layout: las salidas etiquetadas por celda en rejilla de 0,625 m pueden servir como ground truth en tareas de segmentación de planos o de predicción de distribución.
- Prototipado de herramientas de diseño asistido: al exponerse como pipeline `image-to-image` con pesos PyTorch, se puede envolver en una interfaz que reciba el contorno dibujado por el usuario y devuelva el plano etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 25 GB de memoria en GPU según la model card (medido en una NVIDIA RTX PRO 6000), con el modelo base FLUX.1-schnell, el adaptador de entrenamiento y los pesos aprendidos cargados.
- GPU recomendadas: NVIDIA RTX PRO 6000 (referencia medida por los autores); cualquier GPU CUDA con soporte de bfloat16 y al menos 25 GB de VRAM.
- Cabe en consumer GPU: no con los 25 GB indicados; no se dispone de datos para cuantizaciones alternativas.
- Tiempo de carga: unos 52 s en la RTX PRO 6000.
- Opciones de despliegue: el motor propio `spatialtimber_apartments` (`load_model` y `sample`), que exige `resources.json`, verificación de sha256 y los ficheros `.pt` por nombre; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de generación: no disponibles (solo se indica que la pintura se realiza en ocho pasos de denoising).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialTimber-LayoutGenerator | 133.851.904 (adaptador LoRA) + FLUX.1-schnell congelado | Rejilla 64x64 de 0,625 m (40x40 m) | Layout de vivienda por celda | Apache-2.0 | Hugging Face (Bauhaus-InfAU) |
| FLUX.1-schnell (Black Forest Labs) | No disponible en la informacion proporcionada | Imagen 512x512 | Generacion de imagen texto-a-imagen | Apache-2.0 | Hugging Face |
| FLUX.1-schnell-training-adapter (ostris) | No disponible en la informacion proporcionada | Adaptador LoRA | Entrenamiento de adaptadores sobre FLUX.1-schnell | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos de generación de layouts de apartamentos en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo produce etiquetas de habitación por celda: no genera muros, puertas, ventanas ni mobiliario.
- Restricciones geométricas estrictas: las esquinas del contorno deben caer en la rejilla de 0,625 m y los muros deben ser ortogonales; no se admiten formas oblicuas.
- El número de dormitorios está limitado a 0-4; aunque el codebook incluye un cuarto baño y dormitorios 5 y 6, el motor no los permite.
- Dependencia de ficheros externos: requiere FLUX.1-schnell y el adaptador de entrenamiento de ostris en revisiones concretas fijadas por el motor; sin ellos no funciona.
- Los pesos se distribuyen como archivos PyTorch con pickle. `final/weights.pt` y `final/initial_adapter.pt` cargan con `weights_only=True`, pero `count/numeric_initializer.pt` contiene arrays de numpy en el estado del generador aleatorio y exige `weights_only=False`, que puede ejecutar código: hay que verificar su sha256 antes de cargarlo.
- El motor rechaza cualquier fichero que no coincida en nombre, tamaño, sha256 y claves exactas; una copia en safetensors no sería leída por el motor.
- Requiere GPU CUDA con bfloat16 y unos 25 GB de memoria; no hay datos sobre cuantización para reducir el consumo.
- No se documentan sesgos, tasas de alucinación ni evaluación cualitativa de las distribuciones generadas en la información disponible.
- Licencia Apache-2.0 en el repositorio del adaptador, pero el uso queda condicionado a las licencias y condiciones de los modelos base (FLUX.1-schnell y el adaptador de entrenamiento), ambas Apache-2.0 según sus model cards.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy incipiente y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Bauhaus-InfAU/SpatialTimber-LayoutGenerator
- Modelo base FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Adaptador de entrenamiento FLUX.1-schnell-training-adapter: https://huggingface.co/ostris/FLUX.1-schnell-training-adapter
- Proyecto SpatialTimber (Bauhaus-Universität Weimar y TU Dresden, programa Zukunft Bau): no disponible en la información proporcionada
