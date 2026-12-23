# Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit

## Resumen

K2-Horizon-0.9B-System1-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo K2-Horizon-0.9B-System1, un fine-tune "System 1" (sin modo de razonamiento extendido) de IFM/K2-Horizon-0.9B. Lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm, respondiendo de forma directa en lugar de generar un bloque de razonamiento largo antes de contestar.

El modelo base tiene arquitectura tipo Llama con aproximadamente 0,9B de parametros y un contexto original de 8K tokens que se amplia mediante YaRN RoPE con factor x16. Esta version cuantizada en 8 bits ocupa un repositorio de 1,1 GB y mantiene una divergencia KL media de 0,0020 frente al modelo BF16, con un 98,1% de coincidencia en el token mas probable, lo que la hace adecuada para despliegue local en equipos con memoria unificada moderada.

Su relevancia actual radica en que ofrece una alternativa ligera y con licencia Apache-2.0 para inferencia local en Mac, con soporte para cambiar entre respuesta directa y modo de razonamiento completo mediante el parametro `reasoning_effort` de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (mlx-lm `llama`) con YaRN RoPE x16 |
| Parametros totales | 0,9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K original ampliado con YaRN RoPE x16 |
| Tipos de cuantizacion | 8-bit MLX (existen variantes 4-bit MLX, OpenVINO int8/int4 y GGUF Q4_K_M) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo Llama, compatible con el tipo `llama` de mlx-lm. El contexto original de 8K tokens se extiende mediante YaRN RoPE con factor x16. La variante System1 es un fine-tune del modelo IFM/K2-Horizon-0.9B entrenado para responder de forma inmediata sin generar un bloque de razonamiento previo (etiquetas think), usando el dataset Lucasgitguy-co/k2-horizon-system1-distill.

La cuantizacion a 8 bits se ha validado frente al modelo BF16 original (commit `ad93c2b`) sobre el conjunto `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y evaluando la segunda mitad de cada uno (8.160 tokens en total), siguiendo el metodo de llama-perplexity para GGUF. El repositorio incluye directorios `calibration/` y `training/` con el conjunto de calibracion, resultados y comandos para reproducir el proceso y hacer fine-tuning posterior.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas directas (modo System 1).
- Modo de razonamiento completo activable mediante `reasoning_effort="high"` en `apply_chat_template`.
- Resolucion de tareas aritmeticas simples y preguntas factuales (el ejemplo de la model card usa "What is 17*23?").
- Soporte de plantilla de chat con roles user/assistant.
- Ejecucion local en Apple Silicon mediante MLX (GPU) y tambien en CPU via OpenVINO en las variantes correspondientes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo responde de forma inmediata sin bloques de razonamiento, adecuado para chat interactivo en equipos Apple Silicon con 16 GB de memoria unificada, donde la variante 8-bit alcanza unas 85 tok/s.
- Generacion rapida de respuestas en aplicaciones de escritorio: al no emitir cadenas de pensamiento largas, reduce tokens generados y latencia percibida en tareas cotidianas como resumenes breves o respuestas a preguntas directas.
- Prototipado de pipelines de texto en Python: la integracion con `mlx_lm.load` y `mlx_lm.generate` permite incorporar el modelo en scripts de experimentacion sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye datos de KLD y coincidencia de token superior frente a BF16, util para decidir entre 8-bit (0,0020 KLD) y 4-bit (0,1586 KLD) segun requisitos de calidad y velocidad.
- Fine-tuning ligero sobre dominio especifico: al ser un modelo de 0,9B con licencia Apache-2.0 y documentacion de entrenamiento en `training/`, es viable adaptarlo a tareas concretas en equipos de consumo.
- Modo dual directo/razonamiento en una misma aplicacion: el parametro `reasoning_effort` permite alternar entre respuestas rapidas y respuestas con razonamiento extendido segun el tipo de consulta.
- Despliegue en entornos sin GPU NVIDIA: las variantes OpenVINO permiten ejecucion en CPU (20,8 tok/s en int8 sobre Apple M4), util para servidores sin acelerador grafico.

## Benchmarks y rendimiento

Datos de la model card medidos el 2026-12-08 sobre el texto retenido de `calibration/heldout.txt` (32 fragmentos de 512 tokens, segunda mitad evaluada, 8.160 tokens). KLD respecto al modelo BF16; velocidad con 128 tokens nuevos, greedy, Apple M4 de 16 GB.

| Variante | KLD media | Percentil 99 | Mismo token superior | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit (este repo) | 0,0020 | 0,012 | 98,1% | 84,9 |
| MLX 4bit | 0,1586 | 1,142 | 82,5% | 133,4 |
| OpenVINO int8 (CPU) | 0,0049 | 0,027 | 96,0% | 20,8 |
| OpenVINO int4 (CPU) | 0,0929 | 0,726 | 86,1% | 17,4 |

Referencia GGUF medida con llama.cpp sobre el mismo texto: Q4_K_M con KLD 0,0802 en modo plain y 0,0161 en modo dynamic.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,1 GB, por lo que la inferencia en 8 bits requiere aproximadamente 1-2 GB de memoria unificada o VRAM, segun overhead de runtime.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada; el benchmark oficial se midio en un Apple M4 de 16 GB.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no esta pensado para GPUs NVIDIA en su formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate` y API Python `load`/`generate`); variantes alternativas en OpenVINO (CPU) y GGUF (llama.cpp).
- Latencia y throughput: 84,9 tok/s en MLX 8-bit sobre M4 de 16 GB (128 tokens greedy); 20,8 tok/s en OpenVINO int8 sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-MLX-8bit (este) | 0,9B | 8K x YaRN x16 | MLX safetensors 8-bit | Apache-2.0 | 84,9 tok/s en M4, KLD 0,0020 vs BF16 |
| K2-Horizon-0.9B-System1 (BF16) | 0,9B | 8K x YaRN x16 | safetensors BF16 | Apache-2.0 | Referencia de calidad; mayor uso de memoria |
| K2-Horizon-0.9B-System1-GGUF | 0,9B | 8K x YaRN x16 | GGUF Q4_K_M | Apache-2.0 | KLD 0,0802 plain / 0,0161 dynamic con llama.cpp |
| IFM/K2-Horizon-0.9B | 0,9B | 8K original | safetensors | no disponible en la informacion | Modelo base con modo de razonamiento |

No se han publicado comparativas frente a otros modelos de 0,9B de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- El modo System 1 prioriza respuestas directas, lo que puede reducir la precision en tareas que requieren razonamiento paso a paso si no se activa `reasoning_effort="high"`.
- El recuento de parametros de 0,9B procede del nombre del modelo y no esta verificado por la plataforma.
- La cuantizacion 8-bit introduce una divergencia pequena pero no nula (KLD 0,0020, 98,1% de coincidencia en token superior); la variante 4-bit deriva de forma apreciable (KLD 0,1586).
- El formato es exclusivamente MLX; para otros entornos hay que recurrir a las variantes OpenVINO o GGUF.
- Riesgo de alucinacion inherente a un modelo de 0,9B, especialmente en conocimiento factual y matematicas complejas.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-8bit
- Modelo base System1: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original IFM/K2-Horizon-0.9B: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset de destilacion: Lucasgitguy-co/k2-horizon-system1-distill
