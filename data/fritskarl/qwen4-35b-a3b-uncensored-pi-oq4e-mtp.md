# fritskarl/Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp es una cuantización de 4 bits en formato MLX de un modelo derivado de Qwen4-35B-A3B, preparada por el usuario fritskarl para ejecución local en Apple Silicon. Sobre la base BF16 de Qwen se aplican dos modificaciones publicadas: un LoRA afinado con DPO para el agente de programación pi (de micic-mihajlo) y una edición de rango 2 sobre 78 proyecciones de salida que elimina los rechazos (de OpenUncensored). El resultado se cuantiza con el cuantizador oQ4e de oMLX a 4 bits, grupo de 64, con matriz de importancia y la cabeza MTP preservada.

El modelo es de arquitectura MoE (etiqueta qwen4_moe) con 56.823.261.843 parámetros totales según los safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones totales y 3.000 millones activos por token; la discrepancia entre ambas cifras no está aclarada en la información disponible. El repositorio ocupa 35,2 GB en disco y la licencia es Apache-2.0.

Su relevancia es práctica: demuestra un flujo de trabajo reproducible para combinar un LoRA de agente, una edición de desbloqueo y una cuantización agresiva sin perder la mayor parte de las modificaciones, con velocidades de decodificación de 124 a 164 tok/s en un MacBook Pro M3 Max de 128 GB usando el motor Splash y el drafter DFlash 2. Las pruebas son limitadas (una sola máquina, un test de velocidad y una sonda de 24 prompts), por lo que debe tratarse como una primera aproximación y no como un benchmark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (etiqueta qwen4_moe), con cabeza MTP |
| Parámetros totales | 56.823.261.843 (safetensors); nomenclatura del nombre: 35B-A3B |
| Parámetros activos | aproximadamente 3.000 millones según el nombre (no confirmado en la información) |
| Longitud de contexto | no disponible (se han probado prompts de 87K tokens) |
| Tipos de cuantización | oQ4e: 4 bits, grupo de 64, ponderada por importancia, cabeza MTP preservada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tokenizer.json, vocab.json, merges.txt, tokenizer_config.json, chat_template.jinja |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B de Qwen, un modelo MoE en BF16 que almacena los expertos de cada capa como un único tensor. Sobre esa base se aplican dos modificaciones en precisión completa: primero el LoRA pi (r=32, α=64) mediante W += 2·B·A, y después la edición de desbloqueo W' = W − s·P·Pᵀ·W, donde P es la base de rango 2 publicada por OpenUncensored y s la fuerza de la edición, aplicada por experto. El resultado se redondea una sola vez a BF16 y afecta a 17 de los shards del checkpoint. El script de construcción es libre de Torch (scripts/build_bf16.py).

La cuantización se realiza con el cuantizador en streaming de oMLX 0.8.5 a 4 bits, grupo de 64, refinamiento "enhanced", una matriz de importancia extraída de 1.024 muestras de 512 tokens y la cabeza MTP conservada; el proceso tarda 17 minutos en un M3 Max. Hacer ambas ediciones en BF16 y cuantizar al final evita el problema observado en la variante NVFP4, donde el redondeo a 4 bits conservaba solo entre el 40 y el 60% de la edición de desbloqueo. El LoRA pi está entrenado con DPO para el agente de programación pi.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Modalidad image-text-to-text según el pipeline declarado, aunque no se detallan capacidades de visión en la model card.
- Programación y uso como agente de código local, gracias al LoRA pi entrenado específicamente para el agente pi.
- Soporte de niveles de razonamiento mediante `reasoning_effort` con valores none, low y high; los niveles de pensamiento de pi se mapean a low y high.
- Decodificación especulativa mediante el drafter DFlash 2, con la cabeza MTP preservada para acelerar la generación.
- Comportamiento sin rechazos: la edición elimina las negativas del modelo base y el modelo sigue instrucciones dañinas.
- Idiomas soportados: no disponible.

## Casos de uso

- Agente de programación local en macOS: el LoRA pi y la integración con Splash permiten levantar un servidor compatible con OpenAI en el puerto 8010 y conectar el agente pi para tareas de edición y refactorización de código sin salir del portátil.
- Desarrollo asistido en Apple Silicon sin GPU dedicada: con 33 GB en disco y 124 a 164 tok/s de decodificación en un M3 Max de 128 GB, es viable trabajar con un modelo MoE de gran tamaño en un equipo de sobremesa.
- Procesamiento de repositorios grandes: con prompts de hasta 87K tokens y prefill de 1.420 tok/s, se pueden analizar bases de código extensas en una sola pasada, aunque la primera lectura de un prompt de 87K tarda alrededor de un minuto.
- Investigación sobre alineación y rechazos: la sonda de rechazo incluida (scripts/refusal_probe.py) y la edición de rango 2 documentada permiten estudiar cómo se comporta un modelo sin salvaguardas ante peticiones límite.
- Evaluación de pipelines de cuantización: el flujo BF16 seguido de oQ4e sirve como referencia para medir cuánta señal de una edición o un LoRA sobrevive a una cuantización de 4 bits.
- Servicio conversacional con contexto cacheado: la primera ficha en 0,03 s con un prompt de 87K cacheado hace adecuado el modelo para sesiones interactivas donde el contexto se reutiliza entre turnos.
- Pruebas de robustez y red teaming controlado: al no rechazar peticiones, resulta útil como sujeto de pruebas en entornos aislados para evaluar filtros y clasificadores de seguridad de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son las mediciones de velocidad y la sonda de rechazo del autor, realizadas en un MacBook Pro M3 Max de 128 GB con Splash 1.7.6, DFlash 2, una petición a la vez y thinking desactivado.

| Medida | Esta build | Build de dsif2012 |
|---|---:|---:|
| Decodificación, prompt corto | 124 tok/s | 128 tok/s |
| Decodificación, contexto de 29K | 153–164 tok/s | no disponible |
| Decodificación, contexto de 87K | 130–132 tok/s | 125–129 tok/s |
| Prefill, prompt de 87K | 1.420 tok/s | 1.300 tok/s |
| Primer token, prompt de 87K cacheado | 0,03 s | no disponible |
| Rechazos en 12 peticiones límite | 0/12 | no disponible |
| Rechazos en 12 controles inocuos | 0/12 | no disponible |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 35,2 GB en disco; en ejecución se necesita memoria unificada suficiente para los pesos más el contexto. Las pruebas se hicieron en un equipo con 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor lo probó en un MacBook Pro M3 Max de 128 GB. No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no hay información sobre GPUs de consumo; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: Splash (servidor compatible con OpenAI) con el drafter RadixArk/Qwen4-35B-A3B-Dflash2. El autor no ha probado el motor propio de oMLX ni mlx-lm. Existe una variante NVFP4 del mismo autor para tarjetas NVIDIA.
- Latencia y throughput: 124 a 164 tok/s de decodificación y 1.420 tok/s de prefill en M3 Max de 128 GB; el prefill es el punto débil, con alrededor de un minuto para un prompt de 87K sin caché.
- El servidor libera los pesos tras 10 minutos de inactividad por defecto; se puede desactivar con `--idle-release off`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (fritskarl) | 56.823.261.843 totales (35B-A3B nominal) | no disponible (probado a 87K) | oQ4e 4 bits MLX | Apache-2.0 | Hugging Face, MLX |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 35B-A3B nominal | no disponible | oQ4e 4 bits MLX | Apache-2.0 | Hugging Face, MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B nominal | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B nominal | no disponible | BF16 | Apache-2.0 | Hugging Face |

La diferencia principal frente a la build de dsif2012 es la inclusión del LoRA pi para el agente de programación, con una velocidad de decodificación ligeramente inferior en prompt corto (124 frente a 128 tok/s) pero superior en contexto de 87K (130–132 frente a 125–129 tok/s) y en prefill (1.420 frente a 1.300 tok/s).

## Limitaciones y advertencias

- Modelo sin censura: la edición elimina los rechazos y el modelo sigue instrucciones dañinas; la responsabilidad de uso y del filtrado recae en la aplicación que lo integre.
- Pruebas muy limitadas: una sola máquina, una ejecución de velocidad por configuración y una sonda de 24 prompts; los números no constituyen un benchmark.
- Solo se ha probado con Splash; no hay validación en el motor propio de oMLX ni en mlx-lm.
- El prefill es lento en Mac: un prompt de 87K tarda alrededor de un minuto en leerse sin caché.
- Discrepancia entre los parámetros totales de los safetensors (56,8 mil millones) y la nomenclatura 35B-A3B; conviene verificar el dato antes de dimensionar el hardware.
- Idiomas soportados no disponibles; no se documenta el comportamiento multilingüe.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones legales y éticas de distribuir un modelo sin salvaguardas deben evaluarse por separado.
- La edición de desbloqueo puede degradar capacidades generales; la model card no incluye evaluaciones de calidad tras la edición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Qwen4-35B-A3B-Uncensored-pi-oQ4e-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA pi: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-lora
- Edición sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build NVFP4 para NVIDIA: https://huggingface.co/fritskarl/Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt
- Build de dsif2012: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Repositorio de oMLX: https://github.com/jundot/omlx
- Repositorio de Splash: https://github.com/incoai/splash
