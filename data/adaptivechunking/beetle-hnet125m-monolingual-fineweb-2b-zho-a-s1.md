# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-a-s1

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-zho-a-s1 es un modelo de lenguaje de 125 millones de parámetros desarrollado por AdaptiveChunking dentro del proyecto de investigación beetle-hnet. Se trata de un modelo byte-level construido sobre la arquitectura H-Net (una familia de modelos jerárquicos que segmentan dinámicamente la secuencia de bytes en lugar de depender de un tokenizador BPE o SentencePiece predefinido). El sufijo "zho" indica que esta variante está orientada al idioma chino dentro de un experimento monolingüe, y "s1" hace referencia a la semilla 1 del entrenamiento.

El modelo se entrenó sobre un subconjunto de FineWeb de aproximadamente 2.000 millones de bytes, con 15.804 pasos de entrenamiento en lotes de 32 secuencias de 2.048 bytes cada uno, lo que arroja un presupuesto de cómputo de aproximadamente 1 billón de bytes procesados. Forma parte de una serie de ejecuciones experimentales del repositorio beetle-hnet, cuyo objetivo es estudiar mecanismos de chunking dinámico y objetivos de entrenamiento basados en ratios, más que ofrecer un modelo listo para producción.

Su relevancia es fundamentalmente de investigación: permite estudiar cómo se comporta un modelo byte-level de tamaño pequeño cuando se le expone a datos multilingües (el entrenamiento incluye 12 idiomas: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my) y se evalúa su capacidad de segmentación mediante las sondas de frontera FLORES+. No es un modelo pensado para despliegue comercial ni para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (byte-level, chunking dinámico, objetivo ratio) |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2.048 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | entrenado con datos de en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; variante orientada a chino (zho) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez y mapeados vía `config.json["tied_weights"]`) |

## Arquitectura y entrenamiento

H-Net es una arquitectura jerárquica byte-level en la que el modelo aprende a agrupar dinámicamente secuencias de bytes en chunks en lugar de usar un vocabulario fijo de tokens. El objetivo de entrenamiento es de tipo "ratio" (según la model card), con un esquema de decodificación de chunking basado en EMA (`dechunk=ema`). El modelo tiene 125 millones de parámetros y se entrenó con semilla 1 durante 15.804 pasos, con lotes de 32 secuencias de 2.048 bytes, lo que supone unos 1.036 millones de bytes vistos en total.

El entrenamiento se realizó sobre un subconjunto monolingüe de FineWeb (2B bytes) que, pese a la etiqueta "monolingual", incluye datos de 12 idiomas distintos. No se documenta en la información disponible el uso de RLHF, DPO ni fases de alineación posteriores. El repositorio sigue un diseño "Beetle-style" con ramas `step-N` para checkpoints en una programación logarítmica (0, 1, 2, 4, 6, 8, 16, ..., 2^k), cada una con pesos, configuración y estado resumible del entrenador, además de una rama `main` con los pesos finales, `log.jsonl`, `final.json` y sondas de frontera FLORES+.

## Capacidades

- Generación de texto a nivel de byte, sin tokenizador externo, lo que permite procesar cualquier secuencia de bytes UTF-8.
- Segmentación dinámica de secuencias mediante chunking aprendido (capacidad central del modelo).
- Procesamiento multilingüe limitado: el entrenamiento cubre 12 idiomas, con foco declarado en chino (zho).
- Evaluación de fronteras de chunk mediante sondas FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidad de reanudación de entrenamiento gracias al estado completo en `training_state/checkpoint.pt`.

## Casos de uso

- Investigación en tokenización byte-level: el modelo sirve para estudiar cómo el chunking dinámico afecta a la calidad de la representación frente a tokenizadores BPE, comparando checkpoints intermedios de la programación logarítmica.
- Análisis de fronteras lingüísticas: las sondas FLORES+ permiten evaluar si el modelo aprende a segmentar correctamente entre idiomas y unidades morfológicas, útil para investigación en lingüística computacional.
- Experimentos de ablación de objetivos: al estar entrenado con objetivo "ratio" y decodificación EMA, permite comparar con otras variantes de la serie beetle-hnet para aislar el efecto de cada componente.
- Reproducción de entrenamiento: el estado resumible en `training_state/checkpoint.pt` permite reanudar o extender el entrenamiento desde cualquier checkpoint, útil para laboratorios que quieran continuar el experimento con más datos.
- Estudio de multilingüismo de bajo recurso: la inclusión de idiomas como birmano (my), tamil (ta) o tailandés (th) permite analizar el comportamiento de modelos byte-level en lenguas con escrituras no latinas.
- Docencia y experimentación académica: su tamaño (125M) y licencia Apache 2.0 lo hacen adecuado para cursos y trabajos fin de máster sobre arquitecturas alternativas al transformer estándar.
- Base para fine-tuning experimental: al ser pequeño y de licencia permisiva, puede servir como punto de partida para adaptaciones a tareas concretas en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo para pesos (125M × 4 bytes), más activaciones y overhead del runtime.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB para pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- El repositorio completo ocupa 21 GB debido a los múltiples checkpoints y estados del entrenador; solo la rama `main` o un `step-N` concreto contienen los pesos necesarios para inferencia.
- Opciones de despliegue: al ser un modelo de arquitectura H-Net no estándar, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere el código de beetle-hnet (repositorio de GitHub) y PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m (este modelo) | 125M | no disponible | Byte-level H-Net con chunking dinámico | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder BPE | MIT | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2.048 tokens | Transformer decoder | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small es la más directa por tamaño de parámetros, aunque el enfoque byte-level y la ausencia de tokenizador hacen que no sean directamente intercambiables. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está diseñado ni validado para uso en producción.
- Entrenado con solo ~2B bytes, un presupuesto muy inferior al de modelos de su tamaño entrenados con billones de tokens; la calidad esperada es limitada.
- Aunque la etiqueta indica "monolingual" y "zho", los datos de entrenamiento cubren 12 idiomas, lo que puede diluir la calidad por idioma.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación; se desconoce su comportamiento en estos aspectos.
- Riesgo elevado de alucinación y de generación incoherente dada la escala y el presupuesto de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validación hace desaconsejable su uso en aplicaciones reales.
- Requiere el código específico de beetle-hnet para cargar y ejecutar el modelo; no es compatible con herramientas estándar de inferencia sin adaptación.
- El repositorio de 21 GB incluye estados de entrenador que no son necesarios para inferencia y pueden confundir a quien intente descargar solo los pesos.
- No hay información sobre la longitud de contexto efectiva más allá de las secuencias de 2.048 bytes usadas en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-a-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Dataset FineWeb (referencia del autor): no disponible enlace directo en la información proporcionada
- Sondas FLORES+: incluidas en la rama `main` del repositorio de Hugging Face (carpeta `probe/`)
