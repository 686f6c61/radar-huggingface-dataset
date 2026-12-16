# joshuaswarren/SelfForge-35B-MLX-4bit

## Resumen

SelfForge-35B-MLX-4bit es la cuantizacion en 4 bits para MLX del modelo SelfForge-35B gen-3.2, desarrollado por el usuario joshuaswarren. Se trata de un modelo de generacion de texto orientado a programacion y trabajo de sistemas, entrenado mediante un bucle automatizado de auto-mejora sobre tareas reales de kernel de GPU e ingenieria de sistemas. La arquitectura es un transformer MoE de tipo Qwen4, con 3B de parametros activos segun la model card.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en Macs con Apple Silicon sin necesidad de un runtime GGUF, usando directamente mlx-lm. El pack ocupa aproximadamente 31,8 GB en 7 shards de safetensors, cuantizados a 4,505 bits por peso, y esta pensado para equipos con 48-64 GB o mas de memoria unificada.

El modelo se publica bajo licencia Apache 2.0, solo soporta ingles y esta etiquetado para generacion de texto conversacional y de codigo. Su fecha de creacion es diciembre de 2026 y no cuenta con descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo Qwen4, `qwen4_exp` / `qwen4_moe` en config) |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (4,505 bits por peso, cuantizacion por grupos de mlx-lm); existe variante 3-bit (~24,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7 shards, ~31,7 GB), formato MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) basada en Qwen4, con 35B de parametros totales y 3B activos por token. La implementacion de referencia en MLX se identifica como `qwen4_exp` en el `config.json`, y la model card menciona que algunos runtimes la reportan como `qwen4_moe`. El tokenizer y la plantilla de chat son los oficiales de Qwen4 (`tokenizer.json`, `chat_template.jinja`).

Segun la model card, SelfForge-35B fue entrenado mediante un bucle automatizado de auto-mejora sobre trabajo real de kernel de GPU e ingenieria de sistemas. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion a 4 bits se realizo con mlx-lm mediante cuantizacion por grupos.

## Capacidades

- Generacion de texto y codigo, con enfasis en Python, SQL y kernels CUDA (verificado en la model card con ejemplos de funcion Python, consulta SQL y kernel CUDA).
- Razonamiento y resolucion de tareas de programacion y sistemas.
- Conversacion multi-turno mediante la plantilla de chat oficial de Qwen4.
- Ejecucion local en Apple Silicon mediante mlx-lm, con servidor compatible con la API de OpenAI (`mlx_lm.server`).
- Compatibilidad con oMLX y mlx-serve, que aceptan el tipo de modelo `qwen4_exp`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistencia de programacion local en macOS: el modelo se carga con `mlx_lm.generate` o `mlx_lm.chat` para generar funciones Python, consultas SQL y kernels CUDA sin salir del Mac, aprovechando que no requiere runtime GGUF.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone un endpoint en `http://127.0.0.1:8080` que permite integrar el modelo en herramientas de desarrollo que hablan el protocolo de OpenAI, como extensiones de editor o scripts de automatizacion.
- Generacion de kernels de GPU y codigo de sistemas: el entrenamiento del modelo se centro en trabajo real de kernel de GPU e ingenieria de sistemas, por lo que es adecuado para prototipar kernels CUDA y utilidades de bajo nivel en un entorno local.
- Prototipado offline en Mac Studio o Mac con 64 GB o mas: con ~32 GB de pico de memoria a 60 tokens generados en un Mac Studio M1 Ultra de 128 GB, el modelo cabe en equipos de gama alta para tareas de generacion de codigo sin conexion.
- Evaluacion de modelos MoE en Apple Silicon: investigadores que necesitan probar arquitecturas MoE de 35B con 3B activos en hardware Apple pueden usar este pack como referencia reproducible con mlx-lm desde git main.
- Generacion de codigo en pipelines de desarrollo locales: mediante el servidor OpenAI-compatible se pueden encadenar peticiones desde scripts de CI local o herramientas de revision de codigo que corran en la misma maquina.
- Despliegue en Macs de 32 GB: la variante 3-bit (~24,7 GB) permite usar el mismo modelo en equipos con menos memoria unificada, aunque con mayor perdida de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio canonico de SelfForge-35B para consultar benchmarks y el changelog generacional, pero no incluye cifras en esta ficha. El unico dato de rendimiento proporcionado es la velocidad de generacion observada: aproximadamente 9-38 tokens por segundo en un Mac Studio M1 Ultra de 128 GB con el pack de 4 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~31,7 GB de pesos en disco; pico de memoria de ~32 GB durante la generacion de 60 tokens en un Mac Studio M1 Ultra de 128 GB.
- Equipos recomendados: Macs con Apple Silicon y 48-64 GB o mas de memoria unificada; probado en Mac Studio M1 Ultra de 128 GB.
- Equipos de 32 GB: usar la variante SelfForge-35B-MLX-3bit (~24,7 GB).
- No apto para GPU consumer NVIDIA con este pack: el formato es MLX y requiere Apple Silicon; para NVIDIA o llama.cpp existe una variante GGUF en el repositorio canonico.
- Despliegue: mlx-lm desde git main (la version de PyPI 0.32.2 falla con `Model type qwen4_moe not supported`; se verifico con `0.32.3.dev30+g7c8a2a6f1`), oMLX y mlx-serve.
- Latencia y throughput: ~9-38 tokens por segundo en Mac Studio M1 Ultra de 128 GB con el pack de 4 bits.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con modelos alternativos de la misma categoria. Como referencias del mismo autor y familia se pueden citar:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-MLX-4bit | 35B totales / 3B activos | no disponible | 4-bit MLX (~31,7 GB) | Apache 2.0 | Hugging Face, mlx-lm |
| SelfForge-35B-MLX-3bit | 35B totales / 3B activos | no disponible | 3-bit MLX (~24,7 GB) | Apache 2.0 | Hugging Face, mlx-lm |
| SelfForge-35B (canonico) | 35B totales / 3B activos | no disponible | pesos originales y GGUF | Apache 2.0 | Hugging Face |

No se han identificado en la informacion disponible modelos comparables de otros autores con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real frente a otros modelos no esta cuantificado.
- La longitud de contexto no esta documentada.
- Requiere mlx-lm desde git main: la version de PyPI 0.32.2 falla al cargar el modelo por el tipo `qwen4_moe` no soportado.
- El pack esta restringido a Apple Silicon; no es utilizable directamente en GPU NVIDIA ni en entornos Linux con CUDA sin recurrir a la variante GGUF.
- El modelo se entreno mediante un bucle automatizado de auto-mejora, lo que puede introducir sesgos hacia los dominios de entrenamiento (kernel de GPU y sistemas) y limitar su generalizacion fuera de ellos.
- Riesgo de alucinacion en codigo no verificado: como cualquier modelo generativo, puede producir APIs inexistentes o kernels incorrectos; se recomienda validacion humana en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas mas alla de las de la propia licencia.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 35B proviene del nombre del modelo y de la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-4bit
- Modelo base canonico: https://huggingface.co/joshuaswarren/SelfForge-35B
- Variante 3-bit: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
