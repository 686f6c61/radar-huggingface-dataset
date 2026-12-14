# anik-jha/Qwen4-35B-A3B-16GB-GGUF

## Resumen

Qwen4-35B-A3B-16GB-GGUF es una compilación podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3 000 millones activos por token, del que cada capa contiene 256 expertos y selecciona 8 por palabra. Esta versión aplica una técnica de poda de expertos (REAP) que conserva el 50 % de los expertos de cada capa, aquellos con mayor relevancia sobre texto de programación, y elimina el resto sin recuantizar los pesos: cada peso restante es una copia byte a byte del fichero 4-bit UD-Q4_K_XL de unsloth.

El resultado es un fichero GGUF de 12,5 GB que permite ejecutar el modelo con 32 000 tokens de contexto en una GPU de 16 GB, usando 13,1 GB de memoria de vídeo, frente a los 23,1 GB que requiere la versión sin podar. El repositorio incluye además una tabla de n-gramas obligatoria (10,7 GB, que permanece en disco mediante mmap) y un modelo auxiliar opcional de decodificación especulativa DFlash2 (0,75 GB) que acelera la generación aproximadamente 1,4 veces.

La relevancia de esta ficha radica en que demuestra una vía práctica para llevar un MoE de 35B a hardware de consumo: la poda de expertos reduce el espacio de almacenamiento a la mitad con una pérdida medida de entre 2 y 5 puntos en benchmarks de código, y la decodificación especulativa recupera velocidad sin aumentar el presupuesto de memoria más allá de los 14,4 GB. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 256 expertos por capa, 8 activos por token; poda REAP al 50 % de expertos |
| Parametros totales | 18 920 993 920 (metadatos del Hub, tras poda); el modelo base declara 35B-A3B |
| Parametros activos | 3B (8 expertos de 128 por capa tras la poda) |
| Longitud de contexto | 32 768 tokens recomendados; soporta hasta 128K con mayor uso de memoria |
| Tipos de cuantizacion | Q4_K_XL (UD, unsloth), tabla de n-gramas en IQ4_NL, caché KV en q8_0, helper DFlash en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 25,7 GB con fichero de modelo de 12,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 subredes por capa, de las que se activan 8 por token, lo que da 3 000 millones de parámetros activos sobre 35 000 millones totales. Esta compilación aplica la técnica REAP (expert pruning) sobre el fichero cuantizado de unsloth: se conserva el 50 % de los expertos de cada capa según su importancia sobre un corpus de texto centrado en programación, y se eliminan los demás. Cada palabra sigue seleccionando 8 expertos, ahora entre los 128 restantes. No hay recuantización: los pesos supervivientes son copias exactas del UD-Q4_K_XL original.

Una innovación destacable es el uso de una tabla de n-gramas (lookup table) que el modelo consulta leyendo 16 filas por palabra; el fichero de tabla (10,7 GB) se mantiene en disco mediante mmap y solo se cargan las filas necesarias, por lo que no consume memoria de GPU. El repositorio incluye además el helper DFlash2 de RadixArk, convertido a GGUF, que implementa decodificación especulativa: un modelo pequeño propone los siguientes tokens y el modelo principal los valida en un solo paso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento: el modelo razona antes de responder por defecto (modo thinking con etiquetas think), con parámetros de muestreo recomendados por Qwen (temperatura 1.0, top-p 0.95, top-k 20).
- Generación de código: evaluado en LiveCodeBench, HumanEval+ y MBPP+, con soporte para funciones Python correctas tras el razonamiento.
- Razonamiento multi-paso y resolución de problemas de competición.
- Integración con llama.cpp mediante plantilla Jinja (`--jinja`), lo que habilita tool calling y function calling según el soporte del servidor.
- Decodificación especulativa opcional mediante DFlash2, que acelera la generación aproximadamente 1,4 veces.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistencia de código en GPU de 16 GB: el modelo cabe con 32K de contexto usando 13,1 GB, lo que permite desplegar un asistente de programación local en tarjetas como RTX 4080 o 4090 sin recurrir a memoria del sistema.
- Generación de código en producción con llama-server: la plantilla Jinja y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Razonamiento sobre problemas de competición: con 108 de 130 problemas resueltos en LiveCodeBench, es adecuado para entornos de evaluación algorítmica y entrenamiento de modelos de razonamiento.
- Servidor de inferencia con contexto largo: con 128K de contexto usa 14,7 GB, útil para analizar repositorios completos o documentos extensos en una sola pasada.
- Aceleración con decodificación especulativa: el helper DFlash2 eleva la velocidad de 56,9 a 80,4 tokens/s con 14,4 GB, adecuado para aplicaciones interactivas donde la latencia importa.
- Despliegue con presupuesto de memoria ajustado: al mantener la tabla de n-gramas en disco con mmap, el proceso servidor usa solo 0,9 GB de RAM adicional, lo que facilita contenedores y entornos con memoria limitada.
- Evaluación comparativa de técnicas de poda: los ficheros `selections/` y `eval/provenance.json` permiten reproducir el proceso y estudiar el impacto de REAP en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor, una respuesta por problema, comparando esta compilación podada con el UD-Q4_K_XL sin podar:

| Benchmark | Este repo (podado) | Sin podar | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas) | 108 | 114 | -5 puntos (IC 95 %: -12 a +2) |
| HumanEval+ (164 problemas) | 146 | 150 | -2 puntos (IC 95 %: -7 a +2) |
| MBPP+ (378 problemas) | 278 | 271 | +2 puntos (IC 95 %: -2 a +6) |

Rendimiento y memoria medidos en una NVIDIA DGX Spark, una petición a la vez:

| Metrica | Sin podar | Este repo |
|---|---|---|
| Fichero del modelo | 23,0 GB | 12,5 GB |
| Memoria de GPU a 32K | 23,1 GB | 13,1 GB |
| Memoria de GPU a 128K | 24,7 GB | 14,7 GB |
| Velocidad, temperatura 0 | 54,8 tokens/s | 56,1 tokens/s |
| Velocidad con DFlash, temperatura 0 | 90,1 tokens/s | 92,7 tokens/s |
| Velocidad con DFlash, muestreo recomendado | No disponible | 80,4 tokens/s |

## Requisitos de hardware

- VRAM estimada: 13,1 GB a 32K de contexto sin helper; 14,4 GB con DFlash2 a 32K; 14,7 GB a 128K sin helper; 16,0 GB a 128K con helper (excede una tarjeta de 16 GB).
- GPU recomendadas: NVIDIA DGX Spark (usada en las mediciones); cualquier GPU con 16 GB o más, como RTX 4080, RTX 4090, RTX 5080 o A100/H100 para mayor concurrencia.
- Cabe en GPU de consumo de 16 GB con contexto de 32K; a 128K conviene una GPU de 24 GB o más.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, PR #33626, commit `a274a3948` verificado); llama-server con `--jinja`, `-fa on`, caché KV en q8_0 y `--ple` para la tabla de n-gramas. No se mencionan vLLM, TGI ni Ollama.
- Memoria del sistema: 0,9 GB de RAM para el proceso servidor, más la caché de fichero de las filas de la tabla leídas.
- Latencia y throughput: 56,1 tokens/s sin helper y 80,4 tokens/s con DFlash2 en las condiciones descritas; el autor advierte que en una tarjeta de 16 GB los números pueden diferir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (32K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-16GB-GGUF (este repo) | 35B totales, 3B activos, 50 % expertos | 32K (hasta 128K) | 13,1 GB | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B UD-Q4_K_XL (unsloth, sin podar) | 35B totales, 3B activos | 32K (hasta 128K) | 23,1 GB | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La poda de expertos introduce una pérdida medible en código: -5 puntos en LiveCodeBench y -2 en HumanEval+, aunque la incertidumbre de la muestra es amplia (intervalos de confianza que cruzan cero en dos de los tres benchmarks).
- La selección de expertos se realizó sobre texto centrado en programación; el rendimiento en otras tareas (redacción general, matemáticas, multilingüe) no está evaluado y podría degradarse más.
- La tabla de n-gramas es obligatoria: sin `--ple` el modelo no arranca, y el fichero de 10,7 GB debe estar disponible en disco.
- El helper DFlash2 a 128K de contexto requiere 16,0 GB, lo que excede una tarjeta de 16 GB; en ese caso hay que prescindir de él o reducir el contexto.
- Las mediciones de velocidad y memoria provienen de una única ejecución en una DGX Spark con una petición concurrente; el throughput con concurrencia y en otras GPU no está documentado.
- No se han publicado datos sobre sesgos, tasas de alucinación ni cobertura de idiomas del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del modelo podado en dominios distintos al código.
- Requiere una build reciente de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no cargarán el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de origen (unsloth UD-Q4_K_XL): no disponible como enlace directo en la informacion proporcionada
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Paper de referencia citado en los tags (arXiv 2607.16721): https://arxiv.org/abs/2607.16721
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
