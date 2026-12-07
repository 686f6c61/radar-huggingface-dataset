# krexito/hydrastream-grand-trinity-r1-qwen-7b

## Resumen

HydraStream Grand Trinity R1 Qwen 7B es un paquete de adaptadores ligeros (denominados "cartuchos" `.hstream`) publicado por el usuario krexito sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, que permanece completamente congelado. En lugar de modificar los pesos del modelo, el sistema monta tres cartuchos de 2 bits (memoria de contexto largo, matematicas y codigo Python) mas un router de cuatro clases de 16 KB que decide, en tiempo de inferencia, que cartucho activar o si desactivar todos. El objetivo declarado es mejorar capacidades concretas sin provocar olvido catastrofico ni interferencia entre tareas.

El modelo base es un transformer denso de 7B parametros derivado de Qwen2.5-7B y destilado a partir de DeepSeek-R1, con modo de razonamiento explicito mediante etiquetas think. Sobre esa base, los cartuchos anaden mejoras declaradas en GSM8K, MATH-500, MBPP y recuperacion en ventanas de 128K tokens, manteniendo una preservacion bit-exacta de la prosa cuando el router selecciona el modo Off.

La relevancia del proyecto es metodologica: propone un esquema de composicion modular de capacidades sobre un modelo congelado con un coste en disco de aproximadamente 1,36 MB y un incremento de VRAM declarado de unos 2,9 GB en BF16. No obstante, el repositorio no incluye pesos en formato convencional (tamano del repo de 0,0 GB) y el codigo del paquete `hydrastream_trinity` no se distribuye en el propio repositorio, por lo que la reproducibilidad es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base DeepSeek-R1-Distill-Qwen-7B) con cartuchos modulares `.hstream` de 2 bits y router de 4 clases |
| Parametros totales | 7B en el modelo base; cartuchos de aproximadamente 1,36 MB en total |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (declarado para el cartucho Vault) |
| Tipos de cuantizacion | Cartuchos en 2 bits; router en FP32 (56 KB) o INT8 (14 KB); modelo base en BF16 segun el ejemplo de uso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hstream` (cartuchos), `.pt` (router); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 7B parametros, destilado por DeepSeek a partir de su modelo R1 sobre la arquitectura Qwen2.5-7B. Incorpora un modo de razonamiento que genera cadenas de pensamiento entre etiquetas think antes de la respuesta final. El autor no modifica estos pesos: los congela al 100 % y superpone tres cartuchos de 2 bits que actuan como memorias o adaptadores de capacidad, mas un router que clasifica el prompt en una de cuatro rutas (Off, Vault_128K, Trim_Math, Trim_Code).

El router se describe como un clasificador Pass-1 de cuatro clases entrenado y evaluado sobre un conjunto held-out de 80 ejemplos, con una precision declarada del 100 % (80/80). Los cartuchos Trim reducen la longitud de las cadenas de pensamiento (2,80x en matematicas, 1,74x en codigo) y el cartucho Vault esta orientado a recuperacion multi-salto en contextos de 128K. El autor declara preservacion bit-exacta de la prosa cuando el router selecciona Off, con una diferencia maxima de logits de 0,000000 sobre WikiText-2. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para los cartuchos.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento explicitas (etiquetas think) heredadas del modelo base destilado de DeepSeek-R1.
- Razonamiento matematico mejorado mediante el cartucho Trim_Math: el autor declara GSM8K de 27,08 % a 73,96 % y MATH-500 zero-shot de 36,67 % a 45,00 %.
- Generacion de codigo Python mejorada mediante el cartucho Trim_Code: el autor declara MBPP pass@1 con ejecucion real de 14,06 % a 57,81 %.
- Memoria de contexto largo de hasta 128K tokens mediante el cartucho Vault, con recuperacion declarada de 1 salto, multi-salto (3 saltos) y consultas temporales.
- Enrutamiento automatico por prompt entre cuatro modos (Off, Vault_128K, Trim_Math, Trim_Code) con latencia declarada inferior a 1 ms.
- Preservacion bit-exacta de la salida del modelo base cuando el router selecciona Off.
- Soporte de tool calling, function calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion: el cartucho Trim_Math reduce la longitud de las cadenas de pensamiento (2,80x segun el autor) y eleva la precision en GSM8K, lo que resulta adecuado para sistemas de resolucion de problemas aritmeticos con latencia y coste de tokens controlados.
- Generacion de codigo Python en pipelines de CI/CD: el cartucho Trim_Code mejora el pass@1 en MBPP con ejecucion real y acorta la cadena de pensamiento, lo que facilita integrar el modelo en tareas de autocompletado y generacion de tests con validacion automatica.
- Analisis de documentos largos: el cartucho Vault permite consultas de recuperacion sobre contextos de hasta 128K tokens, util para resumen y extraccion de informacion en contratos, informes o expedientes extensos.
- Asistente de investigacion con memoria temporal: las consultas temporales declaradas en el cartucho Vault permiten razonar sobre eventos ordenados en el tiempo dentro de un corpus largo, como historiales de incidencias o registros de auditoria.
- Enrutamiento selectivo de capacidades en un servicio multi-tenant: el router de cuatro clases permite decidir por prompt si se activa matemáticas, codigo, contexto largo o el modelo base sin modificaciones, reduciendo el coste frente a desplegar variantes separadas.
- Despliegue con presupuesto de VRAM ajustado: al mantener el modelo base congelado y anadir solo 1,36 MB de cartuchos, el incremento de memoria declarado (de 15,3 GB a 18,21 GB en BF16 sobre A100-40GB) es contenido frente a alternativas de fine-tuning completo.
- Evaluacion comparativa de tecnicas de composicion modular: el esquema de cartuchos y router sirve como banco de pruebas para investigar olvido catastrofico e interferencia entre tareas sobre modelos congelados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DeepSeek-R1-Distill-Qwen-7B en una A100 de 40 GB:

| Benchmark | Base congelado 7B | Con Grand Trinity OS (1,36 MB) |
|---|---|---|
| Router de 4 clases (n=80 held-out) | — | 100,0 % (80/80) |
| Off-Route Prose Guard (WikiText-2) | 22,020 PPL | 0,000000 de diferencia maxima de logits (bit-exact) |
| Vault a 128K (1 salto / temporal / 3 saltos) | — | 100,0 % / 100,0 %-0,0 % / 100,0 % |
| Trim-Math GSM8K (n=96 / n=48 enrutado) | 27,08 % (493,2 tokens think) | 73,96 % (176,3 tokens think, 2,80x mas corto) / 68,75 % (n=48) |
| Trim-Math zero-shot OOD MATH-500 (n=60) | 36,67 % (928,6 tokens think) | 45,00 % (+8,33 puntos, 1,46x mas corto) |
| Trim-Code MBPP (n=64, ejecucion real) | 14,06 % (571,4 tokens think) | 57,81 % (+43,75 puntos, 1,74x mas corto) |
| VRAM pico (7B BF16 + 3 cartuchos) | 15,3 GB | 18,21 GB |

Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,3 GB para el modelo base en BF16 y 18,21 GB con los tres cartuchos montados simultaneamente, segun el autor.
- GPU recomendadas: A100-40GB es la plataforma usada en los benchmarks del autor; H100 o GPUs con 24 GB o mas de VRAM deberian ser suficientes para BF16 con los tres cartuchos.
- GPU de consumo: una RTX 4090 (24 GB) o RTX 3090 (24 GB) podria alojar el modelo en BF16 con los cartuchos segun las cifras declaradas; en GPUs de 16 GB seria necesario cuantizar el modelo base, extremo no documentado en la informacion disponible.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `device_map="auto"` y el paquete `hydrastream_trinity`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor declara tiempos de intercambio en caliente de cartuchos entre 16,3 ms y 37,6 ms y una latencia de enrutamiento inferior a 1 ms. No se proporcionan cifras de throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HydraStream Grand Trinity R1 Qwen 7B | 7B (base) + 1,36 MB de cartuchos | 128K (declarado) | Cartuchos 2 bits sobre base congelado + router | Apache 2.0 | Repositorio HF sin pesos convencionales (0,0 GB) |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 128K (heredado del base) | Destilacion con razonamiento explicito | Apache 2.0 | Ampliamente disponible en HF |
| Qwen2.5-7B-Instruct | 7B | 128K | Instruccion generalista | Apache 2.0 | Ampliamente disponible en HF |
| Llama 3.1 8B Instruct | 8B | 128K | Instruccion generalista | Llama 3.1 Community License | Ampliamente disponible en HF |

No se dispone de comparaciones independientes de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks, la precision del router y la preservacion bit-exacta son datos declarados por el autor y no han sido verificados de forma independiente.
- El repositorio tiene un tamano de 0,0 GB y no incluye el codigo del paquete `hydrastream_trinity` necesario para cargar los cartuchos, lo que limita la reproducibilidad.
- El router se evalua sobre 80 ejemplos held-out; un conjunto de ese tamano no permite garantizar un comportamiento robusto en dominios fuera de distribucion.
- El cartucho Vault declara un 0 % de acierto en consultas temporales en una de las condiciones evaluadas, lo que indica fragilidad en ese tipo de razonamiento.
- Las cifras de GSM8K, MATH-500 y MBPP corresponden a muestras pequenas (n=96, n=60, n=64) y pueden no generalizar a otros conjuntos o distribuciones.
- No se documentan los datos de entrenamiento de los cartuchos, su procedencia ni posibles sesgos heredados del modelo base.
- El modelo base puede presentar alucinaciones y sesgos propios de DeepSeek-R1-Distill-Qwen-7B; la informacion disponible no cuantifica este extremo.
- No se documenta soporte multilingue especifico ni comportamiento en idiomas distintos del ingles.
- Aunque la licencia es Apache 2.0, el uso comercial requeriria validar de forma independiente la calidad de los cartuchos y la estabilidad del enrutamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krexito/hydrastream-grand-trinity-r1-qwen-7b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
- Repositorio del paquete `hydrastream_trinity`: no disponible en la informacion proporcionada
