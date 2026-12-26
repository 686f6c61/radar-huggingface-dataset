# GreenBitAI/GLM-5.3-Flash-4bit-paged

## Resumen

GLM-5.3-Flash-4bit-paged es una build cuantizada a 4 bits con paginacion de expertos del modelo GLM-5.3-Flash, publicada por GreenBitAI a partir del checkpoint `pipenetwork/GLM-5.3-Flash-MLX-4bit`. Se trata de un transformer de tipo mixture-of-experts (MoE) con capacidad multimodal de entrada (image-text-to-text), pensado para ejecutarse en Apple Silicon mediante la libreria propietaria `gbx_lm` y, en Linux, exclusivamente en NVIDIA DGX Spark (GB10).

La particularidad de esta build es que separa los pesos residentes de los expertos enrutados en contenedores distintos: `model.safetensors` (5,89 GiB) contiene los pesos residentes, `experts.bin` (159,47 GiB) contiene los expertos enrutados y `mtp/` (3,90 GiB) alberga una cabeza draft (decodificacion especulativa) desactivada por defecto. El total del repositorio es de 169,27 GiB. La carga de expertos se decide en tiempo de ejecucion segun la memoria disponible de la maquina: lo que cabe se mantiene residuo y lo que no se transmite desde el SSD.

Es relevante porque permite ejecutar un modelo MoE de gran tamano en hardware de memoria limitada (desde unos 48 GB en Mac, o 128 GB en un DGX Spark donde el modelo no cabe completo) sin convertir los pesos a un formato de menor precision: la cuantizacion a 4 bits, el tokenizador, la plantilla de chat y la licencia del build original no se modifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con capacidad multimodal de entrada; 42 capas segun la verificacion de build |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado y no se debe inferir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantizacion heredada de `pipenetwork/GLM-5.3-Flash-MLX-4bit`) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors para pesos residentes; contenedores propietarios (`experts.bin` y `mtp/`) no legibles por `mlx-lm`; ejecucion mediante binario `gbx_lm` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos: cada token se enruta a unos pocos expertos. En esta build, los pesos residentes se almacenan en `model.safetensors` (5,89 GiB) y los expertos enrutados en `experts.bin` (159,47 GiB), un contenedor disenado para paginacion bajo demanda (*expert paging*). La build incluye ademas una cabeza draft en `mtp/` (3,90 GiB), desactivada por defecto y activable con la variable de entorno `GBX_GLM53_MTP=on`, que habilita decodificacion especulativa. La verificacion de build reporta equivalencia exacta capa por capa frente a la version residente: 42 capas x 2 muestreos, con un pico de 60,93 GiB para esa prueba.

No se proporciona en la informacion disponible el numero de parametros del modelo, el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion a 4 bits procede del checkpoint base de pipenetwork y GreenBitAI no la modifica; lo que anade es la separacion de pesos en contenedores y el binario de ejecucion `gbx_lm`.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes de entrada combinada con texto: se envian como partes `image_url` de la API compatible con OpenAI, con la imagen en linea como URL `data:` base64; el servidor no descarga imagenes de la web.
- Razonamiento extendido, segun la referencia de la model card a un "reasoning" previo a la respuesta y a la recomendacion de dejar `--max-tokens` amplio.
- Decodificacion especulativa mediante la cabeza draft `mtp/` (desactivada por defecto, se activa con `GBX_GLM53_MTP=on`).
- Soporte de API compatible con OpenAI (`/v1/chat/completions`) y de modo CLI (`gbx_lm generate` y `gbx_lm chat`).
- Capacidad multilingue limitada a ingles y chino.
- No se menciona soporte de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Analisis local de imagenes en Mac: para tareas de descripcion o preguntas sobre imagenes enviadas en base64 al endpoint `/v1/chat/completions`, sin salida de datos a servicios externos.
- Asistente de chat en estacion de trabajo Apple Silicon: con 48 GB o mas de memoria, `gbx_lm` streaming sirve un chat interactivo (`gbx_lm chat`) explotando el espacio en disco disponible.
- Procesamiento por lotes en DGX Spark: en una maquina de 128 GB donde el modelo no cabe, los expertos se paginan desde el SSD y permiten ejecutar el modelo en un nodo Linux arm64 dedicado.
- Sustitucion de endpoint compatible con OpenAI: el servidor por defecto expone la API en el puerto 11688, por lo que puede conectarse a clientes y librerias ya existentes sin cambios de protocolo.
- Investigacion de decodificacion especulativa: activando `GBX_GLM53_MTP=on` se puede medir el impacto de la cabeza draft en latencia sobre hardware concreto.
- Inferencia con control de memoria explicito: la variable `GBX_PAGING=off` fuerza los expertos residentes, util para comparar y validar el rendimiento cuando el modelo cabe completo.
- Evaluacion de modelos MoE cuantizados a 4 bits en entornos no CUDA: permite experimentar con un MoE grande en Apple Silicon sin infraestructura de servidores GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion de verificacion es la equivalencia numerica de la paginacion: 42 capas x 2 muestreos exactos, con un pico de 60,93 GiB para esa prueba. En un Mac Studio de 512 GB con margen, el modelo estabiliza unos 172 GB residentes. Para maquinas de 48 GB o mas, el rendimiento depende de la distancia entre la memoria disponible y el tamano de los expertos, y de la velocidad del disco; el autor no proporciona cifras de throughput o latencia estimadas.

## Requisitos de hardware

- Memoria minima estimada: unos 48 GB o mas segun el autor, si bien en ese caso el modelo transmite expertos desde el SSD y el rendimiento sera menor.
- Mac: macOS 15.0 o posterior, chip Apple Silicon (arm64); no hay build para Intel.
- Mac Studio de 512 GB con margen: unos 172 GB residentes.
- Linux: exclusivamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o posterior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13, `gbx_lm` v0.8.1 o posterior. En un DGX Spark de 128 GB el modelo no cabe y los expertos se paginan desde SSD.
- No se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: unicamente mediante el binario `gbx_lm` (sin `pip install`). Los contenedores de esta build no los lee `mlx-lm`; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- La decodificacion especulativa se activa con `GBX_GLM53_MTP=on`; la paginacion se desactiva con `GBX_PAGING=off`.
- El binario sirve la API por defecto en el puerto 11688; `--host 127.0.0.1` restringe el acceso a localhost.
- Latencia y throughput: no disponibles. El propio autor señala que la espera depende del SSD y de cuanta parte de los expertos quepa en memoria, y que no ha medido este efecto para distintos tamanos de maquina.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| GLM-5.3-Flash-4bit-paged (este) | Build paginada de expertos | no disponible | no disponible | no disponible (sin benchmarks publicados) | MIT |
| pipenetwork/GLM-5.3-Flash-MLX-4bit | Modelo base (build MLX 4 bits sin paginar) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

El checkpoint base es el unico comparable documentado evaluado, ya que esta build conserva su cuantizacion, tokenizador, plantilla de chat y licencia; difiere en la separacion de expertos en contenedores, la ejecucion con `gbx_lm` en lugar de `mlx-lm` y la disponible cabeza draft. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El rendimiento en paginacion depende del SSD y de la memoria disponible. En maquinas cercanas al minimo de 48 GB la espera por lectura de expertos puede ser frecuente, y no se ofrecen cifras de throughput.
- Hardware muy restringido: no funciona en Linux fuera de NVIDIA DGX Spark (GB10), no hay build Intel para Mac y no se menciona soporte en GPUs CUDA convencionales. El despliegue exige `gbx_lm` (v0.8.1 o posterior en Linux), no una libreria estandar de Python.
- Los contenedores de pesos (`experts.bin`, formato propietario) no son legibles por `mlx-lm` ni por formatos estandar como GGUF; esto limita la portabilidad y las herramientas de inspeccion.
- Idiomas limitados a ingles y chino; no se menciona soporte de castellano.
- El servidor no descarga imagenes de la web: las imagenes deben enviarse como base64 en linea.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia MIT para el modelo base y la build; no obstante, el binario `gbx_lm` es un ejecutable firmado de codigo cerrado ("single signed binary"), lo que puede condicionar el uso en tu entorno de produccion.
- El numero de descargas del repositorio es 79 y la model card recomienda `--max-tokens` generoso porque el modelo incluye razonamiento previo a la respuesta (por defecto 100 en `generate` y 256 en `chat`).
- La model card menciona etiquetas think del modelo en su comportamiento de razonamiento; no se documenta un modo de activacion o desactivacion de estas.
- Aviso de build: al actualizar `gbx_lm` en Mac puede aparecer `Killed: 9` si quedan archivos de la version anterior en el directorio de descompresion; se debe borrar `~/.libra/cache/onefile/gbx_lm` antes de instalar.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/GLM-5.3-Flash-4bit-paged
- Modelo base: https://huggingface.co/pipenetwork/GLM-5.3-Flash-MLX-4bit
- Repositorio y binario `gbx_lm`: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Descarga directa macOS: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Descarga directa Linux arm64: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
