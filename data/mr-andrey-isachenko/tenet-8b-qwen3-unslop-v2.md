# mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen3-8B de Alibaba, desarrollado por un laboratorio de investigación independiente (mr-andrey-isachenko) y publicado bajo licencia Apache 2.0. Se trata de un modelo de 8.190 millones de parámetros orientado a generación de texto con razonamiento explícito, tool calling y generación de código, construido sobre la arquitectura transformer densa de Qwen3 con una ventana de contexto heredada del modelo base.

La propuesta diferencial del modelo es un pipeline propio denominado Tenet v2, que combina una cirugía de pesos por fases (abliteración segmentada por anclas de razonamiento, herramienta y SQL) con un entrenamiento GRPO de ventana dual calibrado por longitud. El autor sostiene que este enfoque evita los problemas típicos de la abliteración convencional sobre modelos con modo thinking, como etiquetas think mal cerradas, cadenas de razonamiento truncadas o bucles infinitos bajo cuantización de 4 bits.

El modelo resulta relevante para quienes necesitan un modelo de 8B con razonamiento preservado, menor tasa de rechazos y pesos abiertos desplegables en vLLM o llama.cpp, incluyendo una escalera oficial de cuantizaciones GGUF protegidas mediante un recetario CKA. No obstante, conviene tratar sus cifras de rendimiento como declaraciones del autor, no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | FP8 E4M3; GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atención completa y modo de razonamiento explícito mediante etiquetas think. Sobre esa base, el autor aplica un proceso en cuatro etapas que denomina Tenet v2: una cirugía de pesos segmentada por fases con tres anclas (autocorrección de la cadena de razonamiento, razonamiento y anclas de herramienta/SQL), un entrenamiento GRPO con ventana dual y calibración de longitud, y una receta de cuantización GGUF calibrada por dominio que denomina i1-CKA-Q4_K_M. El objetivo declarado es preservar la ortogonalidad del subespacio intervenido durante la abliteración y evitar el colapso de longitud o la fuga de contenido no deseado.

El autor declara datasets propios de entrenamiento y evaluación: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO más allá del GRPO mencionado. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal; las innovaciones declaradas se concentran en el pipeline de ajuste y cuantización.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento explícito en modo thinking, con etiquetas think preservadas según el autor (100 % de integridad declarada).
- Razonamiento matemático y resolución de problemas tipo GSM8K y MATH-500.
- Generación de código y consultas SQL, con un conjunto de evaluación específico de SQL de solo lectura (6/6 declarado).
- Tool calling y function calling, con anclas específicas de herramienta en el pipeline de ajuste.
- Uso agéntico y razonamiento multi-paso.
- Modo sin censura (abliterated/uncensored) con menor tasa de rechazos declarada (0,0 % de slop/refusal según el autor).
- Compatibilidad con vLLM, llama.cpp, Ollama y LM Studio; pesos FP8 y GGUF oficiales.

## Casos de uso

- Asistencia técnica y atención al cliente: el modelo mantiene conversaciones multi-turno con modo thinking y menor tasa de rechazos, lo que reduce respuestas evasivas en consultas legítimas pero delicadas; encaja en backends servidos con vLLM.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y anclas de herramienta, puede integrarse en flujos de revisión automática, generación de parches o explicación de errores de compilación.
- Generación y revisión de SQL: el ajuste incluye un conjunto específico de SQL de solo lectura, lo que lo hace adecuado para asistentes de consulta sobre bases de datos analíticas con permisos restringidos.
- Razonamiento matemático asistido: con un 72,2 % declarado en MATH-500 y un 89,3 % en GSM8K, sirve para tutores o verificadores de cálculos en entornos educativos.
- Agentes autónomos de múltiples pasos: el soporte de tool use y el modo thinking permiten encadenar llamadas a herramientas con trazas de razonamiento auditables.
- Despliegue en hardware de consumo: gracias a la escalera GGUF oficial (IQ4_XS a Q8_0), puede ejecutarse en estaciones con GPU de 8-16 GB para prototipado local y pruebas de integración.
- Procesamiento multilingüe en inglés, chino y ruso: útil para equipos que gestionan documentación o soporte en esos tres idiomas, aunque no se garantiza cobertura fuera de ellos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8078 |
| IFEval | Instruction-level Strict Accuracy | 0,8681 |
| MATH-500 | Accuracy | 0,7220 |
| GSM8K | Strict Match | 0,8931 |
| GSM8K | Accuracy | 0,9090 |
| GSM8K | Flexible Extract | 0,9090 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4040 |
| MMLU-Pro | Accuracy | 0,5972 |

El autor declara además métricas internas del pipeline: 10/10 puertas de publicación superadas, 100,0 HP (24/24 artefactos válidos) en la serie Arena House, 0,0 % de colapso de longitud, 6/6 en SQL de solo lectura, 100 % de tasa de paso unslop, 2,72 % de re-fuga en el subespacio FP8 E4M3 y un crest factor de fila de 4,37 (umbral < 25,0).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16/BF16 para los 8.190 millones de parámetros; unos 5-6 GB en Q4_K_M; unos 9 GB en Q8_0; el checkpoint FP8 E4M3 requiere del orden de 8-9 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 y despliegues de producción con vLLM; RTX 3090 o 4090 para FP8 y cuantizaciones altas.
- Cabe en GPU de consumo: sí. Q4_K_M en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti), Q5_K_M/Q6_K en 12 GB (RTX 3060 12 GB, RTX 4070), Q8_0 en 16 GB (RTX 4060 Ti 16 GB, RTX 4080).
- Opciones de despliegue: vLLM (referencia del autor para evaluación), llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona que la cuantización GGUF oficial está pensada para ahorrar VRAM sin degradar el subespacio de razonamiento, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 | 8,19 B | no disponible | Apache 2.0 | Ajuste abliterado con GRPO y GGUF oficial; benchmarks declarados por el autor |
| Qwen/Qwen3-8B | 8,19 B | no disponible | Apache 2.0 | Modelo base; referencia directa de arquitectura y contexto |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Llama 3.1 Community | Alternativa densa de tamaño similar, sin modo thinking nativo |
| Mistral 7B Instruct | 7,24 B | 32 K | Apache 2.0 | Alternativa más pequeña y ligera, sin razonamiento explícito |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada, ya que el autor solo publica resultados del propio modelo y no una tabla comparativa con el base u otros modelos.

## Limitaciones y advertencias

- Los benchmarks son declaraciones del autor, no verificadas de forma independiente; deben tomarse como indicativos y no como garantía de rendimiento en producción.
- El proceso de abliteración reduce los rechazos, lo que implica menor alineación de seguridad: puede producir contenido que otros modelos rechazarían y requiere filtros propios si se expone a usuarios finales.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en GPQA Diamond (40,4 %) y MMLU-Pro (59,7 %), donde el margen de error es notable.
- Idiomas declarados limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla contra la model card de Qwen3-8B antes de diseñar aplicaciones con ventanas largas.
- El autor advierte que las cuantizaciones automáticas de terceros degradan el subespacio intervenido; recomienda usar exclusivamente la escalera GGUF oficial del repositorio complementario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-8B y conviene revisar las condiciones del modelo base y de los datasets empleados.
- Proyecto de un único investigador, con gobernanza y soporte limitados; evaluar el riesgo de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab de ajuste LoRA: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
