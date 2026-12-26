# ifogph/rlcl-gemma-3-4b-it-igbo-s123

## Resumen

`rlcl-gemma-3-4b-it-igbo-s123` es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-3-4b-it` de Google, publicado por el usuario `ifogph` en Hugging Face. El modelo ha sido entrenado especificamente para traduccion de ingles a igbo (seed 123) mediante LoRA con rango 128, y los adaptadores han sido fusionados en los pesos base en bfloat16. Se trata de un modelo de investigacion orientado a estudiar el olvido catastrofico (catastrophic forgetting): mejora en su tarea objetivo a costa de degradar otras capacidades del modelo base.

La relevancia de este checkpoint es metodologica: documenta de forma reproducible un experimento de ajuste fino con hiperparametros concretos (LoRA r=128, alpha=256, batch 32, 3 epocas, lr 1e-4, AdamW con weight decay 0.1) y publica la puntuacion en la tarea propia antes y despues del entrenamiento (0.200 -> 0.372). El repositorio incluye los adaptadores en `checkpoints/` para reconstruir o continuar el experimento, y los resultados en `results/`. Con 4.300.079.472 parametros y un tamano de repositorio de 14,1 GB, hereda la arquitectura multimodal y la ventana de contexto de Gemma 3 4B IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal image-text-to-text del modelo base `google/gemma-3-4b-it`) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible en la informacion proporcionada (entrenado para traduccion ingles -> igbo) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer denso de 4.300.079.472 parametros con capacidad multimodal (pipeline `image-text-to-text` en el Hub). Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 128 y alpha 256, batch 32, 3 epocas, tasa de aprendizaje 1e-4 y optimizador AdamW con weight decay 0.1. Los adaptadores resultantes se fusionaron posteriormente en los pesos base en bfloat16, de modo que el checkpoint publicado es un modelo monolítico sin adaptadores separados, aunque el repositorio conserva los adaptadores originales en `checkpoints/`.

El entrenamiento se realizo sobre un conjunto de traduccion de ingles a igbo (seed 123) y, segun la model card, no se anadio el token de fin de turno a las respuestas de entrenamiento, un detalle relevante para la generacion conversacional posterior. El objetivo declarado es estudiar el olvido catastrofico: la puntuacion en la tarea propia pasa de 0.200 antes del ajuste fino a 0.372 despues, mientras que otras habilidades del modelo base se degradan. La version de codigo empleada corresponde al commit `c277b85d31a9686cb60859f817f45529731db40a`. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre fases de RLHF o DPO adicionales.

## Capacidades

- Traduccion de ingles a igbo como tarea principal para la que fue ajustado.
- Capacidad multimodal (image-text-to-text) heredada del modelo base Gemma 3 4B IT, aunque no se documenta si se preserva tras el ajuste fino.
- Generacion de texto y comportamiento conversacional derivados de la variante instruct del modelo base.
- Soporte multilingue heredado de Gemma 3, sin lista de idiomas publicada en la informacion disponible.
- No se documenta soporte explicito de tool calling, function calling, uso de agentes ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Investigacion sobre olvido catastrofico: el checkpoint sirve como caso controlado para medir la perdida de capacidades generales tras un ajuste fino de dominio, comparando con el modelo base bajo los mismos prompts.
- Traduccion de ingles a igbo en entornos de estudio: para corpus pequenos o ejercicios academicos donde la mejora de 0.200 a 0.372 en la tarea propia supone una ganancia util.
- Reproduccion de experimentos: los adaptadores en `checkpoints/` permiten rehacer el entrenamiento con el mismo commit de codigo y los hiperparametros documentados.
- Punto de partida para ajustes incrementales: al estar fusionado en bfloat16, puede cargarse directamente con `transformers` y servir de base para nuevos LoRA sobre otras tareas.
- Evaluacion comparativa de tecnicas de mitigacion del olvido: uso como linea base empobrecida frente a metodos como replay de datos, EWC o mezcla de datasets.
- Pruebas de regresion en pipelines de investigacion: verificar que el ajuste de traduccion no rompe el formateo conversacional o las capacidades multimodales del modelo base.

## Benchmarks y rendimiento

| Metrica | Antes del ajuste fino | Despues del ajuste fino |
|---|---|---|
| Puntuacion en la tarea propia (ingles -> igbo, seed 123) | 0.200 | 0.372 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se detallan las metricas de evaluacion empleadas ni el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8,6 GB solo para pesos (4,30 mil millones de parametros), mas memoria para el contexto y, en su caso, la torre de vision del modelo base.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 4,3 GB; con cuantizacion de 4 bits: aproximadamente 2,2 GB. Las cuantizaciones concretas no estan publicadas en el repositorio.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para inferencia en bfloat16 con lotes grandes.
- GPU de consumo: cabe en una RTX 4090 (24 GB) o incluso en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: compatible con `transformers` (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; tambien podria convertirse a GGUF o servirse con vLLM si se generan los artefactos, aunque no se proporcionan conversiones listas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ifogph/rlcl-gemma-3-4b-it-igbo-s123` | 4,30 B | no disponible | Ajuste fino LoRA fusionado para traduccion ingles -> igbo | Gemma | Hub de Hugging Face (0 descargas, 0 likes) |
| `google/gemma-3-4b-it` (modelo base) | 4,30 B | no disponible | Modelo multimodal instruct generalista | Gemma | Hub de Hugging Face |
| Otros checkpoints de la serie `rlcl-gemma-3-4b-it-*` del mismo autor | 4,30 B | no disponible | Ajustes con distintas semillas o tareas para estudiar olvido catastrofico | Gemma | Hub de Hugging Face |

No se dispone de datos publicados que permitan comparar rendimiento numerico con alternativas de traduccion ingles -> igbo de tamano similar.

## Limitaciones y advertencias

- El modelo esta disenado para degradar sus capacidades generales: el propio autor advierte de que empeora en otras habilidades distintas de la tarea de traduccion.
- No se anadio el token de fin de turno a las respuestas de entrenamiento, lo que puede provocar problemas de formateo conversacional en produccion.
- Riesgo de alucinacion en la traduccion hacia igbo, agravado por la ausencia de datos sobre el tamano y la calidad del dataset de entrenamiento.
- No se especifican sesgos conocidos ni evaluaciones de seguridad; al heredar la licencia Gemma, se aplican las Gemma Terms of Use, con restricciones de uso que deben revisarse antes de cualquier despliegue comercial.
- La puntuacion en la tarea propia es baja en terminos absolutos (0.372), por lo que no se recomienda para uso en produccion como traductor fiable.
- No hay informacion publicada sobre cuantizaciones, conversion a GGUF ni soporte verificado de tool calling o capacidades multimodales tras el ajuste.
- Uso previsto: investigacion y experimentacion; no hay senales de validacion externa (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-4b-it-igbo-s123
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
