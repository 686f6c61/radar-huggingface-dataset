# nebulette/ultrabert-150m-vision

## Resumen

UltraBERT 150M Vision es un modelo de lenguaje enmascarado (fill-mask) desarrollado por el usuario nebulette, obtenido por ajuste fino del modelo base dmis-lab/UltraBERT-150M. Su particularidad es que incorpora "in-fusion vision modules", un mecanismo que permite procesar indistintamente texto o parches de imagen dentro de la misma arquitectura, sin depender de un codificador visual separado. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

El modelo resuelve el problema de unificar la representacion de texto e imagen en un unico espacio semantico mediante dos objetivos de entrenamiento: el emparejamiento de tokens de texto y vision (de forma que el embedding pooled se mantenga aproximadamente constante con independencia de la modalidad de entrada) y la prediccion de tokens enmascarados centrada en bigramas. A diferencia de alternativas como MNN vision o UltraVBERT, no requiere un encoder visual externo ni esta limitado a una sola modalidad de entrada.

Con 305,5 millones de parametros reales en safetensors y un repositorio de 2,4 GB, se trata de un modelo compacto pensado para tareas de representacion y enmascarado, no para generacion autoregresiva. Su relevancia actual reside en la tendencia a integrar vision directamente en el tronco del transformer en lugar de acoplar encoders independientes, lo que simplifica el despliegue y reduce el numero de componentes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT con modulos de vision "in-fusion" |
| Parametros totales | 305.567.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-150M, un transformer encoder de tipo BERT orientado a fill-mask, y le anade modulos de vision integrados en el propio tronco ("in-fusion vision modules"). La model card no detalla el numero de capas, dimension oculta ni cabezas de atencion, por lo que esos datos no estan disponibles. La innovacion principal es la ausencia de un encoder visual separado: los parches de imagen se proyectan e inyectan en la misma pila de atencion que los tokens de texto, de modo que el modelo acepta tanto secuencias de etiquetas separadas por comas como secuencias con marcadores de imagen.

El entrenamiento persigue dos objetivos explicitos. El primero es el emparejamiento de tokens de texto y vision, buscando que el embedding pooled sea aproximadamente el mismo con independencia de la modalidad de entrada; la model card advierte que dichos embeddings pueden diferir por un vector constante sin perder el significado semantico. El segundo es la prediccion de tokens enmascarados centrada en bigramas. Los datos de entrenamiento provienen de 50.000 etiquetas comunes de booru en gelbooru, con al menos una etiqueta unica por imagen de muestra. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO, algo esperable en un modelo encoder de estas caracteristicas. La model card cita tres referencias (2610.15028, 2610.39302 y 2611.17334) sin titulo ni enlace directo.

## Capacidades

- Relleno de mascaras (fill-mask) sobre texto en ingles, con enfasis en la prediccion de bigramas.
- Procesamiento de entrada visual mediante parches de imagen delimitados por el marcador de imagen, usando la misma arquitectura que el texto.
- Emparejamiento texto-imagen en un espacio de embeddings compartido, apto para tareas de similitud y recuperacion.
- Manejo de etiquetas separadas por comas como formato de entrada estructurado (etiquetas de tipo booru).
- Uso indistinto con entrada de texto o de vision, a diferencia de modelos que solo admiten una modalidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no es generativo autoregresivo).
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial de vision integrada sin encoder externo; no se mencionan modos de pensamiento ni audio.

## Casos de uso

- Etiquetado automatico de imagenes de estilo booru: el modelo predice etiquetas enmascaradas a partir de parches de imagen y etiquetas parciales, adecuado porque fue entrenado sobre 50.000 etiquetas de gelbooru con ese formato exacto.
- Recuperacion texto-imagen: al compartir espacio de embeddings entre modalidades, permite calcular similitud entre una consulta textual y una imagen para motores de busqueda visual.
- Moderacion y clasificacion de contenido visual: el emparejamiento de tokens de texto y vision facilita asignar categorias a imagenes mediante relleno de mascaras sobre listas de etiquetas.
- Completado de metadatos en catalogos de imagenes: dado un conjunto parcial de etiquetas, el modelo rellena las faltantes, util para enriquecer bases de datos de assets.
- Experimentacion en arquitecturas multimodales sin encoder separado: sirve como banco de pruebas para investigar la fusion de vision en el tronco del transformer con un modelo de solo 305 millones de parametros.
- Prototipado de pipelines de vision-lenguaje en entornos con recursos limitados: su tamano compacto permite desplegarlo en una sola GPU consumer para pruebas de concepto.
- Analisis de similitud semantica entre descripciones e imagenes en sistemas de recomendacion de contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,2 GB solo para pesos, mas activaciones y buffers; el repositorio ocupa 2,4 GB.
- En fp16/bf16: aproximadamente 0,6 GB para los pesos, holgado en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia comoda; RTX 3060, RTX 4060, RTX 4090 o superiores; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al usar custom_code, requiere cargar el codigo remoto del repositorio con transformers (trust_remote_code); no se confirma soporte en llama.cpp, Ollama, vLLM ni TGI, por lo que estas opciones deben validarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| nebulette/ultrabert-150m-vision | 305,5 M | no disponible | texto + vision integrada | Apache 2.0 | Objeto de esta ficha; sin encoder visual separado |
| nebulette/mnn-pocket-0.3b-vision | no disponible | no disponible | vision (segun model card) | no disponible | Citado como alternativa que no admite entrada de texto |
| athrael-soju/UltraVBERT | no disponible | no disponible | texto + vision con encoder separado | no disponible | Depende de un encoder visual externo |
| dmis-lab/UltraBERT-150M | no disponible | no disponible | texto | no disponible | Modelo base del que deriva este ajuste |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Al ser un modelo de fill-mask y no generativo, no es adecuado para tareas de generacion libre de texto, razonamiento multi-paso ni agentes.
- Riesgo de alucinacion y sesgos: los datos de entrenamiento provienen de etiquetas de booru de gelbooru, un dominio con sesgos propios y contenido potencialmente sensible; no se documentan evaluaciones de sesgo.
- La model card advierte que los embeddings pooled de texto e imagen pueden diferir por un vector constante, lo que exige calibracion si se usan directamente para similitud.
- La longitud de contexto no esta documentada, lo que dificulta planificar entradas largas en produccion.
- El uso de custom_code implica ejecutar codigo remoto del autor; conviene auditar el repositorio antes de desplegarlo.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de origen pueden tener condiciones adicionales que deben revisarse para uso comercial.
- El modelo tiene 43 descargas y ningun "like", lo que indica validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nebulette/ultrabert-150m-vision
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Referencia de los modulos de vision in-fusion: https://unbundling.github.io/#placement
- Alternativa MNN vision: https://huggingface.co/nebulette/mnn-pocket-0.3b-vision
- Alternativa UltraVBERT: https://huggingface.co/athrael-soju/UltraVBERT
- Referencias citadas en la model card: 2610.15028, 2610.39302, 2611.17334 (sin enlace directo disponible)
