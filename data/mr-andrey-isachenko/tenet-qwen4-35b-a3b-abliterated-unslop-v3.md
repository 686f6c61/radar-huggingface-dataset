# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un ajuste fino del modelo Qwen4-35B-A3B (arquitectura MoE, 56.823 millones de parametros totales) desarrollado por el laboratorio independiente de Andrey Isachenko bajo la marca Tenet. El modelo aplica una tecnica quirurgica de "de-refusal" (eliminacion de negativas) y "de-slop" (limpieza de respuestas vacias o redundantes) mediante el motor Lancet, seguida de un entrenamiento GRPO con compuertas para preservar el razonamiento intacto, y se distribuye como checkpoint completo en safetensors BF16 junto con una escalera de cuantizaciones GGUF.

El objetivo es ofrecer una variante del modelo base con menor tendencia a rechazar peticiones y a producir respuestas genericas, sin degradar las capacidades de razonamiento, matematicas o generacion de codigo que sufre la ablacion ingenua. Segun el autor, la receta Lancet mantiene el 96% de los expertos del MoE sin tocar y un drift nulo en el router y en el controlador de bucle, lo que se traduce en una preservacion medible de las capacidades originales.

El modelo esta pensado para despliegues agénticos y de tool calling en produccion: incluye soporte nativo para vLLM, OpenRouter, llama.cpp, Ollama y LM Studio, sin codigo personalizado ni `trust_remote_code`, y con decodificacion especulativa MTP. Los idiomas declarados son ingles, chino y ruso, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4), con decodificacion especulativa MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 E4M3, GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; LoRA GGUF nativo (281 KB) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Sobre esa base se aplica el motor Lancet, que realiza un trabajo quirurgico de de-refusal y de-slop sobre subespacios concretos de los pesos en lugar de una ablacion global. Segun los datos del autor, esta intervencion deja intactos el 96% de los expertos (ratio de expertos no tocados de 0,96), con drift nulo en los pesos del router MoE y en el controlador de bucle, y un crest-factor maximo por fila de 18,48 (por debajo del umbral de 25,0 que el autor considera seguro).

El ajuste se finaliza con GRPO con compuertas ("gated unslop GRPO") empleando tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El resultado se exporta como checkpoint BF16 completo, acompanado de una LoRA GGUF nativa y una escalera CKA-GGUF calibrada. La receta CKA protege la ortogonalidad del subespacio intervenido por Lancet frente a la compresion de cuantizadores uniformes, que segun el autor degradan las compuertas del router MoE.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (resultados declarados en MATH-500 y GSM8K).
- Generacion de codigo y tareas de SQL (dataset de entrenamiento especifico de incidentes SQL).
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso y uso de agentes.
- Capacidades multimodales de entrada imagen-texto (tag image-text-to-text en el repositorio).
- Modo de razonamiento con etiquetas think y variante "terse-think" configurable.
- Decodificacion especulativa MTP para reducir latencia.
- Multilingue en ingles, chino y ruso.
- Comportamiento de de-refusal: menor tendencia a rechazar peticiones que el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias) y generar respuestas sin las negativas sistematicas del modelo base, lo que reduce friccion en soporte.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento en SQL lo hacen adecuado para integrarse en pipelines de CI/CD, generar migraciones o diagnosticar consultas problematicas.
- Agentes autonomos de multiple paso: la combinacion de razonamiento, function calling y decodificacion especulativa MTP permite construir agentes que encadenan llamadas a herramientas con latencia controlada.
- Analisis de documentos con imagen: la capacidad image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de back office.
- Asistencia matematica y financiera: con un 86,8% en MATH-500 y un 94,9% de exactitud flexible en GSM8K, es util para calculos encadenados, verificacion de resultados y explicaciones paso a paso.
- Despliegue en infraestructura propia con vLLM u OpenRouter: al no requerir codigo personalizado ni `trust_remote_code`, se puede servir directamente en proveedores compatibles o en un cluster interno con FP8 para reducir VRAM.
- Ejecucion local en estaciones de trabajo: la escalera GGUF oficial (Q4_K_M, Q5_K_M, etc.) permite correr el modelo en llama.cpp, Ollama o LM Studio en equipos con VRAM limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts). No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match (CoT) | 0,854435 |
| GSM8K | Accuracy (math) | 0,949204 |
| GSM8K | Flexible Extract (CoT) | 0,949204 |
| GPQA Diamond | Accuracy (zero-shot) | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares ni datos de throughput o latencia.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (56.823 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU.
- VRAM estimada en FP8 E4M3: aproximadamente 57 GB para pesos, viable en una sola GPU de 80 GB (A100, H100) con margen para contexto.
- GGUF Q8_0: en torno a 60 GB; Q6_K: unos 45 GB; Q5_K_M: unos 38 GB; Q4_K_M: unos 33 GB; IQ4_XS: algo menos de 30 GB. Cifras estimadas a partir del numero de parametros, no confirmadas en la informacion.
- GPU recomendadas: A100 80 GB o H100 para BF16/FP8 en vLLM; multiples RTX 4090 (24 GB) para cuantizaciones GGUF bajas repartidas.
- En GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS pueden caber en configuraciones de 32-48 GB de VRAM combinada; una unica RTX 4090 de 24 GB no es suficiente para el modelo completo.
- Opciones de despliegue: vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | 56,8B totales (MoE) | no disponible | Apache 2.0 | Ajuste de-refusal/de-slop sobre Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | no disponible | Modelo original sin intervencion Lancet |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible comparaciones directas con otros modelos de tamano o tarea similar.

## Limitaciones y advertencias

- El modelo ha sido sometido a un proceso deliberado de de-refusal ("abliterated"): puede generar contenido que el modelo base rechazaria. Requiere revision y politicas de contenido propias antes de exponerlo a usuarios finales.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse como orientativos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la intervencion sobre los pesos puede alterar calibraciones de confianza.
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no esta declarado como idioma soportado.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de disenar flujos con documentos largos.
- El autor advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y las compuertas del router MoE; recomienda usar exclusivamente los GGUF oficiales CKA-protegidos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo recae en el desplegador.
- Proyecto de un unico investigador independiente: el soporte, la frecuencia de actualizacion y la continuidad del proyecto no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteracion: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
