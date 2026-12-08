# AdaptiveChunking/tok26s1_flex_prem_s1

## Resumen

tok26s1_flex_prem_s1 es un modelo de investigación desarrollado por AdaptiveChunking, centrado en tokenización dinámica a nivel de byte mediante una arquitectura H-Net (hierarchical network). No es un modelo de lenguaje conversacional al uso: su propósito es explorar mecanismos de chunking adaptativo, es decir, agrupar bytes de entrada en unidades de longitud variable de forma aprendida, en lugar de depender de un tokenizador BPE o SentencePiece fijo. El modelo se distribuye a través de Hugging Face con licencia Apache 2.0 y pesos en formato safetensors.

El modelo tiene 22.516.992 parámetros totales (aproximadamente 22,5 millones), lo que lo sitúa en la categoría de modelos pequeños orientados a experimentación más que a producción. Se entrenó con el framework beetle-hnet, con objetivo "flex", programación de decodificación "ema" y semilla 1, durante 4985 pasos con lotes de 32 secuencias de 1024 bytes cada una. Los idiomas incluidos en el entrenamiento fueron inglés, turco, ruso, hindi, tailandés y chino.

La relevancia de este modelo es metodológica: sirve como banco de pruebas para investigar cómo el chunking dinámico a nivel de byte afecta a la representación multilingüe y a los límites de segmentación. El repositorio incluye ramas por checkpoint (step-N), estado completo del entrenador reanudable y sondas de frontera FLORES+, lo que facilita la reproducibilidad y el análisis de la tokenización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) a nivel de byte, con chunking dinámico |
| Parámetros totales | 22.516.992 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia (longitud de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; mapa en `config.json["tied_weights"]`) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (hierarchical network) que opera a nivel de byte, con un mecanismo de chunking dinámico. En lugar de tokenizar la entrada con un vocabulario fijo, el modelo aprende a agrupar bytes en chunks de longitud variable, lo que permite adaptar la segmentación a la estructura del texto y a las características de cada idioma. El objetivo de entrenamiento es "flex", con una programación de decodificación basada en media móvil exponencial (ema) y sin programación de fases adicional (schedule=None).

El entrenamiento se realizó con el framework beetle-hnet durante 4985 pasos, con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino. El repositorio conserva checkpoints intermedios en ramas step-N siguiendo una programación log2 (0, 1, 2, 4, 6, 8, 16, ..., 2^k), además del estado completo del entrenador para permitir la reanudación exacta. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de los idiomas indicados.

## Capacidades

- Modelado de lenguaje a nivel de byte con chunking dinámico aprendido.
- Segmentación adaptativa multilingüe para seis idiomas (en, tr, ru, hi, th, zh).
- Análisis de fronteras de chunk mediante las sondas FLORES+ incluidas en la rama `main`.
- Reproducción y reanudación de entrenamiento gracias al estado completo del entrenador.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se ha documentado una interfaz de generación de texto de alto nivel; el uso previsto es la investigación sobre tokenización y representación.

## Casos de uso

- Investigación en tokenización adaptativa: el modelo permite estudiar cómo el chunking dinámico a nivel de byte afecta a la segmentación en distintos idiomas, comparando las fronteras aprendidas con tokenizadores BPE o SentencePiece.
- Análisis multilingüe de fronteras: las sondas FLORES+ incluidas en el repositorio permiten evaluar la calidad de la segmentación en inglés, turco, ruso, hindi, tailandés y chino sin necesidad de reentrenar.
- Reproducción de experimentos: el estado completo del entrenador y las ramas step-N facilitan la replicación exacta de los resultados y la comparación entre checkpoints intermedios.
- Desarrollo de tokenizadores aprendidos: los pesos y la configuración pueden servir como base para construir tokenizadores dinámicos en pipelines de preprocesamiento personalizados.
- Estudio de eficiencia en contextos de bajos recursos: al operar a nivel de byte, el modelo es relevante para idiomas con tokenizadores subóptimos, como hindi o tailandés, donde el chunking adaptativo puede reducir la fragmentación.
- Docencia y divulgación: el tamaño reducido (22,5 M de parámetros) y la licencia Apache 2.0 lo hacen adecuado para entornos educativos donde se quiera ilustrar el funcionamiento de H-Net y chunking dinámico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,5 M de parámetros (los pesos ocupan aproximadamente 90 MB en fp32 y 45 MB en fp16), aunque el repositorio completo ocupa 6,7 GB por los checkpoints y el estado del entrenador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser un modelo de investigación basado en PyTorch con pesos safetensors, el despliegue se realiza mediante carga directa con `torch.load` o `safetensors`; no se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_prem_s1 | 22,5 M | 1024 bytes | H-Net con chunking dinámico a nivel de byte | Apache 2.0 | Hugging Face |
| Byte-level transformers (p. ej., ByT5-small) | ~300 M | variable | Transformer a nivel de byte | Apache 2.0 | Hugging Face |
| Tokenizadores BPE estándar (p. ej., SentencePiece) | no aplica | no aplica | Segmentación fija basada en frecuencia | Apache 2.0 | Amplia |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas, ya que no se han publicado benchmarks del modelo.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni documentado para uso en producción como modelo de lenguaje conversacional.
- Contexto limitado: la longitud de entrenamiento es de 1024 bytes por secuencia, lo que restringe el análisis a ventanas cortas.
- Idiomas limitados: solo se entrenó con en, tr, ru, hi, th y zh; no se ha documentado comportamiento en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño y de investigación, la generación de texto coherente no está garantizada.
- Sesgos: no documentados; el corpus de entrenamiento no se detalla, por lo que no se puede evaluar la composición ni los sesgos potenciales.
- Licencia Apache 2.0: permite uso comercial, pero al no haber documentación sobre el dataset de entrenamiento, el cumplimiento de derechos de autor del corpus subyacente no está garantizado.
- El repositorio incluye checkpoints intermedios y estado del entrenador que incrementan el tamaño a 6,7 GB; conviene descargar solo la rama necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_prem_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
