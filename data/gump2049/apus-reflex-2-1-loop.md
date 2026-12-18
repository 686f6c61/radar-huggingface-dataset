# gump2049/APUS-Reflex-2.1-Loop

## Resumen

APUS Reflex 2.1 Loop es un modelo de decisión multimodal desarrollado por gump2049 (con el modelo base apus-ailab/APUS-Reflex2.1) que plantea un enfoque poco habitual: en lugar de generar texto, calcula decisiones directamente en el espacio latente mediante múltiples pasadas recurrentes sobre representaciones ocultas. Acepta texto e imágenes o vídeo corto como entrada y devuelve una decisión estructurada con probabilidades (elección entre opciones, juicio binario o nivel ordenado).

La innovación principal es el mecanismo de "loop": si en la primera pasada las dos opciones más probables están a menos de 0,20 de distancia, el modelo ejecuta hasta tres pasadas adicionales usando 8 slots de memoria para transportar información entre iteraciones. Esto permite un razonamiento adaptativo en profundidad sin generar borradores textuales intermedios, lo que reduce latencia y coste en tareas de clasificación o toma de decisiones.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors (52,5 GB en el repositorio) y soporte de inglés y chino. Su relevancia actual radica en explorar una alternativa a los modelos generativos para tareas de decisión, con despliegue mediante servicio HTTP con autenticación Bearer y capacidades de visión sobre imágenes y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con capas de loop y 8 slots de memoria; codificador visual con posiciones espaciales y temporales |
| Parametros totales | no disponible (el recuento sin verificar no permite inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con un lector ("reader") que procesa texto y, opcionalmente, imágenes o vídeo. El codificador visual aporta embeddings junto con posiciones espaciales y temporales al lector. Las capas recurrentes emplean 8 slots de memoria para propagar información entre pasadas sucesivas, y la capa de lectura devuelve directamente una decisión y sus probabilidades sin generar texto intermedio.

El mecanismo de profundidad adaptativa está configurado en `loop_config.json`: por defecto permite hasta 3 pasadas cuando las dos opciones más probables se separan menos de 0,20 en probabilidad. El usuario puede fijar `passes` (1, 2 o 3) y `tau_loop` a 0 para forzar la profundidad solicitada. El modelo base es apus-ailab/APUS-Reflex2.1 y se ha afinado sobre él; no se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada en tres formatos: `choice` (elección entre opciones nombradas), `noul` (decisión binaria) y `score` (niveles ordenados).
- Procesamiento de texto y de hasta 8 imágenes estáticas ordenadas en una misma petición.
- Procesamiento de vídeo corto (hasta 60 segundos, muestreo a 2 Hz, máximo 32 fotogramas), con soporte de MP4, WebM, PNG, JPEG, WebP y GIF estático.
- Razonamiento adaptativo mediante pasadas recurrentes controladas por `passes` y `tau_loop`.
- Servicio HTTP con endpoints `/v1/systemone` y `/v1/decide` (formato `apus/1.0`), autenticación Bearer y verificación local de ficheros en el arranque.
- Idiomas inglés y chino.
- No soporta detección de cajas delimitadoras ni seguimiento de objetos.

## Casos de uso

- Moderación de contenido visual: el modelo puede evaluar hasta 8 imágenes ordenadas o un vídeo corto y devolver una decisión binaria (`noul`) sobre si el contenido cumple una política, con la ventaja de no generar texto intermedio y de poder aumentar la profundidad de cómputo cuando la confianza es baja.
- Control de calidad en líneas de producción: con decisiones `choice` sobre opciones predefinidas (por ejemplo, tipo de defecto), el modelo clasifica imágenes de inspección y usa el mecanismo de loop para casos ambiguos.
- Verificación de secuencias de vídeo: con muestreo a 2 Hz y hasta 32 fotogramas, es adecuado para confirmar si un evento breve aparece en un clip, aunque el propio autor advierte que eventos muy breves pueden caer entre fotogramas.
- Enrutamiento de peticiones en pipelines de agentes: como el modelo devuelve directamente una decisión con probabilidades, puede actuar como clasificador de intención o router entre herramientas sin coste de generación textual.
- Evaluación de orden y consistencia en pares de imágenes: el ejemplo del autor compara `before.png` y `after.png` para decidir si un cambio se ha producido, útil en flujos de verificación visual.
- Sistemas de decisión con presupuesto de latencia variable: con `passes` configurable (1 a 3), se puede fijar una pasada para casos de alta confianza y permitir pasadas adicionales solo cuando la separación entre opciones es inferior a 0,20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reporta puntuaciones de benchmark ni de leaderboard, que las evaluaciones visuales formales están pendientes y que el dataset de evaluación adjunto (8 ejemplos de texto, 12 preguntas) sirve solo para comprobar el servicio.

## Requisitos de hardware

- GPU NVIDIA compatible con Linux y Python 3.12 (requisito explícito del autor).
- VRAM estimada: no disponible; el repositorio ocupa 52,5 GB en safetensors, pero el autor advierte que el recuento de parámetros sin verificar no permite inferir tamaño ni VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: servicio propio mediante `deploy.sh` (escucha en 127.0.0.1:8000 por defecto) y cliente `httpx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala que las pasadas adicionales aumentan la latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| APUS Reflex 2.1 Loop | Decisor multimodal con loop recurrente | no disponible | Apache 2.0 | Hugging Face (gump2049) |
| apus-ailab/APUS-Reflex2.1 | Modelo base del anterior | no disponible | no disponible | Hugging Face |
| Alternativas de clasificación multimodal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- No se han publicado evaluaciones formales de texto ni de visión; los ejemplos incluidos solo verifican el funcionamiento del servicio y no miden precisión general.
- El muestreo de vídeo a 2 Hz y 32 fotogramas puede perder eventos breves.
- Límites de entrada: 8 imágenes estáticas o un vídeo de hasta 60 segundos, y 48 MiB para la petición codificada en Base64.
- No soporta cajas delimitadoras ni seguimiento de objetos.
- Aumentar el número de pasadas incrementa la latencia y puede cambiar la decisión final.
- El modelo solo cubre inglés y chino.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio para confirmar términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.1-Loop
- Dataset de evaluación: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.1-Loop-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex2.1
