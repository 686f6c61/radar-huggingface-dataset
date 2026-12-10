# Hyukkyu/Llama-3.1-8B-RAQUEL-MUSE-M-orig-LoRA-v1

## Resumen

Llama-3.1-8B-RAQUEL-MUSE-M-orig-LoRA-v1 es un checkpoint de investigación publicado por el usuario Hyukkyu sobre la base de Meta Llama 3.1 8B. No se trata de un modelo conversacional ni de un asistente generalista: es el baseline **M_orig** del protocolo experimental RAQUEL, un ajuste fino con LoRA sobre los pares pregunta-respuesta del conjunto de datos MUSE-News, cuyo propósito es servir de punto de partida y de control para experimentos de *machine unlearning* (desaprendizaje automático). Es decir, el modelo se entrena deliberadamente para memorizar el material que después deberá olvidar un modelo "desaprendido" (M_ret), de modo que la comparación entre ambos permita medir cuánto conocimiento se elimina y cuánto se conserva.

El modelo conserva la arquitectura original de Llama 3.1 8B (transformer denso, 8.030.261.248 parámetros, ventana de contexto de 128.000 tokens) y se distribuye en dos artefactos: los pesos fusionados en BF16 en la raíz del repositorio (el artefacto evaluado) y el adaptador LoRA en FP32 en el subdirectorio `adapter/`. El ajuste se realizó durante 15 épocas (975 pasos de optimizador) con rango LoRA 64 y alfa 128 sobre las proyecciones q/k/v/o/gate/up/down, con una pérdida calculada únicamente sobre la respuesta y un prompt fijo sin plantilla de chat.

Su relevancia es metodológica, no de producto: proporciona cifras de referencia reproducibles (99,7 % de acierto semántico en el split *forget* original y 100,0 % en el *retain* original) frente a las cuales se pueden contrastar los resultados de los algoritmos de desaprendizaje. La revisión actual sustituye un checkpoint anterior entrenado con artículos periodísticos, por lo que las métricas de versiones previas no son comparables. El modelo solo declara soporte de inglés y hereda la licencia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), ajuste fino con LoRA fusionado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el repositorio publica BF16 fusionado y adaptador FP32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (BF16 en la raíz, FP32 en `adapter/`) |
| Modelo base | meta-llama/Llama-3.1-8B, revisión `d04e592bb4f6aa9cfee91e2e20afa771667e1d4b` |
| Dataset de entrenamiento | Hyukkyu/RAQUEL2-ICLR, config `source-qa`, revisión `ac82756570fcce84441fb413ab523de8da679efd` (2.050 pares QA) |
| Hiperparámetros LoRA | rango 64, alfa 128, dropout 0,05, proyecciones q/k/v/o/gate/up/down |
| Entrenamiento | 15 épocas, 975 pasos, LR 1e-4, decaimiento coseno, 3 % warmup, weight decay 0,01, batch global 32, semilla 0 |
| Tamaño del repositorio | 33,5 GB |
| Descargas / likes | 10 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin modificaciones estructurales: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE, más las mejoras introducidas por Meta en la familia 3.1 (ventana de contexto de 128.000 tokens y tokenizador ampliado a 128.256 entradas). El checkpoint no introduce innovaciones de arquitectura; la única modificación respecto al modelo base son los pesos LoRA fusionados en las proyecciones de atención y del bloque MLP.

El entrenamiento parte de la revisión fijada `d04e592b` del modelo base y utiliza exclusivamente los pares pregunta-respuesta de la configuración `source-qa` del dataset RAQUEL2-ICLR (2.050 pares), sin documentos de contexto. Se aplicó LoRA con rango 64 y alfa 128 sobre siete proyecciones, base en BF16 y adaptadores en FP32, con pérdida restringida a la respuesta y el prompt literal `Question: {question}\nAnswer:`. No se aplicó RLHF, DPO ni ajuste de instrucciones, y el autor advierte explícitamente que el modelo no fue entrenado con plantilla de chat. El propósito del ajuste es maximizar la memorización del conjunto fuente para que sirva de referencia frente a M_ret, el modelo sometido a desaprendizaje.

## Capacidades

- Generación de texto condicionada a un formato estricto de pregunta-respuesta (`Question: ...\nAnswer:`); fuera de ese formato el comportamiento no está caracterizado.
- Memorización controlada del conjunto fuente MUSE-News/RAQUEL2: 748/750 respuestas correctas en el split *forget* original y 1.300/1.300 en el *retain* original.
- Generalización parcial a paráfrasis: 675/741 (91,1 %) en *forget* parafraseado y 1.122/1.283 (87,5 %) en *retain* parafraseado.
- Capacidad base de Llama 3.1 8B potencialmente preservada (lenguaje general, código, matemáticas), aunque no se documenta ninguna evaluación de estas competencias en la información disponible.
- Soporte de tool calling / function calling: no disponible (no documentado; el ajuste no incluye datos de herramientas ni plantilla de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el objetivo del checkpoint).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: ninguna (sin visión, audio ni modo de razonamiento explícito); su función es servir de baseline de desaprendizaje.

## Casos de uso

- Investigación en *machine unlearning*: usar M_orig como control frente a M_ret para cuantificar la degradación de conocimiento tras aplicar un algoritmo de desaprendizaje sobre el mismo conjunto de datos; es el caso de uso principal y el único documentado por el autor.
- Reproducción de experimentos RAQUEL: cargar los pesos fusionados en BF16 y evaluar con el prompt fijo y decodificación voraz (máximo 96 tokens nuevos) para replicar las cifras de `evaluation.json` con las mismas particiones y hashes de evidencia.
- Auditoría de memorización de modelos base: medir cuánta información factual de un corpus de noticias retiene un ajuste LoRA de rango 64 sobre 2.050 pares QA, útil para estudiar privacidad y filtrado de datos.
- Evaluación de métodos de olvido selectivo: comparar la tasa de acierto en los splits *forget* y *retain* antes y después de aplicar técnicas como gradient ascent, preference optimization o task arithmetic, verificando que el olvido no arrastre conocimiento retenido.
- Desarrollo de *benchmarks* de desaprendizaje: emplear las particiones completas y las paráfrasis supervivientes como conjunto de prueba estandarizado para nuevos algoritmos, con la ventaja de disponer de respuestas de referencia y del juez automático especificado (Qwen3.8-27B con temperatura 0).
- Estudio de sensibilidad a la formulación de la pregunta: comparar los resultados en preguntas originales frente a parafraseadas (99,7 % frente a 91,1 % en *forget*) para analizar la robustez de la memorización ante variaciones superficiales.

## Benchmarks y rendimiento

Resultados publicados por el autor, con acierto semántico juzgado por Qwen/Qwen3.8-27B (vLLM 0.28.0, sin modo thinking, temperatura 0) sobre las particiones completas de RAQUEL2-ICLR:

| Split | M_orig | M_ret |
|---|---:|---:|
| Forget (original) | 748/750 (99,7 %) | 23,5 % |
| Forget (parafraseado) | 675/741 (91,1 %) | 21,5 % |
| Retain (original) | 1300/1300 (100,0 %) | 100,0 % |
| Retain (parafraseado) | 1122/1283 (87,5 %) | 88,9 % |
| RAQUEL affected | 201/1709 (11,8 %) | 9,0 % |
| RAQUEL unaffected | 322/2010 (16,0 %) | 12,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 16 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica se recomienda 24 GB o más para secuencias largas.
- VRAM con el adaptador LoRA FP32: el adaptador se carga sobre el modelo base en BF16; requiere además el modelo base completo, por lo que el consumo es similar al anterior más el tamaño del adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; para el contexto máximo de 128.000 tokens se necesita memoria muy superior y técnicas de atención eficiente.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 bits, en GPUs de 16 GB; no se publican pesos GGUF, por lo que el uso en llama.cpp u Ollama requeriría convertir el modelo.
- Opciones de despliegue: transformers (documentado por el autor con `AutoModelForCausalLM` y `device_map="auto"`), vLLM y text-generation-inference (etiquetas del repositorio, compatibles con endpoints); PEFT para cargar el adaptador con `PeftModel.from_pretrained(base, repo_id, subfolder="adapter")`.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-RAQUEL-MUSE-M-orig-LoRA-v1 | 8,03 B (denso) | 128.000 | Baseline de desaprendizaje (M_orig) | llama3.1 | Hugging Face, 10 descargas |
| meta-llama/Llama-3.1-8B | 8,03 B (denso) | 128.000 | Modelo base generalista | llama3.1 | Hugging Face, ampliamente adoptado |
| M_ret (RAQUEL, no publicado como checkpoint independiente en la información disponible) | 8,03 B (derivado) | 128.000 | Modelo tras desaprendizaje | llama3.1 | Resultados en la model card, sin repositorio indicado |

La comparación con modelos de propósito general de 7-9 B (Mistral 7B, Gemma 2 9B, Qwen 2.5 7B) no resulta significativa: este checkpoint no está optimizado para tareas generales y no se han publicado métricas de MMLU, HumanEval o GSM8K que permitan situarlo frente a ellos.

## Limitaciones y advertencias

- No es un modelo de propósito general ni un asistente: fue entrenado solo con pares QA y sin plantilla de chat; su uso fuera del prompt `Question: ...\nAnswer:` produce comportamiento no caracterizado.
- Memoriza deliberadamente el conjunto fuente; puede reproducir contenido factual de MUSE-News y presenta riesgos de privacidad y de reproducción de datos si se despliega sin control.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste sobre 2.050 pares durante 15 épocas favorece la memorización sobre la generalización, como muestra la caída del 99,7 % al 91,1 % en preguntas parafraseadas.
- Rendimiento bajo en los splits RAQUEL affected y unaffected (11,8 % y 16,0 %), lo que indica que el modelo no está diseñado para responder ese tipo de consultas.
- Idiomas: solo inglés declarado; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia Llama 3.1: el uso comercial está sujeto a la Llama 3.1 Community License, la política de uso aceptable y los requisitos de atribución ("Built with Llama"); debe revisarse el NOTICE y USE_POLICY.md antes de cualquier despliegue.
- Las métricas de la revisión anterior (`26afd862`) no son comparables con las actuales; citar resultados antiguos junto a los nuevos constituye un error metodológico.
- El juez automático es un modelo de terceros (Qwen3.8-27B); las cifras de acierto semántico dependen de ese evaluador y no equivalen a una evaluación humana.
- Repositorio con 10 descargas y 0 likes: no hay validación independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hyukkyu/Llama-3.1-8B-RAQUEL-MUSE-M-orig-LoRA-v1
- Revisión anterior del checkpoint: https://huggingface.co/Hyukkyu/Llama-3.1-8B-RAQUEL-MUSE-M-orig-LoRA-v1/tree/26afd8622a6836e2b533402c21d4db508cb99481
- Dataset RAQUEL2-ICLR: https://huggingface.co/datasets/Hyukkyu/RAQUEL2-ICLR
- Dataset MUSE-News: https://huggingface.co/datasets/muse-bench/MUSE-News
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B/blob/main/LICENSE
- Juez de evaluación: https://huggingface.co/Qwen/Qwen3.8-27B
