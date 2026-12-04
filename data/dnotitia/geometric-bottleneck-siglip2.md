# dnotitia/geometric-bottleneck-siglip2

## Resumen

Geometric-bottleneck-siglip2 es un artefacto de investigación publicado por dnotitia que parte de `google/siglip2-so400m-patch16-256`, un codificador visión-lenguaje de tipo SigLIP-2 con torre de visión de 400M de parámetros y parches de 16x16 a 256 píxeles. La modificación consiste en sustituir únicamente los tres primeros bloques del codificador de texto (de un total de 27) por pesos calibrados, manteniendo intactas la torre de visión, los 24 bloques de texto restantes y la cabeza de proyección. El resultado es un modelo de 1.135 millones de parámetros totales orientado a clasificación de imágenes zero-shot y recuperación multimodal multilingüe.

El problema que aborda es la brecha de rendimiento de los codificadores visión-lenguaje multilingües en idiomas de bajos recursos: según la model card, estos modelos quedan más de 30 puntos porcentuales por detrás del inglés en tareas de recuperación. El trabajo localiza la causa no en una dirección lineal de idioma en la salida, sino en una deriva de trayectoria por idioma del estado oculto EOS agrupado a medida que aumenta la profundidad de la red. Calibrar solo los tres primeros bloques, acercando la proyección de cada idioma al centroide de contenido paralelo, recupera buena parte de esa brecha sin tocar la mitad congelada del modelo.

La relevancia actual reside en que demuestra que una intervención quirúrgica y de bajo coste (2000 pasos de entrenamiento sobre un subconjunto de CC12M traducido) puede mejorar sustancialmente idiomas como suajili (+23,3 pp en R@1) o telugu (+26,5 pp) sin degradar el rendimiento en idiomas de altos recursos. Es un artefacto de investigación, no un modelo listo para producción, y su licencia Apache 2.0 heredada del modelo base permite uso comercial con las cautelas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (torre de visión ViT + torre de texto bidireccional), SigLIP-2 |
| Parametros totales | 1.135.670.962 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (max_length en el procesador) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | en, fr, de, es, zh, ko, bn, fil, hi, sw, te |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP-2 SO400M con parches de 16x16 a 256 píxeles: una torre de visión tipo ViT y una torre de texto bidireccional de 27 bloques con pooling del último token (EOS fijo) y una longitud máxima de 64 tokens. La innovación no está en la arquitectura, que es idéntica al modelo base, sino en el procedimiento de calibración: solo se reemplazan los pesos de los tres primeros bloques del codificador de texto. La torre de visión nunca se entrena y permanece byte a byte idéntica al modelo público congelado, igual que los 24 bloques de texto restantes y la cabeza de proyección.

El entrenamiento usa un objetivo InfoNCE combinado con un término de alineamiento (λ·(1 − coseno al centroide de contenido paralelo)) con λ_align = 1.0, temperatura 0.02, learning rate 0.00024, weight decay 0.05 y 2000 pasos con 200 de warmup, en precisión bfloat16. Los datos provienen de un subconjunto de subtítulos de CC12M traducidos automáticamente a los 11 idiomas del pool. La hipótesis técnica subyacente es que la brecha multilingüe no es una dirección lineal separable en la salida (borrarla con LEACE o INLP deja la recuperación dentro de ~1,5 pp), sino una deriva de trayectoria dependiente de la profundidad que se corrige calibrando las primeras capas.

## Capacidades

- Clasificación de imágenes zero-shot mediante similitud texto-imagen.
- Recuperación multimodal imagen-texto y texto-imagen (retrieval).
- Codificación de texto multilingüe en 11 idiomas: inglés, francés, alemán, español, chino, coreano, bengalí, filipino, hindi, suajili y telugu.
- Codificación de imágenes idéntica al modelo base SigLIP-2 SO400M.
- Representaciones normalizables para búsqueda por similitud coseno.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un codificador, no un modelo generativo.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes con embeddings de la torre de visión y consultar en lenguaje natural en cualquiera de los 11 idiomas, aprovechando que la codificación visual no ha cambiado respecto al base.
- Moderación y etiquetado zero-shot de imágenes: clasificar contenido en categorías definidas por texto sin entrenamiento adicional, con etiquetas redactadas en español, francés o alemán.
- Recuperación de imágenes para mercados de bajos recursos: desplegar búsqueda imagen-texto en suajili, telugu o bengalí, donde el modelo base cae a R@1 de 5,2-12,4 y este modelo alcanza 31,7-35,7.
- Accesibilidad y descripción de imágenes: emparejar imágenes con descripciones candidatas en múltiples idiomas para sistemas de narración automática o verificación de subtítulos.
- Filtrado y deduplicación de datasets multimodales: usar los embeddings para detectar pares imagen-texto mal alineados o duplicados en corpus multilingües.
- Investigación en sesgos lingüísticos: servir como línea base calibrada para estudiar la brecha entre idiomas de altos y bajos recursos en codificadores visión-lenguaje.
- Sistemas de recomendación visual: calcular similitud entre preferencias textuales del usuario e imágenes del inventario en su idioma nativo.

## Benchmarks y rendimiento

Resultados medidos en XM3600 (Crossmodal-3600), subconjunto fijo de 1000 imágenes, recuperación imagen-a-texto R@1, bfloat16. La columna "congelado" es el modelo base sin modificar medido en el mismo arnés.

| Idioma | Nivel | Congelado | Este modelo | Delta |
|---|---|---|---|---|
| Inglés (en) | HRL | 66,1 | 70,4 | +4,3 |
| Francés (fr) | HRL | 78,2 | 82,6 | +4,4 |
| Alemán (de) | HRL | 33,7 | 43,8 | +10,1 |
| Español (es) | HRL | 64,1 | 67,4 | +3,3 |
| Chino (zh) | HRL | 63,8 | 70,5 | +6,7 |
| Coreano (ko) | HRL | 74,0 | 77,0 | +3,0 |
| Bengalí (bn) | LRL | 30,2 | 42,7 | +12,5 |
| Filipino (fil) | LRL | 26,9 | 44,9 | +18,0 |
| Hindi (hi) | LRL | 33,5 | 38,4 | +4,9 |
| Suajili (sw) | LRL | 12,4 | 35,7 | +23,3 |
| Telugu (te) | LRL | 5,2 | 31,7 | +26,5 |
| Media HRL-6 | | 63,32 | 68,62 | +5,30 |
| Media LRL-5 | | 21,64 | 38,68 | +17,04 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,3 GB de pesos más activaciones; con 4-6 GB de VRAM es suficiente para lotes pequeños.
- En float32 la huella ronda los 4,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores; también en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers (referencia), vLLM no aplica para codificadores de este tipo, TGI con soporte de embeddings, ONNX Runtime y exportación a TensorRT para producción.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un codificador de 1,1B de parámetros con secuencias de 64 tokens, la latencia por lote es baja en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto texto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dnotitia/geometric-bottleneck-siglip2 | 1,13B | 64 tokens | 11 | Apache 2.0 | Calibración de 3 bloques de texto; mejoras de hasta +26,5 pp en LRL |
| google/siglip2-so400m-patch16-256 | 1,13B | 64 tokens | Multilingüe (amplio) | Apache 2.0 | Modelo base; referencia congelada en la tabla de benchmarks |
| google/siglip2-base-patch16-256 | ~375M | 64 tokens | Multilingüe | Apache 2.0 | Variante más pequeña; menor capacidad de recuperación |
| openai/clip-vit-large-patch14 | ~428M | 77 tokens | Principalmente inglés | MIT | Referencia CLIP clásica; sin enfoque multilingüe |

## Limitaciones y advertencias

- Específico de idioma: la calibración se entrena solo para los 11 idiomas listados; no se transfiere a idiomas no vistos y puede degradar el rendimiento en ellos.
- Alcance de vocabulario visual: las mejoras se miden en subtítulos de imágenes; la prosa abstracta se beneficia mucho menos.
- No alcanza la paridad: el nivel LRL mejora sustancialmente (media 38,68 frente a 21,64) pero sigue lejos del nivel HRL (68,62).
- Ejecución única: no se reporta varianza entre semillas para este checkpoint, por lo que la robustez de las ganancias no está cuantificada.
- Riesgo de alucinación: al ser un codificador de similitud, no genera texto, pero puede producir emparejamientos falsos positivos en clasificación zero-shot con etiquetas ambiguas.
- Contexto de texto limitado a 64 tokens, insuficiente para descripciones largas o documentos.
- Licencia Apache 2.0 heredada del modelo base; los pesos contienen parámetros del modelo original, por lo que se aplican sus términos.
- Artefacto de investigación: no hay garantías de soporte, mantenimiento ni validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnotitia/geometric-bottleneck-siglip2
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-256
- Repositorio de código: https://github.com/dnotitia/geometric-bottleneck
- Paper citado: Han, Moon, Zhakatayev, Cha y Lee, "Where Do Multilingual Vision-Language Encoders Fail on Low-Resource Languages?", EMNLP 2026, pp. 19474-19505.
