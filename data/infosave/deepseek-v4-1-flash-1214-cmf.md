# infosave/DeepSeek-V4.1-Flash-1214-cmf

## Resumen

DeepSeek-V4.1-Flash-1214-cmf es una cuantizacion en formato CMF (Cortiq Model Format) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario infosave. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 384 expertos enrutados mas un experto compartido, 6 expertos activos por token, y un mecanismo de memoria de n-gramas denominado Engram. La cuantizacion esta disenada para ejecutarse en cortiq, un motor de inferencia escrito en Rust sin dependencias de Python, con soporte para GPU via CUDA o Vulkan.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo o semiprofesional mediante tecnicas de cuantizacion agresiva (q4tp y q2tp-v2 con GPTQ) y gestion de expertos entre VRAM, RAM del host y disco. Se ofrecen variantes "code" que recortan el numero de expertos por capa (128 o 192 en lugar de 384) para reducir el tamano del archivo a ~212 GB, priorizando el rendimiento en tareas de codigo. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos enrutados + 1 compartido, 6 activos por token, memoria Engram de n-gramas) |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos por token en 40 capas (parametros exactos no disponibles) |
| Longitud de contexto | 32768 posiciones de cache por defecto (configurable via `CMF_DSV41_CTX`) |
| Tipos de cuantizacion | q4tp, q2tp-v2 (GPTQ: gate y up en q2tp, down en q4tp), tablas Engram en E2M1 con escalas E8M0 x64 |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | CMF (Cortiq Model Format), archivos unicos `.cmf` |
| Tamano de archivos | q4tp ~401 GB; q2tp ~304 GB; code-q4tp 211,6 GB; code-q2tp ~212 GB |
| Expertos por capa | 384 (archivos completos) o 128/192 (archivos code) |
| Pipeline | image-text-to-text |
| Libreria | cortiq |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados y un experto compartido, del que se activan 6 expertos por token en cada una de las 40 capas. Incorpora un mecanismo de memoria de n-gramas llamado Engram en las capas 1 y 14. En la cuantizacion CMF, las tablas Engram almacenan nibbles E2M1 bajo escalas E8M0 de DeepSeek multiplicadas por 64, lo que reduce su tamano de 203 GB a 104 GB con una similitud coseno por fila de 0,994 respecto al original.

La atencion, los routers, el experto compartido y la cabeza de salida se cuantizan en q4tp en todos los archivos. Los archivos "code" seleccionan los expertos mas usados por una mezcla de prompts de codigo (35 % codigo, 30 % paginas web, 15 % razonamiento, 10 % trazas de agente, 10 % texto general), elegidos por capa segun el peso del router. El recorte a 128 expertos conserva el 74 % del peso en codigo y el 55 % en texto general; el de 192 expertos conserva el 87 % y el 73 %. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo responde directamente por defecto; el modo de razonamiento se activa con `"enable_thinking": true`.
- Generacion de codigo: los archivos "code" estan optimizados para tareas de programacion; en pruebas con 10 tareas pequenas supera 6 (correccion de bugs, intervalos en Rust, orden topologico, JSON, pagina de juego en canvas).
- Entrada multimodal image-text-to-text segun el pipeline declarado.
- Soporte multilingue limitado a ingles, chino y ruso.
- Servidor compatible con endpoints `/v1/chat/completions`, `/v1/completions` y `/v1/models`, ademas de interfaz web.
- Decodificacion especulativa opcional mediante DSpark (`CMF_DSV41_SPEC=N`), desactivada por defecto cuando los expertos se transmiten desde RAM o disco.
- Gestion de expertos entre VRAM, RAM del host y archivo en disco, con fijacion configurable (`CMF_DSV41_PIN`, `CMF_GPU_VRAM_MB`).

## Casos de uso

- Generacion de codigo en produccion: los archivos code-q4tp y code-q2tp priorizan los expertos mas relevantes para programacion, lo que permite integrar el modelo en pipelines de asistencia a la escritura de codigo con un servidor local compatible con la API de OpenAI.
- Razonamiento multi-paso en local: el modo `enable_thinking` habilita cadenas de razonamiento para tareas de analisis y planificacion, ejecutandose integramente en GPU sin dependencias de Python.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o paginas escaneadas junto con texto.
- Atencion al cliente multilingue (en, zh, ru): el modelo cubre tres idiomas y puede gestionar conversaciones multi-turno con una ventana de 32768 posiciones.
- Evaluacion de modelos en entornos sin Python: cortiq es un binario Rust, lo que facilita el despliegue en contenedores minimos o sistemas con restricciones de dependencias.
- Investigacion sobre cuantizacion MoE: los archivos publicados permiten estudiar el impacto del recorte de expertos (128 vs 192 vs 384) en perplexity y calidad de tareas, con datos de referencia (wiki.test.raw 22,95; code 5,06).
- Despliegue en estaciones de trabajo con GPU de 48-96 GB: con RAM suficiente (~97 GB para los expertos de un archivo code), el modelo funciona a velocidades interactivas (60-66 tok/s en RTX PRO 6000).

## Benchmarks y rendimiento

Rendimiento medido con `dsv41-1214-code-q4tp.cmf` en RTX PRO 6000 Blackwell (96 GB VRAM, 176 GB RAM), decodificacion greedy, 256 tokens de una respuesta de codigo:

| Metrica | CUDA | Vulkan |
|---|---:|---:|
| Decodificacion (`cortiq run`) | 60,7 tok/s | 38,2 tok/s |
| Decodificacion (`cortiq serve`) | 64,5-66 tok/s | no disponible |
| Prompt de 512 tokens | 372 tok/s | 96 tok/s |
| Arranque (archivo en cache de pagina) | 9 s | 8 s |

Perplexity (8 ventanas de 512 tokens): wiki.test.raw 22,95; code 5,06. En 10 tareas pequenas verificadas supera 6; falla en nombres copiados (`TTLCate`), un nombre de tabla en SQL y aritmetica.

En A100 40 GB con 83 GB RAM, el 71 % de los expertos del archivo code cabe entre GPU y RAM; el resto se lee de disco en cada token, obteniendo 1,3 tok/s.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los archivos code requieren ~97 GB de expertos en total; los archivos completos requieren ~290 GB (q4tp) o ~193 GB (q2tp) de expertos.
- GPU de 96 GB (RTX PRO 6000 Blackwell): cualquier archivo code cabe casi por completo en la tarjeta.
- GPU de 48-80 GB: archivo code mas RAM del host suficiente para el resto de expertos (~97 GB en total).
- Archivos completos: GPU mas RAM >= ~300 GB (q4tp) o ~200 GB (q2tp), o varias GPU.
- A100 40 GB con 83 GB RAM: solo el 71 % de los expertos cabe entre GPU y RAM; rendimiento de 1,3 tok/s por lectura de disco.
- Opciones de despliegue: cortiq con `--features cuda` (CUDA) o sin esa flag (Vulkan/wgpu, requiere `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y `XDG_RUNTIME_DIR=/tmp` en Linux headless).
- Latencia y throughput: 60,7-66 tok/s en decodificacion CUDA con RTX PRO 6000; 372 tok/s de prompt con CUDA, 96 tok/s con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-cmf (esta ficha) | MoE 384+1 expertos, 6 activos/token (totales no disponibles) | 32768 | MIT | Hugging Face, formato CMF |
| DeepSeek-V4.1-Flash-1214 (base) | MoE 384+1 expertos, 6 activos/token (totales no disponibles) | no disponible | MIT | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos code con 128 expertos pierden rendimiento en nombres poco frecuentes y en idiomas distintos del ingles.
- En las pruebas de tareas pequenas, el modelo falla en nombres copiados (`TTLCate`), nombres de tabla en SQL y aritmetica.
- El rendimiento depende criticamente de donde residan los expertos: en GPU es gratuito, en RAM implica copia por PCIe y en disco supone lectura del archivo en cada token.
- `cortiq bench` usa un prompt sintetico cuyos expertos se agrupan; su decodificacion es un techo y no debe citarse como rendimiento real.
- Requiere cortiq con el PR 257 (tablas Engram en FP4) hasta la siguiente release.
- La longitud de contexto por defecto es de 32768 posiciones; valores mayores requieren configuracion manual via `CMF_DSV41_CTX` y VRAM adicional.
- El modelo solo soporta ingles, chino y ruso.
- La licencia MIT se hereda de los pesos originales; no se indican restricciones adicionales para uso comercial.
- El pipeline image-text-to-text no detalla que modalidades de imagen se soportan ni con que resolucion.
- No se dispone de datos sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/DeepSeek-V4.1-Flash-1214-cmf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio CMF / cortiq: https://github.com/infosave2007/cmf
- PR 257 (tablas Engram FP4): https://github.com/infosave2007/cmf/pull/257
