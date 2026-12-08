# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-a-s0

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-zho-a-s0 es un modelo de lenguaje de 125 millones de parámetros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de un modelo con arquitectura H-Net que opera a nivel de byte (byte-level), es decir, sin tokenizador subword tradicional, y que ha sido entrenado sobre un subconjunto monolingüe de FineWeb (2 mil millones de bytes) con foco en el idioma chino (código "zho" en el identificador). Su objetivo principal es explorar el chunking dinámico como mecanismo de segmentación aprendida, sustituyendo la tokenización estática por una agrupación adaptativa de bytes.

El modelo se presenta como una ejecución experimental (seed 0, variante "a-s0") dentro de una familia más amplia de experimentos de beetle-hnet, con checkpoints organizados en ramas por paso de entrenamiento siguiendo una programación logarítmica. Emplea una función objetivo basada en ratio y decodificación con media móvil exponencial (ema), y ha sido entrenado durante 15.804 pasos con lotes de 32 secuencias de 2.048 bytes.

Es relevante ahora como artefacto de investigación reproducible: no es un modelo orientado a producción ni a tareas de usuario final, sino una pieza dentro de un estudio sobre tokenización adaptativa y arquitecturas H-Net a escala pequeña. Su licencia Apache 2.0 y su formato de pesos safetensors facilitan la inspección y la reproducción de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (byte-level, dynamic chunking) |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2.048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 12 idiomas en el corpus de entrenamiento: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una variante que sustituye la tokenización fija por un mecanismo de chunking dinámico sobre bytes. El modelo procesa directamente secuencias de bytes y aprende a agruparlos de forma adaptativa; la función objetivo es de tipo ratio y la decodificación utiliza una media móvil exponencial (ema). Los pesos están atados (tied weights) y se almacenan una sola vez en el safetensors, con un mapa en `config.json` que relaciona los nombres eliminados con los almacenados.

El entrenamiento consistió en 15.804 pasos con lotes de 32 secuencias de 2.048 bytes, sobre un subconjunto monolingüe de FineWeb de 2 mil millones de bytes, abarcando 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my). No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineación. El repositorio organiza los checkpoints en ramas `step-N` siguiendo una programación logarítmica por fases, e incluye el estado completo del entrenador para reanudación, además de sondas de frontera FLORES+ en la rama `main` una vez finalizada la ejecución.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica aprendida.
- Entrenamiento multilingüe sobre 12 idiomas, con foco declarado en chino (zho).
- Soporte de reanudación de entrenamiento mediante el estado completo del entrenador.
- Sondas de evaluación de fronteras mediante FLORES+.
- No se dispone de información sobre tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre tokenización adaptativa: el modelo sirve como banco de pruebas para comparar chunking dinámico frente a tokenizadores subword estáticos en tareas controladas.
- Reproducción de experimentos: las ramas `step-N` y el estado del entrenador permiten reanudar o inspeccionar el entrenamiento en puntos concretos de la programación logarítmica.
- Evaluación de fronteras lingüísticas: las sondas FLORES+ de la rama `main` permiten analizar cómo segmenta el modelo en distintos idiomas.
- Estudio de arquitecturas H-Net a escala pequeña: con 125M de parámetros, es viable ejecutarlo en hardware modesto para analizar el comportamiento de la decodificación con ema.
- Análisis de multilingüismo de bajo recurso: la inclusión de idiomas como birmano (my), tamil (ta) o tailandés (th) permite estudiar el rendimiento byte-level en lenguas con escrituras no latinas.
- Docencia y formación: sirve como ejemplo didáctico de pipeline de entrenamiento con checkpoints por fases, pesos atados y evaluación por sondas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (125M parámetros), más memoria para activaciones y buffers de secuencia.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, ampliamente.
- Opciones de despliegue: PyTorch nativo (formato safetensors); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser byte-level con chunking dinámico es probable que requiera código específico del proyecto beetle-hnet.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-zho-a-s0 | 125M | no disponible (2.048 bytes en entrenamiento) | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder subword | MIT | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | Transformer decoder subword | Apache 2.0 | Hugging Face |
| Pythia-160M | 160M | 2.048 tokens | Transformer decoder subword | Apache 2.0 | Hugging Face |

La comparación con modelos subword de tamaño similar es solo orientativa: beetle-hnet no comparte tokenizador ni objetivo de entrenamiento con ellos, y no se dispone de métricas comparables publicadas.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Sin datos de benchmarks: no se puede evaluar su calidad frente a alternativas.
- Sesgos desconocidos: no se documenta análisis de sesgo ni composición detallada del corpus FineWeb utilizado.
- Riesgo de alucinación: inherente a cualquier modelo de lenguaje; no cuantificado.
- Contexto limitado: entrenado con secuencias de 2.048 bytes, lo que en texto multibyte equivale a menos caracteres que en inglés.
- Idiomas: aunque el corpus cubre 12 idiomas, el identificador indica foco en chino; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de garantías desaconseja su despliegue en entornos reales.
- Dependencia del código del proyecto beetle-hnet para la carga y el chunking dinámico; no es un modelo plug-and-play en frameworks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-a-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
