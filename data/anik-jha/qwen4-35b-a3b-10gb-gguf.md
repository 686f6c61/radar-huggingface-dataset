# anik-jha/Qwen4-35B-A3B-10GB-GGUF

## Resumen

Qwen4-35B-A3B-10GB-GGUF es una compilación podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha. Se trata de un modelo de mezcla de expertos (MoE) en el que cada capa contiene 256 subredes expertas y el modelo activa 8 por token; esta versión conserva 66 expertos por capa (los 64 más relevantes sobre texto de código, más 2 restaurados y reentrenados) y añade un adaptador LoRA de recuperación que corrige la deriva introducida por la poda. El resultado es un archivo GGUF de 7,6 GB que, junto a un adaptador de 0,6 GB y una tabla n-gram auxiliar de 10,7 GB que permanece en disco, permite ejecutar el modelo en una GPU de 10 GB con contexto de 32K.

La motivación es práctica: el archivo original sin podar ocupa 23,0 GB y requiere más de 23 GB de VRAM, lo que lo excluye de GPUs de consumo. La poda selectiva de expertos (técnica REAP) reduce el peso en un 67 % manteniendo, según el autor, buena parte de la capacidad de razonamiento y generación de código. El adaptador de recuperación y dos flags de muestreo (presence-penalty y repeat-last-n) mitigan el fallo característico de los modelos podados en exceso: la repetición en bucle durante el razonamiento.

El modelo es relevante para desarrolladores con hardware limitado que necesitan un modelo de código con contexto largo (hasta 128K con 10,4 GB de VRAM) y licencia Apache 2.0, sin depender de APIs externas. La receta incluye un script de cliente (`redraw.py`) que detecta repeticiones y reintenta la generación, un componente necesario para un uso fiable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 256 expertos por capa, 8 activos por token; poda REAP a 66 expertos por capa |
| Parametros totales | 11.114.509.440 (según safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según denominación A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración probada; hasta 128K con 10,4 GB de VRAM |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL para el modelo; tabla n-gram en IQ4_NL; caché de contexto en q8_0 (claves y valores) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más adaptador LoRA en GGUF y tabla n-gram en archivo GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: cada capa contiene 256 expertos y el router selecciona 8 por token. Los expertos representan el 89 % del tamaño del archivo original, de modo que la poda de expertos es la palanca principal para reducir el peso. Esta compilación aplica la receta REAP (Router-weighted Expert Activation Pruning) descrita en el paper arXiv:2611.20419: se ejecutaron 3,10 millones de tokens de texto con carga de código para medir la activación ponderada por router de cada experto y se conservaron los 64 mejores por capa, a los que se añadieron los 2 siguientes en el ranking, restaurados y reentrenados junto con el adaptador.

El adaptador LoRA de recuperación se entrena para acercar las capas podadas a las del modelo sin podar y se carga en llama.cpp con `--lora-scaled` a escala 1. El autor no detalla el volumen de datos de entrenamiento del adaptador ni la composición exacta del corpus de calibración más allá de los 3,10 millones de tokens mencionados. La innovación técnica destacable es la combinación de poda selectiva, adaptador de recuperación y una estrategia de decodificación con penalizaciones y reintento que evita el bucle repetitivo típico de los MoE podados agresivamente.

## Capacidades

- Generación de texto y razonamiento: el modelo base razona antes de responder por defecto (modo thinking con etiquetas think).
- Generación de código: principal dominio objetivo de la poda; evaluado en LiveCodeBench, HumanEval+ y MBPP+.
- Razonamiento multi-paso: soportado mediante el modo de razonamiento del modelo base.
- Contexto largo: hasta 32K tokens en la configuración de 10 GB y hasta 128K con 10,4 GB de VRAM.
- Integración con llama.cpp: servidor compatible con la API de endpoints, plantilla Jinja (`--jinja`) y tool calling según las capacidades del modelo base.
- Multilingüismo: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de código en estación de trabajo con GPU de 10 GB: el modelo cabe en una RTX 3080 o RTX 4070 con contexto de 32K, lo que permite autocompletado, explicación y refactorización de código sin conexión a la nube.
- Generación de tests y parches en pipelines de CI/CD: con tool calling y contexto de 32K se puede integrar en un servidor llama.cpp local que reciba diffs y devuelva parches o casos de prueba.
- Revisión de código en repositorios medianos: la ventana de 32K admite varios archivos o un diff extenso en una sola pasada, adecuada para revisiones automatizadas previas al merge.
- Prototipado de agentes de código: el servidor llama.cpp expone una API compatible con endpoints, lo que facilita conectar frameworks de agentes que necesiten un modelo local con razonamiento.
- Educación y formación en programación: el modelo puede explicar soluciones paso a paso en local, sin coste por token y con privacidad de los enunciados.
- Evaluación de técnicas de poda: investigadores pueden reproducir la receta REAP con los archivos de selecciones de expertos incluidos y comparar el adaptador con la poda simple al 25 %.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para código propietario que no puede salir de la organización.

## Benchmarks y rendimiento

| Benchmark | Poda simple al 25 % | Esta compilación |
|---|---|---|
| LiveCodeBench (130 problemas de concurso) | 65 | 87 |
| HumanEval+ (164 problemas) | 126 | 135 |
| MBPP+ (378 problemas) | 233 | 233 |

El autor indica que la mejora en LiveCodeBench es de +17 puntos con un intervalo del 95 % de +8 a +25, y que esta compilación resolvió 29 problemas que la poda simple falló y falló 7 que esta resolvió. No se han publicado resultados frente al modelo sin podar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,8 GB con contexto de 32K (modelo de 7,6 GB más adaptador de 0,6 GB, caché en q8_0); 10,4 GB con contexto de 128K; 9,1 GB a 32K si la caché se deja en 16 bits.
- La tabla n-gram de 10,7 GB permanece en disco con `-lm mmap -lzm on` y no consume VRAM; el proceso del servidor usa 0,8 GB de RAM más la caché de página del sistema operativo.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM, como RTX 3080, RTX 4070, RTX 4080 o superiores; A100 y H100 sobran para esta compilación, aunque el autor ofrece una versión de 16 GB que conserva la mitad de los expertos.
- Cabe en GPU de consumo: sí, en modelos con 10 GB o más de VRAM.
- Despliegue: llama.cpp (versión con soporte Qwen4, PR #33626, commit `a274a3948` verificado) mediante `llama-server`; requiere `--ple` para cargar la tabla n-gram y `--lora-scaled` para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Esta compilación (Qwen4-35B-A3B-10GB-GGUF) | 35B totales, ~3B activos, 66 expertos por capa | 32K (128K con 10,4 GB) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B sin podar (unsloth UD-Q4_K_XL) | 35B totales, ~3B activos, 256 expertos por capa | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-16GB-GGUF (misma receta) | 35B totales, ~3B activos, ~128 expertos por capa | No disponible | Apache 2.0 | GGUF en Hugging Face |

La comparación de rendimiento entre esta compilación y el modelo sin podar no está publicada en la información disponible; solo se documenta la comparación frente a la poda simple al 25 %.

## Limitaciones y advertencias

- La poda agresiva de expertos degrada la calidad respecto al modelo original; el autor no publica la comparación directa con el modelo sin podar.
- El modelo tiende a entrar en bucles de repetición durante el razonamiento si no se aplican las penalizaciones de muestreo y el reintento con `redraw.py`; sin esa receta, el uso en producción es poco fiable.
- El adaptador es obligatorio: el archivo del modelo sin el adaptador no fue evaluado y su calidad no está garantizada.
- La tabla n-gram de 10,7 GB debe estar presente en disco aunque no ocupe VRAM; sin ella el servidor no arranca.
- Los ajustes de muestreo recomendados (temperatura 0,6, top-p 0,95, top-k 20, min-p 0) difieren de los valores por defecto de Qwen (temperatura 1,0), lo que puede afectar a la reproducibilidad de otros usos.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá de lo que herede el modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del código.
- Solo se verificó con un commit concreto de llama.cpp; otras versiones pueden no cargar el modelo o el adaptador correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión de 16 GB de la misma receta: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Paper de la receta REAP: https://arxiv.org/abs/2611.20419
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
