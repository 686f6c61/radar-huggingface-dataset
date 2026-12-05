# alcrid/qwen3-1.7b-kd-qwen3-8b-1k

## Resumen

alcrid/qwen3-1.7b-kd-qwen3-8b-1k es un modelo derivado de Qwen3-1.7B, desarrollado por el usuario alcrid, concebido especificamente como "drafter" (modelo borrador) para decodificacion especulativa sobre Qwen3-8B. No es un modelo de proposito general, sino una pieza de infraestructura de inferencia: se ha destilado por logits desde el propio Qwen3-8B para que sus predicciones se alineen con las del modelo grande y asi maximizar la tasa de aceptacion en decodificacion especulativa, reduciendo la latencia sin alterar la distribucion de salida del modelo objetivo.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parametros, segun los pesos en safetensors) y se ha afinado completamente sobre 1.000 prompts de entrenamiento del proyecto ZPJA, con perdida KL forward contra la distribucion top-20 del profesor. El entrenamiento completo requirio solo 3 minutos en una A100 de 40 GB, lo que da idea de la escala modesta del ajuste.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas extendidas para acelerar inferencia de LLM sin perdida de calidad, y disponer de un drafter destilado del modelo objetivo (en lugar de usar el Qwen3-1.7B original) puede mejorar la aceptacion en dominios concretos. En los datos publicados por el autor, sin embargo, la mejora frente al Qwen3-1.7B de stock es marginal y no uniforme. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el dataset de entrenamiento incluye chat/codigo, traduccion checo-ingles, resumen, QA, matematicas y RAG) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen3-1.7B, un transformer denso con atencion estandar. No se introduce ninguna modificacion arquitectonica: el cambio es exclusivamente en los pesos, orientado a que la distribucion de siguiente token del drafter se aproxime a la del profesor Qwen3-8B. Esto es lo que permite que, en decodificacion especulativa, el modelo objetivo acepte con mayor frecuencia las propuestas del drafter.

El entrenamiento usa los primeros 1.000 prompts de entrenamiento del dataset del profesor (mezcla estilo Spec-Bench: chat y codigo, traduccion checo-ingles, resumen CNN/DM, QA de NQ, matematicas GSM8K y RAG sobre NQ, disjunta de Spec-Bench). Las completaciones del profesor se muestrearon con temperatura 1 y maximo 512 tokens, con el modo de razonamiento (etiquetas think) desactivado. La perdida es KL forward contra la distribucion top-20 del profesor renormalizada, con temperatura 1,0 y peso de etiquetas duras alpha=0,0. Se hicieron 2 epocas con lr 1e-05, scheduler coseno con warmup 0,05, AdamW (0,9, 0,95), batch de 32 secuencias, pesos maestros en fp32 con autocast bf16. La perdida de validacion bajo de 1,0575 (step 0) a 0,7527 (step 32) y 0,7562 (step 64), con una concordancia top-1 en validacion que paso de 0,8014 a 0,8079.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades de Qwen3-1.7B, aunque el ajuste esta orientado a imitar al profesor, no a maximizar calidad propia.
- Generacion de codigo y matematicas: presente en el dataset de destilacion (codigo y GSM8K), con alta aceptacion medida en la categoria math_reasoning (alpha 0,925).
- Traduccion: el dataset incluye traduccion checo-ingles; la aceptacion en traduccion es de 0,802.
- Resumen y QA con contexto (RAG): cubiertos en el entrenamiento.
- Decodificacion especulativa: capacidad principal; actua como drafter de Qwen3-8B.
- Tool calling / function calling: no documentado de forma especifica; heredado del modelo base en la medida en que Qwen3-1.7B lo soporte.
- Modo de razonamiento (etiquetas think): el entrenamiento se hizo con thinking desactivado; no se documenta su comportamiento con thinking activo.
- Capacidades multilingues: no documentadas mas alla del par checo-ingles del dataset.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: desplegar este modelo como drafter junto a Qwen3-8B en un motor que soporte decodificacion especulativa (por ejemplo, vLLM con draft model) para reducir el numero de pasos de decodificacion del modelo grande. Es su proposito declarado.
- Servicio de chat de baja latencia: en cargas interactivas donde el tiempo hasta el primer token y el throughput importan, el drafter puede proponer varios tokens por paso y el modelo objetivo validarlos en paralelo.
- Generacion de codigo asistida: dado que el dataset incluye codigo y la aceptacion en matematicas es alta (0,925), es un drafter razonable para asistentes de programacion sobre Qwen3-8B.
- Traduccion automatica checo-ingles: la categoria de traduccion muestra una aceptacion de 0,802, por lo que puede usarse como drafter en pipelines de traduccion con Qwen3-8B como verificador.
- Resumen de documentos y RAG: con aceptacion de 0,748 en resumen y 0,780 en RAG, sirve como drafter en pipelines de resumen extractivo/abstractivo y de respuesta sobre documentos recuperados.
- Investigacion en decodificacion especulativa: como ejemplo reproducible de destilacion por logits de un drafter a partir del modelo objetivo, util para experimentos de aceptacion y comparativas de estrategias (greedy vs. probabilistica).
- Prototipado y evaluacion de infraestructura: al ser un modelo pequeno (3,5 GB en safetensors) y con licencia Apache 2.0, es comodo para probar integraciones de motores de inferencia sin coste de licencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card.

Proxy de aceptacion sobre 700 prompts retenidos, frente a Qwen3-1.7B de stock (alpha = sum min(p, q); top1 = aceptacion greedy):

| Categoria | alpha | top1 | alpha stock | top1 stock |
|---|---|---|---|---|
| mt_bench | 0,787 | 0,788 | 0,791 | 0,786 |
| translation | 0,802 | 0,830 | 0,820 | 0,821 |
| summarization | 0,748 | 0,764 | 0,757 | 0,754 |
| qa | 0,740 | 0,752 | 0,742 | 0,740 |
| math_reasoning | 0,925 | 0,928 | 0,921 | 0,923 |
| rag | 0,780 | 0,794 | 0,784 | 0,782 |
| overall | 0,801 | 0,809 | 0,804 | 0,802 |

Spec-Bench (60 prompts, k=4, 128 tokens nuevos, NVIDIA A100-SXM4-40GB):

| Estrategia | Aceptacion | Tokens/paso | Aceptacion stock | Tokens/paso stock |
|---|---|---|---|---|
| greedy | 0,597 | 3,35 | 0,588 | 3,31 |
| probabilistica | 0,568 | 3,23 | 0,585 | 3,29 |

No se han publicado resultados de benchmarks de calidad general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 3,4 GB solo para pesos (1,72 mil millones de parametros); en fp32, unos 6,9 GB. Como drafter se ejecuta junto a Qwen3-8B, que en bf16 ocupa unos 16 GB adicionales.
- GPU recomendadas: el autor reporta entrenamiento en una A100 40GB; para inferencia conjunta con Qwen3-8B conviene una GPU con al menos 24-40 GB (A100 40GB, L40S, RTX 4090 24GB con cuantizacion del modelo objetivo).
- Cabe en GPU de consumo: si, el drafter por si solo cabe en cualquier GPU con 6-8 GB; el conjunto drafter + Qwen3-8B requiere cuantizacion o una GPU de 24 GB o mas.
- Opciones de despliegue: motores con soporte de decodificacion especulativa y draft model (por ejemplo, vLLM). No se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras de latencia ni throughput absolutos; solo tasas de aceptacion y tokens por paso (3,35 tokens/paso en greedy con k=4 en A100 40GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alcrid/qwen3-1.7b-kd-qwen3-8b-1k | 1,72 B | no disponible | Drafter destilado de Qwen3-8B | apache-2.0 | Hugging Face (4 descargas) |
| Qwen/Qwen3-1.7B (stock) | 1,72 B | no disponible | Modelo general / drafter generico | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8,2 B (aprox., no confirmado en la informacion) | no disponible | Modelo objetivo | apache-2.0 | Hugging Face |

Frente al Qwen3-1.7B de stock, el destilado mejora ligeramente la aceptacion en Spec-Bench greedy (0,597 vs. 0,588; 3,35 vs. 3,31 tokens/paso) pero empeora en la estrategia probabilistica (0,568 vs. 0,585). En el proxy de 700 prompts, el rendimiento global es practicamente identico (alpha 0,801 vs. 0,804). No se dispone de comparativas con otros drafters especializados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: esta disenado como drafter de Qwen3-8B; usarlo de forma autonoma dara una calidad inferior a la de Qwen3-1.7B original en muchas tareas.
- La mejora frente al Qwen3-1.7B de stock es marginal y no consistente: en Spec-Bench probabilistico y en varias categorias del proxy (traduccion, resumen, QA, RAG) el stock obtiene mejores cifras.
- Entrenado sobre solo 1.000 prompts y 2 epocas, con 3 minutos de computo: cobertura de dominios limitada a la mezcla descrita (chat/codigo, traduccion checo-ingles, resumen, QA, matematicas, RAG).
- El modo de razonamiento (etiquetas think) se desactivo durante el entrenamiento; su comportamiento con thinking activo no esta documentado.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-1.7B y los del dataset de destilacion.
- Riesgo de alucinacion: presente como en cualquier LLM, aunque en su rol de drafter el modelo objetivo valida las propuestas, lo que mitiga el impacto en la salida final.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y del profesor Qwen3-8B.
- Proyecto de un autor individual, con 4 descargas y sin pipeline declarado: no hay garantias de mantenimiento ni soporte.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita su uso en entornos con llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alcrid/qwen3-1.7b-kd-qwen3-8b-1k
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo objetivo (profesor): https://huggingface.co/Qwen/Qwen3-8B
- Dataset del profesor citado en la model card: zpja-kd-qwen3-8b-teacher (no se proporciona URL)
- Spec-Bench (referencia del benchmark citado en la model card): no se proporciona URL en la informacion disponible
