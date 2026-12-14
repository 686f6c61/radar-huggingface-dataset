# lylybig8/Marco-Nano-hau-500k-top8-lora-r64

## Resumen

Marco-Nano-hau-500k-top8-lora-r64 es un checkpoint de entrenamiento publicado por el usuario lylybig8 en Hugging Face. Se trata de un ajuste fino mediante LoRA (rango 64) sobre el modelo base lylybig8/Marco-Nano-Base, con una configuración de mezcla de expertos (MoE) con top-8 y un volumen de entrenamiento de 500k (presumiblemente pasos o muestras, no especificado en la información disponible). El repositorio contiene pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador.

La relevancia de esta ficha es limitada: el modelo no cuenta con descargas ni interacciones, no dispone de model card técnica descriptiva (solo un README de tipo manifiesto de subida) y no se han publicado resultados de evaluación. Su interés principal es como artefacto de entrenamiento reproducible para quien quiera inspeccionar el proceso de ajuste LoRA sobre una arquitectura MoE multilingüe, no como modelo listo para producción.

La información disponible no permite determinar parámetros totales, longitud de contexto, composición del dataset ni licencia. Todo lo que sigue se basa exclusivamente en los metadatos del repositorio y en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), top-8; detalles del transformer no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE top-8, número de expertos no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (según tag); lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags); checkpoints y estados de optimizador en el repo |
| Modelo base | lylybig8/Marco-Nano-Base |
| Metodo de ajuste | LoRA con rango 64 |
| Tamano del repositorio | 3.7 GB |
| Volumen de entrenamiento | 500k (unidad no especificada) |

## Arquitectura y entrenamiento

El modelo se describe como una mezcla de expertos (MoE) con enrutamiento top-8, ajustada mediante LoRA de rango 64 sobre el modelo base Marco-Nano-Base. No se dispone de información sobre el número total de expertos, la dimensión del modelo, el número de capas ni la estrategia de enrutamiento (por ejemplo, si usa top-8 sobre cuántos expertos candidatos). El tag "training-checkpoints" y el contenido del README indican que el repositorio preserva estados intermedios y estados de optimizador, lo que sugiere que se publica como artefacto de entrenamiento más que como release final.

No se especifican los datos de entrenamiento: ni el número de tokens, ni la composición del corpus, ni si hubo fases de RLHF o DPO. El sufijo "hau" en el nombre no se explica en la información disponible. El README advierte que los directorios de checkpoint sin archivos de pesos se conservan tal cual y no deben asumirse reanudables, y que los adaptadores de origen pueden retener rutas de servidor originales, por lo que es necesario cargar explícitamente el repositorio Base público correspondiente.

## Capacidades

- Generación de texto multilingüe: el tag "multilingual" sugiere cobertura de varios idiomas, aunque no se detalla cuáles.
- Razonamiento y mezcla de expertos: la arquitectura MoE top-8 permite activar un subconjunto de expertos por token, aunque no hay datos sobre calidad o especialización de los expertos.
- Ajuste LoRA: al ser un checkpoint LoRA r64, puede cargarse junto con el modelo base para reproducir el ajuste.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre ajuste LoRA en arquitecturas MoE: el repositorio incluye estados de optimizador y checkpoints intermedios, lo que permite estudiar la evolución del entrenamiento y comparar el efecto del rango 64 en un MoE top-8.
- Reproducción de experimentos: cargando el adaptador junto con lylybig8/Marco-Nano-Base se puede replicar el ajuste y verificar la correspondencia de archivos mediante UPLOAD_MANIFEST.json.
- Auditoría de artefactos de entrenamiento: el README documenta la preservación byte a byte de model cards originales y atributos Git en original_metadata/, útil para trazabilidad.
- Base para futuros ajustes: al ser un checkpoint intermedio, puede servir como punto de partida para continuar el entrenamiento o aplicar nuevas fases de alineamiento.
- Evaluación comparativa de checkpoints: los estados intermedios permiten medir cómo evoluciona el rendimiento a lo largo del entrenamiento en tareas multilingües.
- Docencia y formación: útil como ejemplo práctico de estructura de repositorio de entrenamiento con manifiesto de subida y checkpoints no reanudables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (3.7 GB) incluye pesos, checkpoints y estados de optimizador, por lo que no equivale al tamaño del modelo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer los parámetros totales y activos.
- Opciones de despliegue: no se documentan; al ser un adaptador LoRA sobre un MoE, requeriría cargar el modelo base con frameworks compatibles (por ejemplo, vLLM o TGI si el base lo soporta), pero no hay confirmación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia o con especificaciones verificables en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de model card técnica: no hay información sobre datos de entrenamiento, evaluación ni uso previsto.
- Licencia no especificada: no se puede confirmar el uso comercial; debe consultarse el repositorio base y el manifiesto de subida.
- Checkpoints no reanudables: el README advierte que los directorios sin pesos no deben asumirse reanudables.
- Rutas de servidor en adaptadores: los configs de adaptador pueden retener rutas originales; es necesario cargar explícitamente el repositorio Base público.
- Riesgo de alucinación y sesgos: no evaluado; sin benchmarks ni análisis de sesgos disponibles.
- Cobertura idiomática incierta: el tag "multilingual" no detalla idiomas ni calidad por idioma.
- Madurez: 0 descargas y 0 likes; sin validación comunitaria.
- Fecha de creación futura (2026-12-14): metadato atípico que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-hau-500k-top8-lora-r64
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
