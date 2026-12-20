# mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM

## Resumen

Qwen3.8-Flash-Next LiteRT-LM es una conversión a formato LiteRT-LM del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario mlboydaisuke. El artefacto consiste en un único archivo `Qwen3.8-Flash-Next-int4.litertlm` de 92,34 GB que empaqueta los pesos cuantizados a int4 junto con el tokenizador, pensado para ejecutarse con el runtime LiteRT-LM de Google AI Edge sobre GPU NVIDIA mediante WebGPU/Vulkan en Linux x86-64.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de una redistribución cuantizada de un modelo base de Qwen. Su interés técnico está en demostrar que un modelo de gran tamaño puede ejecutarse en un único archivo autocontenido con un runtime ligero, a cambio de restricciones severas: solo texto (el original acepta imagen y vídeo), contexto limitado a 2.048 tokens y requisitos de memoria muy altos (65.985 MiB de VRAM en pico y una tabla de embeddings N-gram de 26,24 GB leída en CPU).

El autor documenta una verificación funcional en GPU NVIDIA RTX PRO 6000 Blackwell Server Edition (97.887 MiB) bajo Ubuntu 24.04, con velocidades de decodificación de en torno a 48-51 tokens/s. No hay datos de benchmarks, ni de tool calling, ni de modo de razonamiento verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next; el artefacto es una cuantizacion LiteRT-LM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados, `max_num_tokens=2048`) |
| Tipos de cuantizacion | int4 (archivo `Qwen3.8-Flash-Next-int4.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo unico con tokenizador embebido |
| Tamano del repositorio | 92,3 GB |
| Backend de ejecucion | GPU via WebGPU sobre Vulkan (Linux x86-64) |
| Runtime requerido | `litert-lm-api-nightly` 0.21.0.dev20261213 |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Modalidad | solo texto (el modelo base acepta imagen y video) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-Flash-Next en la documentacion proporcionada: no se indican numero de capas, dimensiones de atencion, si es denso o MoE, ni detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Todo lo que se sabe del artefacto es que se trata de una cuantizacion a int4 del modelo base, empaquetada en un unico archivo LiteRT-LM con el tokenizador incluido.

El detalle tecnico mas destacable que si aparece es la presencia de una tabla de embeddings N-gram de 26,24 GB dentro del archivo, que el runtime lee en CPU en lugar de en GPU. Esto sugiere que el modelo base emplea algun mecanismo de embeddings N-gram (posiblemente para decodificacion especulativa o mejora de prediccion), aunque el autor no lo confirma ni lo describe. El prompt de chat utilizado en el ejemplo sigue el formato ChatML con etiquetas think vacias, lo que indica que el modelo base soporta modo de razonamiento, aunque el autor solo probo el bloque de pensamiento vacio.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con soporte de plantilla de prompt desactivable (`apply_prompt_template=False`).
- Generacion de codigo: el autor verifica la escritura de una funcion Python con docstring, validacion de argumentos y manejo de errores.
- Modo de razonamiento: el modelo base usa etiquetas think, pero el autor solo ejecuto el bloque vacio y no verifico respuestas con razonamiento activo.
- Tool calling / function calling: no probado por el autor; no disponible.
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Capacidades multilingues: no disponibles; solo se documentan respuestas en ingles.
- Vision y video: no soportadas en este artefacto (el modelo base si las admite).
- Muestreo configurable: `SamplerConfig` con `top_k` y `seed`; en el ejemplo se usa `top_k=1` (greedy).
- Streaming de decodificacion mediante `run_decode_stream()`.

## Casos de uso

- Prototipado de inferencia local en un unico archivo: el artefacto permite descargar un solo `.litertlm` y ejecutarlo con el runtime LiteRT-LM sin gestionar multiples shards ni configuraciones de tokenizador, util para entornos de investigacion controlados.
- Evaluacion de runtimes alternativos: sirve para comparar el rendimiento de LiteRT-LM sobre Vulkan frente a vLLM, llama.cpp o TGI en el mismo modelo base, midiendo prefill y decode en tokens/s.
- Asistente de codigo en estaciones de trabajo con GPU de gama alta: con 48-51 tokens/s de decodificacion en una RTX PRO 6000, es viable para generacion interactiva de funciones y scripts cortos, siempre que las peticiones quepan en 2.048 tokens.
- Generacion de respuestas cortas en pipelines internos: preguntas factuales, resumenes breves o clasificacion con salida acotada, donde la ventana de 2.048 tokens es suficiente.
- Banco de pruebas de cuantizacion int4: permite medir la degradacion de calidad de int4 frente al modelo base en tareas de codigo y conocimiento general, aunque sin benchmarks publicados por el autor.
- Despliegue en contenedores Linux x86-64 con GPU dedicada: el autor valida Ubuntu 24.04 con driver NVIDIA 595.112.x y manifiesto Vulkan (`nvidia_icd.json`), lo que facilita reproducir el entorno en infraestructura de servidor.
- Experimentacion con decodificacion especulativa basada en N-gram: la tabla de 26,24 GB sugiere un mecanismo de este tipo que podria estudiarse o sustituirse en variantes del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta mediciones de velocidad en una NVIDIA RTX PRO 6000 Blackwell Server Edition (97.887 MiB), con prompt de 1.024 tokens, 256 tokens nuevos y `max_num_tokens=2048`:

| Llamada | Prefill | Decode |
|---|---:|---:|
| Primera llamada tras la carga (3 lanzamientos) | 575-577 tokens/s | 48,5-49,0 tokens/s |
| Llamadas 2-4 (mediana de 3 lanzamientos) | 605 tokens/s | 51,3 tokens/s |

Tiempo de carga del archivo: 45,2 s a 52,5 s (46,7 s en la grabacion de terminal citada). En esa grabacion, la primera respuesta se genero a 45,4 tokens/s y la segunda (215 tokens) a 47,9 tokens/s.

## Requisitos de hardware

- VRAM estimada: 65.985 MiB en pico para una ejecucion de modelo completo, segun la medicion del autor en la RTX PRO 6000.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (97.887 MiB) es la unica verificada. No se probaron GPUs con menos memoria.
- GPU de consumo: no cabe en GPUs de consumo; el propio autor indica que no funciono en GPUs mas pequenas y que no se probaron Macs, Windows ni telefonos.
- Memoria host: la tabla de embeddings N-gram (26,24 GB del archivo) se lee en CPU. La maquina de la prueba tenia 147,9 GB de RAM disponible; el pico de memoria host no se registro.
- Almacenamiento: el archivo ocupa 92,34 GB y la cache de pesos que LiteRT-LM escribe en el primer arranque ocupa unos 67 GB adicionales (unos 160 GB en total si archivo y cache comparten carpeta).
- Runtime: `litert-lm-api-nightly` 0.21.0.dev20261213 sobre Python 3.11 o superior (probado con 3.12), backend GPU via WebGPU/Vulkan.
- Dependencias del sistema: manifiesto Vulkan de NVIDIA (`nvidia_icd.json`) y paquetes `libvulkan1 libegl1 libgl1 libgles2 libglvnd0`; validado en Ubuntu 24.04 con drivers 595.112.07 y 595.112.13.
- Multi-GPU: no probado.
- Linux aarch64 (Arm): no probado.
- Latencia y throughput: prefill de 575-605 tokens/s y decode de 48,5-51,3 tokens/s en la RTX PRO 6000; tiempo de carga de 45-52 s.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa: no hay benchmarks del modelo base ni del artefacto cuantizado, y no se documentan parametros totales ni activos. La comparativa se limita a aspectos de formato y despliegue.

| Modelo / artefacto | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next LiteRT-LM (este) | `.litertlm` int4, archivo unico | 2.048 tokens | qwen-community-1.0 | Hugging Face, runtime LiteRT-LM |
| Qwen/Qwen3.8-Flash-Next (base) | safetensors (no confirmado) | "far more" que 2.048 segun el autor | qwen-community-1.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | GGUF | no disponible | qwen-community-1.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Solo texto: el artefacto no procesa imagen ni video, a diferencia del modelo base.
- Contexto muy reducido: 2.048 tokens para prompt y respuesta combinados, frente a una ventana mucho mayor en el modelo original.
- Requisitos de hardware extremos: 65.985 MiB de VRAM en pico, 26,24 GB de tabla N-gram en CPU y unos 160 GB de disco entre archivo y cache. No cabe en GPU de consumo.
- Modo de razonamiento no verificado: solo se ejecuto el bloque think vacio; no hay evidencia de que las respuestas con razonamiento funcionen correctamente.
- Tool calling no probado.
- Multi-GPU no probado; Linux aarch64 no probado; Mac, Windows y telefonos no probados.
- Version unica de runtime: solo se verifico `litert-lm-api-nightly` 0.21.0.dev20261213; otras versiones pueden fallar.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de calidad ni de fidelidad factual.
- Sesgos: no documentados.
- Idiomas: no disponibles; solo se documentan respuestas en ingles.
- Licencia: qwen-community-1.0, etiquetada como `other` en Hugging Face. Es una licencia comunitaria con posibles restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de autor individual, no una publicacion oficial de Qwen.
- Errores conocidos de despliegue: fallo `NOT_FOUND` si `run.py` no se ejecuta en la carpeta del archivo; fallo de cache si el disco de `cache_dir` se llena; fallo de deteccion de GPU si falta el manifiesto Vulkan o los paquetes de Vulkan/EGL.
- El autor indica que la velocidad "sigue ajustandose", por lo que las cifras de rendimiento pueden variar entre versiones del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM
- Archivo de pesos: https://huggingface.co/mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM/blob/main/Qwen3.8-Flash-Next-int4.litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
