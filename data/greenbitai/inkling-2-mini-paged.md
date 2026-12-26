# GreenBitAI/Inkling-2-Mini-paged

## Resumen

Inkling-2-Mini-paged es una version empaquetada para `gbx_lm` del modelo Thinking Machines/Inkling-2-Mini, un modelo de mezcla de expertos (MoE) con arquitectura en bucle ("looped") de 26.400 millones de parametros totales y 3.400 millones activos. La desarrolla GreenBitAI a partir de los pesos oficiales de Thinking Machines y esta pensada para ejecutarse en Mac con Apple Silicon o en una NVIDIA DGX Spark, con paginacion de expertos desde disco cuando la memoria es escasa.

El problema que resuelve es el despliegue de un modelo MoE de mas de 26.000 millones de parametros en equipo de consumo o de escritorio con 32 GB de memoria o mas: el tronco (atencion, embeddings y cabeza de salida) se guarda en 8 bits en lugar de 16, mientras que los expertos enrutados se mantienen exactamente como fueron publicados en NVFP4 y MXFP8, sin recuantizar. Incluye ademas la torre de vision y el cabezal de draft (MTP) originales, lo que habilita tareas image-text-to-text y decodificacion especulativa.

Es relevante porque muestra una via practica para ejecutar un MoE multimodal de gran tamano con paging en memoria unificada (Apple Silicon) o en hardware Blackwell de escritorio (DGX Spark), con una penalizacion de calidad medida y acotada respecto al checkpoint oficial: la prediccion del siguiente token coincide con la del modelo oficial aproximadamente el 98 % de las veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con arquitectura en bucle ("looped MoE") |
| Parametros totales | 26.400 millones (segun model card) |
| Parametros activos | 3.400 millones |
| Longitud de contexto | Hasta 38.800 tokens en Mac de 64 GB o mas (prompts); no se especifica el maximo declarado por el modelo |
| Tipos de cuantizacion | Tronco en 8 bits; expertos enrutados en NVFP4 y MXFP8 (formato original); torre de vision y cabezal MTP sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `mtp.safetensors`, `visual.safetensors`) y `experts.bin` para los expertos enrutados |

Datos adicionales del paquete: tamano total de 17,43 GiB (`model.safetensors` 1,63 GiB, `experts.bin` 14,60 GiB, `mtp.safetensors` 0,59 GiB, `visual.safetensors` 0,59 GiB), repositorio de 18,7 GB, libreria `gbx-lm`, pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

Se trata de un MoE con estructura en bucle: el modelo repite bloques de expertos y atencion en un ciclo en lugar de apilar capas independientes, lo que permite 26.400 millones de parametros totales con solo 3.400 millones activos por token. GreenBitAI no reentrena el modelo: toma los pesos oficiales de `thinkingmachines/Inkling-2-Mini`, conserva los expertos enrutados en su formato publicado (NVFP4 y MXFP8) y unicamente comprime a 8 bits el tronco (atencion, embedding y cabeza de salida), que pasa de 3,00 GiB a 1,63 GiB.

La validacion de esa compresion se hizo comparando, sobre 14 textos y 3.421 posiciones de token, la deriva de las predicciones del siguiente token de esta version frente al modelo oficial, y comparandola con la deriva natural del propio modelo oficial al cambiar el tamano de los fragmentos de procesado. La version paged se desvia 1,24 veces respecto a esa referencia; una conversion alternativa con tronco de 8 bits y expertos de 4 bits en las cuatro ultimas capas se desvia 1,66 veces. Ambas coinciden con el oficial en la eleccion del siguiente token aproximadamente el 98 % de las veces. No hay informacion disponible sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirrondo, con soporte de etiquetas think segun el modelo base.
- Comprension de imagenes (image-text-to-text) mediante torre de vision propia, que se carga solo cuando llega la primera imagen.
- Decodificacion especulativa mediante el cabezal de draft (MTP) incluido en `mtp.safetensors`, activado por defecto.
- Inferencia con expertos paginados desde disco: el modelo llena la memoria disponible y lee el resto bajo demanda.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`), incluido entrada de imagenes en formato `image_url` con base64 inline.
- Modo linea de comandos con `gbx_lm generate`, con soporte de `--images` y `--prompt`.
- Capacidades de tool calling, function calling y agentes multi-paso: no confirmadas en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo de 26.400 millones de parametros con vision en un Mac de 64 GB o mas, con prompts de hasta 38.800 tokens, para consultas sobre documentos e imagenes sin salir del equipo.
- Analisis de imagenes en escritorio: pregunta-respuesta sobre capturas, fotografias o diagramas enviando las imagenes como `image_url` en base64 al endpoint compatible con OpenAI.
- Prototipado de aplicaciones conversacionales: el servidor expone `/v1/chat/completions`, de modo que un cliente existente de OpenAI puede apuntar a `http://127.0.0.1:11688` sin cambiar el codigo.
- Servidor de inferencia en red local: por defecto el binario publica en el puerto 11688 en todas las interfaces, lo que permite compartir el modelo con otros equipos; `--host 127.0.0.1` lo restringe a localhost.
- Despliegue en NVIDIA DGX Spark: en esta maquina de 128 GB el modelo se mantiene entero en memoria, sin paginacion, con CUDA 13 en un binario arm64 autocontenido.
- Ejecucion en Mac de 32 GB con paginacion: sirve para sesiones largas limitando la memoria a unos 26 GiB mientras los expertos se leen desde disco.
- Generacion por lotes desde linea de comandos: `gbx_lm generate` con `--images` y `--max-tokens` para tareas de analisis de imagenes repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento disponibles son de fidelidad respecto al modelo oficial: sobre 14 textos y 3.421 posiciones de token, esta version se desvia 1,24 veces mas que la variacion natural del oficial por cambio de tamano de fragmento, y coincide con el oficial en el siguiente token aproximadamente el 98 % de las veces. En memoria, en Mac de 64 GB o mas alcanza 24,5 GiB de pico con el cabezal de draft activo y 22,8 GiB con el desactivado.

## Requisitos de hardware

- Mac: macOS 15.0 o posterior, Apple Silicon arm64 (no hay build para Intel), 32 GB de memoria o mas. Con 64 GB o mas el modelo cabe entero (24,5 GiB de pico con draft, 22,8 GiB sin el) y admite prompts de hasta 38.800 tokens; la torre de vision suma 0,6 GiB al llegar una imagen. Con 32 GB los expertos se paginan y el uso puede llegar a 26 GiB en conversaciones largas.
- Linux: unicamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o posterior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13; no se necesita toolkit de CUDA. En DGX Spark (128 GB) el modelo cabe entero.
- No se indica compatibilidad con GPUs de consumo como RTX 4090 ni con A100 o H100; otras maquinas Linux no estan soportadas todavia.
- Despliegue: el runtime es `gbx_lm` (v0.8.7 o posterior), un binario firmado y notarizado que no requiere Python ni `pip install`. Los contenedores no son legibles por `mlx-lm`. El binario se descarga desde los releases de GitHub de GreenBitAI/gbx-lm.
- Variables de entorno: `GBX_PAGING=off` fuerza a mantener los expertos en memoria; `HF_HOME` redirige la cache de pesos y `HF_TOKEN` evita los limites de descarga anonima del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-paged (este) | 26,4B totales / 3,4B activos | hasta 38.800 tokens en Mac de 64 GB (no declarado) | Apache-2.0 | `gbx_lm` en Mac Apple Silicon y DGX Spark |
| thinkingmachines/Inkling-2-Mini (oficial) | 26,4B totales / 3,4B activos | no disponible | no disponible | Hugging Face, checkpoint en 16 bits con expertos NVFP4/MXFP8 |
| Conversion de omlx de este modelo | 26,4B totales / 3,4B activos | no disponible | no disponible | tronco 8 bits + expertos 4 bits en las 4 ultimas capas |

La diferencia medible entre las tres versiones es de fidelidad: la conversion de omlx se desvia 1,66 veces respecto a la referencia de fragmentacion frente a 1,24 veces de este paquete. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo conversacional multimodal conviene evaluar sesgos antes de uso productivo.
- Riesgo de alucinacion: no se documenta; como en cualquier modelo generativo, las salidas deben validarse.
- La cuantizacion a 8 bits del tronco introduce una deriva medible respecto al modelo oficial (1,24 veces la variacion natural por fragmentacion), con coincidencia del 98 % en el siguiente token.
- Restriccion de plataforma: solo funciona con `gbx_lm` en Apple Silicon (macOS 15 o posterior) y en NVIDIA DGX Spark. No hay build Intel ni soporte para otras maquinas Linux, A100, H100 o GPUs de consumo.
- La longitud de contexto de 38.800 tokens se indica como limite de prompts en Mac de 64 GB o mas; no se especifica el contexto maximo declarado del modelo.
- El servidor escucha por defecto en todas las interfaces de red en el puerto 11688; en entornos compartidos conviene usar `--host 127.0.0.1`.
- El servidor no descarga imagenes de la web: las imagenes deben enviarse inline como data URL base64.
- Memoria: en Mac de 32 GB se depende de la paginacion desde disco, con impacto en latencia no cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base; no se detallan restricciones adicionales del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Inkling-2-Mini-paged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Releases del binario gbx-lm: https://github.com/GreenBitAI/gbx-lm/releases/latest
