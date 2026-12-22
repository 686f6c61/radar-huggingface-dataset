# anik-jha/Qwen4-35B-A3B-10GB-GGUF

## Resumen

Qwen4-35B-A3B-10GB-GGUF es una compilación GGUF podada del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. El autor, anik-jha, aplica una técnica de poda de expertos (REAP) que reduce los 256 expertos por capa del modelo original a 66, más un adaptador LoRA de recuperación entrenado para acercar las capas podadas al comportamiento del modelo sin podar. El resultado es un archivo de 7,6 GB (frente a los 23,0 GB del Q4_K_XL sin podar) que, junto con el adaptador de 0,6 GB, ocupa 8,8 GB de VRAM con 32K de contexto, lo que permite ejecutarlo en GPUs de 10 GB.

La relevancia de esta ficha radica en que demuestra una vía práctica para llevar modelos MoE grandes a hardware de consumo mediante poda selectiva de expertos y recuperación con LoRA, manteniendo una calidad de código competitiva: en LiveCodeBench resuelve 87 de 130 problemas frente a los 65 de una poda uniforme al 25% sin adaptador. Requiere llama.cpp con soporte para Qwen4 (PR #33626) y una tabla n-gram (`--ple`) que el modelo consulta durante la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos por capa en el modelo base; 66 expertos por capa en esta compilación podada (64 seleccionados + 2 restaurados y reentrenados) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el modelo card no indica el recuento tras la poda |
| Parametros activos | 3B (modelo base, A3B) |
| Longitud de contexto | 32.768 tokens en la configuración de prueba; soporta hasta 128K según la tabla de memoria del autor |
| Tipos de cuantizacion | UD-Q4_K_XL para el modelo; adaptador GGUF; tabla n-gram en IQ4_NL; caché de contexto en q8_0 (opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos por capa, de los cuales se activan 8 por token. Esta compilación aplica poda de expertos REAP: se ranquearon los expertos según su importancia en texto con alta proporción de código (3,10 millones de tokens según el model card, que queda truncado) y se conservaron 66 por capa: los 64 más relevantes más los 2 siguientes, restaurados y reentrenados. El archivo de modelo pasa de 23,0 GB a 7,6 GB.

El proceso de recuperación consta de tres componentes: un adaptador LoRA (`--lora-scaled`) entrenado para acercar las capas podadas al modelo sin podar; dos flags de muestreo (`--presence-penalty 1.5 --repeat-last-n 20480`) para mitigar bucles de repetición; y un script `redraw.py` que detiene respuestas que empiezan a repetirse y las vuelve a generar con nueva semilla hasta tres veces. El modelo requiere además una tabla n-gram (`--ple`) de 10,7 GB que permanece en disco y se lee bajo demanda mediante mmap, sin ocupar VRAM.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder por defecto (etiquetas think), con 32.768 tokens permitidos por intento en la configuración evaluada.
- Generación de código: especializado en código tras la poda selectiva sobre texto con alta proporción de código; evaluado en LiveCodeBench, HumanEval+ y MBPP+.
- Razonamiento multi-paso: soportado mediante el modo de razonamiento nativo del modelo base.
- Conversación multi-turno: pipeline `text-generation` con plantilla de chat Jinja (`--jinja`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente de código en GPU de consumo: con 8,8 GB de VRAM a 32K de contexto, el modelo cabe en GPUs de 10 GB (por ejemplo, RTX 3080 10 GB o RTX 4070) y puede usarse como autocompletado o generación de funciones en entornos de desarrollo locales sin depender de la nube.
- Generación de código en producción con presupuesto de memoria limitado: el archivo de 7,6 GB más el adaptador de 0,6 GB permiten desplegar un MoE de 35B en instancias con 10-16 GB de VRAM, útil cuando no hay acceso a A100/H100.
- Resolución de problemas de programación competitiva: el modelo resuelve 87 de 130 problemas de LiveCodeBench en la evaluación del autor, adecuado para pipelines de generación y verificación de soluciones.
- Servidor local con llama.cpp: el comando `llama-server` documentado expone una API compatible con endpoints, integrable en herramientas de chat o IDE mediante el cliente `redraw.py` para evitar repeticiones.
- Evaluación de técnicas de poda de MoE: el repositorio incluye `selections/` (expertos conservados por capa) y `eval/provenance.json` (hashes, versión de llama.cpp, mediciones de memoria), útil para investigadores que quieran reproducir o comparar recetas de poda.
- Prototipado de agentes con contexto largo: con 128K de contexto el modelo usa 10,4 GB de VRAM, lo que permite conversaciones largas o análisis de repositorios completos en hardware de gama alta de consumo.

## Benchmarks y rendimiento

| Benchmark | Poda uniforme 25% (sin adaptador) | Esta compilación |
|---|---|---|
| LiveCodeBench (130 problemas) | 65 | 87 |
| HumanEval+ (164 problemas) | 126 | 135 |
| MBPP+ (378 problemas) | 233 | 233 |

Los datos provienen de la evaluación del autor con la misma configuración de muestreo (temperatura 0.6, top-p 0.95, top-k 20, min-p 0, presence-penalty 1.5, repeat-last-n 20480) y `redraw.py` con hasta tres intentos. La diferencia en LiveCodeBench es de +17 puntos (rango del 95%: +8 a +25). No se han publicado resultados frente al modelo sin podar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,8 GB con 32K de contexto (modelo + adaptador, caché en q8_0); 10,4 GB con 128K de contexto; 9,1 GB a 32K si la caché de contexto va en 16 bits.
- GPU recomendadas: cualquier GPU con 10 GB o más de VRAM; el autor verificó el funcionamiento en una GPU de 10 GB. Con más memoria existe una versión de 16 GB que conserva la mitad de los expertos.
- Cabe en GPU de consumo: sí, en modelos de 10 GB o superiores (RTX 3080 10 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, PR #33626, verificado con el commit `a274a3948`) mediante `llama-server`; requiere `--ple` con la tabla n-gram, `--lora-scaled` con el adaptador, `-lm mmap -lzm on` para la tabla y `-ctk q8_0 -ctv q8_0 -fa on` para la caché.
- Latencia y throughput: no disponibles. El proceso servidor usó 0,8 GB de RAM además de la caché de ficheros del sistema operativo para las filas de la tabla n-gram leídas.
- Almacenamiento: el repositorio ocupa 20,4 GB; la tabla n-gram de 10,7 GB permanece en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (sin podar, UD-Q4_K_XL de unsloth) | 35B totales / 3B activos | 32K-128K | No evaluado en la información disponible | Apache 2.0 | Hugging Face; 23,0 GB de archivo, 23,1 GB de VRAM a 32K |
| Qwen4-35B-A3B-10GB-GGUF (esta compilación) | 35B base, 66 expertos por capa | 32K-128K | LiveCodeBench 87/130, HumanEval+ 135/164, MBPP+ 233/378 | Apache 2.0 | Hugging Face; 7,6 GB de archivo, 8,8 GB de VRAM a 32K |
| Qwen4-35B-A3B-16GB-GGUF (misma receta, 16 GB) | 35B base, la mitad de expertos | 32K-128K | No disponible | Apache 2.0 | Hugging Face; requiere ~16 GB de VRAM |

## Limitaciones y advertencias

- La poda agresiva de expertos (de 256 a 66 por capa) puede provocar bucles de repetición durante el razonamiento; el autor lo mitiga con flags de penalización y `redraw.py`, pero las aplicaciones de chat deben implementar esa lógica o el modelo puede degradarse.
- El adaptador es obligatorio: el archivo de modelo sin adaptador no fue evaluado y no se recomienda su uso aislado.
- La tabla n-gram (`--ple`) es obligatoria; sin ella el modelo no arranca. Ocupa 10,7 GB en disco y debe permanecer accesible.
- Las puntuaciones de benchmarks provienen de la evaluación del propio autor, no de una evaluación independiente.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la tabla n-gram provienen de Qwen y unsloth respectivamente; conviene verificar sus términos.
- El modelo requiere una versión reciente de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no lo cargarán.
- El recuento de parámetros tras la poda no está verificado ni documentado; no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Paper de la receta de poda: https://arxiv.org/abs/2611.20419
- llama.cpp (PR #33626, soporte Qwen4): https://github.com/ggml-org/llama.cpp/pull/33626
