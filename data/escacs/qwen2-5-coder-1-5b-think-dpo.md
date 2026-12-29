# Escacs/Qwen2.5-Coder-1.5B-Think-DPO

## Resumen

Qwen2.5-Coder-1.5B-Think-DPO es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por Escacs (un estudio de aplicaciones de dos personas fundado por Mel y Lexi). El modelo toma la base de 1.500 millones de parámetros de Qwen2.5-Coder en su variante Instruct cuantizada en 4 bits y le enseña a razonar de forma explícita mediante etiquetas think antes de responder, combinando Supervised Fine-Tuning con Direct Preference Optimization (DPO).

La propuesta es relevante dentro del ecosistema de modelos compactos porque demuestra un pipeline completo de post-entrenamiento (QLoRA, verificación mediante tests unitarios ejecutados realmente en subprocesos de Python, verificación numérica exacta y DPO) ejecutado de principio a fin en una única GPU de consumo, una NVIDIA GeForce RTX 3060 de 12 GB de VRAM. El autor publica además los resultados de benchmarks de forma transparente, incluyendo el trade-off frente al modelo base.

El modelo está orientado a generación de código, matemáticas y razonamiento de tipo chain-of-thought en inglés, con licencia Apache 2.0 y un tamaño en disco de aproximadamente 1,1-1,2 GB en formato de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (modelo base Qwen2.5-Coder-1.5B; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (bitsandbytes) en el modelo base y en el ajuste QLoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`, una versión cuantizada en 4 bits del Qwen2.5-Coder-1.5B-Instruct, y se ajusta mediante QLoRA con la librería Unsloth. La innovación principal es el entrenamiento para que el modelo emita razonamiento explícito dentro de etiquetas think antes de producir la respuesta final, combinado con Direct Preference Optimization para refinar las preferencias entre respuestas.

Los datos de entrenamiento provienen de siete conjuntos públicos e inspeccionados a nivel de fila: `OpenCoder-LLM/opc-sft-stage2` (funciones Python con suites de `assert` reales, usadas tanto para SFT como para DPO), `sollamon/ox-alpha-glm-5.3-flash-distillation-coding-17k-raw`, `openai/gsm8k`, `ianncity/GLM-5.2-Logic-Puzzles`, `allenai/tulu-3-sft-mixture`, `open-r1/verifiable-coding-problems-python_decontaminated-tested` y `greghavens/fable-5-coding-and-debugging-traces`. El proceso de verificación incluye la ejecución real de tests unitarios de Python en subprocesos y la comprobación numérica exacta de respuestas matemáticas. El autor publica tres variantes de checkpoint (v2, v3 y Unified) con mezclas de datos y configuraciones distintas.

## Capacidades

- Generación de código Python con verificación mediante tests unitarios ejecutados en subprocesos.
- Razonamiento explícito de tipo chain-of-thought mediante etiquetas think antes de la respuesta final.
- Resolución de problemas matemáticos de aritmética y razonamiento (evaluado sobre GSM8K).
- Razonamiento lógico y resolución de puzles lógicos.
- Cumplimiento de formato estructurado (por ejemplo, respuestas en exactamente tres viñetas).
- Depuración y trazas de código (incluido el dataset de trazas de codificación y depuración).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Asistente de código en local para desarrolladores individuales: el modelo cabe en una GPU de consumo y puede generar y depurar funciones Python sin enviar código a servicios en la nube, manteniendo el flujo de trabajo íntegramente en la máquina del usuario.
- Prototipado rápido de algoritmos con verificación de tests: gracias al entrenamiento con tests unitarios ejecutados realmente, el modelo tiende a generar funciones acompañadas de comprobaciones `assert` que el usuario puede ejecutar directamente para validar el resultado.
- Tutoría de matemáticas nivel escolar: el modo de razonamiento explícito con etiquetas think permite al estudiante inspeccionar los pasos intermedios antes de la respuesta final, algo útil en entornos educativos donde la trazabilidad del razonamiento importa.
- Generación de puzles y ejercicios lógicos: el entrenamiento con `GLM-5.2-Logic-Puzzles` lo hace adecuado para generar variaciones de problemas lógicos y comprobar soluciones paso a paso.
- Preprocesamiento de código en pipelines de CI: con un modelo de 1,1 GB y ejecución en 4 bits, puede integrarse como paso ligero de revisión estática o generación de parches en entornos con recursos limitados, validando después con la propia batería de tests del repositorio.
- Experimentación académica con post-entrenamiento: el autor publica el pipeline de verificación (tests en subprocesos, verificación numérica, DPO) y las mezclas de datos, por lo que sirve como referencia reproducible para investigadores que quieran replicar QLoRA + DPO en hardware de consumo.
- Cumplimiento de formatos estrictos en salida: en la suite interna de 12 comprobaciones se incluyen pruebas de formato en tres viñetas, lo que permite usarlo en generación de resúmenes estructurados o listas con restricciones de formato.
- Evaluación comparativa de modelos pequeños: al publicar resultados de HumanEval y GSM8K con protocolo detallado (greedy, `max_new_tokens=768`, `n=20`), el modelo y sus checkpoints son útiles como referencia metodológica para comparaciones locales.

## Benchmarks y rendimiento

Todos los resultados se midieron localmente en la misma RTX 3060 (12 GB), con `max_new_tokens=768`, decodificación greedy y `n=20` por prueba.

| Modelo | HumanEval (`n=20`) | GSM8K test (`n=20`) | Global (`n=40`) | CoT valido (`n=40`) | Suite 12 comprobaciones | Tiempo (`40` items) |
|---|---:|---:|---:|---:|---:|---:|
| Base (`Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`) | 90,0 % (18/20) | 35,0 % (7/20) | 62,5 % (25/40) | 0,0 % (0/40) | 8/12 (0/12 CoT) | 91,0 s |
| Think-DPO v2 (principal) | 70,0 % (14/20) | 40,0 % (8/20) | 55,0 % (22/40) | 87,5 % (35/40) | 10/12 (11/12 CoT) | 57,6 s |
| Think-DPO v3 (pulido CoT) | 80,0 % (16/20) | 40,0 % (8/20) | 60,0 % (24/40) | 95,0 % (38/40) | 8/12 (12/12 CoT) | 63,3 s |
| Unified (Opus + GLM-5.3 + Open-R1) | 50,0 % (10/20) | 35,0 % (7/20) | 42,5 % (17/40) | 75,0 % (30/40) | 9/12 (10/12 CoT) | 68,6 s |

Lectura de los datos: v2 y v3 mejoran GSM8K sobre el base en +5,0 puntos (40,0 % frente a 35,0 %); v2 es 1,58 veces más rápido que el base (57,6 s frente a 91,0 s); v3 recupera +10,0 puntos de HumanEval respecto a v2 y alcanza un 95,0 % de CoT válido. Como contrapartida, el base sin cadena de pensamiento mantiene mejor HumanEval `pass@1` (90,0 % frente a 80,0 % / 70,0 %), atribuido por el autor a desviaciones ocasionales de código o bucles al forzar bloques de razonamiento a 1,5 B de parámetros. Se cita como referencia externa (no ejecutada localmente) que `google/gemma-4-E2B-it` reporta ~54,3 % en HumanEval, ~65,1-68,4 % en GSM8K y ~44,0 en LiveCodeBench.

## Requisitos de hardware

- VRAM estimada: modelo de 1,5 B en 4 bits (bitsandbytes), aproximadamente 1,1-1,2 GB en disco; la inferencia cabe holgadamente en GPUs de 6-8 GB de VRAM si se cuantiza a 4 bits.
- GPU usadas por el autor: una única NVIDIA GeForce RTX 3060 de 12 GB para todo el entrenamiento y la evaluación.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 y superiores; en GPUs de 6-8 GB con 4 bits debería ser viable, aunque no se documentan pruebas específicas.
- Opciones de despliegue: la model card no detalla frameworks de servicio; por formato safetensors y base Qwen2, los despliegues habituales serían vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF (no verificado en la información disponible).
- Latencia y throughput: suite de 40 items en 57,6 s para v2 y 63,3 s para v3 en RTX 3060 con greedy y 768 tokens máximos por respuesta; el base tarda 91,0 s. No se publican medidas de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (`n=20`) | GSM8K (`n=20`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Think-DPO (v2/v3) | ~1,5 B | No disponible | 70,0 % / 80,0 % | 40,0 % | Apache 2.0 | Hugging Face (Escacs) |
| Qwen2.5-Coder-1.5B-Instruct-bnb-4bit (base) | ~1,5 B | No disponible | 90,0 % | 35,0 % | Apache 2.0 (herencia) | Hugging Face (unsloth) |
| Unified (Opus + GLM-5.3 + Open-R1) | ~1,5 B | No disponible | 50,0 % | 35,0 % | Apache 2.0 | Checkpoint interno del autor |
| `google/gemma-4-E2B-it` (referencia externa) | ~2,3 B efectivos (hibrido) | 128K | ~54,3 % (publicado, no ejecutado localmente) | ~65,1-68,4 % (publicado) | No especificada en la informacion | No especificada en la informacion |

## Limitaciones y advertencias

- El propio autor declina competir con modelos de frontera: es un modelo de 1,5 B diseñado para ser ligero y auditable, no para igualar modelos de centro de datos.
- Trade-off de rendimiento: forzar el razonamiento con etiquetas think reduce HumanEval `pass@1` frente al modelo base (80,0 % / 70,0 % frente a 90,0 %), con posible desviación de código o bucles a esta escala.
- Riesgo de alucinación: el modelo puede inventar código, resultados o pasos de razonamiento; el autor recomienda inspeccionar la traza de razonamiento y verificar el código generado antes de usarlo en producción.
- Idiomas: solo inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada; no se debe asumir una ventana concreta.
- Prompt de sistema: la model card recomienda usar un prompt de sistema concreto para que el razonamiento estructurado se active de forma fiable.
- Licencia: Apache 2.0 heredada del modelo base, sin restricciones comerciales documentadas adicionales, pero muestras de datos derivados de terceros (Tulu-3, GSM8K y otros) pueden tener sus propias condiciones de uso que conviene revisar.
- Estado del repo: 0 descargas y 0 me gusta en el momento de la consulta; es un lanzamiento muy reciente (creado el 2026-12-29) sin validación de la comunidad.
- Métricas con `n=20`: el tamaño de muestra es pequeño, por lo que la varianza de los porcentajes es alta.
- Cuantización: el modelo está entrenado sobre una base ya cuantizada en 4 bits; el comportamiento en otras cuantizaciones (8 bits, GGUF, bf16) no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Escacs/Qwen2.5-Coder-1.5B-Think-DPO
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Sitio del autor: https://escacs.net
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
  - https://huggingface.co/datasets/sollamon/ox-alpha-glm-5.3-flash-distillation-coding-17k-raw
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/ianncity/GLM-5.2-Logic-Puzzles
  - https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
  - https://huggingface.co/datasets/open-r1/verifiable-coding-problems-python_decontaminated-tested
  - https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
- Benchmarks de referencia: https://huggingface.co/datasets/openai/openai_humaneval
