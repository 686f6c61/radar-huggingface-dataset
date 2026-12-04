# dnotitia/geometric-bottleneck-msiglip

## Resumen

mSigLIP base — trunk-calibrated es un artefacto de investigación derivado de `google/siglip-base-patch16-256-multilingual`, un codificador visión-lenguaje de tipo SigLIP. Lo publica dnotitia como acompañamiento del paper "Where Do Multilingual Vision-Language Encoders Fail on Low-Resource Languages?" (EMNLP 2026). El modelo no se reentrena: se sustituyen únicamente los cuatro primeros bloques del codificador de texto por pesos calibrados, manteniendo intactos el torre de visión, los ocho bloques de texto restantes y la cabeza de proyección.

El problema que aborda es el desfase de los codificadores visión-lenguaje multilingües en idiomas de bajos recursos: según la model card, la brecha frente al inglés supera los 30 puntos porcentuales en recuperación. El paper localiza la causa no en una dirección lineal de idioma en la salida, sino en una deriva de trayectoria del estado oculto EOS agrupado a medida que aumenta la profundidad. Calibrar solo los primeros cuatro bloques acerca la proyección de cada idioma al centroide de contenido paralelo y cierra buena parte de la brecha sin modificar la mitad congelada.

Con 370,6 millones de parámetros y un repositorio de 0,7 GB, el modelo se distribuye en safetensors y es compatible con transformers. Su relevancia actual está en que demuestra una intervención quirúrgica y barata (solo un tercio del torre de texto) que mejora idiomas de bajos recursos de forma sustancial manteniendo el rendimiento en idiomas de altos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (torre de visión ViT patch16-256 + torre de texto bidireccional de 12 bloques, pooling EOS fijo, cabeza de proyección) |
| Parametros totales | 370.626.050 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | máximo 64 tokens de texto (según la model card) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bfloat16; el repo no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, fr, de, es, zh, ko, bn, fil, hi, sw, te (11 idiomas) |
| Licencia | apache-2.0 (hereda la del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP base multilingüe: un codificador de imágenes ViT con parches de 16x16 a 256x256 y un codificador de texto bidireccional de 12 bloques que aplica pooling sobre el último token (EOS fijo), con un máximo de 64 tokens. La innovación del checkpoint es que solo se calibran los cuatro primeros bloques del torre de texto; el resto de parámetros son idénticos byte a byte al modelo público congelado en la revisión `8952a4eafcde3cb7ab46b1dd629b33f8784ca9c6`.

El entrenamiento usa una función de pérdida InfoNCE más un término de alineamiento con peso λ_align = 2.0 que penaliza la distancia coseno al centroide de contenido paralelo. Se emplean tasa de aprendizaje 0,00012, temperatura 0,02, weight decay 0,05, calentamiento de 500 pasos y 12.001 pasos de un total previsto de 20.000, en precisión bfloat16. Los datos son un subconjunto de subtítulos de CC12M traducidos automáticamente a los 11 idiomas del conjunto. No se reporta RLHF ni DPO; el objetivo es puramente contrastivo.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings texto-imagen.
- Recuperación imagen-texto y texto-imagen (retrieval) en 11 idiomas, con especial mejora en idiomas de bajos recursos.
- Codificación de texto multilingüe con alineamiento cross-lingüe hacia contenido visual paralelo.
- Codificación de imágenes sin cambios respecto al modelo base (la torre de visión no se entrenó).
- Soporte de similitud coseno normalizada entre modalidades para búsqueda y ranking.
- No incluye generación de texto, tool calling, agentes, razonamiento multi-paso ni modo thinking; es un codificador, no un modelo generativo.
- Capacidades multilingües limitadas a los 11 idiomas entrenados; no se garantiza transferencia a idiomas no vistos.

## Casos de uso

- Búsqueda multimodal en catálogos: indexar imágenes de producto y consultar en swahili, telugu o bengalí para recuperar resultados relevantes, aprovechando la mejora de +25,1 y +29,2 puntos en R@1 en esos idiomas.
- Moderación y etiquetado de contenido visual: clasificación zero-shot de imágenes contra un conjunto de etiquetas textuales en varios idiomas, sin necesidad de entrenamiento específico por tarea.
- Accesibilidad y descripción de imágenes: generar candidatos de subtítulo o etiqueta en idiomas de bajos recursos comparando la imagen con frases candidatas, útil en herramientas de asistencia.
- Investigación en equidad lingüística: servir como referencia calibrada para estudiar la brecha entre idiomas de altos y bajos recursos en codificadores visión-lenguaje.
- Filtrado y curación de datasets multilingües: puntuar pares imagen-texto por similitud para descartar traducciones deficientes en corpus como CC12M traducido.
- Sistemas de recomendación visual: recuperar imágenes afines a descripciones textuales en el idioma del usuario, con latencia baja gracias a los 370 millones de parámetros.
- Análisis de contenido en redes sociales: agrupar y buscar publicaciones visuales por consultas en idiomas poco representados sin depender de APIs comerciales.

## Benchmarks y rendimiento

Resultados de la model card en XM3600 (subconjunto fijo de 1.000 imágenes), recuperación imagen-texto R@1, bfloat16. La columna "congelado" es el modelo base sin modificar medido en el mismo entorno.

| Idioma | Nivel | Congelado | Este modelo | Delta |
|---|---|---|---|---|
| Inglés (en) | HRL | 68,3 | 69,0 | +0,7 |
| Francés (fr) | HRL | 81,0 | 82,5 | +1,5 |
| Alemán (de) | HRL | 86,2 | 86,3 | +0,1 |
| Español (es) | HRL | 75,6 | 76,6 | +1,0 |
| Chino (zh) | HRL | 58,5 | 70,1 | +11,6 |
| Coreano (ko) | HRL | 71,0 | 73,2 | +2,2 |
| Bengalí (bn) | LRL | 45,5 | 58,3 | +12,8 |
| Filipino (fil) | LRL | 40,7 | 54,5 | +13,8 |
| Hindi (hi) | LRL | 37,1 | 46,5 | +9,4 |
| Swahili (sw) | LRL | 25,4 | 50,5 | +25,1 |
| Telugu (te) | LRL | 11,9 | 41,1 | +29,2 |
| Media HRL-6 | | 73,43 | 76,28 | +2,85 |
| Media LRL-5 | | 32,12 | 50,18 | +18,06 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,75 GB de pesos más activaciones; con un lote pequeño cabe holgadamente en 2-4 GB.
- VRAM estimada en float32: aproximadamente 1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4060, RTX 4090; en servidor, A100 o H100 para lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: transformers (referencia), vLLM no aplica por ser codificador, TGI no aplica; para servicio de embeddings puede usarse transformers con batching o un servidor de inferencia basado en PyTorch. No se publican pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto texto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dnotitia/geometric-bottleneck-msiglip | 370,6 M | 64 tokens | 11 | apache-2.0 | Calibración de 4 bloques de texto; mejora LRL media +18,06 pp |
| google/siglip-base-patch16-256-multilingual | 370,6 M | 64 tokens | multilingüe (amplio) | apache-2.0 | Modelo base congelado; referencia de partida |
| google/siglip-base-patch16-256 | ~203 M | 64 tokens | inglés | apache-2.0 | Variante monolingüe, menor cobertura idiomática |
| openai/clip-vit-base-patch32 | ~151 M | 77 tokens | inglés | MIT | Codificador CLIP clásico, solo inglés |

La comparación directa de rendimiento entre estos modelos no está disponible en la información proporcionada; los únicos datos cuantitativos son los de XM3600 frente al modelo base.

## Limitaciones y advertencias

- Específico de idioma: la calibración se entrenó para 11 idiomas y no transfiere a idiomas no vistos, donde puede incluso degradar el rendimiento.
- Alcance de vocabulario visual: las mejoras se miden en subtítulos de imágenes; la prosa abstracta se beneficia mucho menos.
- No alcanza la paridad: el nivel LRL mejora sustancialmente pero sigue por debajo del nivel HRL (media 50,18 frente a 76,28).
- Ejecución única: no se reporta varianza entre semillas para este checkpoint, por lo que la robustez de las mejoras no está cuantificada.
- Contexto de texto muy corto (64 tokens), lo que limita consultas largas o descripciones extensas.
- Es un codificador, no un generador: no produce texto libre ni admite tool calling ni razonamiento multi-paso.
- Riesgo de sesgo heredado del corpus CC12M y de las traducciones automáticas usadas en el entrenamiento.
- Licencia apache-2.0 heredada del modelo base; los pesos contienen parámetros del modelo base, por lo que su licencia rige el uso. Verificar términos para uso comercial en producción.
- Artefacto de investigación: no se garantiza soporte, mantenimiento ni validación fuera del entorno de evaluación del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnotitia/geometric-bottleneck-msiglip
- Modelo base: https://huggingface.co/google/siglip-base-patch16-256-multilingual
- Código del proyecto: https://github.com/dnotitia/geometric-bottleneck
- Paper citado: Han, Donghoon et al., "Where Do Multilingual Vision-Language Encoders Fail on Low-Resource Languages?", EMNLP 2026, páginas 19474-19505.
