# hocky/kairos-qwen3-4b-text-lora

## Resumen

Kairos es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario hocky para la competición de post-entrenamiento White Circle Halo (pista `ft-hf`). El adaptador no es un modelo de propósito general: está especializado en una tarea muy concreta de análisis de directos (live streams), consistente en leer cuatro momentos de 90 segundos de un mismo directo, transcritos con ElevenLabs Scribe (incluyendo risas, pausas, hablantes y líneas con volumen alto), y señalar cuál de ellos hizo reír más al chat. Repitiendo estas comparaciones sobre los momentos más activos de un directo y equilibrando el orden de las letras de respuesta, el mismo modelo permite ordenar el directo completo, que es lo que necesita el sistema de selección de clips Poiesis.

El modelo resuelve un problema de ranking y selección de momentos destacados a partir de señales conversacionales (reacciones del chat) y de transcripción, un caso de uso poco habitual que combina comprensión de lenguaje natural con comparación relativa. Se entrenó con la herramienta Halo sobre el modelo base congelado, con LoRA de rango 32 y alpha 64 en todas las proyecciones de atención y MLP, durante 2 épocas y 140 pasos en una sola GPU H200 (unos 7 minutos de entrenamiento).

Es relevante ahora porque demuestra que un adaptador pequeño (0,1 GB de repositorio) sobre un modelo de 4B puede mejorar de forma medible una tarea de selección de momentos en directos (+7,5 puntos en precisión de elección entre cuatro opciones), aunque con una receta inestable entre reentrenamientos. Su licencia Apache-2.0 y su tamaño lo hacen fácil de reproducir y desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés (en), indonesio (id), malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen3-4B-Instruct-2507, que permanece congelado. El entrenamiento se realizó con Halo (SFT), con schedule coseno, batch de 4 x 4, pérdida solo sobre las completaciones (completions-only loss) y semilla 0: 2 épocas a una tasa de aprendizaje de 1e-4, 140 pasos, en una GPU H200 a través de Hugging Face Jobs, con un tiempo aproximado de 7 minutos.

Los datos de entrenamiento consisten en 1.172 conjuntos de entrenamiento extraídos de 38 directos con licencia CC BY de 14 canales, transcritos con ElevenLabs Scribe (directorio `data/train` del dataset hocky/kairos-laugh). La receta está definida en `kairos/configs/sft-qwen3-4b-text-lora.yaml` en la rama `work` del fork público de Halo. Como innovación destacable, el autor documenta que la receta es inestable: seis reentrenamientos idénticos obtuvieron entre 0,211 y 0,429 en la prueba de elección entre cuatro opciones (media 0,340, base 0,329), y este adaptador es una de las mejores tiradas.

## Capacidades

- Comparación y ranking de momentos de un directo a partir de transcripciones: identifica cuál de cuatro fragmentos de 90 segundos provocó más risas en el chat.
- Ordenación completa de los 16 momentos más activos de un directo mediante comparaciones repetidas con orden de letras equilibrado.
- Comprensión de transcripciones con marcas de risa, pausas, hablantes y líneas de volumen alto.
- Generación de texto y razonamiento general heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a inglés, indonesio y malayo según la model card.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think) en esta ficha.

## Casos de uso

- Selección automática de clips para plataformas de vídeo: el modelo compara cuatro momentos de un directo y señala el que más hizo reír al chat, lo que permite priorizar fragmentos candidatos antes de la edición final.
- Ranking de momentos destacados en un directo completo: repitiendo comparaciones sobre los 16 momentos más activos con orden de letras equilibrado, se obtiene un orden de calidad que alimenta el sistema de selección de clips Poiesis.
- Investigación sobre señales de audiencia: permite estudiar qué características de la transcripción (risas, pausas, hablantes) correlacionan con la reacción del chat, usando el adaptador como evaluador automático.
- Moderación y curaduría de contenido en comunidades de streaming: ayuda a identificar momentos de humor para resúmenes o recopilaciones, reduciendo la revisión manual.
- Evaluación comparativa de modelos pequeños en tareas de preferencia: sirve como referencia reproducible (Apache-2.0, 0,1 GB) para medir la mejora de un LoRA sobre un base de 4B en tareas de ranking.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador pequeño sobre un modelo de 4B, se puede desplegar en infraestructura modesta para pruebas de concepto de análisis de directos.
- Generación de resúmenes de directos con foco en humor: combinando el ranking con el modelo base, se pueden producir resúmenes que destaquen los momentos de mayor reacción del chat.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 46 directos reservados de 18 canales no vistos en entrenamiento.

Prueba de elección entre cuatro opciones (4-way pick, benchmark oficial): 161 ítems, letras de respuesta equilibradas, una letra, decodificación greedy, azar 0,250.

| Modelo | Precisión 4-way (intervalo 95 %) | Aciertos de 161 | Eligió el señuelo más activo (menor es mejor) |
|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | 0,329 (0,261-0,405) | 53 | 0,186 |
| + este adaptador | 0,404 (0,331-0,481) | 65 | 0,224 |

Mejora: +7,5 puntos. Para escala en los mismos ítems: GPT-6.2 Astra (thinking high) 0,646; el mejor modelo abierto, GLM-5.4 (thinking low), 0,491; azar 0,250.

Ranking (segundo benchmark): ordenar los 16 momentos activos de cada directo. Precisión en pares claros: de los pares en que un momento atrajo al menos el doble de risas y al menos 5 más, la proporción colocada en el orden correcto.

| Modelo | Precisión en pares claros (intervalo 95 %) | Calidad top-3 (NDCG@3) | Pick-4 desde el ranking |
|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | 0,653 (0,617-0,711) | 0,535 | 0,410 |
| + este adaptador | 0,651 (0,619-0,698) | 0,492 | 0,435 |

Diferencia pareada en pares claros: -0,002 (-0,036 a +0,027). Para escala en los mismos directos: GPT-6.2 Astra (thinking max) 0,789; el mejor modelo abierto, Qwen4-Max (thinking off) 0,749; azar 0,500.

Comprobación general, base a adaptador: GSM8K (100) 0,91 -> 0,94; MMLU (100) 0,63 -> 0,71; 30 instrucciones de formato 29 -> 29.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3-4B-Instruct-2507 y de su cuantización. Un modelo de 4B en FP16 requiere aproximadamente 8 GB de VRAM, y en cuantizaciones de 4 bits puede caber en GPUs de consumo con 6-8 GB, aunque estos valores no están documentados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una H200. Para inferencia, al tratarse de un adaptador sobre un modelo de 4B, cabría en GPUs de consumo como RTX 3090 o RTX 4090 (24 GB) con margen amplio, y potencialmente en GPUs de 8-12 GB con cuantización, si bien no se aportan datos concretos.
- ¿Cabe en GPU de consumo? Probablemente sí con el modelo base cuantizado, pero no hay confirmación en la información disponible.
- Opciones de despliegue: el adaptador se usa dentro de la imagen Halo 1.3.0 desde la rama `work` del fork público, con comandos `kairos/run_train.sh`, `kairos/run_eval.sh` y `kairos/run_rank_eval.sh`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de una comparativa directa con otros adaptadores LoRA de la misma categoría en la información proporcionada. Como referencia, el autor compara con modelos generales en las mismas pruebas:

| Modelo | Precisión 4-way | Precisión en pares claros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (Kairos) | 0,404 | 0,651 | Apache-2.0 | Hugging Face (0,1 GB) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 0,329 | 0,653 | Apache-2.0 (según base) | Hugging Face |
| GLM-5.4 (thinking low) | 0,491 | No disponible | No disponible | No disponible |
| Qwen4-Max (thinking off) | No disponible | 0,749 | No disponible | No disponible |
| GPT-6.2 Astra (thinking high/max) | 0,646 | 0,789 | Propietaria | No disponible |

## Limitaciones y advertencias

- La receta es inestable: seis reentrenamientos idénticos obtuvieron entre 0,211 y 0,429 en la prueba de elección entre cuatro opciones (media 0,340), por lo que el rendimiento puede variar notablemente entre ejecuciones.
- El modelo base nunca responde con la letra A; el adaptador corrige parcialmente este sesgo (65/161 frente a 53/161 del base), pero persiste una dependencia del orden de las letras.
- En la prueba de ranking, el adaptador no mejora al base en precisión de pares claros (0,651 frente a 0,653) y empeora el NDCG@3 (0,492 frente a 0,535), aunque mejora el pick-4 desde el ranking (0,435 frente a 0,410).
- Riesgo de alucinación inherente al modelo base; no se documentan medidas específicas de mitigación.
- Idiomas limitados a inglés, indonesio y malayo; no se garantiza un buen rendimiento en castellano ni en otras lenguas.
- Uso comercial permitido por la licencia Apache-2.0, pero la especialización en una tarea concreta (ranking de momentos de directos) limita su aplicabilidad general.
- El adaptador requiere el modelo base Qwen3-4B-Instruct-2507 y la herramienta Halo para su uso previsto; no es un modelo autónomo.
- No se documentan sesgos específicos más allá del sesgo de posición en las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-qwen3-4b-text-lora
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Código (rama work): https://github.com/hockyy/halo/tree/work/kairos
- Reproducción: https://huggingface.co/datasets/hocky/kairos-laugh/tree/main/repro
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
