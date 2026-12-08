# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-a-s0

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-eng-a-s0` es un modelo de lenguaje de 125 millones de parámetros (124.979.328 exactos según los pesos en safetensors) entrenado con la arquitectura H-Net, una variante jerárquica que opera directamente sobre bytes en lugar de sobre tokens subword. Lo desarrolla el usuario AdaptiveChunking dentro del proyecto beetle-hnet, cuyo objetivo es estudiar el chunking dinámico y la tokenización a nivel de byte como alternativa a los tokenizadores BPE convencionales.

El modelo se presenta como un checkpoint de investigación más que como un modelo listo para producción: la model card lo describe como una ejecución de H-Net con `objective=ratio`, `schedule=None` y `dechunk=ema`, entrenada durante 17.566 pasos con batches de 32 secuencias de 2.048 bytes cada una, lo que equivale aproximadamente a 1.150 millones de bytes procesados (unos 2 GB de datos, de ahí el sufijo "2b" del nombre). El entrenamiento declaró un conjunto multilingüe de 12 idiomas, aunque el nombre del checkpoint indica un ajuste monolingüe en inglés sobre FineWeb.

Su relevancia es metodológica: explora si un modelo puede aprender a segmentar y recomponer representaciones a nivel de byte sin depender de un vocabulario fijo, lo que elimina el problema de los tokens fuera de vocabulario y facilita el tratamiento de idiomas con escrituras diversas. El repositorio tiene 23 GB porque incluye múltiples ramas `step-N` con estados completos del entrenador reanudables, no porque el modelo en sí sea grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (jerárquica, byte-level, con chunking dinámico) |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (las secuencias de entrenamiento son de 2.048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | entrenamiento declarado en 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my); checkpoint etiquetado como monolingüe inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; mapa en `config.json["tied_weights"]`), más `checkpoint.pt` de PyTorch para estados reanudables |

## Arquitectura y entrenamiento

La arquitectura es H-Net, un diseño jerárquico que procesa la entrada como secuencia de bytes y aprende a agruparlos dinámicamente en unidades de mayor nivel (chunks) mediante un objetivo de ratio. El checkpoint usa `dechunk=ema` para la reconstrucción de la salida, es decir, un mecanismo de media móvil exponencial para deshacer el chunking antes de la decodificación. Los pesos están atados (tied weights): `model.safetensors` almacena cada tensor ligado una sola vez y `config.json` mapea los nombres eliminados a los almacenados, lo que reduce el tamaño efectivo del modelo.

El entrenamiento consistió en 17.566 pasos con batch de 32 secuencias de 2.048 bytes, sobre datos declarados de 12 idiomas (inglés, alemán, vietnamita, turco, finés, ruso, griego, hindi, tamil, tailandés, chino y birmano), aunque este checkpoint concreto se etiqueta como monolingüe inglés y con FineWeb como fuente. No se documenta en la información disponible el uso de RLHF, DPO ni un recuento exacto de tokens; la estimación de bytes procesados ronda los 1.150 millones. El repositorio organiza los checkpoints en ramas `step-N` siguiendo un calendario logarítmico por fases (0, 1, 2, 4, 6, 8, 16, ... hasta 2^k), lo que permite reproducir la evolución del entrenamiento paso a paso e incluye sondas de frontera FLORES+ en la rama `main` una vez finalizada la ejecución.

## Capacidades

- Generación de texto a nivel de byte: el modelo produce secuencias de bytes directamente, sin tokenizador subword intermedio.
- Modelado de lenguaje autoregresivo: la model card no documenta ajuste por instrucciones ni diálogo; su función principal es la continuación y el modelado de lenguaje.
- Chunking dinámico: aprende a segmentar la entrada en unidades de longitud variable, capacidad central del proyecto beetle-hnet.
- Multilingüismo potencial: el entrenamiento declaró 12 idiomas, aunque este checkpoint está etiquetado como monolingüe inglés y no se aportan evaluaciones por idioma.
- Sondas de frontera: el repositorio incluye pruebas FLORES+ para inspeccionar los límites de chunk aprendidos.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en tokenización: sirve para comparar empíricamente el chunking dinámico a nivel de byte frente a tokenizadores BPE, cargando distintas ramas `step-N` para analizar cómo evoluciona la segmentación durante el entrenamiento.
- Reproducción de experimentos: las ramas incluyen el estado completo del entrenador (`training_state/checkpoint.pt`), lo que permite reanudar o bifurcar el entrenamiento desde cualquier checkpoint conservado.
- Estudio de multilingüismo sin vocabulario: al operar sobre bytes, el modelo puede procesar escrituras como tamil, birmano o tailandés sin tokens fuera de vocabulario, lo que resulta útil para analizar el comportamiento en idiomas de baja representación.
- Prototipado de pipelines de bytes: integrable en flujos que necesiten un modelo pequeño (125 M) para experimentar con preprocesado, normalización o detección de fronteras de palabra a nivel de byte.
- Evaluación de sondas de frontera: las pruebas FLORES+ del repositorio permiten medir la calidad de los límites de chunk aprendidos sobre texto paralelo multilingüe.
- Docencia y experimentación con arquitecturas jerárquicas: su tamaño reducido y su licencia Apache 2.0 lo hacen apto para laboratorios que quieran estudiar H-Net sin grandes recursos de cómputo.
- Base para ajuste fino experimental: al ser un modelo pequeño y con licencia permisiva, puede servir como punto de partida para tareas de clasificación o modelado de lenguaje en dominios concretos, siempre asumiendo que no hay evaluación publicada de su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni perplejidad, y únicamente menciona la existencia de sondas de frontera FLORES+ en la rama `main` sin aportar sus resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 125 M de parámetros en fp32, el modelo ocupa aproximadamente 0,5 GB; en fp16, unos 0,25 GB; en cuantizaciones de 8 bits, alrededor de 0,13 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite holgura para batches grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de arquitectura H-Net no estándar, no se garantiza soporte en vLLM, llama.cpp, Ollama o TGI; la vía documentada es PyTorch con la librería beetle-hnet del repositorio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m (este modelo) | 125 M | no disponible (entrenado con 2.048 bytes) | Byte-level H-Net con chunking dinámico | Apache 2.0 | Hugging Face, repo de 23 GB con ramas de checkpoint |
| GPT-2 small | 124 M | 1.024 tokens | Transformer decoder con tokenizador BPE | MIT | Ampliamente disponible, soporte en todas las herramientas |
| Pythia-160m | 160 M | 2.048 tokens | Transformer decoder estándar | Apache 2.0 | Hugging Face, con checkpoints intermedios |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Transformer decoder | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y Pythia-160m es la más directa por tamaño; la diferencia clave es que este modelo prescinde de tokenizador y usa una arquitectura jerárquica no estándar, lo que limita su compatibilidad con el ecosistema de herramientas frente a los transformers convencionales. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas publicadas de calidad, perplejidad ni evaluación multilingüe, por lo que no puede recomendarse para producción sin una evaluación propia.
- Modelo de investigación: la model card lo describe como una ejecución experimental con objetivos y calendarios de entrenamiento concretos; no está ajustado por instrucciones ni para diálogo.
- Compatibilidad limitada: la arquitectura H-Net con chunking dinámico no es estándar y probablemente no funcione en vLLM, llama.cpp, Ollama o TGI sin adaptaciones.
- Riesgo de alucinación: como cualquier modelo de lenguaje de 125 M entrenado con ~1.150 millones de bytes, la coherencia a larga distancia y la factualidad son limitadas.
- Idiomas: aunque el entrenamiento declaró 12 idiomas, este checkpoint se etiqueta como monolingüe inglés y no se documenta su rendimiento en los demás.
- Contexto: no se documenta la longitud de contexto efectiva; el entrenamiento usó secuencias de 2.048 bytes, lo que sugiere un límite práctico cercano a esa cifra.
- Sesgos: no se documenta ningún análisis de sesgos; los datos de FineWeb pueden arrastrar sesgos de la web en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero al no haber evaluación de calidad, el uso comercial no está justificado técnicamente con la información disponible.
- Tamaño del repositorio: 23 GB por los estados reanudables y las ramas de checkpoint, lo que complica su descarga y almacenamiento en entornos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-a-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
