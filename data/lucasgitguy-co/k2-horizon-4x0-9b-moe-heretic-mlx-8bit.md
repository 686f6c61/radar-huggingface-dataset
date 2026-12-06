# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo K2-Horizon-4x0.9B-MoE-heretic, publicado por el usuario Lucasgitguy-co. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno, lo que arroja un total real de 3.060.266.496 parametros segun los tensores safetensors del repositorio. El sufijo "heretic" indica que el modelo base ha sido sometido a un proceso de ablacion de rechazos (decensurado), orientado a reducir las negativas del modelo a responder ciertas peticiones.

La relevancia de esta publicacion es fundamentalmente practica: ofrece una version cuantizada a 8 bits pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX, con un tamano de repositorio de 3,3 GB. El autor reporta una concordancia top-1 del 95,5 % con el modelo original en fp32 sobre 22 posiciones de un smoke test, lo que sugiere una degradacion limitada por la cuantizacion.

Conviene subrayar que el modelo no incluye la arquitectura `k2_horizon` en mlx-lm, por lo que el repositorio distribuye un fichero `k2_horizon_mlx.py` referenciado desde `config.json` y requiere `--trust-remote-code` para cargarse. Aplicaciones que no pasan ese flag, como el motor MLX de LM Studio, no podran cargar este repositorio. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, implementacion custom `k2_horizon` para MLX |
| Parametros totales | 3.060.266.496 (3,06 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base dispone de otras variantes, incluida GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo es una Mixture of Experts con cuatro expertos de aproximadamente 0,9 B de parametros cada uno, lo que resulta en 3,06 B de parametros totales. La implementacion concreta de la capa MoE no forma parte de mlx-lm, por lo que el autor la distribuye como modulo Python independiente (`k2_horizon_mlx.py`) cargado via `model_file` en `config.json`. Esta cuantizacion se genero con `mlx_lm.convert` y la herramienta lvw-calibrate del propio autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. El sufijo "heretic" sugiere un proceso de ablacion de direcciones de rechazo, habitual en la familia de modelos "heretic", pero no se detalla la metodologia en la informacion disponible. Tampoco hay datos sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el formato estandar de mlx-lm (`mlx_lm.generate`).
- Razonamiento basico y respuesta a preguntas factuales sencillas, segun el smoke test publicado (por ejemplo, la capital de Francia).
- Conversacion en formato chat, tal como demuestra la prueba incluida en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado local en Apple Silicon: el modelo puede cargarse con `mlx_lm.generate` en un Mac con chip de la serie M, lo que permite experimentar con una arquitectura MoE sin depender de GPU dedicadas ni de servicios en la nube.
- Pruebas de integracion de arquitecturas MoE personalizadas: al requerir `--trust-remote-code` y un modulo `k2_horizon_mlx.py`, sirve para validar pipelines que cargan modelos con implementaciones no nativas de mlx-lm.
- Evaluacion de cuantizacion 8 bits frente a fp32: la concordancia top-1 del 95,5 % reportada permite usar este repositorio como referencia para medir el impacto de la cuantizacion en tareas de generacion corta.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse localmente y pesar 3,3 GB, es viable en escenarios donde los datos no pueden salir del dispositivo.
- Experimentacion con modelos decensurados ("heretic") en investigacion sobre rechazos y alineacion: util para estudiar el comportamiento de modelos con ablacion de negativas en un entorno controlado.
- Base para fine-tuning ligero o destilacion: sus 3,06 B de parametros totales y su licencia Apache 2.0 facilitan su uso como punto de partida en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es el smoke test del autor:

| Metrica | Valor |
|---|---|
| Concordancia top-1 con el modelo transformers en fp32 (22 posiciones) | 0,955 |
| Salida de chat de ejemplo | respuesta parcial a "What is the capital of France?" sin completar la frase |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB de pesos en 8 bits, mas overhead de activaciones y cache KV; el consumo real depende de la longitud de contexto, que no se especifica.
- GPU recomendadas: hardware Apple Silicon (serie M1, M2, M3, M4) con memoria unificada suficiente; el modelo esta empaquetado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para contextos largos.
- Opciones de despliegue: `mlx_lm.generate` con `--trust-remote-code`; el motor MLX de LM Studio no lo cargara por no pasar ese flag, por lo que el autor sugiere usar la version GGUF en ese caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit | 3,06 B | no disponible | Apache 2.0 | safetensors MLX 8-bit | Requiere `--trust-remote-code`; solo Apple Silicon |
| K2-Horizon-4x0.9B-MoE-heretic (base) | 3,06 B | no disponible | Apache 2.0 | safetensors (fp) | Modelo original sin cuantizar; referencia de calidad |
| Variante GGUF del mismo modelo base | 3,06 B | no disponible | Apache 2.0 | GGUF | Compatible con llama.cpp, Ollama y LM Studio; no requiere trust-remote-code |

No se dispone de informacion sobre modelos comparables de otros autores con arquitectura y tamano equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La arquitectura `k2_horizon` no es nativa de mlx-lm: sin `--trust-remote-code` el modelo no carga, lo que excluye herramientas que no permiten ese flag.
- El proceso "heretic" implica una ablacion de rechazos; el modelo puede generar contenido que el modelo base rechazaria, con implicaciones eticas y de seguridad en produccion.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en casos multilingues o con contextos largos.
- Riesgo de alucinacion: no hay datos de evaluacion que permitan cuantificarlo; el smoke test muestra una respuesta de chat incompleta, lo que sugiere limitaciones en la generacion.
- El modelo es una cuantizacion 8 bits: aunque la concordancia top-1 es alta (0,955), puede degradarse en tareas mas complejas que las probadas.
- Solo es compatible con MLX (Apple Silicon); no es desplegable en CUDA, ROCm ni CPU convencional sin conversion.
- El repositorio no registra descargas ni likes, y no hay evidencia de validacion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo decensurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
