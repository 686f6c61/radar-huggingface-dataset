# Alienssun/qwen-4_roleplay-lora

## Resumen

`Alienssun/qwen-4_roleplay-lora` es un adaptador LoRA de rango 16 publicado por el usuario Alienssun sobre el modelo base `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` (variante cuantizada en Q4_K_M). Está entrenado mediante ajuste supervisado (SFT) para conversaciones de rol multirrondo para adultos (ERP), y su propósito es desplazar el estilo y el formato del modelo base hacia el registro sintético del conjunto de datos utilizado, sin modificar los pesos originales.

El adaptador es muy pequeno: unos 57 MB en `adapter_model.safetensors` con 14,25 millones de parámetros entrenables, aproximadamente el 0,15 % de los 9,57 mil millones de parámetros rastreados del modelo base, según la model card. Se distribuye también una versión GGUF del adaptador en Q8_0 (unos 35 MB) para su uso con llama.cpp. El repositorio incluye además los ficheros del tokenizador y la plantilla de chat (`chat_template.jinja`) empleados durante el entrenamiento.

Su relevancia es limitada y muy específica: se trata de un experimento local, sin autor público identificado, con 0 descargas y 0 likes en el momento de la consulta, y con una evaluación mínima. No es un modelo de propósito general y la propia model card desaconseja su uso para instrucciones generales, respuesta factual, código o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, `CAUSAL_LM`) sobre `Qwen4ExpForCausalLM`; el modelo base es un transformer MoE con 35B totales y 3B activos segun su denominacion |
| Parametros totales | Adaptador: 14,25 M entrenables (~57 MB). Modelo base: 9,57 B rastreados en la model card; la denominacion del base indica 35B-A3B |
| Parametros activos | No disponible para el adaptador (el base se denomina A3B) |
| Longitud de contexto | 4096 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo del base: no disponible |
| Tipos de cuantizacion | Base en GGUF Q4_K_M; adaptador GGUF en Q8_0; adaptador PEFT en safetensors |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 (hereda la del modelo base; la model card remite a la del base) |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador Q8_0) |

Configuración LoRA declarada: rango (`r`) 16, `lora_alpha` 16, `lora_dropout` 0, tarea `CAUSAL_LM`, sin sesgo. Módulos objetivo: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`. Los adaptadores se colocaron solo en capas lineales de atención y densas; las pilas de expertos no se entrenaron porque no cabían en la GPU de entrenamiento a esa longitud de secuencia.

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo MoE (denominado Qwen4-35B-A3B) cargado en formato GGUF empaquetado Q4_K_M mediante Unsloth. El entrenamiento usó TRL `SFTTrainer` con carga de GGUF empaquetado, 2 épocas (84 pasos de optimizador), semilla 3407, tamaño de lote por dispositivo 1 con acumulación de gradiente 4 (lote efectivo 4), optimizador `adamw_8bit`, weight decay 0,001, planificador lineal con 5 pasos de calentamiento y LR pico de 2e-4. Se desactivó el empaquetado (`packing: off`) y se usó `use_gradient_checkpointing="unsloth"`. El hardware fue una única NVIDIA GeForce RTX 4070 Ti SUPER de 16 GB. La pérdida final registrada fue de aproximadamente 1,02 en el paso 84 (aproximadamente 1,08 al final de la primera época). Los puntos de control se guardaron en `outputs/qwen4_roleplay/checkpoint-42` y `checkpoint-84`.

Los datos de entrenamiento consisten en 96 conversaciones de entrenamiento y 8 de validación (104 registros brutos), divididas por tarjeta de personaje para que ningún personaje aparezca en ambos conjuntos. Todas las conversaciones son sintéticas, en inglés, generadas por `Gemma-4-26B-MTP-Vision-Heretic` a partir de 52 tarjetas semilla en `data/cards/seed_cards.jsonl` (incluidas tarjetas de personajes de anime canónicos) y filtradas con `filter.py` (validación de contenido solo para adultos, límites de longitud, listas de bloqueo, comprobaciones de repetición y deduplicación). Cada conversación tiene entre 2 y 10 intercambios, con longitudes medidas de 1768 a 3598 tokens y longitud máxima de secuencia de 4096. El formato es de chat al estilo HTML (`<|im_start|>...<|im_end|>`) con `reasoning_effort="off"`, y la pérdida se calculó únicamente sobre las respuestas del asistente.

## Capacidades

- Generación de texto conversacional multirrondo en inglés con estilo de rol de personaje.
- Mantenimiento de personajes definidos en tarjetas semilla durante conversaciones de 2 a 10 intercambios.
- Adaptación de formato y registro hacia el estilo sintético del conjunto de datos (formato de chat `<|im_start|>` / `<|im_end|>`).
- Trazabilidad con el modelo base: el adaptador no elimina las capacidades del base, pero la model card no las documenta ni las evalúa.
- Soporte de tool calling: no disponible según la model card (fuera de alcance).
- Razonamiento multi-paso o modo thinking: no disponible; el entrenamiento se realizó con el esfuerzo de razonamiento desactivado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: contenido NSFW para adultos (18+) declarado explícitamente como componente del entrenamiento.

## Casos de uso

- Personajes conversacionales en aplicaciones de rol con control de edad: el adaptador se carga sobre el base Q4_K_M para generar respuestas de personaje con un estilo consistente; es adecuado porque el entrenamiento se hizo exactamente sobre ese formato y ese tipo de tarjetas, aunque exige una puerta de edad y filtros de contenido delante.
- Experimentación local de ajuste fino con LoRA: sirve como ejemplo reproducible de entrenamiento SFT con Unsloth y TRL sobre un base en GGUF empaquetado en una GPU de 16 GB, incluidos el script `train_lora.py`, `gen.py` y `filter.py` citados en la model card.
- Investigación sobre el efecto de adaptadores pequeños en modelos MoE: el adaptador solo toca capas de atención y densas (14,25 M parámetros), lo que permite estudiar cómo un ajuste del 0,15 % de los parámetros rastreados altera el estilo de salida sin tocar las pilas de expertos.
- Pruebas de técnicas de detección de repetición: la model card documenta `quirk_eval.json`, un conjunto de 8 prompts con métricas heurísticas (recuento de caracteres, n-gramas repetidos, frases cortas duplicadas, palabras gatillo de repetición) que puede reutilizarse como banco de pruebas para medir degeneraciones.
- Despliegue de demostraciones con llama.cpp: el adaptador GGUF Q8_0 (unos 35 MB) se carga con `--lora` sobre el base Q4_K_M, lo que permite montar una demo local de rol con una GPU de consumo.
- Evaluación comparativa base frente a adaptador: el repositorio incluye `lora_eval.json` (5 prompts, 4 de personaje y 1 general) para comparar generaciones del base y del modelo adaptado con temperatura 0,7 y top_p 0,95.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La única evaluación documentada consiste en dos comprobaciones locales con una única generación muestreada por prompt (temperatura 0,7, top_p 0,95, razonamiento desactivado): un conjunto de 5 prompts (`lora_eval.json`) y un conjunto de 8 prompts de rarezas (`quirk_eval.json`) puntuado con heurísticas de texto. No se realizó evaluación con modelo juez, ni evaluación humana, ni medición de pérdida sobre datos retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. La model card recuerda que el recuento de parámetros es sin verificar y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él. El único dato de hardware documentado es el de entrenamiento: 1× RTX 4070 Ti SUPER de 16 GB con GGUF Q4_K_M empaquetado y longitud de secuencia 4096.
- GPU recomendadas: no disponible. Para el entrenamiento se usó una RTX 4070 Ti SUPER de 16 GB; no hay datos de rendimiento en A100, H100 u otras GPUs.
- ¿Cabe en GPU de consumo?: el entrenamiento cabe en una RTX 4070 Ti SUPER de 16 GB con la configuración descrita; no hay datos de inferencia sobre ese hardware.
- Opciones de despliegue: llama.cpp (con el adaptador GGUF Q8_0 mediante `--lora`), PEFT (`PeftModel.from_pretrained` sobre el base cargado con la plantilla de chat de Qwen4 y razonamiento desactivado) y la ruta de carga de GGUF empaquetado de Unsloth. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado alternativas comparables en la informacion proporcionada. La tabla siguiente resume los datos disponibles del propio adaptador y su base.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Alienssun/qwen-4_roleplay-lora` | LoRA (rango 16) sobre Qwen4-35B-A3B | 14,25 M entrenables (~57 MB) | 4096 (entrenamiento) | Apache 2.0 | 0 descargas, 0 likes |
| `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` | Modelo base MoE en GGUF Q4_K_M | 35B-A3B por denominación; 9,57 B rastreados | no disponible | no disponible | no disponible |
| Adaptador GGUF Q8_0 del mismo repo | LoRA en GGUF | ~35 MB | 4096 (entrenamiento) | Apache 2.0 | incluido en el repo |

## Limitaciones y advertencias

- Contenido para adultos: los datos de entrenamiento son texto NSFW de rol para mayores de 18 años; el adaptador puede aumentar la probabilidad de que el base genere salidas explícitas o de límites difusos. Solo debe usarse en contextos con verificación de edad y consentimiento.
- Datos sintéticos: todas las conversaciones fueron generadas por `Gemma-4-26B-MTP-Vision-Heretic` a partir de 52 tarjetas semilla (incluidos personajes de anime canónicos); las salidas pueden reflejar peculiaridades de plantilla, repetición y estereotipos del generador.
- Entrenamiento muy pequeño y de una sola ejecución: 96 conversaciones de entrenamiento, 2 épocas y una semilla; es previsible que se ajuste mejor a los personajes de entrenamiento que a personajes nuevos.
- Evaluación mínima y mixta: sin modelo juez, sin valoraciones humanas y sin pérdida sobre datos retenidos; solo comprobaciones heurísticas con una generación por prompt.
- Artefactos heredados del base: el adaptador conserva las limitaciones y comportamientos no previstos del modelo base.
- Fuera de alcance: seguimiento general de instrucciones, respuesta factual, generación de código y uso de herramientas; la model card desaconseja explícitamente estos usos y recomienda partir del base para comportamiento general.
- Riesgo de alucinación: no evaluado en la informacion disponible; el entrenamiento se centró en estilo de rol, no en fidelidad factual.
- Limitaciones de idioma y contexto: el entrenamiento es solo en inglés y con secuencias de hasta 4096 tokens; el comportamiento por encima de esa longitud no está documentado.
- Licencia: el encabezado del repositorio indica Apache 2.0, pero la model card afirma que hereda la licencia del modelo base (cuyo dato no se especifica); conviene verificarlo antes de un uso comercial.
- Advertencia de uso en producción: la model card recomienda revisar una muestra de generaciones antes del despliegue, colocar una puerta de edad y un filtro de contenido delante de cualquier aplicación de cara al usuario, y no usar el adaptador para tareas ajenas al rol.
- Nota de fiabilidad del repositorio: el ID del repositorio y los metadatos mencionan Qwen4 y Gemma 4, y la fecha de creación es 2027-01-01; el recuento de parámetros figura como sin verificar.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Alienssun/qwen-4_roleplay-lora
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Ficheros citados en la model card (sin URL pública): `adapter_model.safetensors`, `Q4_K_M-lora-q8_0.gguf`, `chat_template.jinja`, `train_lora.py`, `gen.py`, `filter.py`, `data/cards/seed_cards.jsonl`, `lora_eval.json`, `quirk_eval.json`
- Paper, blog, repositorio de código o demo: no disponibles en la informacion proporcionada
