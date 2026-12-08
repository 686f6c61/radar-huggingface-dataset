# Franjarjar/Qwen3.6-35B-A3B-EQ4DHB

## Resumen

Qwen3.6-35B-A3B-EQ4DHB es una cuantizacion del modelo Qwen/Qwen3.6-35B-A3B realizada por el desarrollador independiente Franjarjar (JarJarFran) para Espetero, un motor de inferencia nativo de Metal para Apple silicon. El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen 3.6, y esta version lo comprime a un formato propietario denominado EQ (LaneQuant), disenado especificamente para aprovechar los kernels matriciales de la GPU de Apple.

El problema que resuelve es el de ejecutar un MoE de gran tamano en equipos Apple con memoria unificada limitada: el archivo ocupa 23,0 GB en disco y requiere un Mac con 32 GB de memoria o mas, con velocidades de decodificacion de 116 tok/s en un M4 Max y 80 tok/s en un M1 Max. Frente a alternativas del mismo tamano como UD-Q4_K_XL de Unsloth, el autor reporta una divergencia KL un 14,0 % menor (intervalo del 95 %: -16,6 % a -11,4 %) con una tasa de acierto top-1 del 96,6 % respecto al modelo BF16 de referencia.

Es relevante ahora porque demuestra que la cuantizacion nativa con codebooks por lane puede superar en calidad a formatos genericos tipo GGUF a igualdad de bits por peso (5,19 frente a 5,16), y porque su formato es exclusivo de Espetero: no se carga en llama.cpp, MLX ni transformers, lo que limita su adopcion fuera del ecosistema Apple. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con atencion lineal y expertos enrutados |
| Parametros totales | 8.863.146.112 (pesos en safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible de forma explicita (el nombre del base sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EQ (LaneQuant): 4-bit con codebook de 16 entradas, 5-bit y 8-bit segun matriz; routers y normas en BF16; embedding y LM head en MLX affine 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato EQ propietario de Espetero (no compatible con GGUF ni MLX estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con atencion lineal en parte de sus capas, segun los tags del repositorio (`qwen3_5_moe`, `mixture-of-experts`). Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento que preserva la estructura de expertos enrutados, el experto compartido, las proyecciones de atencion y la cabeza MTP (multi-token prediction), que se incluye en el archivo. La torre de vision no se incluye.

La innovacion tecnica esta en el formato EQ: almacena codigos de 4 bits con un codebook de 16 entradas y codigos de 5 y 8 bits, con una escala con signo de 8 bits por cada 16 entradas y una escala fp16 por cada 256. La eleccion de 16 entradas por escala responde a que cada lane de los kernels matriciales de la GPU de Apple necesita exactamente una escala por paso. Las proyecciones gate/up de los expertos enrutados usan 4 bits EQ con codebook ajustado por pila de expertos (5 bits en capas 0-7 y 36-39); las proyecciones down usan 5 bits (codebook de 4 bits en capas 16-31); el resto de matrices usan 8 bits EQ (6 bits en capas 16-31). La calibracion se hizo con `calibration_v5.txt` de mlx-lm (112.640 tokens, ventanas de 2048) y el proceso es reproducible byte a byte con el commit `616c21a` de Espetero.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.6-35B-A3B, incluyendo modo de pensamiento (etiquetas think) segun la familia Qwen.
- Generacion de codigo: el conjunto de calibracion incluye ventanas de codigo y el modelo base esta orientado a tareas de programacion.
- Matematicas y razonamiento multi-paso: capacidades propias del base, no verificadas de forma independiente en esta cuantizacion.
- Tool calling y function calling: el servidor de Espetero expone una API compatible con OpenAI, Anthropic y Ollama, lo que permite integrar herramientas.
- Soporte de agentes: la inclusion de la cabeza MTP facilita la decodificacion especulativa y flujos multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida (la torre de vision se excluye del archivo).
- Inferencia local en Apple silicon: unica via de ejecucion soportada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede ejecutarse con `espetero serve` y conectarse a cualquier cliente compatible con OpenAI, Anthropic u Ollama, ofreciendo autocompletado y generacion de funciones sin enviar codigo a la nube, con 116 tok/s en M4 Max.
- Desarrollo de agentes con tool calling en estaciones de trabajo Apple: la API compatible con OpenAI permite integrar el modelo en frameworks de agentes existentes y aprovechar la cabeza MTP para decodificacion especulativa.
- Prototipado de aplicaciones de razonamiento con contexto largo: util para investigadores que necesitan un MoE de calidad cercana a BF16 (KLD 0,00857, top-1 96,6 %) en un portatil con 64 GB de memoria unificada.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar formatos EQ frente a GGUF y MLX a igualdad de bits por peso, con metricas KLD y top-1 publicadas.
- Procesamiento de texto por lotes en local: con 23 GB en disco y un consumo de memoria contenido para un MoE de este tamano, es viable para tareas de resumen, extraccion y clasificacion en un Mac Studio.
- Educacion e investigacion en inferencia eficiente: el codigo de Espetero es MIT y el proceso de cuantizacion es reproducible byte a byte, lo que permite estudiar el impacto de cada decision de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Este archivo (EQ4DHB) | UD-Q4_K_XL (Unsloth) | MLX 4-bit DWQ | MLX 4-bit |
|---|---|---|---|---|
| Bits por peso | 5,19 | 5,16 | 4,77 | 4,71 |
| KLD media | 0,00857 | 0,00996 | 0,0234 | 0,0694 |
| KLD mediana | 0,00221 | 0,00255 | 0,00725 | 0,0263 |
| KLD p99 | 0,0880 | 0,1039 | 0,2343 | 0,6018 |
| Top-1 | 96,6 % | 96,4 % | 94,2 % | 89,7 % |
| Decodificacion M4 Max (tok/s) | 116 | 91 | no disponible | no disponible |
| Decodificacion M1 Max (tok/s) | 80 | 62 | no disponible | no disponible |

La comparacion pareada sobre las mismas ventanas (62 ventanas, bootstrap de 10.000 muestras) da una reduccion de KLD del 14,0 % frente a UD-Q4_K_XL y del 13,4 % frente a su version dequantizada a fp32. Las mediciones se hicieron con Espetero 616c21a, contexto de 128 tokens y una sola secuencia; no se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Memoria: minimo 32 GB de memoria unificada en un Mac; el archivo ocupa 23,0 GB en disco.
- GPU: Apple silicon exclusivamente (M1 Max, M4 Max y superiores validados); no hay soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: solo en Mac con memoria unificada de 32 GB o mas; no es compatible con GPUs NVIDIA o AMD.
- Despliegue: exclusivamente mediante Espetero 0.2.0 o superior (`brew install JarJarFran/espetero/espetero`); no funciona con vLLM, llama.cpp, Ollama nativo, TGI ni transformers.
- Latencia y throughput: 116 tok/s en M4 Max (128 GB) y 80 tok/s en M1 Max (64 GB), medidos con `bench_native --quick --batch 1` y contexto de 128 tokens.
- Conversion: 30 minutos en M4 Max con BLAS mono-hilo y 6 GB de pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-EQ4DHB | 8,86B en safetensors cuantizados | no disponible | EQ (Espetero) | Apache 2.0 | Hugging Face, solo Apple silicon |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, multiplataforma |
| unsloth UD-Q4_K_XL (mismo base) | similar en bits/peso (5,16) | no disponible | GGUF | Apache 2.0 | Hugging Face, llama.cpp |
| MLX 4-bit DWQ (mlx-community) | similar | no disponible | MLX | Apache 2.0 | Hugging Face, Apple silicon via MLX |

Frente al base BF16, esta cuantizacion reduce el espacio en disco y permite ejecucion local, a costa de una perdida de calidad medida (KLD 0,00857, top-1 96,6 %). Frente a UD-Q4_K_XL, gana en calidad y velocidad dentro de Espetero, pero pierde portabilidad total.

## Limitaciones y advertencias

- Formato propietario: los archivos EQ no se cargan en llama.cpp, MLX ni transformers; la unica via de ejecucion es Espetero, lo que crea dependencia de un unico proyecto.
- Plataforma unica: solo Apple silicon con Metal; no hay soporte para GPUs NVIDIA, AMD ni entornos cloud estandar.
- Vision excluida: la torre de vision no esta incluida, por lo que no admite entradas de imagen.
- Idiomas no declarados: la model card no especifica la cobertura linguistica; se hereda la del base, sin verificacion en esta cuantizacion.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion anade una divergencia KL media de 0,00857 respecto a BF16, que se concentra en la cola (p99 de 0,0880).
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia comercial: Apache 2.0 permite uso comercial, pero el motor Espetero es MIT y su soporte depende de un unico mantenedor.
- Memoria: requiere 32 GB minimo; en Mac de 32 GB el margen es ajustado dado el tamano del archivo.
- Madurez: 44 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Franjarjar/Qwen3.6-35B-A3B-EQ4DHB
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de Espetero: https://github.com/JarJarFran/espetero
- Documentacion del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Instalacion via Homebrew: https://github.com/JarJarFran/espetero
