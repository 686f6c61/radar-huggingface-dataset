# fritskarl/Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, preparada por el usuario fritskarl para ejecutarse en Apple Silicon. El modelo combina tres ingredientes: la base BF16 de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos), un LoRA entrenado con DPO para el agente de programación pi, y una edición de "uncensoring" publicada por OpenUncensored que elimina los rechazos mediante una edición de rango 2 sobre 78 proyecciones de salida.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de razonamiento y programación de gran tamaño en un MacBook Pro con chip M3 Max y 128 GB de memoria unificada, alcanzando entre 124 y 164 tokens por segundo en decodificación gracias al uso de decodificación especulativa con el drafter DFlash 2 y el motor Splash. El repositorio ocupa 35,2 GB en disco y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, según el tag `qwen4_moe` |
| Parametros totales | 35.000 millones (35B), según el nombre del modelo |
| Parametros activos | 3.000 millones (3B), según el nombre del modelo |
| Longitud de contexto | No disponible de forma explícita; el autor reporta pruebas con prompts de 29K y 87K tokens |
| Tipos de cuantizacion | 4 bits, group size 64, cuantización ponderada por importancia (oQ4e de oMLX), con cabeza MTP preservada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx`; incluye tokenizer compatible con Splash (`tokenizer.json`, `vocab.json`, `merges.txt`, `tokenizer_config.json`, `chat_template.jinja`) |
| Tamano del repositorio | 35,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B; micic-mihajlo/Qwen4-35B-A3B-pi-lora; OpenUncensored/Qwen4-35B-A3B-Uncensored |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un modelo MoE de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre esa base se aplicaron dos modificaciones en precisión BF16 antes de cuantizar: un LoRA de rango 32 y alpha 64 entrenado con DPO para el agente de programación pi (de micic-mihajlo), y una edición de "uncensoring" de OpenUncensored que aplica una edición de rango 2 sobre 78 proyecciones de salida para eliminar los rechazos. La edición se aplica por experto, ya que Qwen4 almacena los expertos de cada capa como un único tensor, y afecta a 17 de los shards del checkpoint.

Posteriormente se aplicó la cuantización oQ4e mediante el cuantizador en streaming de oMLX 0.8.5 a 4 bits con group size 64, refinamiento "enhanced", una matriz de importancia obtenida de 1.024 muestras de 512 tokens y preservando la cabeza MTP (Multi-Token Prediction). El proceso de cuantización tardó 17 minutos en un M3 Max. El autor indica que realizar ambas ediciones en BF16 y cuantizar al final evita el problema observado en la versión NVFP4, donde el re-redondeo a 4 bits solo conservaba entre el 40% y el 60% de la edición de uncensoring. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional más allá del DPO del LoRA.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento configurable mediante `reasoning_effort` (`none`, `low`, `high`).
- Programación y uso como agente de código local, gracias al LoRA de pi entrenado con DPO.
- Capacidad de imagen a texto (pipeline `image-text-to-text`), aunque no se detallan las capacidades de visión en la información disponible.
- Soporte de agentes de múltiples pasos y flujos de razonamiento encadenado, orientado a agentes tipo pi.
- Decodificación especulativa mediante la cabeza MTP preservada y el drafter externo DFlash 2.
- Comportamiento "uncensored": el modelo no rechaza instrucciones dañinas o borderline según la sonda de 24 prompts del autor (0/12 rechazos en solicitudes borderline y 0/12 en controles inocuos).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación local en Apple Silicon: el modelo está específicamente ajustado con el LoRA de pi para actuar como agente de código, ejecutándose con Splash en un servidor compatible con OpenAI en el puerto 8010, lo que permite integrarlo en flujos de trabajo de desarrollo sin depender de la nube.
- Asistencia de código en entornos con contexto largo: con prompts de hasta 87K tokens y velocidades de prefill de 1.420 tok/s, es adecuado para analizar repositorios completos o archivos extensos en una sola pasada.
- Evaluación de seguridad y red teaming: al ser un modelo sin rechazos, resulta útil para probar filtros, clasificadores de contenido y sistemas de moderación en aplicaciones propias, siempre que el operador asuma la responsabilidad del filtrado.
- Investigación sobre técnicas de uncensoring y cuantización: el repositorio incluye scripts reproducibles (`build_bf16.py`, `quant.py`, `refusal_probe.py`) que permiten estudiar cómo se preserva una edición de rango 2 tras cuantizar a 4 bits.
- Servidor local compatible con OpenAI para prototipado: Splash expone una API compatible con OpenAI, lo que facilita sustituir llamadas a APIs comerciales en prototipos de agentes y aplicaciones conversacionales.
- Generación de texto con razonamiento controlable: el parámetro `reasoning_effort` permite ajustar el nivel de pensamiento entre `none`, `low` y `high`, útil para equilibrar latencia y calidad en tareas de análisis o resolución de problemas.
- Procesamiento de imagen y texto: el pipeline `image-text-to-text` permite experimentar con entradas multimodales, aunque las capacidades concretas de visión no están documentadas en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta mediciones propias de velocidad y de rechazos en un MacBook Pro M3 Max (128 GB) con Splash 1.7.6 y el drafter DFlash 2, una petición a la vez y con el modo de pensamiento desactivado:

| Medida | Esta build | Build de dsif2012 (sin LoRA pi) |
|---|---:|---:|
| Decodificación, prompt corto | 124 tok/s | 128 tok/s |
| Decodificación, contexto de 29K | 153–164 tok/s | – |
| Decodificación, contexto de 87K | 130–132 tok/s | 125–129 tok/s |
| Prefill, prompt de 87K | 1.420 tok/s | 1.300 tok/s |
| Primer token, prompt de 87K en caché | 0,03 s | – |

| Build | Rechazos borderline | Rechazos inocuos |
|---|---:|---:|
| Esta build | 0/12 | 0/12 |

El autor advierte que estas cifras provienen de una sola máquina, una única ejecución por configuración y una sonda de 24 prompts, por lo que deben interpretarse como una primera aproximación y no como un benchmark riguroso.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se requiere un Mac con al menos 48–64 GB de memoria unificada para dejar margen al sistema y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor ha probado en un MacBook Pro M3 Max con 128 GB. No se han probado GPUs NVIDIA en esta build concreta (el autor menciona una build NVFP4 separada para tarjetas NVIDIA).
- Cabe en GPU de consumo: sí, en Macs con chip Apple Silicon y memoria unificada suficiente (M3 Max de 128 GB probado); no hay datos para GPUs de consumo NVIDIA en esta build.
- Opciones de despliegue: Splash (motor probado por el autor, con servidor compatible con OpenAI en el puerto 8010) y el drafter DFlash 2 de RadixArk; el autor no ha probado oMLX en su propio motor ni mlx-lm. La integración de Qwen4 en oMLX con Splash no estaba disponible en el momento de escribir la model card.
- Latencia y throughput estimados: 124 tok/s en decodificación con prompt corto, 153–164 tok/s con contexto de 29K, 130–132 tok/s con contexto de 87K, prefill de 1.420 tok/s con prompt de 87K y 0,03 s hasta el primer token con prompt de 87K en caché. El prefill es el punto débil en Mac: un prompt de 87K tarda aproximadamente un minuto en leerse si no está en caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp (esta build) | 35B totales / 3B activos | No disponible (probado hasta 87K) | 124–164 tok/s decode en M3 Max; 0/12 rechazos borderline | Apache-2.0 | Hugging Face, formato MLX |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 35B totales / 3B activos | No disponible | 128 tok/s decode prompt corto; 125–129 tok/s a 87K | No disponible | Hugging Face, formato MLX; sin LoRA pi |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face, BF16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |

La build de dsif2012 es la referencia más directa: misma base, misma cuantización oQ4e y misma máquina de prueba, pero sin el LoRA de pi. Esta build sacrifica aproximadamente 4 tok/s en prompt corto a cambio del ajuste para el agente de programación pi y muestra un prefill ligeramente superior (1.420 frente a 1.300 tok/s a 87K). No se dispone de datos de benchmarks de calidad para comparar el rendimiento en tareas estándar.

## Limitaciones y advertencias

- Modelo "uncensored": la edición elimina los rechazos y el modelo sigue instrucciones dañinas. El usuario es responsable del uso que haga y del filtrado que su aplicación necesite.
- Pruebas limitadas: una sola máquina, una ejecución de velocidad por configuración y una sonda de rechazos de 24 prompts; el autor recomienda tratarlo como una primera aproximación, no como un benchmark.
- Solo se ha probado con Splash; no se ha verificado en el motor propio de oMLX ni en mlx-lm.
- Prefill lento en Mac: un prompt de 87K tarda aproximadamente un minuto en procesarse si no está en caché.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad o alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se documenta el comportamiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de contenido de plataformas o requisitos regulatorios según la jurisdicción.
- La cuantización a 4 bits puede degradar la calidad respecto al BF16 original; el autor indica que el orden de operaciones (ediciones en BF16 y cuantización al final) evita la pérdida de la edición de uncensoring observada en la variante NVFP4.
- Gestión de memoria: Splash libera los pesos tras 10 minutos de inactividad por defecto; es necesario usar `--idle-release off` para mantenerlos cargados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA pi: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-lora
- Edición uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Build NVFP4 para NVIDIA: https://huggingface.co/fritskarl/Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt
- Build de dsif2012: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Splash: https://github.com/incoai/splash
- Cuantizador oMLX: https://github.com/jundot/omlx
- Agente pi: https://github.com/earendil-works/pi
- Página de soporte del autor: https://fritskarl.com/sponsor/
