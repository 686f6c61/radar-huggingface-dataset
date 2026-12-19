# joshuaswarren/SelfForge-35B-MLX-4bit

## Resumen

SelfForge-35B-MLX-4bit es la cuantizacion en 4 bits, en formato MLX, del modelo SelfForge-35B gen-3.2, desarrollado por joshuaswarren. Se trata de un modelo de pesos abiertos orientado a generacion de codigo y trabajo de ingenieria de sistemas, entrenado mediante un bucle automatizado de auto-mejora sobre tareas reales de kernels de GPU e ingenieria de sistemas. Su publicacion responde a la necesidad de ejecutar localmente un modelo de codigo de gran tamano en Macs con Apple Silicon, sin depender de runtimes GGUF ni de CUDA.

El modelo original emplea una arquitectura Qwen4 MoE con 35B parametros totales y aproximadamente 3B parametros activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamano equivalente. Esta version concreta esta cuantizada a 4.505 bits por peso y ocupa aproximadamente 31,7 GB repartidos en siete shards de safetensors. Esta pensada para Macs de 48-64 GB o superiores; el autor la ha probado en un Mac Studio M1 Ultra de 128 GB con un pico de memoria de unos 32 GB.

La relevancia actual del paquete radica en que permite inferencia local de un modelo MoE de 35B en hardware de consumo de Apple, con soporte para servidor compatible con OpenAI via mlx-lm. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tipo `qwen4_exp` en config.json) |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (4.505 bits por peso, cuantizacion por grupos de mlx-lm); existe variante 3-bit del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, ~31,7 GB) |

## Arquitectura y entrenamiento

SelfForge-35B utiliza una arquitectura Mixture of Experts (MoE) basada en Qwen4, con 35B parametros totales y aproximadamente 3B activos por token. El tipo de modelo declarado en `config.json` es `qwen4_exp`, una implementacion que requiere mlx-lm desde git main (la version de PyPI 0.32.2 falla con el error `Model type qwen4_moe not supported`). El tokenizer y la plantilla de chat son los oficiales de Qwen4.

El entrenamiento del modelo base se realizo mediante un bucle automatizado de auto-mejora sobre tareas reales de kernels de GPU e ingenieria de sistemas, segun indica la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en varios lenguajes: la model card verifica generacion correcta de funciones Python, consultas SQL y kernels CUDA.
- Razonamiento y generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo chat interactivo mediante `mlx_lm.chat` con la plantilla de chat oficial de Qwen4.
- Servidor local compatible con la API de OpenAI via `mlx_lm.server`.
- Enfoque en tareas de programacion y sistemas (tags `code`, `coding`, `local-ai`).
- Soporte multilingue: limitado a ingles segun el campo `language`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en macOS: el modelo puede ejecutarse con `mlx_lm.chat` en un Mac con Apple Silicon de 48 GB o mas, ofreciendo un asistente de codigo sin conexion a internet ni envio de datos a terceros, gracias a su cuantizacion 4-bit de ~31,7 GB.
- Generacion de kernels CUDA y codigo de sistemas: el modelo fue entrenado sobre trabajo real de kernels de GPU, por lo que es adecuado para generar y completar funciones de bajo nivel en entornos de desarrollo locales.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server --port 8080` se puede exponer el modelo en `http://127.0.0.1:8080` e integrarlo en herramientas que esperan la API de OpenAI, como editores o scripts propios.
- Generacion de consultas SQL y scripts de automatizacion: la model card verifica la generacion de consultas SQL correctas, lo que permite usarlo en tareas de analitica y automatizacion de bases de datos en local.
- Prototipado rapido de codigo en entornos aislados: al ejecutarse completamente en local, es adecuado para entornos con requisitos de privacidad o sin acceso a la nube, donde no se pueden usar APIs externas.
- Evaluacion e investigacion de modelos MoE cuantizados: el paquete permite estudiar el comportamiento de un MoE de 35B con 3B activos en hardware Apple, comparando la variante 4-bit con la 3-bit del mismo autor.
- Integracion en pipelines de desarrollo con mlx-lm desde Python: la API `load` y `generate` permite incorporar el modelo en scripts de generacion de codigo o documentacion dentro de flujos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio canonico del modelo base (SelfForge-35B) para consultar benchmarks y el changelog generacional.

El unico dato de rendimiento proporcionado es el throughput observado en el hardware de prueba: aproximadamente 9-38 tokens por segundo en un Mac Studio M1 Ultra de 128 GB con el paquete 4-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~31,7 GB de pesos; pico de memoria de ~32 GB observado en el Mac Studio M1 Ultra de 128 GB con 60 tokens generados.
- Hardware recomendado: Macs con Apple Silicon de 48-64 GB o superiores; probado en Mac Studio M1 Ultra de 128 GB.
- Para Macs de 32 GB: el autor recomienda la variante SelfForge-35B-MLX-3bit (~24,7 GB).
- GPU NVIDIA: este paquete es exclusivo de MLX/Apple Silicon; para NVIDIA o llama.cpp el autor remite a las cuantizaciones GGUF del repositorio canonico.
- Opciones de despliegue: mlx-lm (requiere instalacion desde git main, version 0.32.3.dev30+g7c8a2a6f1 o superior), oMLX y mlx-serve (aceptan el tipo `qwen4_exp`). Con mlx-lm 0.32.2 de PyPI la carga falla.
- Latencia y throughput: ~9-38 tok/s en Mac Studio M1 Ultra de 128 GB con el paquete 4-bit.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna al propio proyecto:

| Modelo | Parametros | Cuantizacion | Tamano | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| SelfForge-35B-MLX-4bit | 35B (3B activos) | 4-bit (4.505 bpw) | ~31,7 GB | Macs 48-64 GB+ | Apache 2.0 |
| SelfForge-35B-MLX-3bit | 35B (3B activos) | 3-bit | ~24,7 GB | Macs 32 GB | Apache 2.0 |
| SelfForge-35B (base) | 35B (3B activos) | sin cuantizar / GGUF | no disponible | NVIDIA / llama.cpp | Apache 2.0 |

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Requisito de version: necesita mlx-lm desde git main; con la version 0.32.2 de PyPI la carga falla con `Model type qwen4_moe not supported`.
- Exclusividad de plataforma: el paquete MLX solo funciona en Apple Silicon con macOS; no es utilizable en NVIDIA, AMD ni Linux con GPU.
- Memoria: con ~31,7 GB de pesos y ~32 GB de pico, no cabe en Macs de 32 GB; requiere 48-64 GB o mas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte formal.
- Modelo de autor independiente con 90 descargas y 0 likes en el momento de la consulta; el ecosistema de herramientas y la validacion comunitaria son limitados.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-4bit
- Modelo base canonico: https://huggingface.co/joshuaswarren/SelfForge-35B
- Variante 3-bit: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-3bit
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Pagina de sponsors del autor: https://joshuawarren.com/sponsors
