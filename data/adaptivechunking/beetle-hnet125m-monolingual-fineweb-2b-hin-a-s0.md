# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-a-s0

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-hin-a-s0 es un modelo de lenguaje de 124,98 millones de parámetros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de un modelo byte-level basado en la arquitectura H-Net (un transformer jerárquico con mecanismo de chunking dinámico), entrenado con el objetivo de ratio sobre un corpus multilingüe de FineWeb y con un foco declarado en hindi (sufijo "hin" en el identificador). El modelo se distribuye como un experimento de investigación sobre tokenización byte-level y segmentación adaptativa, no como un asistente conversacional listo para producción.

La relevancia del modelo reside en su enfoque arquitectónico: en lugar de tokenizar el texto con un vocabulario BPE fijo, procesa bytes directamente y aprende a agruparlos dinámicamente mediante chunking adaptativo. Esto elimina la dependencia de un tokenizador externo y permite, en teoría, manejar cualquier idioma o secuencia arbitraria de bytes sin tokens fuera de vocabulario. El entrenamiento se realizó durante 15.219 pasos con batches de 32 secuencias de 2.048 bytes, lo que equivale a aproximadamente 1.000 millones de bytes procesados (2B en el nombre hace referencia a la configuración de datos, no a parámetros).

El modelo se publica bajo licencia Apache 2.0 y con pesos en safetensors, pero su naturaleza experimental (cero descargas, cero likes, pipeline no definido) indica que está pensado para reproducibilidad de investigación más que para despliegue directo. No se han publicado resultados de benchmarks ni una model card con especificaciones de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (transformer jerárquico byte-level con chunking dinámico) |
| Parámetros totales | 124.979.328 (124,98 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2.048 bytes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | entrenado con datos de en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; foco declarado en hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; mapa en `config.json["tied_weights"]`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net implementada en el repositorio beetle-hnet, con `architecture=hnet`, `objective=ratio` y `schedule=None`. Se trata de un transformer jerárquico que opera sobre bytes en lugar de tokens: el modelo recibe secuencias de bytes y aprende a agruparlos en chunks de forma dinámica, con una estrategia de dechunking basada en media móvil exponencial (`dechunk=ema`). Los pesos están atados (tied weights), de modo que `model.safetensors` almacena cada tensor compartido una sola vez y `config.json` mapea los nombres eliminados a los almacenados.

El entrenamiento se realizó con semilla 0, durante 15.219 pasos con batch de 32 secuencias de 2.048 bytes, sobre un corpus multilingüe de FineWeb con 12 idiomas (inglés, alemán, vietnamita, turco, finés, ruso, griego, hindi, tamil, tailandés, chino y birmano). El identificador indica una variante monolingüe con foco en hindi ("hin"), aunque la lista de idiomas del entrenamiento es multilingüe. No se especifica el número total de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO. El repositorio incluye checkpoints por fase en ramas `step-N` con una programación logarítmica (0, 1, 2, 4, 6, 8, 16, ..., 2^k) y el estado completo del entrenador para reanudación.

## Capacidades

- Generación de texto a nivel de byte, sin tokenizador externo ni vocabulario fijo.
- Procesamiento multilingüe sobre 12 idiomas del corpus de entrenamiento, con foco declarado en hindi.
- Segmentación adaptativa de secuencias mediante chunking dinámico aprendido.
- Modelado de lenguaje autoregresivo con objetivo de ratio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- No se documenta una API de chat ni plantilla de instrucciones.

## Casos de uso

- Investigación en tokenización byte-level: el modelo sirve como banco de pruebas para estudiar si el chunking dinámico supera a la tokenización BPE en tareas de modelado de lenguaje, comparando checkpoints por fase del repositorio.
- Experimentos de multilingüismo sin tokenizador: al operar sobre bytes, permite evaluar transferencia entre idiomas con alfabetos distintos (tamil, birmano, tailandés, chino) sin artefactos de vocabulario compartido.
- Reproducción de entrenamiento: el repositorio incluye `training_state/checkpoint.pt` por rama, lo que permite reanudar el entrenamiento exactamente desde cualquier fase y verificar resultados de forma reproducible.
- Estudio de eficiencia de contexto: con secuencias de 2.048 bytes, es adecuado para analizar cómo escala el coste computacional del chunking dinámico frente a la atención estándar en contextos cortos.
- Evaluación de fronteras de chunk: las sondas FLORES+ de frontera (`probe/`) permiten analizar dónde el modelo decide segmentar texto multilingüe, útil para investigación lingüística computacional.
- Prototipado de modelos pequeños en hardware modesto: con 124,98 M de parámetros, cabe en GPUs de consumo para experimentación académica, aunque no se garantiza calidad de generación utilizable.
- Base para fine-tuning académico: al ser Apache 2.0 y estar en safetensors, puede servir como inicialización para experimentos de ajuste en tareas concretas de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo para pesos (124,98 M × 4 bytes), más overhead de activaciones y estado del chunking.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB para pesos.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- No se dispone de datos de latencia ni throughput publicados.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura H-Net personalizada, requiere el código de beetle-hnet para cargar los pesos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El tamaño del repositorio (21,0 GB) se debe a los múltiples checkpoints por fase y al estado del entrenador, no al peso del modelo en sí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-hin-a-s0 | 124,98 M | 2.048 bytes (entrenamiento) | Byte-level H-Net con chunking dinámico | Apache 2.0 | Hugging Face, experimental |
| GPT-2 small | 124 M | 1.024 tokens | Transformer decoder BPE | MIT | Ampliamente disponible |
| Pythia-160M | 160 M | 2.048 tokens | Transformer decoder BPE | Apache 2.0 | Ampliamente disponible |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Transformer decoder BPE | Apache 2.0 | Ampliamente disponible |

La comparación directa con modelos BPE es limitada porque la unidad de contexto (bytes frente a tokens) y el objetivo de entrenamiento difieren. No se dispone de benchmarks que permitan comparar rendimiento real con estas alternativas.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- No se han publicado benchmarks, por lo que se desconoce su calidad real de generación frente a modelos BPE del mismo tamaño.
- El contexto de entrenamiento es de 2.048 bytes, muy inferior al de modelos actuales; no se documenta si soporta secuencias más largas en inferencia.
- El sesgo de los datos de FineWeb se hereda sin filtrado documentado; no se detalla ningún proceso de alineación o mitigación de sesgos.
- Riesgo de alucinación no evaluado; al ser un modelo de modelado de lenguaje sin ajuste por instrucciones, no está diseñado para responder preguntas de forma fiable.
- Requiere el código de beetle-hnet para cargar la arquitectura; no es compatible con herramientas estándar de inferencia sin adaptación.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de benchmarks y de soporte hace desaconsejable su uso en producción sin evaluación previa.
- El identificador sugiere foco monolingüe en hindi, pero la lista de idiomas de entrenamiento es multilingüe; no se especifica el peso real del hindi en el corpus.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-a-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
