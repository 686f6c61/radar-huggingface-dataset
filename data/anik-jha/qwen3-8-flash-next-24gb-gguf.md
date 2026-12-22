# anik-jha/Qwen3.8-Flash-Next-24GB-GGUF

## Resumen
Qwen3.8-Flash-Next-24GB-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario anik-jha, derivado del modelo base Qwen/Qwen3.8-Flash-Next de Qwen. No es un modelo nuevo entrenado desde cero, sino una poda de expertos (expert pruning) sobre un MoE de Qwen: de los 512 expertos por capa del original se conservan 128 (el 25 %), se restauran 2 expertos reentrenados por capa (130 en total) y se añade un adaptador LoRA de recuperación que llama.cpp aplica en tiempo de ejecución.

El objetivo declarado es ejecutar el modelo en una GPU de 24 GB manteniendo calidad de código y razonamiento. El autor reporta 21,1 GB de VRAM a 32K de contexto con caché KV de 8 bits y 22,9 GB a 128K, y una mejora sustancial en LiveCodeBench frente a la poda simple sin adaptador (109 de 130 problemas resueltos frente a 63).

Es relevante ahora porque demuestra una técnica práctica de compresión agresiva de MoE con recuperación de calidad mediante adaptadores, algo que interesa a quien necesita inferir modelos grandes en hardware de consumo. El repositorio pesa 51,0 GB e incluye además una tabla n-gram de 26,8 GB que puede permanecer en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), podada a 130 expertos por capa y con adaptador LoRA de recuperación |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y el autor no lo publica) |
| Parametros activos | no disponible (el modelo base activa 10 de 512 expertos por token; tras la poda a 130 el dato no se especifica) |
| Longitud de contexto | 32K y 128K medidos en el autor; el maximo del modelo base no se indica |
| Tipos de cuantizacion | GGUF de 4 bits (derivado de UD-IQ4_XS de unsloth) con imatrix; cache KV de 8 y 16 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), mas adaptador LoRA y tabla n-gram en fichero aparte |

## Arquitectura y entrenamiento
El modelo base es un mixture-of-experts con 512 subredes expertas por capa, de las que cada token activa 10. Este repositorio parte del GGUF de 4 bits sin podar de unsloth (UD-IQ4_XS, 87,2 GB) y aplica poda de expertos tipo REAP: conserva los 128 expertos mejor clasificados por capa, reentrena y reinserta 2 expertos adicionales por capa hasta 130, y entrena un adaptador LoRA que corrige las capas podadas para acercarlas al modelo sin podar. El adaptador no está fusionado en los pesos cuantizados; llama.cpp lo carga con `--lora-scaled` y calcula la corrección durante la inferencia.

La receta completa que el autor consideró necesaria para evitar bucles de repetición tiene tres componentes: el adaptador, dos parámetros de muestreo (`--presence-penalty 1.5 --repeat-last-n 20480`) y un cliente de parada y reintento (`redraw.py`, incluido) que corta la respuesta si empieza a repetirse y la vuelve a muestrear con otra semilla, hasta tres intentos. Además se distribuye una tabla n-gram de 26,8 GB que el modelo consulta leyendo 16 filas por token; llama.cpp la deja en disco y solo lee las filas necesarias, sin consumo de VRAM. No se detallan en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto conversacional en inglés y, presumiblemente, multilingüe, aunque los idiomas no están declarados.
- Generación de código y resolución de problemas de programación competitiva, con benchmarks publicados (LiveCodeBench, HumanEval+, MBPP+).
- Razonamiento en modo de cadena de pensamiento; el autor menciona que la poda agresiva provoca bucles de repetición durante el razonamiento, mitigados por la receta de tres partes.
- Ejecución en llama.cpp con soporte de adaptadores LoRA en tiempo de ejecución y de caché KV cuantizada.
- Compatible con endpoints (etiqueta `endpoints_compatible`), pensado para despliegue como servidor de texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistencia de programación en local con GPU de 24 GB: el modelo resuelve el 89,6 % de HumanEval+ y el 75,4 % de MBPP+ con la receta de redibujo, por lo que puede usarse como copiloto de código offline en una RTX 4090 o similar, sin depender de APIs externas.
- Generación de código en producción con presupuesto de VRAM ajustado: con 21,1 GB a 32K de contexto cabe en GPUs de 24 GB, lo que permite desplegar un MoE de gran tamaño donde un modelo denso equivalente no cabría.
- Resolución de problemas algorítmicos y pruebas de razonamiento: el rendimiento en LiveCodeBench (109/130) lo hace adecuado para entornos de evaluación de agentes de código o generación de soluciones a problemas de concurso.
- Chat conversacional de contexto largo: la ventana de 128K con solo 22,9 GB de VRAM permite conversaciones multi-turno extensas o análisis de documentos largos en hardware de consumo.
- Investigación sobre compresión de MoE: el repositorio sirve como referencia reproducible para estudiar poda de expertos, adaptadores de recuperación y su impacto en calidad y latencia.
- Despliegue en estaciones de trabajo con memoria unificada (DGX Spark): el autor midió 19 tokens por segundo por usuario y 0,8 GB de RAM para el servidor, un perfil válido para uso interactivo individual.
- Servidores de inferencia con llama.cpp: al cargar el adaptador con `--lora-scaled` y dejar la tabla n-gram en disco, se puede servir el modelo con requisitos de VRAM acotados.

## Benchmarks y rendimiento

| Benchmark | Poda simple (128 expertos, sin adaptador) | Este repositorio | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas faciles y medios, con redibujo) | 63/130 | 109/130 | +35,4 puntos (IC 95 %: +26,2 a +44,6) |
| LiveCodeBench (primer intento) | 59/130 | 98/130 | +30,0 puntos (IC 95 %: +21,5 a +38,5) |
| LiveCodeBench faciles | 45/63 | 61/63 | no calculado |
| LiveCodeBench medios | 18/67 | 48/67 | no calculado |
| HumanEval+ (164 problemas) | 138 | 147 (89,6 %) | +5,5 puntos (IC 95 %: +0,6 a +10,4) |
| MBPP+ (378 problemas) | 282 | 285 (75,4 %) | +0,8 puntos (IC 95 %: -2,6 a +4,2) |

El autor indica que el modelo sin podar no se ejecutó en estos benchmarks, por lo que no hay comparación directa con el original. En HumanEval+ el resultado sin redibujo es 88,4 % y en MBPP+ 74,1 %.

## Requisitos de hardware
- VRAM medida por el autor: 21,1 GB a 32K de contexto con caché KV de 8 bits; 21,5 GB a 32K con 16 bits; 22,9 GB a 128K con 8 bits.
- Tamaño de ficheros en disco: modelo 18,9 GB (20,29 GB según Hugging Face), adaptador 1,8 GB (1,92 GB), tabla n-gram 26,8 GB (28,80 GB); descarga total de 51,0 GB.
- RAM del servidor tras una respuesta: 0,8 GB; la tabla n-gram se lee del disco y las filas leídas quedan en la caché de ficheros del sistema operativo.
- GPU recomendadas: el autor midió en una NVIDIA DGX Spark (memoria unificada CPU-GPU) y espera un consumo similar en una GPU dedicada de 24 GB, aunque no lo verificó en ese escenario. No se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 3090 o RTX 4090) según las mediciones del autor, siempre que se respete la receta de muestreo y redibujo.
- Despliegue: llama.cpp con `--lora-scaled`, penalización de presencia 1,5, `--repeat-last-n 20480` y el cliente `redraw.py` incluido; etiqueta `endpoints_compatible` para servidores compatibles con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Rendimiento: 19 tokens por segundo por usuario en la DGX Spark; 20,4 a 20,5 tokens por segundo con la tabla en disco frente a en RAM en NVMe. El adaptador sin fusionar hace la prueba de LiveCodeBench 2,5 veces más lenta en tiempo total que la poda simple (31.202 s frente a 12.256 s con 16 peticiones concurrentes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-24GB-GGUF (este repo) | no disponible (MoE podado a 130/512 expertos) | 32K-128K medidos | LiveCodeBench 109/130; HumanEval+ 89,6 % | qwen-community-1.0 | GGUF en Hugging Face, 51,0 GB |
| Qwen3.8-Flash-Next (base, sin podar) | 512 expertos por capa, 10 activos | no disponible | no ejecutado en los benchmarks del autor | qwen-community-1.0 | Hugging Face (Qwen) |
| GGUF UD-IQ4_XS de unsloth (origen de la poda) | sin podar | no disponible | no disponible (no se ejecutó) | qwen-community-1.0 | 87,2 GB en Hugging Face |
| Ornith-1.5-122B-16GB-GGUF (misma receta) | no disponible | no disponible | LiveCodeBench 116/130 frente a 104 de su poda simple | no disponible | Hugging Face (anik-jha) |

## Limitaciones y advertencias
- La poda elimina el 75 % de los expertos por capa; aunque el adaptador recupera calidad, no hay comparación con el modelo sin podar en los benchmarks publicados, por lo que la brecha real frente al original es desconocida.
- Tendencia a bucles de repetición durante el razonamiento: en LiveCodeBench, 25 de 130 primeros intentos se detuvieron por repetición (40 en la poda simple); tras tres intentos, 9 problemas seguían en bucle y 2 alcanzaron el límite de tokens. La receta de muestreo y el cliente `redraw.py` son obligatorios en la práctica.
- El adaptador no está fusionado en los pesos cuantizados, lo que reduce el rendimiento: 2,5 veces más tiempo de pared en la prueba de LiveCodeBench frente a la poda simple.
- La tabla n-gram de 26,8 GB debe permanecer accesible en disco; el rendimiento depende de la velocidad del almacenamiento (aunque en NVMe el autor midió diferencias mínimas frente a tenerla en RAM).
- La licencia qwen-community-1.0 es "other" y no se detallan sus restricciones en la información disponible; conviene revisar el fichero LICENSE antes de uso comercial.
- Los idiomas soportados no están declarados; el autor solo documenta pruebas en inglés y en problemas de código.
- Las mediciones de VRAM se hicieron en una DGX Spark con memoria unificada; el comportamiento en una GPU dedicada de 24 GB no se midió.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los benchmarks de LiveCodeBench cubren solo problemas fáciles y medios (releases v1 a v3); los problemas difíciles no se evaluaron.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/anik-jha/Qwen3.8-Flash-Next-24GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio con la misma receta sobre otro modelo: https://huggingface.co/anik-jha/Ornith-1.5-122B-16GB-GGUF
- Paper referenciado en las etiquetas (arXiv:2611.20419): https://arxiv.org/abs/2611.20419
- Resultado de búsqueda web no relacionado con el modelo (Anki, tarjetas de memoria): https://apps.ankiweb.net/
