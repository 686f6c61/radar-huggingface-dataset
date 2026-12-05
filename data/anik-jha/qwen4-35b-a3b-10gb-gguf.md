# anik-jha/Qwen4-35B-A3B-10GB-GGUF

## Resumen

Qwen4-35B-A3B-10GB-GGUF es una compilación podada y cuantizada del modelo Mixture-of-Experts Qwen4-35B-A3B de Qwen, publicada por el usuario anik-jha. El objetivo es hacer viable la inferencia de un MoE de gran tamaño en una GPU consumer de 10 GB de VRAM manteniendo una ventana de contexto de 32K tokens. Para ello se elimina la mayor parte de los expertos por capa (de 256 a 66) mediante la técnica REAP, se restauran los dos expertos siguientes en el ranking y se entrena un adaptador LoRA de recuperación que corrige la degradación introducida por la poda.

El resultado es un archivo GGUF de 7,6 GB (frente a los 23,0 GB del original sin podar) más un adaptador de 0,6 GB, que en conjunto ocupan 8,8 GB de VRAM con contexto de 32K y 10,4 GB con 128K. La receta incluye además dos flags de muestreo (presence-penalty 1.5 y repeat-last-n 20480) y un script auxiliar (`redraw.py`) que detecta y reinicia respuestas que entran en bucles de repetición, un problema frecuente en modelos podados agresivamente.

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de decenas de miles de millones de parámetros en hardware de gama media, a costa de sacrificar capacidades generales en favor de un dominio concreto (código y razonamiento). La model card advierte de que los resultados de benchmarks de código aún no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), 256 expertos por capa en el original, 66 tras la poda |
| Parametros totales | 11.114.509.440 (según safetensors del modelo base); el archivo GGUF podado pesa 7,6 GB |
| Parametros activos | 8 expertos por token (top-8 de 66 tras la poda) |
| Longitud de contexto | 32K tokens probados; hasta 128K con 10,4 GB de VRAM |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo), IQ4_NL (tabla n-gram), adaptador LoRA en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), adaptador LoRA GGUF, tabla n-gram IQ4_NL |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: cada capa contiene 256 subredes expertas y el modelo selecciona 8 por token. Esta compilación aplica poda de expertos mediante REAP (puntuación basada en el peso que el modelo asigna a cada experto en los tokens para los que fue seleccionado), conservando 66 expertos por capa: los 64 mejor puntuados en texto orientado a código más los 2 siguientes, restaurados y reentrenados. La selección se realizó pasando 3,10 millones de tokens por el archivo original de unsloth: 2.047 conversaciones con un 35% de instrucciones de código, 30% de chat general, 17% de logs de sesiones de agente de código y 17% de function calling, todo en el formato de chat propio de Qwen4.

Sobre el modelo podado se entrena un adaptador LoRA de recuperación que aproxima las capas podadas al modelo sin podar; llama.cpp lo carga en tiempo de ejecución con `--lora-scaled`. La receta de mitigación de bucles incluye además los flags `--presence-penalty 1.5` y `--repeat-last-n 20480`, y el script `redraw.py`, que detiene una respuesta cuando detecta un tramo repetido seis veces seguidas (hasta 6.000 caracteres, con un mínimo de 200 caracteres repetidos) y la vuelve a generar con una semilla nueva, hasta tres intentos. El modelo requiere una tabla n-gram externa (`--ple`) que se mantiene en disco mediante mmap y se lee bajo demanda, sin ocupar VRAM. Se necesita una build de llama.cpp con soporte de Qwen4 (PR #33626, commit `a274a3948` verificado).

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento previo a la respuesta activado por defecto en Qwen4.
- Generación de código: la poda se optimizó sobre instrucciones de código y sesiones de agente de código.
- Function calling y tool calling (17% del corpus de calibración).
- Conversaciones multi-turno con contexto de hasta 32K tokens (128K con más VRAM).
- Ejecución de tareas de agente multi-paso, según los logs de sesiones incluidas en la calibración.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de código en estación de trabajo con GPU de 10 GB: el modelo puede generar funciones y explicar código en local, sin depender de la nube, gracias a sus 8,8 GB de VRAM con contexto de 32K.
- Autocompletado y revisión en IDE: la ventana de 32K permite incluir varios archivos de contexto y el adaptador mantiene la calidad en tareas de código, que fue el dominio de calibración.
- Agente de refactorización multi-paso: soporta tool calling y sesiones de agente, por lo que puede encadenar lecturas de archivos, ediciones y ejecuciones de tests dentro de un pipeline local.
- Chat técnico con contexto largo: 32K tokens permiten mantener conversaciones extensas o resumir documentación técnica en una sola pasada.
- Prototipado y evaluación de modelos MoE en hardware consumer: útil para investigadores que quieran estudiar el efecto de la poda de expertos sin acceso a GPUs de datacenter.
- Despliegue embebido o en equipos con poca VRAM: con contexto reducido y cuantización Q4 el modelo cabe en GPUs de 10-12 GB, lo que habilita asistentes locales en portátiles con RTX 3080/4070 o similares.
- Generación de scripts y automatización de tareas de CI/CD: integrable vía `llama-server` con API compatible con endpoints, útil para tareas de generación de código en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones en LiveCodeBench, HumanEval+ y MBPP+ "aún no están" y que se medirán tanto para esta build como para el recorte plano del 25% sin adaptador. Como única referencia cualitativa, el autor señala que el modelo resolvió 3 de 4 problemas de práctica de LiveCodeBench, y que en uno de ellos todas las generaciones entraron en bucle y fueron detenidas por `redraw.py`.

## Requisitos de hardware

- VRAM estimada: 8,8 GB con contexto de 32K (modelo 7,6 GB + adaptador 0,6 GB); 10,4 GB con contexto de 128K; 9,1 GB a 32K si la caché de contexto se guarda en 16 bits en lugar de 8 bits.
- La tabla n-gram (10,7 GB) no ocupa VRAM: se mantiene en disco con mmap y se lee bajo demanda; el proceso del servidor usa 0,8 GB de RAM más la caché de fichero del sistema.
- GPU recomendadas: cualquier GPU con 10 GB o más de VRAM (RTX 3080 10 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). El autor ofrece una versión de 16 GB que conserva la mitad de los expertos.
- Cabe en GPU consumer de 10 GB; con más VRAM se recomienda la build de 16 GB para mayor calidad.
- Despliegue: llama.cpp (`llama-server`) con soporte de Qwen4 (PR #33626); requiere `--ple`, `--lora-scaled`, `-lm mmap -lzm on`, `-ngl 99`, `-ctk q8_0 -ctv q8_0 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (32K) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-10GB (esta build) | 11,1B totales, 8 expertos activos de 66 | 32K (128K con más VRAM) | 8,8 GB | Apache 2.0 | Podado con REAP + adaptador de recuperación |
| Qwen4-35B-A3B-16GB (misma familia) | 11,1B totales, mitad de expertos | no disponible | ~16 GB | Apache 2.0 | Conserva más expertos, mayor calidad esperada |
| unsloth UD-Q4_K_XL (sin podar) | 11,1B totales, 256 expertos | no disponible | 23,1 GB | Apache 2.0 | Referencia completa, no cabe en 10 GB |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- La poda agresiva (de 256 a 66 expertos) degrada capacidades generales; el modelo está optimizado para código y razonamiento, no para chat general ni tareas fuera del dominio de calibración.
- Tendencia a entrar en bucles de repetición durante el razonamiento; es obligatorio usar los flags de penalización y el script `redraw.py` o una lógica equivalente en el cliente.
- El adaptador es obligatorio: la model card advierte de que el modelo sin adaptador no es la configuración probada y no será evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo sin podar ni frente a alternativas.
- Idiomas soportados no declarados; no hay garantía de rendimiento multilingüe.
- Requiere una build específica de llama.cpp (PR #33626) y la tabla n-gram externa; sin `--ple` el modelo no arranca.
- La configuración de muestreo (temperatura 0.6, top-p 0.95, top-k 20, min-p 0) difiere de la recomendada por Qwen (temperatura 1.0) y está ajustada a esta receta.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base y pueden amplificarse por la poda.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Versión de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia (REAP): https://arxiv.org/abs/2611.20419
- llama.cpp (PR #33626, soporte Qwen4): https://github.com/ggml-org/llama.cpp
