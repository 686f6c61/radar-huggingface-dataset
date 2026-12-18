# hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-6bit es una cuantizacion en 6 bits (formato MLX, `group_size=64`) del modelo hletrd/kanana-2-3b-instruct-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del modelo Kanana 2 de 3B de parametros, orientado a generacion de texto conversacional en coreano e ingles. La cuantizacion pesa 2,73 GB en disco y esta pensada para ejecutarse con la libreria `mlx-lm` en hardware Apple Silicon.

El modelo base emplea una arquitectura de tipo Qwen3 (segun los tags del repositorio), con el modulo `embed_tokens` atado (tied) y mantenido en 8 bits durante la cuantizacion para preservar precision. El autor publica mediciones de degradacion frente a la version BF16 abliterated: la variante de 6 bits obtiene un KL medio de 0,004900 (top-1 ~96,4-96,9 %), lo que supone una perdida de calidad muy contenida respecto al modelo sin cuantizar.

Su relevancia radica en ofrecer un modelo pequeno (3B) sin filtros de rechazo, ejecutable en local sobre Mac con memoria limitada, con soporte de coreano e ingles, y con una licencia propia (Kanana Open License Agreement) que debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag `qwen3`) |
| Parametros totales | 3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (`group_size=64`), `embed_tokens` en 8-bit; variantes publicadas en 8, 6, 4 y 3 bits |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es una variante "abliterated" de Kanana 2 (3B), es decir, una version a la que se han eliminado o atenuado los comportamientos de rechazo mediante tecnicas de abliteration. Los tags del repositorio lo asocian a la familia Qwen3, lo que sugiere una arquitectura transformer decoder-only con atencion estandar, aunque la model card no detalla capas, dimensiones ni mecanismos de atencion concretos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion MLX: se aplica cuantizacion de 6 bits con `group_size=64` y se mantiene el tensor `embed_tokens` (atado) en 8 bits, lo que reduce el tamano a 2,73 GB manteniendo un KL medio de 0,004900 frente a BF16.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones (variante `instruct`).
- Comportamiento sin rechazo (abliterated/uncensored): el autor reporta 0/200 en HarmBench y 0/30 en pruebas de contenido danino en coreano para la version BF16.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Capacidades multilingues limitadas a ko y en segun los metadatos.

## Casos de uso

- Asistente conversacional local en coreano: el modelo puede gestionar dialogos multi-turno en coreano e ingles ejecutandose en un Mac con `mlx-lm`, adecuado para prototipos de chat privado sin conexion.
- Generacion de texto creativo sin filtros: util para escritura de ficcion o guiones donde los modelos alineados aplican rechazos innecesarios, aprovechando la naturaleza abliterated.
- Investigacion sobre seguridad y alineacion: permite estudiar el comportamiento de modelos sin rechazo en entornos controlados, comparando respuestas frente a variantes alineadas.
- Evaluacion de cuantizacion: el repositorio incluye metricas KL por configuracion (8/6/4/3 bits), lo que lo convierte en un caso practico para medir el impacto de la cuantizacion en modelos pequenos.
- Despliegue en Apple Silicon con memoria limitada: con 2,73 GB en disco, cabe en Macs con 8 GB o 16 GB de memoria unificada para tareas de generacion de texto.
- Traduccion y asistencia bilingue ko-en: para tareas sencillas de traduccion o resumen entre coreano e ingles en local.
- Prototipado rapido de chatbots: al cargarse con `mlx_lm.generate`, sirve para validar prompts y flujos conversacionales antes de pasar a modelos mayores.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (KL frente a BF16 abliterated) en `mlx-lm 0.32.2`:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 2,7 GB; con overhead de ejecucion en `mlx-lm` se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; no aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en consumer: si, en Macs con 8 GB o mas de memoria unificada para la variante de 6 bits; las variantes de 4 y 3 bits (1,95 GB y 1,60 GB) permiten configuraciones aun mas limitadas.
- Opciones de despliegue: `mlx-lm` (libreria nativa); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-6bit | 3B (sin verificar) | no disponible | KL medio 0,004900 vs BF16 | Kanana Open License Agreement | HF, MLX |
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B (sin verificar) | no disponible | KL medio 0,002791 vs BF16 | Kanana Open License Agreement | HF, MLX |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B (sin verificar) | no disponible | KL medio 0,039515 vs BF16 | Kanana Open License Agreement | HF, MLX |
| kanana-2-3b-instruct-Uncensored (BF16) | 3B (sin verificar) | no disponible | Referencia (KL 0) | Kanana Open License Agreement | HF |

No se dispone de datos de comparacion con modelos de otros autores (por ejemplo, Qwen3-4B u otros 3B) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica rechazos de seguridad, por lo que puede generar contenido danino o inapropiado; no es adecuado para despliegue publico sin moderacion adicional.
- Riesgo de alucinacion: al ser un modelo de 3B, la precision factual es limitada; no se han publicado evaluaciones de alucinacion.
- Idiomas: solo coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea bajo.
- Contexto: no se especifica la longitud de contexto; no asumir ventanas largas.
- Licencia: Kanana Open License Agreement con posibles restricciones para uso comercial; revisar `LICENSE` y `NOTICE` antes de produccion.
- Formato: exclusivo para `mlx-lm` en Apple Silicon; no es portable directamente a CUDA sin reconvertir.
- Tamano de parametros sin verificar: el recuento de 3B proviene del nombre del modelo, no de una verificacion independiente.
- Cuantizacion de 6 bits: aunque la perdida es baja (KL 0,004900), existe degradacion frente a BF16; para tareas sensibles a precision considerar la variante de 8 bits.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Benchmarks: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/NOTICE
