# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-a-s0

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-tur-a-s0 es un modelo de investigación de 125 M de parámetros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de una implementación de arquitectura H-Net (hierarchical network) que opera a nivel de byte, sin tokenizador, y que incorpora un mecanismo de chunking dinámico como objeto central del entrenamiento. El modelo se ha entrenado sobre un subconjunto multilingüe de FineWeb (2 mil millones de bytes) con doce idiomas declarados en la configuración de entrenamiento, aunque el identificador del modelo indica un ajuste monolingüe orientado al turco (sufijo "tur").

La relevancia del modelo es principalmente metodológica: explora la hipótesis de que el agrupamiento dinámico de bytes (dynamic chunking) puede sustituir o complementar la tokenización estática, con una programación de checkpoints por fases logarítmicas y un mecanismo de dechunking con media móvil exponencial (EMA). No es un modelo orientado a producción ni a tareas de usuario final, sino una pieza de ablación reproducible (seed 0, 19481 pasos, batch de 32 secuencias de 2048 bytes) que permite estudiar el comportamiento del modelo en distintas fases del entrenamiento.

El repositorio contiene ramas por checkpoint (step-N) con pesos, configuración, configuración de entrenamiento y estado completo del trainer, lo que facilita la reanudación exacta y el análisis de trayectorias de entrenamiento. La licencia Apache 2.0 permite reutilización, aunque la ausencia de benchmarks publicados y de documentación de capacidades limita su uso fuera de la investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network), byte-level con dynamic chunking |
| Parámetros totales | 124.979.328 (124,98 M) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2048 bytes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my (según configuración de entrenamiento); ajuste monolingüe orientado a turco según el identificador |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), más checkpoint.pt del trainer |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net del proyecto beetle-hnet, con `architecture=hnet` y `objective=ratio`. Se trata de un modelo byte-level: la entrada se procesa como bytes crudos y el modelo aprende a agruparlos dinámicamente en chunks, en lugar de depender de un vocabulario de subpalabras predefinido. El mecanismo de dechunking utiliza una media móvil exponencial (`dechunk=ema`) y la programación de fases es `schedule=None`, con checkpoints guardados en una rejilla logarítmica (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase objetivo, más el paso final).

El entrenamiento se ejecutó durante 19.481 pasos con un batch efectivo de 32 secuencias de 2048 bytes, sobre un corpus monolingüe derivado de FineWeb de 2 mil millones de bytes. La configuración declara doce idiomas en el corpus, pero el identificador del modelo apunta a un ajuste específico para turco. No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencias. La semilla es 0 y el estado completo del trainer se conserva en cada rama, lo que permite reproducibilidad exacta.

## Capacidades

- Generación de texto a nivel de byte, sin tokenizador externo, lo que elimina el vocabulario fijo y permite procesar cualquier secuencia de bytes.
- Modelado de lenguaje autorregresivo entrenado con objetivo de ratio sobre chunking dinámico.
- Procesamiento multilingüe declarado para doce idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), con especialización indicada hacia el turco.
- Sondas de frontera FLORES+ incluidas en la rama `main` tras finalizar el entrenamiento, orientadas a evaluar la segmentación aprendida.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta una ventana de contexto de inferencia más allá de las secuencias de 2048 bytes usadas en entrenamiento.

## Casos de uso

- Investigación en tokenización sin vocabulario: el modelo sirve como banco de pruebas para comparar chunking dinámico frente a BPE o SentencePiece en tareas de modelado de lenguaje, gracias a sus checkpoints intermedios reproducibles.
- Estudio de segmentación multilingüe: las sondas FLORES+ y la configuración multilingüe permiten analizar cómo el modelo agrupa bytes en idiomas con escrituras diversas (tamil, birmano, tailandés, chino, griego).
- Ablaciones de objetivos de entrenamiento: la combinación `objective=ratio` con `dechunk=ema` y semilla fija facilita experimentos controlados sobre el efecto del dechunking.
- Reproducción de entrenamiento a pequeña escala: el estado completo del trainer en cada rama permite reanudar y extender el entrenamiento en entornos con recursos limitados (125 M de parámetros).
- Análisis de trayectorias por fases: la rejilla logarítmica de checkpoints permite estudiar la evolución de representaciones a lo largo del entrenamiento sin reentrenar.
- Prototipado de modelos byte-level para idiomas con tokenización problemática: el enfoque sin tokenizador es adecuado para lenguas con morfología aglutinante o escrituras no latinas donde los vocabularios subpalabra son ineficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo para pesos (124,98 M de parámetros × 4 bytes), más activaciones y estado del chunking.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB para pesos; en int8, unos 125 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por tamaño; para entrenamiento o reanudación desde checkpoint conviene una GPU con al menos 16 GB para acomodar el estado del optimizador y el batch de 32 × 2048 bytes.
- Cabe holgadamente en GPU consumer; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors y arquitectura H-Net no estándar, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere el código de beetle-hnet.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-tur-a-s0 | 124,98 M | no disponible (entrenado a 2048 bytes) | H-Net byte-level con dynamic chunking | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 small | 124 M | 1024 tokens | Transformer decoder con BPE | MIT | Ampliamente disponible |
| Pythia-160M | 160 M | 2048 tokens | Transformer decoder con tokenizador | Apache 2.0 | Ampliamente disponible |
| CANINE-c | 132 M | 2048 caracteres | Transformer byte-level (encoder) | Apache 2.0 | Hugging Face |

La comparación es cualitativa: no hay benchmarks publicados para el modelo beetle que permitan contrastar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación; el modelo se entrenó sobre un subconjunto de FineWeb sin filtrado documentado en la información disponible.
- El tamaño (125 M) y el corpus (2 mil millones de bytes) son limitados; la calidad de generación será inferior a la de modelos de mayor escala.
- El identificador sugiere un ajuste monolingüe al turco, pese a que la configuración declara doce idiomas; el rendimiento real por idioma no está documentado.
- No hay ventana de contexto de inferencia declarada más allá de las secuencias de entrenamiento de 2048 bytes.
- La arquitectura H-Net no estándar implica que las herramientas habituales (vLLM, llama.cpp, transformers estándar) probablemente no carguen el modelo sin adaptaciones.
- El repositorio ocupa 21 GB por la acumulación de checkpoints y estados del trainer; conviene descargar solo la rama necesaria.
- Uso comercial permitido por Apache 2.0, pero sin garantías de idoneidad para producción dada la ausencia de benchmarks y de documentación de capacidades.
- Los pesos atados se almacenan una sola vez; es necesario consultar `config.json["tied_weights"]` para reconstruir el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-a-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Perfil del autor en Hugging Face: https://huggingface.co/AdaptiveChunking
