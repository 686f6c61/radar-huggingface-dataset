# kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE

## Resumen

Particle-Qwen4-35B-A3B-IQ2-Q1-PLE es una cuantizacion GGUF del modelo Qwen4-35B-A3B publicada por el usuario kineticforge. No se trata de un modelo entrenado desde cero, sino de una reempaquetado que combina dos piezas: el cuerpo IQ2_M publicado por Unsloth (que se mantiene byte a byte) y una tabla de embeddings por capa reemplazada, comprimida con el formato Q1_0 de llama.cpp. El resultado reduce el espacio en disco a 17,97 GB frente a los 35,18 GB del Q4_K_M publico, aproximadamente un 49% menos.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) de Qwen. Los safetensors reales del repositorio declaran 20.480.458.752 parametros totales, aunque la nomenclatura comercial del modelo base habla de 35B y de 3B activos. La ficha tecnica del modelo base no esta incluida en la informacion disponible, por lo que los detalles de arquitectura, contexto nativo y datos de entrenamiento se marcan como no disponibles.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de la familia Qwen4 en una GPU de consumo con un contexto configurado de 65.536 tokens y un pico de VRAM medido de aproximadamente 17 GiB en una RTX 5090, usando llama.cpp estandar en Linux con CUDA. La model card advierte que la tabla de embeddings se sustituyo sin reentrenamiento adicional y que las capacidades de vision, tool use y MLX no se han verificado en esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) segun tags del repositorio; detalles no disponibles |
| Parametros totales | 20.480.458.752 (safetensors reales); el nombre comercial indica 35B |
| Parametros activos | 3B segun la nomenclatura del modelo base (A3B); no verificado en la informacion disponible |
| Longitud de contexto | 65.536 tokens configurados en las pruebas del autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Cuerpo IQ2_M (Unsloth) + tabla de embeddings por capa Q1_0 (PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos, tal como indican los tags del repositorio. Esta publicacion concreta no entrena ni afina el modelo: conserva el cuerpo IQ2_M de Unsloth sin modificaciones y sustituye la tabla separada de embeddings por capa (per-layer token embedding) por una version comprimida en Q1_0, que pasa de 11,52 GB a 2,88 GB. El autor indica explicitamente que el release no incluye entrenamiento adicional.

La innovacion tecnica de esta build es el uso del flag `--ple` de llama.cpp para cargar la tabla de reemplazo, junto con `-ot per_layer_token_embd=CPU` para mantener esa tabla en CPU y `--lazy-mode on`. Ademas, la model card menciona un cabezal de borrador integrado (draft head) que puede activarse con `--spec-type draft-mtp --spec-draft-n-max 3` para decodificacion especulativa, con diferencias de velocidad y memoria medidas en su informe de benchmarks. No hay informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en llama.cpp estandar, verificado por el autor en Linux con CUDA.
- Razonamiento de tipo "thinking" mediante los parametros de plantilla `reasoning_effort` y `preserve_thinking` que el autor usa en sus pruebas.
- Generacion de codigo Python: se evaluo con LiveCodeBench en 50 problemas, con 25 aciertos de 50.
- Seguimiento de instrucciones estrictas: se evaluo con IFEval en 50 prompts, con 40 aciertos de 50.
- Conocimiento general y razonamiento: se evaluo con MMLU-Pro en dos paneles de 50 preguntas, con 38/50 y 46/50.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`, lo que permite integrarlo con clientes existentes.
- Tool calling, vision y agentes multi-paso: no verificados en esta build segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Chat de texto en GPU de consumo: con un pico de unos 17 GiB de VRAM en una RTX 5090 y 17,97 GB en disco, permite desplegar un modelo de la familia Qwen4 en un equipo de sobremesa con una sola GPU. Es adecuado cuando el espacio en disco y la VRAM son la restriccion principal.
- Asistencia de codigo en local: el modelo resuelve problemas de Python en LiveCodeBench con un rendimiento cercano al Q4 publico (25/50 frente a 27/50). Se usaria como asistente de programacion en un servidor llama.cpp compatible con OpenAI, aceptando que una parte de las respuestas agota el limite de 10.000 tokens.
- Prototipado de aplicaciones con contexto largo: la configuracion de 65.536 tokens permite procesar documentos extensos o conversaciones multi-turno largas en una unica sesion, con la tabla de embeddings en CPU para liberar VRAM.
- Evaluacion comparativa de cuantizaciones: al mantener el cuerpo IQ2_M intacto y solo cambiar la tabla de embeddings, sirve para estudiar el impacto de la compresion de embeddings en calidad y velocidad sin alterar el resto de pesos.
- Despliegue en entornos con presupuesto de memoria ajustado: frente al IQ1_S publico, que usa 12,0 GiB de VRAM pero pesa 21,27 GB en disco, Particle prioriza el ahorro de disco a costa de unos 5 GiB mas de VRAM. Encaja en equipos con disco limitado y GPU de gama alta.
- Servicio de inferencia con API compatible: el servidor llama.cpp expone un endpoint estilo OpenAI, lo que permite conectarlo a frameworks de agentes o interfaces de chat existentes sin adaptadores propios.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Cada fila usa las mismas preguntas para todos los modelos comparados.

| Prueba | Particle | Q4 publico | Otra cuantizacion publica |
|---|---:|---:|---:|
| MMLU-Pro, primeras 50 preguntas | 38/50 | 39/50 | IQ2_M 40/50 |
| MMLU-Pro, otras 50 preguntas | 46/50 | 42/50 | IQ1_S 44/50 |
| IFEval, 50 prompts estrictos | 40/50 | 38/50 | IQ1_S 39/50 |
| LiveCodeBench, 50 problemas Python | 25/50 | 27/50 | IQ1_S 22/50 |

| Metrica adicional | Particle | Comparativa |
|---|---:|---|
| Segundos por respuesta correcta en MMLU-Pro (segundo panel) | 4,43 s | IQ1_S 6,17 s |
| VRAM de pico (contexto 65.536, RTX 5090) | 17,0 GiB | Q4 24,8 GiB; IQ1_S 12,0 GiB |
| Tamano en disco | 17,97 GB | Q4 35,18 GB; IQ1_S 21,27 GB |
| Respuestas que agotan el limite de 10.000 tokens en LiveCodeBench | 21/50 | Q4 16/50; IQ1_S 25/50 |

En una comparacion adicional de 50 preguntas que incluye KarLexAI, el autor reporta Particle 43/50, KarLexAI 42/50 (19,29 GB) y 42/50 (20,37 GB), y Unsloth 39/50 (IQ1_S) y 43/50 (Q4_K_M). El tiempo por respuesta correcta fue de 6,17 s para Particle frente a 4,63 s para KLX-IQ1_S y 3,61 s para KLX-IQ1_M. El autor advierte que las diferencias pequenas deben tratarse como inciertas y que cada panel uso una sola semilla de generacion.

## Requisitos de hardware

- VRAM estimada: 17,0 GiB de pico en una RTX 5090 con contexto de 65.536 tokens y los ajustes del autor. El consumo real depende de la configuracion del runtime y de otros programas en la GPU.
- GPU recomendadas: RTX 5090 segun las pruebas del autor. No se han publicado mediciones para A100, H100, RTX 4090 ni otras GPU en la informacion disponible.
- GPU de consumo: si, cabe en una RTX 5090 con los ajustes indicados. El ajuste a 16 GiB en Mac queda sin verificar segun la model card.
- Opciones de despliegue: llama.cpp b12977 con CUDA en Linux, mediante `llama-server` con los flags `--ple`, `-ot per_layer_token_embd=CPU`, `--lazy-mode on`, `-ngl 99`, `--fit on --fit-target 4096`, `-fa on`, `--jinja` y `-c 65536`. Tambien se puede activar decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput: el autor reporta 4,43 s por respuesta correcta en MMLU-Pro en el segundo panel, frente a 6,17 s para IQ1_S. No se publican tokens por segundo en la informacion disponible.
- Requisito de disco: 17,97 GB, que incluyen el cuerpo IQ2_M de Unsloth (15,09 GB) y la tabla PLE de 2,88 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (panel 2) | Disco | VRAM de pico | Licencia |
|---|---|---:|---:|---:|---:|---|
| Particle (esta ficha) | 20,48B totales (35B nominales, 3B activos) | 65.536 configurado | 46/50 | 17,97 GB | 17,0 GiB | Apache 2.0 |
| Q4_K_M publico (Unsloth) | Mismo modelo base | 65.536 configurado | 42/50 | 35,18 GB | 24,8 GiB | Apache 2.0 |
| IQ1_S publico | Mismo modelo base | 65.536 configurado | 44/50 | 21,27 GB | 12,0 GiB | Apache 2.0 |
| KarLexAI (dos variantes) | Mismo modelo base | No disponible | 42/50 | 19,29 GB y 20,37 GB | No disponible | No disponible |

La comparativa se limita a cuantizaciones del mismo modelo base Qwen4-35B-A3B. No se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La tabla de embeddings se sustituyo por una version Q1_0 sin reentrenamiento; el autor no ha verificado el impacto completo en todas las capacidades del modelo base.
- Vision, tool use, MLX y el ajuste a 16 GiB en Mac estan sin verificar para esta build.
- En LiveCodeBench, 21 de 50 respuestas agotaron el limite de 10.000 tokens, mas que el Q4 publico (16/50), lo que sugiere respuestas mas largas o menos eficientes en codigo.
- El autor advierte que las diferencias de puntuacion en MMLU-Pro e IFEval son pequenas y deben tratarse como inciertas; cada panel uso una sola semilla.
- La model card y el informe de benchmarks fueron generados por un agente de IA a partir de resultados registrados, lo que anade un riesgo de error en la transcripcion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio y la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El despliegue requiere una version concreta de llama.cpp (b12977) y los flags `--ple` y `--lazy-mode`; configuraciones distintas pueden no cargar la tabla de reemplazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card, sin URL absoluta en la informacion disponible)
- Resumen divulgativo del autor: SOCIAL.md (referenciado en la model card, sin URL absoluta en la informacion disponible)
