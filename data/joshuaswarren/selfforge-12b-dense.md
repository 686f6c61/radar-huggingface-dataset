# joshuaswarren/SelfForge-12B-Dense

## Resumen

SelfForge-12B-Dense Gen-8.2 es un adaptador LoRA publicado por joshuaswarren sobre el modelo base google/gemma-4-12B-it (revisión 43c9d014b231474fa7212dbb48a762566c2b255d). No es un modelo completo: se distribuye como pesos PEFT (safetensors), conversión MLX y LoRA en GGUF F16, y su objetivo declarado es mejorar el rendimiento del base en tareas de programación, en particular generación de kernels CUDA y tareas de optimización.

El adaptador se entrena sobre 24 proyecciones de atención con rango 16 y alpha 32. La model card reporta resultados propios en NVIDIA RTX PRO 6000 (CUDA Blackwell, PEFT en BF16 con SDPA) y en Apple Silicon, con una evaluación de "coding canary" de 50 tareas, OptBench-v4 (60 tareas) y OptBench-v5h (42 tareas). Es relevante para desarrolladores que necesiten un ajuste ligero, de licencia Apache 2.0, sobre un modelo Gemma 4 de 12B para código de bajo nivel, sin coste de reentrenamiento completo.

El modelo está orientado exclusivamente al inglés y cuenta con 341 descargas y 7 likes en el momento de la consulta. El tamaño del repositorio aparece como 0.0 GB en los metadatos, por lo que no se pueden inferir pesos ni VRAM a partir de esa cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 4 (gemma-4-12B-it); 24 proyecciones de atención, rango 16, alpha 32 |
| Parametros totales | No disponible (el adaptador se distribuye como LoRA; el recuento de parametros del repositorio no esta verificado y no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye adaptador PEFT en safetensors, build MLX y LoRA GGUF F16; no se listan cuantizaciones del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT), MLX, GGUF F16 LoRA |

## Arquitectura y entrenamiento

SelfForge-12B-Dense Gen-8.2 es un adaptador PEFT de tipo LoRA acoplado a google/gemma-4-12B-it. El adaptador modifica 24 proyecciones de atención con rango 16 y alpha 32, lo que supone un ajuste de bajo rango sobre las capas de atención del modelo base. La librería declarada es peft, y la model card incluye un ejemplo de carga con `Gemma4UnifiedForConditionalGeneration` de Transformers junto con `PeftModel`. No se especifica la arquitectura interna completa del base (tipo de atención, normalización, etc.) en la información disponible.

No se detallan los datos de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión directa. Tampoco se describen innovaciones técnicas más allá de la configuración LoRA. La model card menciona dos entornos de evaluación: CUDA Blackwell sobre NVIDIA RTX PRO 6000 con PEFT en BF16 y SDPA, y Apple Silicon con MLX-LM. En la evaluación CUDA se aplica un intento de reparación con feedback del verificador a las tareas de kernel fallidas.

## Capacidades

- Generación de texto en inglés.
- Programación, con foco declarado en kernels CUDA y tareas de optimización (Coding canary, OptBench-v4 y OptBench-v5h).
- Razonamiento multi-paso limitado a las tareas evaluadas; no se documentan capacidades de agentes.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (visión, audio, modo de razonamiento): no documentadas; no se mencionan etiquetas think ni modos de pensamiento en la model card.
- Distribución en tres formatos: PEFT (safetensors), MLX-LM y LoRA GGUF F16 para llama-cli.

## Casos de uso

- Generación de kernels CUDA en pipelines de desarrollo: el adaptador está entrenado y evaluado específicamente en tareas de kernels CUDA (Coding canary 50/50 en CUDA Blackwell y 48/50 en Apple Silicon), por lo que encaja en asistentes de código para kernels de reducción o similares.
- Reparación automática de código fallido: la evaluación con reparación tras feedback del verificador eleva el resultado de 102/157 a 133/157, lo que hace plausible un bucle generar-verificar-reparar en CI.
- Prototipado de optimizaciones de bajo nivel: OptBench-v4 (47/60) y OptBench-v5h (31/42) sugieren utilidad en tareas de optimización de código, aunque el rendimiento en v5h es inferior.
- Despliegue local en Apple Silicon: existe build MLX y evaluación en Apple Silicon (Coding canary 48/50, 0 fugas de prefijo en 53 pruebas), adecuado para estaciones de trabajo Mac.
- Integración en herramientas CLI basadas en llama.cpp: la variante GGUF F16 LoRA permite cargar el adaptador sobre un base GGUF con `llama-cli --lora`.
- Ajuste ligero sobre Gemma 4 para equipos con recursos limitados: al ser un LoRA de rango 16, se puede aplicar sobre el base sin reentrenar el modelo completo, con licencia Apache 2.0.
- Evaluación comparativa de adaptadores LoRA: útil como referencia reproducible de un adaptador de código sobre Gemma 4 con métricas propias publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Entorno | General | Coding canary | OptBench-v4 | OptBench-v5h | Primer intento | Con reparaciones |
|---|---:|---:|---:|---:|---:|---:|
| Blackwell CUDA (RTX PRO 6000, PEFT BF16, SDPA) | 5/5 | 50/50 | 47/60 | 31/42 | 102/157 | 133/157 |
| Apple Silicon (MLX) | No disponible | 48/50 | No disponible | No disponible | No disponible | No disponible |

Además, en Apple Silicon se reportan 0 fugas de prefijo sobre 53 pruebas. Las tareas de kernel fallidas reciben un intento de reparación con feedback del verificador. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio se distribuye como adaptador LoRA y el tamano de pesos no se indica (el tamano del repo figura como 0.0 GB, dato no utilizable).
- GPU recomendadas: la evaluación se realizó en NVIDIA RTX PRO 6000 con CUDA Blackwell; también se evalúa en Apple Silicon mediante MLX.
- Compatibilidad con GPU de consumo: no se documenta. Dado que el base es un modelo de 12B, la viabilidad en GPU de consumo dependería de la cuantización del base, dato no disponible.
- Opciones de despliegue: PEFT con Transformers (`Gemma4UnifiedForConditionalGeneration` + `PeftModel`), MLX-LM con soporte completo de module-path, y llama.cpp (`llama-cli` con `--lora` sobre un GGUF base).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-12B-Dense (Gen-8.2) | Adaptador LoRA sobre base de 12B | No disponible | Coding canary 50/50 (CUDA), 48/50 (Apple Silicon); OptBench-v4 47/60 | Apache 2.0 | Hugging Face (PEFT, MLX, GGUF F16 LoRA) |
| google/gemma-4-12B-it | 12B (base) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (modelo base) |
| Alternativas de adaptadores LoRA para código | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores de código comparables.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar el base google/gemma-4-12B-it en la revisión exacta 43c9d014b231474fa7212dbb48a762566c2b255d.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación en código no evaluado fuera de las tareas de Coding canary y OptBench; no hay garantías de corrección en kernels o código de producción sin verificación.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 para el adaptador, pero el uso está sujeto además a la licencia y términos del modelo base, no detallados en la información disponible.
- Métricas autoinformadas por el autor, sin revisión independiente; los conjuntos (Coding canary, OptBench) no son estándares ampliamente reconocidos.
- En OptBench-v5h el rendimiento baja a 31/42, lo que indica menor fiabilidad en ese subconjunto.
- El tamaño del repositorio (0.0 GB) y el recuento de parámetros no están verificados; no se deben usar para planificar recursos.
- No se documentan contexto máximo, cuantizaciones del base ni requisitos de VRAM; habrá que consultarlos en la ficha del modelo base.
- La reparación con feedback del verificador supone un bucle externo; los resultados con reparaciones no son comparables directamente con una generación en un solo intento.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Recibo de evaluación (CUDA): https://huggingface.co/joshuaswarren/SelfForge-12B-Dense/blob/gen-8.2/gen8.2/eval_receipt.json
- Directorio PEFT: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense/tree/gen-8.2/gen8.2
- Directorio MLX: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense/tree/gen-8.2/gen8.2/mlx
- LoRA GGUF F16: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense/blob/gen-8.2/SelfForge-12B-Dense-Gen8.2-F16-LoRA.gguf
