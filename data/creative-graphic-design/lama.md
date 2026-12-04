# creative-graphic-design/lama

## Resumen

LaMa (Resolution-robust Large Mask Inpainting with Fourier Convolutions) es un modelo de eliminación de contenido y relleno de imágenes (inpainting) desarrollado originalmente por Samsung AI Center y publicado en arXiv en 2021. Esta ficha concreta, `creative-graphic-design/lama`, es un paquete de conversión a la librería `transformers` del checkpoint `big-lama`, que permite cargar los pesos originales mediante las interfaces estándar de Hugging Face (pipeline `image-to-image` y procesador de imagen).

El modelo resuelve el problema del inpainting de alta resolución: rellena regiones enmascaradas de una imagen RGB preservando los píxeles no enmascarados, con capacidad de generalizar a huecos grandes y resoluciones superiores a las vistas en entrenamiento. Su innovación central son las convoluciones de Fourier, que aportan un campo receptivo global con coste computacional bajo, algo crítico cuando la máscara cubre áreas extensas.

Con 51.057.027 parámetros (unos 51 M), el modelo es muy ligero (repo de 0,2 GB en safetensors) y está pensado para investigación y edición de imágenes. La licencia del checkpoint no está declarada por el repositorio upstream, lo que constituye una advertencia importante para uso comercial. Los datos de entrenamiento (Places365-Challenge) limitan su uso a investigación y educación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de inpainting con convoluciones de Fourier (Fourier convolutions), encoder-decoder con skip connections |
| Parametros totales | 51.057.027 (aproximadamente 51 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo no procesa texto) |
| Licencia | other — `lama-checkpoint-terms-not-stated` (términos del checkpoint no declarados por upstream; código fuente Apache-2.0) |
| Formato de pesos | safetensors (librería transformers) |
| Tarea | image-to-image / image-inpainting |
| Modelo base | smartywu/big-lama (espejo de los pesos oficiales big-lama) |
| Entrada | imagen RGB + máscara en escala de grises (L) |
| Preprocesado | padding a múltiplo de 8, crop de la predicción al tamaño de entrada |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

LaMa emplea una arquitectura de inpainting basada en convoluciones de Fourier, que sustituyen parte de las convoluciones espaciales por operaciones en el dominio de la frecuencia. Esto proporciona un campo receptivo global sin el coste cuadrático de la atención, lo que permite manejar máscaras grandes y resoluciones altas de forma robusta. El modelo sigue un esquema encoder-decoder con conexiones residuales y genera la imagen completada preservando los píxeles originales fuera de la máscara.

El checkpoint `big-lama` fue entrenado sobre Places365-Challenge, un dataset de escenas con términos que restringen su uso a investigación y educación no comercial. El paquete de esta ficha no reproduce el entrenamiento: se limita a convertir los pesos publicados al formato de `transformers`. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de visión de este tipo). La innovación técnica destacable es el uso de convoluciones de Fourier para inpainting de alta resolución.

## Capacidades

- Relleno de regiones enmascaradas en imágenes RGB (inpainting) preservando los píxeles no enmascarados.
- Manejo de máscaras de gran tamaño y resoluciones altas gracias al campo receptivo global de las convoluciones de Fourier.
- Preprocesado integrado: padding a múltiplo de 8 y recorte de la predicción al tamaño original.
- Compatible con las interfaces `transformers` (pipeline `image-to-image` y procesador de imagen).
- Integración en aplicaciones de edición de imágenes mediante llamada con imagen RGB y máscara en escala de grises.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión descriptiva, audio ni generación de texto.

## Casos de uso

- Eliminación de objetos no deseados en fotografías: se pasa la imagen y una máscara sobre el objeto; el modelo rellena el hueco con contenido coherente, adecuado por su robustez ante máscaras grandes.
- Restauración de imágenes antiguas o dañadas: se enmascaran arañazos, manchas o zonas deterioradas y el modelo reconstruye la textura, aprovechando su campo receptivo global.
- Edición de imágenes en aplicaciones de diseño gráfico: integración del pipeline en herramientas que permiten al usuario pintar una máscara y obtener el relleno en una sola llamada.
- Limpieza de marcas de agua o logotipos en flujos de preprocesado de datasets de investigación (respetando los términos de las imágenes de entrada).
- Relleno de regiones faltantes en pipelines de aumento de datos o reconstrucción de imágenes incompletas en investigación.
- Prototipado rápido en cuadernos de investigación: al ser un modelo de ~51 M de parámetros y 0,2 GB, se puede cargar y ejecutar en CPU para pruebas con casos fijos, como demuestra la suite de paridad del autor.

## Benchmarks y rendimiento

El autor declara en el model-index una evaluación de paridad con el proveedor original sobre "LaMa reference fixtures": tres casos fijos de entrada y máscara ejecutados en CPU, con la métrica "Bitwise inference agreement" (valor "see Parity Results", no verificado). No se han publicado resultados de benchmarks estándar (PSNR, SSIM, FID, etc.) en la información disponible.

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Image-to-image | LaMa reference fixtures (3 casos fijos, CPU) | Bitwise inference agreement | ver Parity Results | No |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~51 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso en CPU para imágenes pequeñas).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para imágenes de resolución moderada; RTX 3060/4060 o superiores son más que suficientes. Para lotes grandes o resoluciones muy altas se recomienda mayor memoria.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU para pruebas puntuales.
- Opciones de despliegue: pipeline `transformers` (image-to-image) con `LamaPipeline.from_pretrained(...).to("cuda")`; instalación vía `pip install "lama @ git+https://github.com/creative-graphic-design/design-generators.git#subdirectory=models/lama"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| creative-graphic-design/lama (esta ficha) | ~51 M | no aplica (visión) | Inpainting | other (términos no declarados) | Hugging Face, transformers |
| smartywu/big-lama | no disponible | no disponible | Inpainting | no disponible | Hugging Face (espejo de pesos) |
| LaMa original (advimman/lama) | no disponible | no disponible | Inpainting | código Apache-2.0; checkpoint sin licencia declarada | GitHub |

No se dispone en la información proporcionada de datos comparativos de rendimiento (PSNR/SSIM/FID) frente a alternativas como MAT, AOT-GAN o Stable Diffusion Inpainting, por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Licencia del checkpoint no declarada: el repositorio upstream no establece términos separados de redistribución o uso; existe una cuestión abierta al respecto (issue 368 de advimman/lama). Riesgo legal para uso comercial.
- Datos de entrenamiento restringidos: Places365-Challenge limita su uso a investigación y educación no comercial; los términos del dataset condicionan el uso del modelo.
- Los términos de las imágenes de entrada son independientes del paquete y del checkpoint; deben verificarse para cada uso.
- Riesgo de resultados poco realistas o artefactos en regiones con estructuras complejas o texturas repetitivas, aunque el modelo está diseñado para ser robusto ante máscaras grandes.
- Modelo puramente visual: no procesa texto, no soporta instrucciones en lenguaje natural ni capacidades multilingües.
- Solo se declara el idioma "en" en el repo, aunque es una etiqueta administrativa sin impacto en la inferencia visual.
- El paquete convierte pesos y no reproduce el entrenamiento; la paridad declarada no está verificada por un tercero.
- Para producción se recomienda inspeccionar los resultados y confirmar que los términos del checkpoint y de las imágenes de entrada encajan con el uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/lama
- Pesos base (espejo): https://huggingface.co/smartywu/big-lama
- Paper: https://arxiv.org/abs/2109.07161
- Repositorio fuente LaMa: https://github.com/advimman/lama/tree/786f5936b27fb3dacd2b1ad799e4de968ea697e7
- Cuestión abierta sobre licencia: https://github.com/advimman/lama/issues/368
- Repositorio del paquete de conversión: https://github.com/creative-graphic-design/design-generators
- Guía de reproducción: https://github.com/creative-graphic-design/design-generators/blob/main/models/lama/REPRODUCING.md
- Documentación transformers: https://huggingface.co/docs/transformers/index
