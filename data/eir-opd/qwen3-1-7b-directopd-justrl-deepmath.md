# EIR-OPD/Qwen3-1.7B-DirectOPD-JustRL-DeepMath

## Resumen

Qwen3-1.7B-DirectOPD-JustRL-DeepMath es un modelo de lenguaje denso de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante destilacion on-policy (Direct-OPD) orientada a razonamiento matematico. Lo publica el usuario EIR-OPD en Hugging Face y su proposito es transferir el comportamiento de razonamiento de dos profesores post-RL de 1.500 millones de parametros (JustRL-DeepSeek-1.5B y DeepMath-1.5B) a un estudiante de mayor tamano pero sin entrenamiento RL previo.

El modelo se entrena sobre el dataset skywork-or1-math-dapo-original durante 300 pasos, con evaluacion cada 20 pasos, y toma como referencia DeepSeek-R1-Distill-Qwen-1.5B. Su relevancia es metodologica: demuestra que la destilacion on-policy desde profesores pequenos especializados en matematicas puede producir un estudiante de 1.7B con rendimiento competitivo en benchmarks de competicion (AIME, HMMT) sin necesidad de un pipeline RL completo sobre el estudiante.

La arquitectura subyacente es la de Qwen3-1.7B (transformer denso con atencion completa y modo de razonamiento), por lo que hereda su tokenizador, ventana de contexto y capacidades generales, aunque el ajuste esta claramente sesgado hacia matematicas. El checkpoint de mejor validacion es global_step_160; la rama main contiene el paso 300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), decoder-only |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only que reutiliza la arquitectura y el tokenizador de Qwen3-1.7B. Sobre esa base se aplica Direct-OPD (destilacion on-policy), una variante de distillation en la que el estudiante genera sus propias trayectorias y estas se corrigen o puntuan con la senal de los profesores, en lugar de imitar pasivamente las salidas de un teacher. Los dos profesores son JustRL-DeepSeek-1.5B y DeepMath-1.5B, ambos modelos de 1.5B afinados con RL sobre tareas matematicas; la referencia externa es DeepSeek-R1-Distill-Qwen-1.5B.

El entrenamiento usa el dataset skywork-or1-math-dapo-original, con semilla 42, 300 pasos y guardado/evaluacion cada 20 pasos. No se documentan en la model card el numero total de tokens vistos, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO sobre el estudiante. La innovacion principal es el esquema de destilacion desde dos profesores post-RL de menor tamano hacia un estudiante de 1.7B, con checkpoints intermedios publicados como ramas global_step_*.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, HMMT), con cadenas de razonamiento largas propias del linaje Qwen3.
- Resolucion de problemas de matematicas de nivel secundaria y olimpiada, especialidad principal del ajuste.
- Razonamiento multi-paso con etiquetas think heredadas del formato Qwen3.
- Generacion de texto general conversacional, aunque fuera del dominio matematico el ajuste no esta validado.
- Soporte de tool calling / function calling: no documentado en la model card; al heredar Qwen3-1.7B podria conservarlo, pero no hay confirmacion.
- Capacidades de agente: no documentadas.
- Capacidades multilingues: no documentadas; los idiomas no estan listados.
- Vision y audio: no soportados (modelo solo texto).

## Casos de uso

- Resolucion de problemas matematicos de olimpiada: el modelo esta entrenado especificamente sobre AIME y HMMT, por lo que encaja en pipelines de generacion de soluciones paso a paso con verificacion posterior.
- Generacion de datos sinteticos de razonamiento matematico: sus cadenas de razonamiento pueden usarse para aumentar datasets de entrenamiento de modelos mayores, filtrando por respuesta final correcta.
- Tutor automatico de matematicas: con 1.7B de parametros puede desplegarse en hardware modesto para explicar ejercicios de nivel preuniversitario, siempre con validacion humana del contenido.
- Evaluacion comparativa de tecnicas de destilacion: sirve como estudiante de referencia para reproducir experimentos Direct-OPD frente a destilacion supervisada clasica.
- Baseline en investigacion sobre RL y distillation: sus checkpoints intermedios (ramas global_step_*) permiten estudiar la evolucion del rendimiento durante el entrenamiento.
- Prototipado de asistentes de estudio en entornos con GPU consumer: al ser un modelo de 2.000 millones de parametros, cabe en GPUs de 8-16 GB con cuantizacion, lo que facilita pruebas locales.
- Filtrado y clasificacion de problemas matematicos: puede usarse para etiquetar la dificultad o el tipo de ejercicios en un corpus educativo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME24 + AIME25 | avg@32 | 0.5255 (global_step_160, mejor validacion) |
| AIME26 | Mean@32 | 0.4792 (held-out, global_step_160) |
| HMMT Noviembre | Mean@32 | 0.3375 (held-out, global_step_160) |
| HMMT Febrero | Mean@32 | 0.3134 (held-out, global_step_160) |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en FP16/BF16 para los 2.030 millones de parametros; en cuantizacion de 8 bits baja a unos 2 GB y en 4 bits a alrededor de 1,2 GB (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala con vLLM; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en BF16.
- GPU consumer: cabe en cualquier GPU con 8 GB o mas en BF16; en 4 bits puede ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles; el tamano del repo (65 GB) sugiere que contiene multiples checkpoints completos, lo que conviene tener en cuenta al descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DirectOPD-JustRL-DeepMath | 2,03B | no disponible | Destilacion on-policy matematica | no disponible | Hugging Face (EIR-OPD) |
| Qwen/Qwen3-1.7B | 1,7B (aprox.) | no disponible en esta ficha | Modelo base generalista | Apache 2.0 (segun Qwen, no confirmado aqui) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Destilacion supervisada de razonamiento | MIT (segun DeepSeek, no confirmado aqui) | Hugging Face |

La comparativa de rendimiento frente a estos modelos no esta publicada en la informacion disponible; los datos de AIME y HMMT del modelo solo permiten situarlo en el rango de 0,31-0,53 de exactitud segun el benchmark.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card, lo que impide confirmar si se permite uso comercial; hay que contactar con el autor antes de usarlo en produccion.
- El ajuste esta centrado en matematicas; el rendimiento en generacion general, codigo o conversacion no esta validado y puede degradarse respecto a Qwen3-1.7B original.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion en razonamientos largos: las cadenas de pensamiento pueden contener pasos incorrectos que lleven a una respuesta final erronea; conviene verificar la respuesta final de forma externa.
- Los benchmarks publicados usan avg@32 y Mean@32, metricas con alta varianza; los resultados de HMMT (0,31-0,34) indican margen de mejora considerable.
- El repo ocupa 65 GB por incluir multiples checkpoints; descargar solo la rama necesaria (por ejemplo, global_step_160) para evitar consumo innecesario de disco.
- No hay confirmacion de soporte de tool calling ni de contexto largo en esta variante concreta.
- El modelo se publico en diciembre de 2026 y no tiene descargas ni likes, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIR-OPD/Qwen3-1.7B-DirectOPD-JustRL-DeepMath
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Referencia de destilacion: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset de entrenamiento: skywork-or1-math-dapo-original (buscar en Hugging Face Datasets; no se proporciona URL directa en la informacion disponible)
- Profesores JustRL-DeepSeek-1.5B y DeepMath-1.5B: no se proporcionan URLs en la informacion disponible.
