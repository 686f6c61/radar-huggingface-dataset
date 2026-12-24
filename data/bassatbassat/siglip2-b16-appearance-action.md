# bassatbassat/siglip2-b16-appearance-action

## Resumen

SigLIP2-B/16 appearance+action es un modelo de recuperación de personas en vídeo (*person retrieval*) desarrollado por el usuario de Hugging Face `bassatbassat`. Se trata de un ajuste fino de `timm/ViT-B-16-SigLIP2`, un encoder visión-lenguaje de arquitectura ViT-B/16 con 16 parches de tamaño 16×16, que permite puntuar *tracklets* (secuencias cortas de recortes de una misma persona) frente a descripciones textuales del tipo "un hombre con chaqueta negra hablando por teléfono".

El modelo resuelve el problema de búsqueda de personas mediante texto combinando apariencia y acción en un espacio de embeddings compartido, y se distribuye con pesos en formato `best.pt` (state dict de open_clip) además de exportaciones ONNX cuantizadas a INT8 e INT4 del encoder de imagen. Es relevante porque demuestra que un ajuste LoRA de bajo coste (2,5 GPU-horas sobre 2 × Tesla T4) sobre un SigLIP2 base puede mejorar sustancialmente el Rank-1 en conjuntos de *re-identification* de personas, con licencia Apache 2.0 y sin usar datos de DukeMTMC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (encoder de imagen y de texto tipo SigLIP2, librería open_clip) |
| Parametros totales | No disponible (encoder de imagen FP32 de 354 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, sin ventana de contexto generativa) |
| Tipos de cuantizacion | FP32 (referencia), INT8 PTQ y INT4 PTQ (encoder de imagen en ONNX) |
| Idiomas soportados | No disponibles (entrenado con descripciones en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` (state dict open_clip), `vision_int8_ptq.onnx`, `vision_int4_ptq.onnx` |

## Arquitectura y entrenamiento

El modelo parte de `timm/ViT-B-16-SigLIP2`, un encoder dual de imagen y texto con backbone ViT-B/16. Sobre ambos encoders y la proyección de imagen se aplica un ajuste fino con LoRA de rango 16, usando pérdida InfoNCE combinada con SDM (*Softmax Distance Margin*), batch de 512 sobre 2 × Tesla T4, tasa de aprendizaje 0,00028 y hasta 30 épocas con *early stopping*. El coste total de entrenamiento reportado es de 2,5 GPU-horas.

Los datos de entrenamiento provienen únicamente de splits de entrenamiento de BenSMOT, las descripciones persona-en-vídeo de Yamaguchi et al., HC-STVG, RSTPReid y las particiones PRID e iLIDS de TVPReid. El autor indica explícitamente que no se usó DukeMTMC. El modelo reportado aplica WiSE-FT con α = 0,5, es decir, promedia los pesos ajustados con los originales de SigLIP2; el archivo `best.pt` contiene los pesos ajustados antes del *blending*.

## Capacidades

- *Text-to-video person retrieval*: puntuación de *tracklets* de personas frente a descripciones textuales mediante similitud coseno en el espacio compartido.
- *Text-based person search*: búsqueda de personas por descripción de apariencia ("hombre con chaqueta negra").
- *Zero-shot image classification*, según el `pipeline_tag` declarado.
- Clasificación y recuperación de apariencia combinada con acción, aunque el rendimiento en consultas puramente de acción es muy bajo.
- Extracción de embeddings normalizados para imagen y texto (`encode_image`, `encode_text`).
- Inferencia en ONNX Runtime con modelos cuantizados INT8 e INT4 para CPU y GPU.

## Casos de uso

- Búsqueda de personas en grabaciones de CCTV: el modelo puntúa *tracklets* extraídos de un vídeo frente a consultas textuales, permitiendo localizar a un individuo por descripción de apariencia en un flujo de vigilancia autorizado.
- *Re-identification* entre cámaras: usando los embeddings de imagen del encoder, se pueden comparar recortes de personas entre distintas cámaras para asociar trayectorias.
- Análisis forense de vídeo: un investigador describe verbalmente a una persona ("mujer con abrigo rojo") y el modelo devuelve los *tracklets* con mayor similitud coseno, reduciendo el tiempo de revisión manual.
- Indexación de archivos audiovisuales: generación de embeddings por *tracklet* para construir un índice de búsqueda textual sobre material de archivo.
- Sistemas de moderación o alerta en entornos controlados: detección de personas con descripciones específicas en flujos de vídeo donde el consentimiento y la legalidad estén cubiertos.
- Evaluación de modelos de recuperación: como *baseline* ajustado para comparar técnicas de fusión apariencia+acción en conjuntos como RSTPReid o TVPReid.
- Despliegue en dispositivos con recursos limitados: la versión ONNX INT8 (90 MB) permite ejecutar el encoder de imagen en CPU a 151 ms/fotograma.

## Benchmarks y rendimiento

Tracklet Rank-1 (%) reportado por el autor con un protocolo fijo y una única semilla de entrenamiento (seed 0):

| Conjunto de prueba | Antes del ajuste | α = 0,5 (reportado) | α = 0,9 | α = 1 |
|---|---:|---:|---:|---:|
| Campus CCTV (129 consultas, privado) | 72,1 | 78,3 | 81,4 | 79,1 |
| GroOT-MOT17 combinado | 22,7 | 30,2 | 25,9 | 23,8 |
| GroOT-MOT17 apariencia | 21,8 | 27,9 | 27,9 | 27,0 |
| GroOT-MOT17 solo acción | 2,2 | 1,5 | 1,1 | 1,3 |
| RSTPReid test | 31,6 | 54,6 | 58,2 | 57,7 |
| TVPReid PRID test | 27,1 | 62,7 | 71,8 | 72,2 |
| TVPReid iLIDS test | 15,3 | 42,0 | 47,3 | 49,3 |

Rendimiento y tamaño del encoder de imagen cuantizado (medido en ONNX Runtime):

| Encoder de imagen | Tamaño (MB) | Campus Rank-1 | GroOT combinado Rank-1 | T4 ms/fotograma | CPU ms/fotograma |
|---|---:|---:|---:|---:|---:|
| FP32 (referencia, no incluido en el repo) | 354 | 78,3 | 30,2 | 11,5 | 214 |
| `vision_int8_ptq.onnx` | 90 | 80,6 | 30,2 | 12,8 | 151 |
| `vision_int4_ptq.onnx` | 50 | 74,4 | 29,7 | 13,6 | 204 |

Nota del autor: el conjunto Campus tiene 129 consultas, de modo que una consulta equivale a 0,78 puntos y las diferencias de pocos puntos son ruido. Los resultados de GroOT usan las leyendas originales; hay una versión corregida en preparación.

## Requisitos de hardware

- VRAM estimada para el encoder de imagen: en torno a 354 MB en FP32, 90 MB en INT8 y 50 MB en INT4; el encoder de texto y los overheads de open_clip añaden una cantidad marginal no detallada por el autor.
- GPU recomendadas: el autor reporta entrenamiento sobre Tesla T4; el modelo cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3080 o incluso GPUs integradas) para inferencia.
- En CPU: 214 ms/fotograma en FP32 y 151 ms/fotograma con INT8 según la medición del autor.
- En T4: 11,5 ms/fotograma en FP32, 12,8 ms en INT8 y 13,6 ms en INT4 (la cuantización reduce memoria pero no acelera de forma significativa en GPU).
- Opciones de despliegue: open_clip con PyTorch, ONNX Runtime para las exportaciones cuantizadas; no se mencionan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un modelo de embeddings de este tipo).
- Ejecución recomendada: muestrear a 8 fps (máximo 16 fotogramas), promediar embeddings en ventanas de 8 fotogramas con *stride* 4, normalizar y puntuar con la mejor ventana.

## Comparativa con modelos similares

No se proporcionan en la información disponible datos comparativos con otros modelos del mismo tipo; el propio autor indica que este es uno de cuatro modelos entrenados con los mismos datos, semilla, tamaño de batch y receta, pero no detalla los otros tres.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SigLIP2-B/16 appearance+action (este) | No disponible (ViT-B/16) | No aplica | Apache 2.0 | Hugging Face | Ajuste LoRA de SigLIP2 |
| timm/ViT-B-16-SigLIP2 (base) | No disponible (ViT-B/16) | No aplica | Apache 2.0 | Hugging Face | Punto de partida sin ajuste |
| Otros modelos del benchmark | No disponible | No disponible | No disponible | No disponible | No detallados en la información |

## Limitaciones y advertencias

- Uso solo para investigación según el autor: aunque la licencia de los pesos es Apache 2.0, los conjuntos de entrenamiento se distribuyen para investigación y deben revisarse sus términos antes de cualquier otro uso.
- Las consultas que describen únicamente una acción fallan casi siempre (Rank-1 de 1,5 en GroOT solo acción, frente a 2,2 antes del ajuste).
- Riesgo de sesgo por los conjuntos de entrenamiento: no se detalla la composición demográfica ni la distribución de género, etnia o edad.
- Riesgo de uso para vigilancia: el propio autor advierte que la tecnología puede emplearse para vigilancia y que debe usarse solo donde sea legal, con las personas informadas y sin identificar o seguir a nadie sin consentimiento.
- Limitaciones de idioma: las descripciones de entrenamiento están en inglés; no se declaran idiomas soportados.
- Los resultados con una sola semilla de entrenamiento y un conjunto de prueba de 129 consultas implican alta varianza; las diferencias de pocos puntos no son fiables estadísticamente.
- Las mediciones de GroOT usan leyendas originales y pueden cambiar con la versión corregida anunciada.
- El modelo está diseñado para recuperación de personas (*re-identification*) y su uso en producción plantea requisitos legales y éticos específicos según la jurisdicción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/bassatbassat/siglip2-b16-appearance-action)
- [Modelo base timm/ViT-B-16-SigLIP2](https://huggingface.co/timm/ViT-B-16-SigLIP2)
- [Documentación de open_clip](https://github.com/mlfoundations/open_clip)
- [Repositorio del modelo en Hugging Face (archivos en `siglip2_b16_appearance_action_v2/`)](https://huggingface.co/bassatbassat/siglip2-b16-appearance-action/tree/main)
