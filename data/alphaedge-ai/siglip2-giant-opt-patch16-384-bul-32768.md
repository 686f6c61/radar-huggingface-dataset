# alphaedge-ai/siglip2-giant-opt-patch16-384-bul-32768

## Resumen

`siglip2-giant-opt-patch16-384-bul-32768` es una version "trimmed" (recortada en vocabulario) del encoder vision-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai`. El modelo original es un encoder SigLIP 2 de tipo ViT con parche de 16x16 y resolucion de entrada de 384x384, orientado a tareas de similitud imagen-texto y clasificacion de imagenes zero-shot. La version recortada reduce el vocabulario de 256.000 a 32.768 tokens (un 87,20% menos) y el numero de parametros de 1.871.885.426 a 1.614.722.162 (un 13,74% menos), lo que se traduce en un repositorio de 6,5 GB con pesos en safetensors.

El objetivo del recorte es especializar el modelo en bulgaro (`bg`) y reducir la huella de memoria, manteniendo un comportamiento cercano al original para ese idioma. El vocabulario se selecciono minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` mediante la tecnica de trimming documentada por Hugging Face. Es relevante ahora porque permite desplegar un encoder SigLIP 2 de gran tamano en entornos con restricciones de memoria sin renunciar a la arquitectura original, a costa de perder cobertura multilingue.

El modelo se distribuye bajo licencia Apache 2.0, con la libreria `sentence-transformers` y el pipeline `zero-shot-image-classification`. Su uso principal es la comparacion imagen-texto y la clasificacion zero-shot en bulgaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT, patch 16x16, resolucion 384x384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de vision-lenguaje, sin ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los metadatos) |
| Idiomas soportados | bulgaro (`bg`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-giant-opt-patch16-384`: un encoder de vision por transformer (ViT) con parches de 16x16 y resolucion de entrada de 384x384, entrenado con el objetivo de similitud imagen-texto de SigLIP 2. La innovacion de SigLIP 2, segun el paper arXiv:2502.14786, incluye mejoras en comprension semantica, localizacion y caracteristicas densas, asi como un enfoque multilingue para encoders vision-lenguaje.

Sobre ese modelo base, `alphaedge-ai` aplica un proceso de trimming de vocabulario: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en bulgaro y se eliminan del vocabulario los tokens poco usados en ese idioma. El resultado reduce el vocabulario de 256.000 a 32.768 tokens y los parametros en un 13,74%. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF, DPO u otras fases de ajuste en el proceso de recorte.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en bulgaro.
- Similitud imagen-texto (embeddings conjuntos de imagen y texto) con `sentence-transformers`.
- Generacion de embeddings de imagen y de texto para busqueda y recuperacion multimodal.
- Capacidades multilingues limitadas al bulgaro; el recorte de vocabulario degrada el rendimiento en otros idiomas.
- No es un modelo generativo de texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo "thinking", vision generativa ni audio.

## Casos de uso

- Clasificacion automatica de imagenes en bulgaro: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en bulgaro para categorizar imagenes sin entrenamiento adicional, aprovechando el vocabulario recortado y la reduccion de memoria.
- Busqueda multimodal en bulgaro: generar embeddings de imagen y texto con `sentence-transformers` y comparar similitudes para recuperar imagenes a partir de consultas textuales en bulgaro.
- Moderacion de contenido visual: etiquetar imagenes con categorias en bulgaro para filtrar contenido no deseado en plataformas dirigidas a publico bulgaro.
- Organizacion de catalogos de producto: clasificar imagenes de productos con etiquetas en bulgaro para inventarios y recomendaciones.
- Anotacion asistida de datasets: preetiquetar imagenes con categorias en bulgaro antes de revision humana, reduciendo el coste de anotacion.
- Filtrado de imagenes en pipelines de datos: usar los embeddings para deduplicar o agrupar imagenes por similitud semantica en bulgaro.
- Despliegue con restricciones de memoria: al ser un 13,74% mas pequeno que el original, es adecuado para entornos donde el modelo base no cabe, siempre que el dominio sea bulgaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.614.722.162 parametros en precision completa (fp32) serian aproximadamente 6,5 GB, y en fp16/bf16 alrededor de 3,2 GB, sin contar activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs con al menos 8-16 GB de VRAM en fp16.
- Cabe en GPU consumer: previsiblemente si en GPUs con 8 GB o mas en fp16, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-bul-32768` | 1.614.722.162 | 32.768 | bulgaro | apache-2.0 | no disponible |
| `google/siglip2-giant-opt-patch16-384` (base) | 1.871.885.426 | 256.000 | multilingue | no disponible en la informacion | no disponible |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo recortado es un 13,74% mas pequeno que su base y reduce el vocabulario un 87,20%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar el rendimiento frente al modelo base.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco usados en bulgaro, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no sirve para generacion de texto, codigo, matematicas ni razonamiento.
- Riesgo de alucinacion en clasificacion zero-shot: las etiquetas candidatas deben estar en bulgaro y bien definidas; etiquetas fuera de dominio pueden producir puntuaciones poco fiables.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base SigLIP 2.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- Caveat para produccion: el modelo esta especializado en bulgaro; no debe usarse como encoder multimodal generalista sin validar el rendimiento en el idioma objetivo.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-bul-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
