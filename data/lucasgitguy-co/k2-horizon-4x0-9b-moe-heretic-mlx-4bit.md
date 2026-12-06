# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo K2-Horizon-4x0.9B-MoE-heretic, publicada por el usuario Lucasgitguy-co. Se trata de una variante de un modelo de arquitectura Mixture of Experts (MoE) con cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno, lo que da un total real de 3.060.266.496 parametros segun los tensores en safetensors. El sufijo "heretic" en el nombre sugiere una variante derivada de un proceso de ablacion de alineamiento, aunque la model card no lo documenta explicitamente.

La relevancia de esta ficha es doble. Por un lado, ilustra el flujo tipico de cuantizacion de un modelo MoE pequeno para ejecucion local en hardware Apple Silicon mediante MLX. Por otro lado, expone una limitacion practica importante: la arquitectura `k2_horizon` no esta integrada de forma nativa en mlx-lm, por lo que el repositorio incluye un fichero Python propio (`k2_horizon_mlx.py`) que obliga a usar `--trust-remote-code` para cargarlo.

El modelo base no dispone de informacion publica sobre datos de entrenamiento, idiomas soportados ni resultados de benchmarks en la informacion disponible. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `k2_horizon` (4 expertos de ~0,9B), implementacion MLX propia |
| Parametros totales | 3.060.266.496 (3,06B) |
| Parametros activos | no disponible (4 expertos, sin dato de top-k) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere `--trust-remote-code` |
| Tamano del repositorio | 1,7 GB |
| Libreria | mlx |
| Modelo base | Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts de cuatro expertos, segun el nombre del modelo base (4x0.9B). El identificador de arquitectura declarado en `config.json` es `k2_horizon`, que no forma parte de las arquitecturas soportadas de serie por mlx-lm; por eso el repositorio incluye `k2_horizon_mlx.py` y lo referencia mediante el campo `model_file`. Esto implica que cualquier runtime MLX debe aceptar codigo remoto para instanciar el modelo.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base. La cuantizacion se realizo con `mlx_lm.convert` usando la herramienta lvw-calibrate (Gitguy268/lvw-calibrate). El smoke test publicado reporta una concordancia top-1 del 0,909 frente al modelo en transformers en fp32 sobre 22 posiciones, lo que indica una degradacion moderada pero no despreciable tras la cuantizacion a 4 bits.

## Capacidades

- Generacion de texto autoregresiva basica, verificada en el smoke test con una pregunta simple ("cual es la capital de Francia").
- Razonamiento de un solo turno: la respuesta de ejemplo muestra un formato de "pensamiento" explicito antes de contestar, aunque el resultado del smoke test queda truncado.
- No hay evidencia publicada de soporte de tool calling o function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card).
- No se documentan modos especiales (vision, audio, thinking mode formal).

## Casos de uso

- Prototipado local en Apple Silicon: el modelo cabe en 1,7 GB y puede ejecutarse con `mlx_lm.generate` en un Mac con memoria unificada, lo que lo hace util para experimentar con arquitecturas MoE pequenas sin GPU dedicada.
- Pruebas de cuantizacion: sirve como caso de estudio para medir la perdida de calidad (top-1 agreement de 0,909) al pasar de fp32 a 4-bit en un MoE pequeno.
- Evaluacion de pipelines con codigo remoto: util para validar flujos que requieren `--trust-remote-code` y arquitecturas no nativas en mlx-lm.
- Generacion de texto de baja latencia en dispositivos: al ser un MoE de 3B totales con activacion parcial, es adecuado para tareas de completado corto en local.
- Educacion e investigacion: permite estudiar el comportamiento de modelos "heretic" (alineamiento ablacionado) en un entorno controlado y de bajo coste.
- Integracion en scripts de automatizacion simples: mediante la CLI de mlx-lm se puede invocar para tareas de generacion por lotes en local, siempre que se acepte el riesgo de codigo remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el smoke test interno:

| Metrica | Valor |
|---|---|
| Concordancia top-1 vs transformers fp32 (22 posiciones) | 0,909 |
| Respuesta de ejemplo a "capital of France" | truncada, formato de razonamiento visible |

## Requisitos de hardware

- VRAM/memoria estimada: ~1,7 GB de pesos en 4-bit mas overhead de activaciones y KV cache; en la practica, unos 2-3 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada; no esta pensado para CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada; en GPU NVIDIA no es el formato nativo (usar la version GGUF).
- Opciones de despliegue: `mlx_lm.generate` con `--trust-remote-code`; LM Studio con motor MLX no lo carga porque no pasa el flag (se recomienda la version GGUF para ese caso).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit | 3,06B (MoE 4x0,9B) | no disponible | 4-bit MLX | apache-2.0 | Hugging Face, requiere trust_remote_code |
| K2-Horizon-4x0.9B-MoE-heretic (base) | 3,06B (MoE) | no disponible | fp32/fp16 | apache-2.0 | Hugging Face |
| Version GGUF del mismo modelo | 3,06B (MoE) | no disponible | GGUF (varias) | apache-2.0 | Hugging Face (mencionada en la model card) |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere `--trust-remote-code`: el modelo incluye codigo Python propio (`k2_horizon_mlx.py`), lo que supone un riesgo de seguridad si no se audita.
- Incompatible con LM Studio (motor MLX) por no pasar el flag de codigo remoto; usar la version GGUF en ese caso.
- Calidad degradada tras cuantizacion: concordancia top-1 de 0,909 frente a fp32, con perdida no trivial.
- El sufijo "heretic" implica posible ablacion de alineamiento; no hay documentacion sobre sesgos ni salvaguardas.
- Sin informacion sobre idiomas, contexto maximo ni datos de entrenamiento.
- Riesgo de alucinacion no evaluado; la respuesta de ejemplo queda truncada y muestra razonamiento interno visible.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el codigo remoto deben verificarse por separado.
- Repositorio sin descargas ni validacion comunitaria (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Herramienta de cuantizacion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
