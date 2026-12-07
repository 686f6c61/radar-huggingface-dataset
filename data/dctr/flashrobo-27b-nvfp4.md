# DCTR/FlashRobo-27B-NVFP4

## Resumen

FlashRobo-27B-NVFP4 es la versión cuantizada en NVFP4 del modelo DCTR/FlashRobo-27B, un VLM (modelo de visión-lenguaje) post-entrenado a partir de Qwen3.8-27B-PEAR y orientado a robótica y razonamiento encarnado (embodied reasoning). Lo desarrolla DCTR y se presenta como un checkpoint de investigación que sirve como política de robot en tiempo real: el modelo recibe imágenes y texto y genera texto (incluido el razonamiento de la tarea y las acciones), apoyándose en su ventana de contexto de hasta 262K tokens para manejar episodios robóticos largos.

La cuantización se realizó con NVIDIA Model Optimizer (nvidia-modelopt v0.48) aplicando la misma receta NVFP4 que nvidia/Qwen3.8-27B-NVFP4, pero calibrada con trayectorias propias del modelo sobre cuatro benchmarks de robótica (LIBERO, LIBERO-Pro, RoboDojo y RoboLab). El objetivo es reducir el coste de despliegue y aumentar el throughput sin renunciar en exceso a la precisión del modelo BF16 original.

Es relevante ahora porque permite ejecutar un VLM de 27B con contexto muy largo en GPUs como la H100 (un solo dispositivo aloja el modelo y el drafter especulativo DFlash2) y porque publica mediciones explícitas del coste de precisión frente a BF16, algo poco habitual en checkpoints cuantizados de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal / atención completa), Qwen3.8-27B (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27B (18.164.649.200 según safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262K tokens |
| Tipos de cuantizacion | NVFP4 (block size 16) en capas MLP y `lm_head`; resto de capas según la receta de NVIDIA; 401 capas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería Model Optimizer) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B-PEAR, un transformer con combinación de atención lineal y atención completa (arquitectura híbrida), post-entrenado por DCTR para convertirlo en política de robot mediante razonamiento en tiempo real. El checkpoint NVFP4 mantiene la arquitectura intacta y solo cambia la precisión numérica de un subconjunto de capas: MLP y cabeza del modelo de lenguaje (`lm_head`) se cuantizan a NVFP4 con tamaño de bloque 16, mientras que el resto sigue la receta de NVIDIA para Qwen3.8-27B. La calibración se hace capa a capa con el algoritmo Local-Hessian de ModelOpt.

El conjunto de calibración son 640 muestras y 5,3 millones de tokens extraídos de trayectorias del propio FlashRobo-27B sobre LIBERO, LIBERO-Pro, RoboDojo y RoboLab: 128 trayectorias completas desde el inicio (hasta 64K tokens cada una) más 512 ventanas de 2K tokens. La decisión de calibrar con episodios largos responde a que las tareas robóticas generan decenas de miles de tokens de contexto, de modo que la calibración cubre contextos largos y no solo conversaciones cortas. No se detallan en la información disponible los datos de preentrenamiento, el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento encarnado: interpreta observaciones visuales de un robot y produce razonamiento y acciones para la tarea.
- Contexto largo de hasta 262K tokens, adecuado para episodios robóticos con muchas observaciones acumuladas.
- Razonamiento multi-paso con cadena de pensamiento (el modelo alarga la cadena de pensamiento en algunos escenarios, según la model card).
- Despliegue con decodificación especulativa mediante el drafter DFlash2, que acelera la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicionales: no disponible salvo la entrada de imagen ya descrita.

## Casos de uso

- Política de robot en tiempo real: el modelo recibe la observación visual y el estado textual de la tarea y genera la siguiente acción; su contexto de 262K tokens permite mantener la historia completa del episodio sin truncar.
- Manipulación en entornos de benchmark (LIBERO, LIBERO-Pro): sirve para evaluar y desplegar políticas de manipulación con el protocolo PEAR de 25 rondas y 32K tokens por turno, tal como se midió en la model card.
- Despliegue en producción con requisitos de throughput: con NVFP4 y el drafter DFlash2 alcanza 803-880 tokens/s de extremo a extremo en los cuatro benchmarks y 3.284 tokens/s con 16 peticiones concurrentes en 4 GPUs, lo que lo hace apto para servidores de inferencia de robots.
- Investigación en razonamiento encarnado: como checkpoint de investigación, permite reproducir experimentos de razonamiento visual y acción con un coste de hardware menor que el BF16.
- Asistencia a operadores de robots: puede generar explicaciones textuales del razonamiento del robot a partir de las imágenes, útil para depuración y supervisión humana.
- Prototipado en una sola GPU: al caber en una H100 con el drafter incluido, facilita entornos de desarrollo y pruebas sin clústeres multi-GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint; los resultados de tarea del modelo BF16 están en la card de FlashRobo-27B y en la página del proyecto. Los datos disponibles para el checkpoint NVFP4 son:

| Metrica | Valor |
|---|---|
| Divergencia KL vs BF16 (0-16K contexto) | 0,026 |
| Divergencia KL vs BF16 (16-32K contexto) | 0,031 |
| Divergencia KL vs BF16 (32-64K contexto) | 0,032 |
| Divergencia KL vs BF16 (64-96K contexto) | 0,031 |
| Acuerdo top-1 vs BF16 | 95,1% |
| LIBERO (168 episodios, éxito) | 68,2% NVFP4 vs 74,1% BF16 (-6,0, significativo) |
| LIBERO-Pro (160 episodios, éxito) | 60,6% NVFP4 vs 55,3% BF16 (sin caída) |
| Velocidad H100, 1 petición en 4 GPUs (TP4) | 576-606 tok/s |
| Velocidad H100, 16 peticiones concurrentes en 4 GPUs | 3.284 tok/s |
| Velocidad 2× B300, TP2 megakernel con DFlash2 | 803-880 tok/s de extremo a extremo |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,1 GB, por lo que la inferencia en NVFP4 requiere del orden de 21 GB de pesos más overhead de contexto; con 262K tokens de contexto el consumo de KV cache crece de forma significativa y no se detalla en la información disponible.
- GPU probadas: NVIDIA H100 (SGLang, una GPU para modelo y drafter) y 2× NVIDIA B300 con el megakernel TP2.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño de pesos (21 GB) supera la VRAM de la mayoría de GPUs de consumo, aunque no se confirma compatibilidad con ninguna.
- Opciones de despliegue: SGLang y vLLM son los motores soportados; la model card incluye un comando de lanzamiento en SGLang con backend de atención fa3, dtype float32 para el estado SSM, `cuda-graph-max-bs-decode 16` y decodificación especulativa DFLASH con el drafter DCTR/FlashRobo-27B-DFlash2.
- Latencia y throughput: 576-606 tok/s con una petición en TP4 sobre H100; 3.284 tok/s agregados con 16 peticiones concurrentes en 4 GPUs; 803-880 tok/s de extremo a extremo en 2× B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashRobo-27B-NVFP4 | 27B | 262K | NVFP4 | Apache 2.0 | Hugging Face (DCTR) |
| FlashRobo-27B (BF16) | 27B | 262K | BF16 | Apache 2.0 | Hugging Face (DCTR) |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4 | no disponible | Hugging Face (NVIDIA) |
| Qwen3.8-27B-PEAR | 27B | no disponible | BF16 | no disponible | Hugging Face (mit-han-lab) |

La comparación con alternativas de la misma categoría (otros VLM para robótica) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 reduce la precisión: en LIBERO la tasa de éxito cae unos 6 puntos (68,2% frente a 74,1%) y la cadena de pensamiento se alarga aproximadamente un 10%; para evaluación se recomienda usar el modelo BF16.
- Es un checkpoint de investigación; la model card no garantiza su idoneidad para producción sin validación adicional.
- Las limitaciones del modelo base (Qwen3.8-27B-PEAR) se aplican también a esta versión, aunque no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada, pero es un riesgo inherente a los modelos generativos de texto.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados (drafter DFlash2, receta de NVIDIA).
- El rendimiento medido depende de configuraciones específicas (SGLang con fa3, decodificación especulativa DFLASH, megakernel TP2 en B300); no se garantizan las mismas cifras en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Modelo base: https://huggingface.co/DCTR/FlashRobo-27B
- Drafter DFlash2: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Colección FlashRobo: https://huggingface.co/collections/DCTR/flashrobo-6b1224b4b49760f678db3fc1
- Paper: https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf
- Página del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Código: https://github.com/xiyuanyang45/FlashRobo
- Scripts de cuantización: https://github.com/xiyuanyang45/FlashRobo/tree/main/3_deployment/quantization/nvfp4/
- Despliegue: https://github.com/xiyuanyang45/FlashRobo/tree/main/3_deployment/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Algoritmo Local-Hessian: https://nvidia.github.io/Model-Optimizer/announcements/local-hessian.html
- Qwen3.8-27B-PEAR: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- nvidia/Qwen3.8-27B-NVFP4: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- SGLang: https://github.com/sgl-project/sglang
