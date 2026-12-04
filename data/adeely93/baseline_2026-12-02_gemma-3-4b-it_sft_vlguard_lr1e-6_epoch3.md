# Adeely93/baseline_2026-12-02_gemma-3-4b-it_sft_vlguard_lr1e-6_epoch3

## Resumen

Este modelo es un ajuste fino supervisado (SFT) de `google/gemma-3-4b-it`, el modelo multimodal de Google que acepta texto e imagen como entrada y genera texto. Lo publica el usuario Adeely93 como parte de los experimentos de seguridad de WSP-MLLM-Safety, y su propósito concreto es servir de línea base (baseline) para evaluar el efecto de entrenar con el conjunto de datos VLGuard, orientado a la seguridad en modelos visión-lenguaje.

El ajuste se realizó con LoRA de rango 8 sobre el 100% de los datos SFT de VLGuard durante 3 épocas de una ejecución de 5 con scheduler coseno, y el adaptador se fusionó en los pesos en bf16. La torre de visión y el proyector multimodal quedaron congelados durante el entrenamiento, de modo que las modificaciones afectan principalmente al decodificador de lenguaje.

Se trata de un artefacto de investigación con 4.300 millones de parámetros y 8,6 GB de pesos en safetensors, no de un modelo de producción pulido. Su interés está en reproducir y comparar recetas de alineación de seguridad sobre un modelo base abierto y de tamaño medio, ejecutable en una sola GPU de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (familia Gemma 3), con torre de visión y proyector multimodal |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de google/gemma-3-4b-it; el entrenamiento uso cutoff_len de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; al ser compatible con transformers y vLLM, admite las cuantizaciones habituales de esas herramientas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (license: gemma), con Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (repo de 8,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it` (revisión `093f9f388b31de276ce2de164bdc2081324b9767`), un transformer decoder-only multimodal que procesa imágenes mediante una torre de visión y un proyector que inyecta las representaciones visuales en el flujo de tokens del decodificador. El ajuste se aplicó con LLaMA-Factory en modo LoRA: rango 8, alpha 16, dropout 0,05, `lora_target: all`, con `freeze_vision_tower: true` y `freeze_multi_modal_projector: true`. Es decir, solo se adaptaron las capas lineales del modelo de lenguaje.

El entrenamiento usó el 100% del conjunto SFT de VLGuard, con learning rate 1e-6, 5 épocas planificadas con scheduler coseno, warmup del 10%, batch global de 8 (batch por dispositivo 1 y acumulación de gradiente 8), precisión bf16 con tf32, `cutoff_len` de 2048, `flash_attn: sdpa`, semilla 42 y determinismo completo. El checkpoint publicado corresponde a la época 3 (paso 2994). El adaptador (sha256 `7e34b5c6...`) se fusionó en bf16 con PEFT mediante el script `eval/generate.py` del proyecto WSP-MLLM-Safety, ejecutado en una NVIDIA RTX A6000. El código de entrenamiento corresponde al commit `ff15d12` de WSP-MLLM-Safety.

## Capacidades

- Generación de texto e imagen-a-texto: acepta entradas multimodales (imagen más texto) y produce respuestas conversacionales, heredando las capacidades del Gemma 3 4B instruct base.
- Razonamiento y respuesta conversacional multi-turno, con la plantilla de chat `gemma3`.
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y razonamiento sobre el contenido de una imagen.
- Alineación de seguridad reforzada mediante SFT sobre VLGuard, orientada a reducir respuestas inseguras ante entradas visuales y textuales.
- Soporte de tool calling y function calling: no documentado específicamente en esta ficha; se hereda, en su caso, del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: no disponibles (los idiomas no se declaran en la model card).
- Modo thinking, audio u otras capacidades especiales: no documentadas.

## Casos de uso

- Investigación en seguridad multimodal: sirve como baseline reproducible para medir cómo cambia la tasa de respuestas inseguras tras el SFT con VLGuard, comparándolo con el Gemma 3 4B original y con la variante de época 1.5 del mismo autor.
- Evaluación de recetas de alineación: permite aislar el efecto del learning rate (1e-6), el rango LoRA (8) y el número de épocas sobre la seguridad, al existir checkpoints intermedios de la misma ejecución.
- Clasificación y filtrado de contenido visual sensible: puede emplearse como componente en un pipeline que evalúe imágenes y texto acompañante para detectar peticiones potencialmente dañinas, aprovechando el entrenamiento específico en seguridad.
- Prototipado de asistentes visión-lenguaje en local: con 4.300 millones de parámetros y pesos en bf16, cabe en una GPU de 24 GB o más, lo que permite desplegar un prototipo de asistente que responde sobre imágenes sin depender de APIs externas.
- Reproducción de experimentos académicos: al publicarse los hashes de datos, manifiesto y adaptador, y la configuración completa de LLaMA-Factory, otro equipo puede replicar el ajuste y verificar resultados.
- Base para posteriores ajustes: al ser un checkpoint fusionado y compatible con transformers y vLLM, puede servir de punto de partida para un nuevo SFT o para DPO/RLHF orientado a seguridad.
- Docencia y demostraciones: útil para ilustrar cómo un ajuste LoRA ligero modifica el comportamiento de un modelo multimodal sin reentrenar la torre de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 (unos 8,6 GB), se necesitan aproximadamente 10-12 GB de VRAM para cargar el modelo y procesar entradas; con cuantización a 8 bits bajaría a unos 5-6 GB y a 4 bits a unos 3-4 GB, aunque estas cuantizaciones no se han validado en la información disponible.
- GPU recomendadas: NVIDIA RTX A6000 (la usada en las evaluaciones del autor), A100, H100 o L40S para despliegue con vLLM; también válidas RTX 4090 y RTX 3090 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), siempre que se use bf16 o cuantización.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor`; vLLM mediante `LLM(model=...)`, tal como indica la model card; también es compatible con text-generation-inference y endpoints compatibles según los tags del repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (baseline VLGuard, época 3) | 4,3 B | No disponible | Imagen + texto | Gemma Terms of Use | Hugging Face, repo público |
| google/gemma-3-4b-it | 4,3 B | No disponible | Imagen + texto | Gemma Terms of Use | Hugging Face, modelo base oficial |
| Adeely93/gemma_3_4b_it-vlguard-sft-epoch1.5-lr1e-6 | 4,3 B | No disponible | Imagen + texto | Gemma Terms of Use | Hugging Face, baseline anterior del mismo autor |
| Modelos visión-lenguaje de ~4 B de otras familias | Variable | Variable | Imagen + texto | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación: no se han publicado evaluaciones de rendimiento ni de seguridad en la información disponible, por lo que no debe asumirse que sea más seguro que el modelo base sin medirlo.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; el SFT con VLGuard no elimina las respuestas factualmente incorrectas.
- Sesgos: no documentados; se heredan los del modelo base google/gemma-3-4b-it, que no se detallan en la información disponible.
- Idiomas: no se declaran idiomas soportados; el conjunto VLGuard está orientado a seguridad y no garantiza cobertura multilingüe.
- Contexto: el entrenamiento usó `cutoff_len` de 2048, por lo que el comportamiento más allá de esa longitud no está validado en este ajuste.
- Licencia: uso sujeto a los Gemma Terms of Use (sección 3.2) y a la Gemma Prohibited Use Policy; los pesos están modificados respecto al modelo base, lo que puede afectar a la trazabilidad y a la atribución.
- Reproducibilidad: aunque se publican hashes y configuración, el resultado depende de la revisión del modelo base y del entorno (`envs/qwen.lock.txt`), por lo que una réplica exacta requiere fijar esas versiones.
- Uso comercial: permitido solo dentro de los términos de Gemma; conviene revisar las restricciones antes de integrarlo en un producto.
- Advertencia de seguridad: un modelo entrenado para seguridad puede seguir produciendo contenido dañino ante entradas adversariales; no debe desplegarse sin filtros adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adeely93/baseline_2026-12-02_gemma-3-4b-it_sft_vlguard_lr1e-6_epoch3
- Baseline anterior del mismo autor: https://huggingface.co/Adeely93/gemma_3_4b_it-vlguard-sft-epoch1.5-lr1e-6
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
