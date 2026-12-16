# anrihaglund/lama-manga

## Resumen

LaMa Manga es un modelo de inpainting de imágenes especializado en ilustración de estilo manga, anime y cómic, publicado por el usuario anrihaglund en Hugging Face. Se trata de una conversión a formato SafeTensors de un modelo Big-LaMa afinado sobre aproximadamente 300.000 imágenes de estilo manga y anime, pensado para rellenar regiones enmascaradas de una imagen, por ejemplo para eliminar texto, rótulos u otros elementos localizados de viñetas y páginas de cómic.

El modelo sigue la arquitectura `FFCResNetGenerator` de Big-LaMa, con 64 características base, 3 etapas de downsampling, 18 bloques residuales FFC y un máximo de 1024 características. Recibe una entrada de cuatro canales (imagen RGB más máscara binaria) y devuelve una salida RGB de tres canales. El checkpoint se distribuye en FP32 con 989 tensores y un tamaño de repositorio de 0,2 GB.

Su relevancia es práctica: el pipeline `image-to-image` de Hugging Face permite integrarlo en flujos de limpieza de arte digital y traducción de manga, donde hace falta reconstruir líneas y texturas coherentes con el dibujo circundante. No obstante, es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin métricas de evaluación publicadas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Big-LaMa `FFCResNetGenerator` (red convolucional con bloques residuales FFC) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (`lama-manga.safetensors`, 989 tensores, FP32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Big-LaMa, concretamente el generador `FFCResNetGenerator`, una red convolucional con bloques residuales de convolución rápida de Fourier (FFC) que permiten capturar contexto global además del local. La configuración declarada incluye 64 características base, 3 etapas de downsampling, 18 bloques residuales FFC y un máximo de 1024 características. La entrada es de cuatro canales (RGB más máscara binaria) y la salida de tres canales RGB.

Según la model card, el checkpoint publicado fue afinado sobre aproximadamente 300.000 imágenes de estilo manga y anime y se describe como una mejora respecto al modelo anterior `lama_mpe`. No se detallan la composición exacta del dataset, el número de tokens o pasos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO, algo que no aplica a un modelo de inpainting. La conversión a SafeTensors elimina únicamente el prefijo del wrapper de TorchScript (`model.generator.`) y preserva formas, tipos y valores de los tensores.

## Capacidades

- Inpainting de imágenes: rellena regiones enmascaradas de una imagen RGB a partir de una máscara binaria de cuatro canales.
- Especialización en ilustración: afinado para arte manga, anime y cómic, con reconstrucción de líneas, tramas y texturas coherentes con el entorno.
- Eliminación de contenido localizado: orientado a borrar texto, rótulos, bocadillos u otros elementos puntuales de viñetas.
- Integración en pipelines de imagen: compatible con el pipeline `image-to-image` de Hugging Face y con el formato SafeTensors para carga en PyTorch.
- Sin capacidades de texto, visión generalista, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de imagen.
- Sin soporte multilingüe ni modo de pensamiento: no dispone de componente lingüístico.

## Casos de uso

- Limpieza de texto en páginas de manga para traducción: se enmascara el texto original y el modelo reconstruye el fondo y las líneas, facilitando la inserción posterior de texto traducido.
- Eliminación de rótulos y marcas de agua en ilustraciones: útil para preparar arte digital antes de su publicación o reutilización.
- Restauración de viñetas escaneadas: relleno de zonas dañadas o con artefactos de escaneo en cómics y manga.
- Edición creativa de ilustraciones: sustitución de elementos localizados (objetos, personajes secundarios) manteniendo la coherencia del dibujo.
- Preprocesado en pipelines de generación aumentada: limpiar regiones antes de aplicar un modelo de generación o de recoloreado.
- Creación de datasets de arte: eliminación de texto y anotaciones para obtener imágenes limpias de entrenamiento.
- Prototipado de herramientas de edición para artistas: integración en interfaces que permitan seleccionar una región y reconstruirla automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se incluyen métricas de evaluación ni artefactos del dataset de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en FP32, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: carga directa en PyTorch con SafeTensors; pipeline `image-to-image` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|
| LaMa Manga (este modelo) | Big-LaMa `FFCResNetGenerator` | Manga, anime y cómic | MIT | Hugging Face, 989 tensores en SafeTensors |
| Big-LaMa original (`advimman/lama`) | Big-LaMa | Inpainting generalista | no disponible en la información | GitHub oficial |
| `lama_mpe` | LaMa | Inpainting generalista | no disponible en la información | Referenciado en la model card como modelo anterior |
| `anime-manga-big-lama.pt` | Big-LaMa | Manga y anime | no disponible en la información | Release de GitHub de Sanster |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Los resultados dependen de la calidad de la máscara y del contexto circundante; máscaras imprecisas producen reconstrucciones deficientes.
- El modelo puede inventar texturas o líneas de dibujo que no corresponden al contenido original.
- No debe utilizarse en escenarios donde los píxeles reconstruidos deban tratarse como contenido factual de la fuente.
- No se incluyen métricas de evaluación ni artefactos del dataset de entrenamiento, lo que dificulta validar su calidad de forma objetiva.
- La licencia del repositorio es MIT, pero la model card recomienda revisar los términos de la implementación de LaMa y del checkpoint original para redistribuciones posteriores.
- Es un modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No dispone de componente de texto ni de soporte multilingüe; cualquier tarea lingüística debe resolverse con otro modelo.
- El checkpoint se distribuye en FP32; no se documentan versiones cuantizadas ni conversiones a otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/anrihaglund/lama-manga
- Checkpoint original: https://github.com/Sanster/models/releases/download/AnimeMangaInpainting/anime-manga-big-lama.pt
- Arquitectura base LaMa: https://github.com/advimman/lama
