# lilrag10/qwen2-vl-2b-latex-ocr

## Resumen

`lilrag10/qwen2-vl-2b-latex-ocr` es un ajuste fino (fine-tuning) del modelo vision-language **Qwen/Qwen2-VL-2B-Instruct** de Alibaba, especializado en una tarea concreta: convertir imágenes de ecuaciones matematicas en codigo LaTeX limpio. Lo publica el usuario `lilrag10` en Hugging Face y esta pensado como un modelo autonomo listo para inferencia, con los pesos LoRA ya fusionados en `bfloat16`.

El problema que resuelve es el de OCR matemático: extraer de forma fiable la representación LaTeX de fórmulas manuscritas o impresas, algo crítico para digitalizar apuntes, papers o material educativo. El modelo base tiene 2.000 millones de parámetros (etiqueta de parámetros sin verificar), y el ajuste se hizo con QLoRA de 4 bits sobre 10.000 muestras del dataset `unsloth/LaTeX_OCR` en una sola GPU RTX 4050 Laptop de 6 GB de VRAM.

Es relevante ahora porque demuestra que un ajuste fino multimodal especializado puede lograrse en hardware consumer, y porque publica una evaluación comparativa concreta (Exact Match y CER) frente al modelo base. Su rendimiento es modesto: 50% de Exact Match y 7,79% de CER en 50 ecuaciones de test retenidas, pero muy superior al 0% y 23,58% del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2-VL: vision encoder + language model) |
| Parametros totales | 2b (según `Qwen/Qwen2-VL-2B-Instruct`; alcance sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen2-VL-2B) |
| Tipos de cuantizacion | Pesos merged en `bfloat16`; entrenado con QLoRA 4-bit NF4. Cuantizaciones GGUF/AWQ propias no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4.4 GB |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | unsloth/LaTeX_OCR (10.000 muestras, 1 época) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-2B-Instruct, un vision-language transformer con encoder de visión y modelo de lenguaje. Se aplicó un ajuste fino multimodal con QLoRA en precisión 4-bit NF4, manteniendo congelado el encoder de visión (`requires_grad = False`) y aplicando los adaptadores LoRA únicamente a las proyecciones del modelo de lenguaje: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La configuración LoRA fue `r = 32`, `lora_alpha = 64` y `lora_dropout = 0.05`.

El entrenamiento se realizó sobre 10.000 muestras del dataset `unsloth/LaTeX_OCR` durante 1 época en una única SDK NVIDIA GeForce RTX 4050 Laptop GPU de 6 GB de VRAM. Tras el entrenamiento, los adaptadores se fusionaron en los pesos completos en `bfloat16` mediante `merge_and_unload`, produciendo un modelo autónomo sin necesidad de cargar LoRA por separado. No se informa de uso de RLHF ni DPO en la información disponible.

## Capacidades

- Conversión de imágenes de ecuaciones matemáticas a código LaTeX en crudo.
- OCR matemático especializado en el formato de salida del dataset `unsloth/LaTeX_OCR`.
- Procesamiento multimodal imagen + texto (pipeline `image-text-to-text`), con plantilla de chat (`apply_chat_template`).
- Generación de texto condicionada por la imagen dentro del tipo de prompt para el que se ajustó.
- Capacidades conversacionales heredadas del modelo base Qwen2-VL-2B (no evaluadas específicamente tras el ajuste).
- No disponible: tool calling, agentes, visión general, audio o modo de razonamiento (`think`) documentados para este ajuste.

## Casos de uso

- **Digitalización de apuntes y libros de matemáticas**: se alimenta una imagen de una fórmula y el modelo devuelve su LaTeX; útil en apps de estudio que convierten escaneos en texto editable.
- **Publicación científica y editores LaTeX**: extracción automática de fórmulas de figuras o screenshots para insertarlas en documentos LaTeX sin reescritura manual.
- **Generación de bancos de problemas**: a partir de imágenes de exámenes se obtienen expresiones LaTeX para bases de datos de ejercicios y plataformas de e-learning.
- **Accesibilidad**: transcripción de material matemático en imagen a texto estructurado para lectores de pantalla y sistemas de accesibilidad.
- **Copia automática en editores tipo Markdown/MathJax**: un plugin de captura de pantalla que convierte formulas a `$...$` para notas técnicas.
- **Preprocesado de datasets**: limpieza y extracción de LaTeX desde corpus de imágenes antes de alimentar otros modelos o búsquedas.
- **Prototipado en edge / hardware consumer**: al caber en GPU de 6 GB y en bfloat16, puede desplegarse en portátiles o estaciones de trabajo modestas para pruebas.
- **OCR de pizarras y manuscritos**: dentro de los límites del dataset de entrenamiento (impreso o manuscrito según `LaTeX_OCR`), para digitalizar material de aula.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre 50 ecuaciones de test retenidas de `unsloth/LaTeX_OCR`:

| Modelo | Exact Match | Character Error Rate (CER) |
|---|---|---|
| Qwen/Qwen2-VL-2B-Instruct (base) | 0,00% (0/50) | 23,58% |
| QLoRA v1 (2k muestras, r=16) | 42,00% (21/50) | 7,80% |
| QLoRA v2 (10k muestras, r=32, este modelo) | 50,00% (25/50) | 7,79% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en `bfloat16`, aproximadamente 4-5 GB para pesos (2B parámetros) más overhead de vision encoder y KV cache; el repo ocupa 4,4 GB en safetensors. Cuantizaciones de 4-bit no oficiales reduciran la huella por debajo de 2 GB de pesos, pero no están publicadas.
- **GPU recomendadas**: cualquier GPU con 6 GB o más en bfloat16; el propio autor entrenó en una RTX 4050 Laptop de 6 GB. Para mayor holgura: RTX 3060/4060/4070, A10, L4. No requiere A100/H100.
- **¿Cabe en consumer GPU?** Sí: cabe en GPUs consumer de 6 GB o más en bfloat16 (la memoria real depende del tamaño de imagen y de la longitud de generación).
- **Opciones de despliegue**: `transformers` con `Qwen2VLForConditionalGeneration` (ejemplo oficial en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo específico en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilrag10/qwen2-vl-2b-latex-ocr | 2b (sin verificar) | no disponible | EM 50%, CER 7,79% (50 test) | apache-2.0 | HF (0 descargas) |
| Qwen/Qwen2-VL-2B-Instruct | 2b | no disponible | EM 0%, CER 23,58% (misma eval) | apache-2.0 | HF |
| QLoRA v1 (2k, r=16) | 2b | no disponible | EM 42%, CER 7,80% | no disponible | no disponible |
| Otras alternativas de OCR matemático (p. ej. ajustes especializados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información disponible comparativas frente a otros modelos de OCR matemático como Nougat, Pix2Tex o LaTeX-OCR, por lo que se limita la comparación al modelo base y a la versión QLoRA v1 reportada por el autor.

## Limitaciones y advertencias

- **Rendimiento limitado**: Exact Match del 50% en 50 muestras; la mitad de las ecuaciones no coincide exactamente con la referencia (aunque el CER es bajo).
- **Evaluación muy reducida**: solo 50 ecuaciones de test; los datos son insuficientes para estimar comportamiento en producción.
- **Idioma**: solo `en`; no hay evidencia de funcionamiento en otros idiomas o notaciones.
- **Alcance de la tarea**: ajustado para un único tipo de prompt ("Convert this mathematical equation image into clean LaTeX code..."); puede degradarse fuera de ese estilo o escala de imagen.
- **Riesgo de alucinación**: como todo LLM multimodal, puede generar LaTeX sintácticamente plausible pero incorrecto, especialmente en fórmulas complejas o con símbolos poco frecuentes.
- **Dataset de entrenamiento acotado**: 10.000 muestras de `unsloth/LaTeX_OCR`, una sola época; poca diversidad de estilos y dominios.
- **Licencia**: Apache 2.0, uso comercial permitido, pero conviene revisar las condiciones del dataset de entrenamiento `unsloth/LaTeX_OCR`.
- **Sin cuantizaciones oficiales**: no se han publicado GGUF, AWQ u ONNX que faciliten despliegues ligeros.
- **Valencia de la evaluación**: los resultados son declarados por el autor del modelo y no han sido reproducidos por terceros; además el modelo tiene 0 descargas y 0 likes.

## Enlaces

- Hugging Face: https://huggingface.co/lilrag10/qwen2-vl-2b-latex-ocr
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/unsloth/LaTeX_OCR
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
