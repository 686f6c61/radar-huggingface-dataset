# AdaptiveChunking/tok26s1_flex_bits_s0

## Resumen

tok26s1_flex_bits_s0 es un modelo de investigación publicado por el usuario AdaptiveChunking en Hugging Face. No es un modelo de lenguaje conversacional al uso, sino un experimento de tokenización dinámica a nivel de byte construido sobre la arquitectura H-Net del proyecto beetle-hnet. El objetivo del entrenamiento es explorar el chunking adaptativo (agrupación dinámica de bytes en unidades de mayor nivel) combinado con un objetivo de tipo flex, en lugar de la predicción de siguiente token sobre un vocabulario fijo.

El modelo tiene 22.516.992 parámetros (unos 22,5 millones) y se entrenó durante 4985 pasos con lotes de 32 secuencias de 1024 bytes, sobre seis idiomas: inglés, turco, ruso, hindi, tailandés y chino. El uso de idiomas con sistemas de escritura muy distintos (alfabetos latino, cirílico, devanagari, tailandés y hanzi) es coherente con la hipótesis de que un tokenizador byte-level con chunking adaptativo puede manejar morfologías y escrituras diversas sin un vocabulario predefinido.

Es relevante ahora como pieza de investigación en tokenización libre de vocabulario y en arquitecturas que aprenden segmentación de forma conjunta con el modelado. No obstante, su naturaleza experimental, la ausencia de benchmarks publicados y sus 22,5 millones de parámetros lo sitúan lejos de un uso en producción como modelo generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (beetle-hnet), tokenización byte-level con chunking dinámico |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento (longitud de entrenamiento; contexto de inferencia no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con tensores atados almacenados una sola vez; mapa en `config.json["tied_weights"]`), más estado del entrenador en `training_state/checkpoint.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net según la implementación beetle-hnet, con `architecture=hnet` y `objective=flex`. Se trata de un modelo byte-level: la entrada son bytes crudos y el modelo aprende a agruparlos dinámicamente (dynamic chunking) en lugar de depender de un tokenizador BPE o SentencePiece preentrenado. La decodificación de chunks usa un esquema `dechunk=ema` (media móvil exponencial), y el entrenamiento no emplea un schedule explícito (`schedule=None`).

El entrenamiento consistió en 4985 pasos con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe con inglés, turco, ruso, hindi, tailandés y chino. El repositorio organiza los checkpoints en ramas `step-N` siguiendo un schedule logarítmico en base 2 por fases (0, 1, 2, 4, 6, 8, 16, …, 2^k), además de una rama `main` con los pesos finales, `log.jsonl`, `final.json` y sondas de frontera FLORES+ en `probe/`. No se documentan en la información disponible detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Modelado de secuencias a nivel de byte con segmentación adaptativa aprendida.
- Procesamiento multilingüe sobre seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa, hanzi).
- Extracción de representaciones y probabilidades sobre bytes de entrada, útil para estudiar fronteras de chunk.
- Evaluación de fronteras de segmentación mediante las sondas FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta una interfaz de generación de texto de alto nivel; el uso previsto es de investigación sobre tokenización.

## Casos de uso

- Investigación en tokenización sin vocabulario: usar el modelo para estudiar cómo aprende fronteras de chunk sobre bytes en distintos alfabetos, comparando con tokenizadores BPE estándar.
- Análisis de multilingüismo en escrituras no latinas: evaluar el comportamiento del chunking adaptativo en hindi, tailandés, chino, ruso y turco, idiomas con densidades de bytes por carácter muy distintas.
- Reproducción de experimentos: las ramas `step-N` con estado completo del entrenador (`training_state/checkpoint.pt`) permiten reanudar o auditar el entrenamiento paso a paso.
- Evaluación de fronteras de segmentación: emplear las sondas FLORES+ en `probe/` para medir la calidad de las fronteras de chunk en texto multilingüe paralelo.
- Base para ablaciones de objetivos: el objetivo `flex` y el esquema `dechunk=ema` pueden compararse con variantes del mismo proyecto beetle-hnet para aislar el efecto del chunking dinámico.
- Estudio de eficiencia en modelos pequeños: con 22,5 millones de parámetros, sirve como banco de pruebas de bajo coste para hipótesis de segmentación antes de escalar a modelos mayores.
- Docencia y experimentación: su tamaño reducido permite entrenar y ejecutar en una sola GPU de consumo para demostraciones de tokenización aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,5 millones de parámetros; en fp32 ocupa aproximadamente 90 MB de pesos, en fp16 unos 45 MB. El repositorio completo pesa 6,7 GB debido a los múltiples checkpoints y al estado del entrenador, no por el tamaño del modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; para reentrenamiento, una RTX 3090, RTX 4090, A100 o H100 según el tamaño de lote deseado.
- Cabe holgadamente en GPU de consumo (GTX 1660, RTX 3060, RTX 4060 y superiores).
- Opciones de despliegue: PyTorch nativo (formato safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje con vocabulario estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_bits_s0 | 22,5 M | 1024 bytes (entrenamiento) | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Modelos byte-level tipo ByT5 (variantes small) | cientos de millones | variable | Transformer byte-level sin tokenizador | Apache 2.0 | Hugging Face |
| Tokenizadores BPE estándar (p. ej. SentencePiece) | no aplica (no es modelo) | no aplica | Segmentación estática por frecuencia | variable | Amplia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado ni validado para generación de texto en producción.
- Con 22,5 millones de parámetros, su capacidad de conocimiento factual y de razonamiento es muy limitada en comparación con modelos de lenguaje convencionales.
- No hay benchmarks publicados que permitan evaluar su calidad frente a alternativas.
- La longitud de contexto documentada (1024 bytes) es la de entrenamiento; no se especifica comportamiento más allá de esa ventana.
- Riesgo de alucinación no evaluado; al no ser un modelo conversacional, la noción de alucinación debe interpretarse en términos de fidelidad de segmentación.
- Sesgos: no se documenta análisis de sesgos; el corpus multilingüe de seis idiomas puede infrarrepresentar otras lenguas y variedades.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación técnica desaconseja su uso en entornos productivos sin evaluación adicional.
- El repositorio incluye estado completo del entrenador y múltiples checkpoints, lo que infla el tamaño de descarga (6,7 GB) respecto al modelo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_bits_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
