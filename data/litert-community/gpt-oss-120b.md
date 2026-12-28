# litert-community/gpt-oss-120b

## Resumen

gpt-oss-120b en formato LiteRT-LM es una conversion del modelo de razonamiento de pesos abiertos de OpenAI (openai/gpt-oss-120b) realizada por litert-community para ejecutarse con la libreria LiteRT-LM 0.19.1. El modelo original es un transformer MoE de 36 capas con atencion alterna por ventana deslizante (128 tokens) y atencion completa, 128 expertos por capa con 4 activos por token, 117B de parametros totales y 5.1B activos. Esta conversion reempaqueta los pesos a int4 por bloques y genera dos artefactos, uno para CPU y otro para GPU, ambos con 77.26 GB y contexto de 4096 tokens.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 117B de parametros en un Mac con 128 GB de memoria unificada, sin depender de un stack CUDA ni de GPUs de datacenter. La model card reporta 66.72 tokens/s de decodificacion en GPU (WebGPU) y 4.82 tokens/s en CPU sobre un Apple M4 Max, con un pico de memoria de 85.83 GB en GPU. La conversion no es un simple reempaquetado: sustituye la SwiGLU con clamp del modelo original por GELU tanh sin clamp y reescala el grafo para evitar desbordamientos en fp16.

Conviene senalar que la model card documenta un problema conocido: con el paquete Python de LiteRT-LM 0.19.1, en conversaciones de varios turnos por GPU las respuestas segunda y tercera degeneran en caracteres "!". El repositorio esta orientado a ejecucion local en Apple Silicon, no a despliegue en servidor GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE; 36 capas con atencion alterna de ventana deslizante (128 tokens) y atencion completa; 128 expertos por capa, 4 activos por token |
| Parametros totales | 117B |
| Parametros activos | 5.1B |
| Longitud de contexto | 4096 tokens (en esta conversion; denominacion `ekv4096` de los artefactos) |
| Tipos de cuantizacion | Expertos: int4 blockwise con bloque de 32 (escalas fp32 en CPU); atencion q/k/v/o y lm_head: int8 por canal; router, sesgos, sinks, normas y tabla de tokens en fp32; KV cache en fp32 en la variante CPU |
| Idiomas soportados | Ingles (`en`) segun los metadatos del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (formato propio de LiteRT-LM; un archivo por backend) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura descrita en la model card de openai/gpt-oss-120b: 36 capas que alternan atencion por ventana deslizante de 128 tokens con atencion completa, y un bloque MoE con 128 expertos por capa en el que solo 4 expertos se calculan por token. El total es de 117B de parametros con 5.1B activos, lo que explica que un archivo de 77.26 GB pueda decodificar a decenas de tokens por segundo en un chip de consumo. El modelo genera su razonamiento en un canal `analysis` antes de la respuesta final, siguiendo el formato harmony. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La conversion a LiteRT-LM introduce cambios numericos explicitos que conviene conocer: los 128 expertos de cada capa se empaquetan en un op custom `moe` de TFLite; los pesos MXFP4 originales se recuantizan a int4; y la activacion pasa de SwiGLU con clamp a `(up + 1) · GELU_tanh(gate)` sin clamp, porque el op `moe` de LiteRT-LM 0.19.1 no soporta clamp ni SiLU. Segun las mediciones del autor, comparando esa activacion con la SwiGLU original manteniendo los pesos MXFP4 sin cambios, el modelo elige el siguiente token del modelo fuente en 399 de 413 posiciones (96.6 %, teacher-forced). El archivo GPU ademas divide cada entrada de RMSNorm por su valor absoluto maximo, transporta el residuo a 1/8, escala q antes de q·k y usa 1/64 como unidad de sesgo de los expertos, para evitar desbordamientos en un grafo fp16. El script de reproduccion esta en el repositorio `john-rocky/hf-to-litertlm` (carpeta `gpt_oss_120b_work`).

## Capacidades

- Generacion de texto con modo de razonamiento explicito: el modelo escribe su cadena de razonamiento en el canal `analysis` y la respuesta final en el canal `final` del formato harmony.
- Razonamiento multi-paso y resolucion de problemas, al ser un modelo de razonamiento de pesos abiertos.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque no se aportan benchmarks en esta conversion.
- Tool calling: las llamadas a herramientas se devuelven como texto con metadato de tipo `generic_model`, es decir, sin un parser estructurado nativo en esta implementacion.
- Ejecucion local en Apple Silicon con WebGPU (artefacto GPU) o CPU de 8 hilos (artefacto CPU).
- Muestreo configurado con sampler `TOP_P` (top_k 50, top_p 1.0, temperature 1.0) y tokens de parada 200002, 199999 y 200012.
- Soporte multilingue limitado: los metadatos del repositorio declaran unicamente ingles.

## Casos de uso

- Razonamiento local en estaciones de trabajo Apple Silicon: el artefacto GPU permite ejecutar un MoE de 117B en un Mac con 128 GB de memoria a 66.72 tokens/s de decodificacion, util para analisis tecnicos y revision de codigo sin salida a la nube.
- Prototipado de agentes con razonamiento visible: el canal `analysis` separado del `final` permite registrar y auditar la cadena de razonamiento en investigacion sobre agentes multi-paso.
- Evaluacion offline en entornos sin GPU dedicada: el artefacto CPU, con 82.1 GB de memoria residente maxima, sirve para procesos por lotes y pruebas comparativas de baja frecuencia.
- Generacion de codigo asistida en local: el modelo base esta orientado a tareas de codigo y el formato de tool calls como texto permite integrarlo en scripts que parseen esas llamadas.
- Investigacion sobre cuantizacion: el repositorio documenta el proceso de recuantizacion de MXFP4 a int4 y la validacion teacher-forced (96.6 % de coincidencia de siguiente token), lo que lo convierte en material de referencia para tecnicas de conversion.
- Docencia y demostraciones: la posibilidad de levantar un modelo de 117B en un portatil permite demostraciones de MoE y razonamiento en formato harmony sin infraestructura.
- Comparacion de backends: los dos artefactos permiten medir el impacto del backend (WebGPU frente a CPU) sobre el mismo modelo con 1.012,98 frente a 55,00 tokens/s de prefill.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de sistema y una validacion de exactitud interna: en 12 preguntas sueltas con decodificacion greedy, los archivos CPU y GPU obtuvieron el mismo veredicto que el modelo fuente en las 12.

Mediciones de rendimiento reportadas (Apple M4 Max de 128 GB, macOS 27.0, LiteRT-LM 0.19.1, 1.024 tokens de prefill y 256 de decode, 2026-11-12):

| Archivo | Backend | Prefill (tok/s) | Decode (tok/s) | Time to first token | Pico de footprint | Memoria residente pico |
|---|---|---:|---:|---:|---:|---:|
| `gpt_oss_120b_mixed_int4_gpu_ekv4096.litertlm` | GPU (WebGPU) | 1.012,98 | 66,72 | 1,03 s | 85,83 GB | 55,5 GB |
| `gpt_oss_120b_mixed_int4_ekv4096.litertlm` | CPU, 8 hilos | 55,00 | 4,82 | 18,8 s | 6,98 GB | 82,1 GB |

## Requisitos de hardware

- VRAM / memoria: ambos artefactos pesan 77,26 GB. La model card indica un Mac con 128 GB de memoria unificada como plataforma de referencia. En GPU el pico de footprint reportado es de 85,83 GB; en CPU el archivo se mapea completo en memoria y el pico residente fue de 82,1 GB en el benchmark y de 80,6 GB en el ejemplo Python.
- GPU recomendadas: el unico backend GPU descrito es WebGPU sobre Apple Silicon con 128 GB (medido en Apple M4 Max). No se documenta soporte para A100, H100 ni RTX 4090 en esta conversion.
- Cabe en GPU de consumo: si, en un Mac con 128 GB de memoria unificada; no hay datos para GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: paquete `litert-lm` 0.19.1 desde PyPI (API Python) y CLI en C++ compilada desde el tag v0.19.1. Para el CLI se requiere `--sampler_handles_input=false`. Requisito minimo de runtime: LiteRT-LM 0.19.0, porque el op `moe` declara `activation='gelu_tanh'` y el kernel GPU de 0.18 solo soporta `activation='gelu'`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con 1.024 tokens de prefill, time to first token de 1,03 s en GPU y 18,8 s en CPU; decodificacion de 66,72 tokens/s en GPU y 4,82 tokens/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| gpt-oss-120b (LiteRT-LM, este repo) | 117B totales, 5.1B activos | 4096 en esta conversion | Apache-2.0 | `.litertlm`, LiteRT-LM 0.19.1 | Orientado a Mac de 128 GB; activacion GELU tanh sin clamp; expertos int4 |
| openai/gpt-oss-120b (modelo fuente) | 117B totales, 5.1B activos | no disponible en la informacion | Apache-2.0 | Pesos originales (safetensors, no confirmado en la informacion) | Modelo fuente en MXFP4 con SwiGLU con clamp; referencia de exactitud de esta conversion |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de alternativas comparables en la informacion |

## Limitaciones y advertencias

- Problema conocido en conversaciones multi-turno por GPU: con el paquete Python de LiteRT-LM 0.19.1, las respuestas segunda y tercera de un chat en GPU fueron solo caracteres "!" en una ejecucion; la causa no se identifico. La recomendacion de la model card es iniciar una conversacion nueva por pregunta, usar el archivo de CPU o emplear el CLI en C++ con `--sampler_handles_input=false`. Un archivo corregido estaba en verificacion.
- Contexto recortado: los artefactos estan construidos con 4096 tokens de contexto (`ekv4096`), muy por debajo de lo que puede ofrecer el modelo fuente; no se documenta el contexto original del modelo fuente.
- Numeros ligeramente distintos del modelo original: la activacion es GELU tanh sin clamp en lugar de SwiGLU con clamp y los expertos pasan de MXFP4 a int4; la coincidencia de siguiente token reportada es del 96,6 % (399 de 413, teacher-forced), no del 100 %.
- Tool calling sin esquema estructurado: las llamadas a herramientas vuelven como texto con metadato `generic_model`, por lo que hay que parsearlas en la aplicacion.
- Idioma: los metadatos declaran solo ingles; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinacion: inherente a los modelos de razonamiento generativos; el canal `analysis` puede contener razonamiento incorrecto aunque la respuesta final sea plausible. No se publican evaluaciones de fiabilidad.
- Licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo fuente debe consultarse en el enlace indicado por el autor.
- Rendimiento sin optimizar: la model card indica que la velocidad sigue en ajuste y que las actualizaciones se publicaran.
- Plataforma: la validacion se limita a macOS 27.0 sobre Apple M4 Max; no hay datos de rendimiento en Linux, Windows ni GPUs CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/gpt-oss-120b
- Modelo fuente: https://huggingface.co/openai/gpt-oss-120b
- Licencia del modelo fuente: https://huggingface.co/openai/gpt-oss-120b/blob/main/LICENSE
- Mediciones de la conversion: https://huggingface.co/litert-community/gpt-oss-120b/blob/main/MEASUREMENTS.md
- Repositorio de reproduccion de la conversion: https://github.com/john-rocky/hf-to-litertlm/tree/main/gpt_oss_120b_work
