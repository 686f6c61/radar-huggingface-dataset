# BonanDing/W4Mem

## Resumen
W4Mem es un modelo de mundo (world model) para generación de vídeo de largo alcance, desarrollado por Bonan Ding, Abdelrahman M. Shaker, Mubarak Shah, Salman Khan y Fahad Shahbaz Khan, con afiliaciones a MBZUAI, University of Central Florida y Linköping University. El modelo se construye sobre el Oasis-500M, un Diffusion Transformer (DiT) espaciotemporal de aproximadamente 500 millones de parámetros, al que se le añade un lector de memoria unificado en cada bloque para mantener coherencia temporal en horizontes largos.

El problema que resuelve es la pérdida de memoria y consistencia en la generación de vídeo de larga duración, especialmente en entornos interactivos como Minecraft, donde el modelo debe recordar observaciones pasadas para generar fotogramas futuros coherentes. Su relevancia radica en que introduce mecanismos explícitos de relevancia, fiabilidad y temporización de la memoria (de ahí el nombre W⁴Mem) dentro de un DiT de difusión, algo poco habitual en modelos de generación de vídeo.

El repositorio ocupa 7,3 GB e incluye los pesos en formato safetensors. El modelo está entrenado sobre el WorldMem Minecraft dataset y se distribuye bajo la licencia S-Lab 1.0, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) espaciotemporal con lector de memoria unificado por bloque |
| Parametros totales | Aproximadamente 500 millones (base Oasis-500M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en términos de tokens; el horizonte evaluado es de 600 fotogramas observados y 500 generados |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de generación de vídeo, no de texto) |
| Licencia | S-Lab License 1.0 (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
W4Mem se basa en el Oasis-500M, un Diffusion Transformer espaciotemporal que genera vídeo mediante difusión. Sobre esta base, el equipo incorpora un lector de memoria unificado en cada bloque del transformer, de modo que el modelo puede consultar observaciones pasadas durante la generación. El mecanismo aborda tres aspectos: relevancia (qué información pasada es útil), fiabilidad (qué memoria es fiable) y temporización (cuándo debe recuperarse cada recuerdo).

El entrenamiento se realiza sobre el WorldMem Minecraft dataset. El repositorio proporciona dos variantes de pesos: `w4mem_minecraft.safetensors`, entrenada con corrupción DMC estructurada más gaussiana, y `w4mem_minecraft_gaussian_dmc.safetensors`, entrenada solo con DMC gaussiana. Ambas se ejecutan con el mismo código. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de difusión.

## Capacidades
- Generación de vídeo condicionada a observaciones previas en entornos interactivos (Minecraft).
- Mantenimiento de memoria a largo plazo mediante el lector de memoria por bloque.
- Generación de secuencias de 500 fotogramas a partir de 600 fotogramas observados en la evaluación publicada.
- Modelo de mundo para simulación de dinámicas visuales coherentes temporalmente.
- No es un modelo de lenguaje: no soporta tool calling, function calling ni razonamiento textual.
- Capacidades multilingües: no aplicables.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso
- Simulación de entornos interactivos: el modelo puede generar fotogramas futuros coherentes en Minecraft recordando observaciones pasadas, útil para investigación en agentes y world models.
- Investigación en generación de vídeo de largo alcance: sirve como banco de pruebas para estudiar mecanismos de memoria en DiT de difusión.
- Evaluación de coherencia temporal: los clips de test y métricas publicadas permiten comparar arquitecturas de memoria en vídeo.
- Generación de datos sintéticos para entrenamiento de agentes: los vídeos generados pueden usarse como datos de mundo simulado.
- Prototipado de memoria en modelos de difusión: el lector de memoria por bloque es reutilizable como componente en otras arquitecturas DiT.
- Benchmark académico de world models: el modelo y sus métricas (MSE, PSNR, LPIPS, FID) permiten comparaciones reproducibles en el dominio Minecraft.
- Estudio de robustez ante corrupción de memoria: las dos variantes de pesos (DMC estructurada+gaussiana frente a gaussiana) permiten analizar el efecto de distintos esquemas de corrupción.

## Benchmarks y rendimiento
Resultados publicados en la model card para los primeros 50 clips de test (600 fotogramas observados, 500 generados), con `w4mem_minecraft.safetensors`:

| Metrica | Valor |
|---|---|
| MSE | 0.0409 |
| PSNR | 21.28 |
| LPIPS | 0.296 |
| FID | 11.67 |

No se han publicado en la información disponible resultados comparativos con otros modelos en forma de tabla.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 500 millones de parámetros en safetensors (repositorio de 7,3 GB), se estima que la inferencia en precisión completa requiere del orden de varios GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo (500M) sugiere que podría caber en GPU de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio de código (github.com/TLDBN/W4Mem) incluye un script `scripts/infer.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos comparativos con modelos alternativos de la misma categoría (world models de vídeo o DiT espaciotemporales). El modelo se apoya en Oasis-500M como base, pero no se ofrecen métricas comparadas con otros modelos.

## Limitaciones y advertencias
- Licencia S-Lab 1.0: restringe el uso comercial; cualquier despliegue en producción comercial requiere revisar LICENSE.md.
- Dominio limitado: entrenado específicamente en Minecraft, por lo que su generalización a otros entornos no está demostrada.
- Riesgo de degradación de memoria en horizontes superiores a los evaluados (600 observados / 500 generados).
- No es un modelo de lenguaje: no ofrece capacidades de texto, tool calling ni multilingüismo.
- No se documentan sesgos ni riesgos de alucinación visual específicos.
- Los datos de cuantización, contexto en tokens y rendimiento en hardware no están disponibles, lo que dificulta planificar despliegues.
- El modelo se presenta en un contexto de conferencia (ICLR 2027 según la cita), por lo que parte de la información puede estar sujeta a revisión.

## Enlaces
- Hugging Face: https://huggingface.co/BonanDing/W4Mem
- Paper: https://arxiv.org/abs/2612.35621
- Código: https://github.com/TLDBN/W4Mem
- Página del proyecto: https://tldbn.github.io/W4Mem-page/
- Test latents: https://huggingface.co/datasets/BonanDing/W4Mem-minecraft-latents
- Dataset de entrenamiento: https://huggingface.co/datasets/zeqixiao/worldmem_minecraft_dataset
- Vídeos de test y métricas: https://huggingface.co/datasets/BonanDing/W4Mem-minecraft-test-videos
- Pesos base Oasis-500M: https://huggingface.co/Etched/oasis-500m
