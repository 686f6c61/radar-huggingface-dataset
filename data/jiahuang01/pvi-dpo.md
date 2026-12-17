# JiaHuang01/PVI-DPO

## Resumen

PVI-DPO es un modelo de inpainting de vídeo basado en difusión, desarrollado por Jia Huang, Hongyou Zhou y colaboradores de varias universidades (Columbia University, TU Berlin, University of Chicago, entre otras), presentado en AAAI 2027. Se trata de un post-entrenamiento del modelo DiffuEraser (lixiaowen/diffuEraser) mediante optimización directa de preferencias (DPO) con minería de preferencias consciente de región y segura para el ganador. Su propósito es rellenar regiones faltantes o no deseadas de un vídeo con detalle nítido, plausible y temporalmente estable.

El modelo resuelve dos tareas principales: restauración de fondos (background restoration) en vídeos con regiones enmascaradas y eliminación de objetos o superposiciones (marcas de tiempo, logotipos) en modo zero-shot. La arquitectura es la de DiffuEraser, compuesta por una rama de condicionamiento BrushNet y un UNet de eliminación de ruido con atención temporal, ambos en formato safetensors y precisión BF16. El repositorio ocupa 4,4 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que aplica DPO a un modelo de difusión de vídeo para mejorar la fidelidad perceptual y la coherencia temporal, superando a los métodos anteriores en métricas como DINO-D, LPIPS-D y VFID sobre los conjuntos DAVIS y YouTube-VOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo (BrushNet + UNet con atención temporal, heredada de DiffuEraser) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusión de vídeo) |
| Tipos de cuantización | no disponible; inferencia en FP16, pesos en BF16 |
| Idiomas soportados | no disponible (no aplica; modelo de vídeo) |
| Licencia | Apache 2.0 (pesos); componentes de inferencia con licencias adicionales (CreativeML OpenRAIL-M, MIT, NTU S-Lab 1.0 no comercial) |
| Formato de pesos | safetensors (BF16) en `brushnet/` y `unet_main/` |

## Arquitectura y entrenamiento

PVI-DPO hereda la arquitectura de DiffuEraser: una rama de condicionamiento BrushNet que procesa la información de la máscara y el vídeo de entrada, y un UNet de eliminación de ruido con atención temporal que genera los fotogramas restaurados. Los pesos publicados en este repositorio sustituyen las carpetas `brushnet/` y `unet_main/` del modelo base. En inferencia se ejecuta en FP16 y se apoya en componentes externos: el codificador de texto de Stable Diffusion 1.5, el tokenizador y la configuración del scheduler, el VAE `sd-vae-ft-mse` y el prior de ProPainter.

El entrenamiento consiste en un post-entrenamiento con optimización directa de preferencias (DPO) específicamente diseñada para inpainting de vídeo, con minería de preferencias consciente de región y segura para el ganador (region-aware, winner-safe). El objetivo es que el modelo prefiera reconstrucciones con mayor fidelidad perceptual y coherencia temporal. Los detalles completos del dataset de entrenamiento, el número de pasos y la composición de los datos no están disponibles en la información proporcionada.

## Capacidades

- Inpainting de vídeo: relleno de regiones enmascaradas con detalle nítido y coherente temporalmente.
- Restauración de fondos: reconstrucción de fondos en vídeos con objetos o regiones eliminadas.
- Eliminación de objetos zero-shot: eliminación de objetos (incluidas sus sombras) sin entrenamiento específico para ese objeto.
- Eliminación de superposiciones: borrado de marcas de tiempo, logotipos y otros elementos superpuestos.
- Entrada de máscara flexible: acepta la máscara como vídeo, carpeta de imágenes o una única imagen.
- Integración con SAM 2 para selección y seguimiento de objetos en la aplicación web.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes, por ser un modelo de difusión de vídeo.

## Casos de uso

- Restauración de archivo audiovisual: reconstruir regiones dañadas o ausentes en vídeos históricos o grabaciones con artefactos, rellenando huecos de forma coherente con el movimiento de la escena gracias a la atención temporal del UNet.
- Eliminación de objetos en postproducción: borrar objetos no deseados (personas, vehículos, elementos de atrezo) de clips de vídeo mediante una máscara, aprovechando la capacidad zero-shot del modelo para objetos no vistos durante el entrenamiento.
- Limpieza de superposiciones y marcas de agua: eliminar marcas de tiempo, logotipos o rótulos incrustados en vídeo antes de reutilizar el material en nuevos montajes.
- Edición interactiva en navegador: usar la aplicación web incluida (`python app.py`) para que un usuario seleccione un objeto con SAM 2, pinte una región fija o suba una máscara, y obtenga el vídeo restaurado sin escribir código.
- Restauración de fondos para vídeo generado o sintético: corregir regiones inconsistentes en vídeos producidos por otros modelos o pipelines, mejorando la continuidad del fondo.
- Investigación en difusión de vídeo: servir como referencia o punto de partida para estudiar DPO aplicado a modelos de difusión de vídeo, con código y pesos abiertos bajo Apache 2.0.
- Automatización de pipelines de limpieza de vídeo: integrar el pipeline de Python (`PVIDPOPipeline`) en flujos de procesamiento por lotes para restaurar múltiples clips con máscaras precalculadas.

## Benchmarks y rendimiento

Resultados de restauración de fondos sobre 50 vídeos de DAVIS y 507 de YouTube-VOS (tabla del paper; nueve métodos en la tabla completa del repositorio de GitHub):

| Métrica | Mejor otro método | PVI-DPO |
|---|---|---|
| DAVIS DINO-D ↓ | 0.0265 | 0.0193 |
| DAVIS LPIPS-D ↓ | 0.0401 | 0.0351 |
| DAVIS VFID ↓ | 0.9509 | 0.9417 |
| YT-VOS DINO-D ↓ | 0.0366 | 0.0261 |
| YT-VOS LPIPS-D ↓ | 0.0379 | 0.0356 |
| YT-VOS VFID ↓ | 0.9693 | 0.9462 |

En un estudio humano con 15 evaluadores, 450 elecciones de cinco vías y 30 vídeos de DAVIS, PVI-DPO fue elegido como la mejor restauración en el 49,6 % de las pruebas (el azar sería el 20 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 4,4 GB en BF16 y la inferencia se ejecuta en FP16, por lo que se requiere una GPU con memoria suficiente para el UNet, BrushNet, el VAE y el prior de ProPainter.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo y el procesamiento de vídeo, se espera que requiera GPU con al menos 16-24 GB de VRAM, aunque este dato no está confirmado.
- ¿Cabe en GPU de consumo? no disponible; no se confirma compatibilidad con tarjetas de consumo.
- Opciones de despliegue: pipeline de Python (`pvi_dpo.PVIDPOPipeline`), interfaz de línea de comandos (`pvi-dpo`) y aplicación web (`python app.py`) incluidas en el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| PVI-DPO | Inpainting de vídeo (difusión, DPO) | Apache 2.0 (pesos) | Hugging Face + GitHub | Supera a los métodos comparados en DAVIS y YT-VOS |
| DiffuEraser (lixiaowen/diffuEraser) | Inpainting de vídeo (difusión) | Apache 2.0 | Hugging Face | Modelo base del que PVI-DPO es fine-tuning |
| ProPainter | Inpainting de vídeo (prior) | NTU S-Lab 1.0 (no comercial) | Repositorio oficial | Se usa como prior en la inferencia de PVI-DPO |

No se dispone de datos comparativos detallados de parámetros, contexto o rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como modelo generativo de difusión, puede producir contenido plausible pero incorrecto en las regiones reconstruidas; la coherencia temporal no está garantizada en todos los casos.
- Limitaciones de contexto o idioma: no aplica (modelo de vídeo); no se especifican restricciones de resolución, duración o número de fotogramas.
- Restricciones de licencia: los pesos son Apache 2.0, pero en inferencia se usan componentes con licencias adicionales: Stable Diffusion 1.5 (CreativeML OpenRAIL-M), `sd-vae-ft-mse` (MIT) y el prior de ProPainter (NTU S-Lab License 1.0, solo uso no comercial). El uso comercial debe respetar todas ellas, en particular la restricción no comercial de ProPainter.
- Caveats para producción: el modelo requiere descargar componentes externos en la primera ejecución; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada; no se han publicado detalles de entrenamiento ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/JiaHuang01/PVI-DPO
- Página del proyecto: https://jiahuang-ai.github.io/PVI-DPO/
- Código en GitHub: https://github.com/jiahuang-ai/PVI-DPO
- Guía de inicio: https://github.com/jiahuang-ai/PVI-DPO#%EF%B8%8F-get-started
- Aplicación web: https://github.com/jiahuang-ai/PVI-DPO#-web-app
- Benchmarks: https://github.com/jiahuang-ai/PVI-DPO#-benchmarks
- Modelo base DiffuEraser: https://huggingface.co/lixiaowen/diffuEraser
