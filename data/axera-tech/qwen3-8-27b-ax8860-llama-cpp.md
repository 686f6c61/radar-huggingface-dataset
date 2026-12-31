# AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp es una cuantizacion en formato GGUF MXFP4 de Qwen3.8-27B, publicada por AXERA-TECH y optimizada para ejecutarse sobre la NPU AX8860 / AX8860P usando `llama.cpp` con el backend `ggml-axera`. El modelo base pertenece a la familia Qwen3.8 de Alibaba y esta preparado para un pipeline image-text-to-text, es decir, acepta tanto texto como imagenes como entrada.

El paquete aporta dos innovaciones concretas sobre el modelo base: una cuantizacion MXFP4 de 4 bits con pesos completos de 1.924.404.480 parametros almacenados en un repositorio de 23,7 GB, y la activacion por defecto de DFlash2, un esquema de decodificacion especulativa por difusion en bloques que, segun las mediciones del autor, multiplica el throughput de 14,1 tokens/s en decodificacion plana hasta 58,8-92,2 tokens/s segun la tarea (hasta 6,5 veces) en un solo flujo.

Su relevancia actual es practica: demuestra que un modelo de ~27B puede servirse con hasta 262.144 tokens de contexto, cache KV en FP8, KV paginado unificado (`-kvu`) con cache de prefijos LCP/RAM multiusuario y concurrencia de 2 a 8 vias, alcanzando un agregado de hasta 349,5 tokens/s en NPU, todo con servidor compatible con OpenAI y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8 (modelo base Qwen/Qwen3.8-27B); backend de inferencia `ggml-axera` sobre `llama.cpp` |
| Parametros totales | 27B (según denominacion del modelo base); 1.924.404.480 parametros reportados en los metadatos del Hub para los pesos del repositorio |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (256K); por defecto 32.768 en el servidor OpenAI-compatible; 128K en modo agente/MCP de un usuario |
| Tipos de cuantizacion | MXFP4 (GGUF); cache KV en FP8 |
| Idiomas soportados | Chino (zh) e ingles (en) segun los tags de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.8-27B base (relacion `quantized` respecto a Qwen/Qwen3.8-27B) a MXFP4, un formato de coma flotante microscaling de 4 bits. El repositorio se publica para el stack `llama.cpp` con el backend `ggml-axera` y la libreria de ejecucion correspondiente a la NPU AX8860 / AX8860P, sobre SDK recomendado V0.9.0+ (minimo V0.5.1+). No se aporta informacion sobre la arquitectura interna del Qwen3.8-27B, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo.

La innovacion tecnica diferencial es la decodificacion especulativa DFlash2, un metodo de difusion en bloques (`block_size=8`, `--spec-draft-n-max 7`) activado por defecto, con rutas de kernel especificas para verificar lotes de 1x8, 2x8, 4x8 y 8x8 (`verify_*`, `draft_*`, `lm_head.verify*.argmax`). El paquete incluye ademas KV paginado unificado (`-kvu`), cache de prefijos LCP/RAM multiusuario, cache de prompt con ahorro de 16-18 ms por cada 186 MiB, y una ruta multimodal (`vit3072`) para el procesado de imagenes. Existe un modo de razonamiento que el autor deja desactivado por defecto (`--reasoning off`) y que puede activarse con `REASONING=auto`.

## Capacidades

- Generacion de texto y conversacion multiturno en chino e ingles.
- Razonamiento matematico y derivaciones paso a paso (la carga de trabajo "maclaurin" es la de mayor aceleracion medida, 92,2 tokens/s con DFlash2).
- Generacion de codigo con distintas estrategias de muestreo y tareas de codigo como generacion de Fibonacci.
- Traduccion china-ingles.
- Generacion de documentos estructurados: tablas Markdown y SVG animado.
- Entrada de imagenes (pipeline image-text-to-text) con codificador de vision `vit3072`; soporta peticiones concurrentes con 4 imagenes simultaneas sin errores de reconocimiento segun el autor.
- Servidor compatible con la API de OpenAI (`sh run.sh -s <puerto>`), utilizable con clientes y frameworks estandar.
- Concurrencia de 2 a 8 vias con KV paginado unificado y cache de prefijos multiusuario (LCP/RAM).
- Modo de razonamiento opcional (`REASONING=auto`) y modo de chat por linea de comandos (`sh run.sh -c`).
- Decodificacion especulativa DFlash2 activada por defecto, con posibilidad de desactivarla (`DFLASH=0`).

## Casos de uso

- Generacion de codigo asistida en produccion: el modelo alcanza 58,8 tokens/s en un flujo con decodificacion especulativa (frente a 14,1 tokens/s sin ella) y 74,8 tokens/s por usuario y 75,3 tokens/s agregados en la tarea de Fibonacci de 128 tokens. Su expositivo OpenAI-compatible permite integrarlo en un IDE o pipeline de CI/CD sin adaptadores propios.
- Traduccion tecnica chino-ingles: es la segunda carga con mayor rendimiento (61,5 tokens/s, 4,36x sobre decodificacion plana) y el modelo declara soporte explicito para ambos idiomas.
- Servicio de atencion al cliente multiusuario: con `NP=8`, contexto de 262.144 tokens y KV paginado unificado (`-c 262144 -kvu`), el modelo logra 142,8 tokens/s agregados en cargas mixtas y 80,5-84,4 tokens/s agregados sin decodificacion especulativa, unos 10,3-10,5 tokens/s por usuario.
- Analisis de imagenes en lote: el modo multimodal con concurrencia `NP=4` procesa cuatro imagenes simultaneamente con un throughput end-to-end de 48,7 tokens/s y 0 errores de reconocimiento segun las pruebas del autor, adecuado para clasificacion o descripcion de documentos escaneados.
- Agente de codigo con contexto largo: la configuracion `CTX=131072 sh run.sh -s 8080` esta documentada especificamente para agentes de un usuario y servidores MCP, con cache de prefijos LCP/RAM que reduce el coste de repetidas instrucciones de sistema.
- Generacion de documentacion tecnica y tablas: el modelo produce tablas Markdown a 47,2 tokens/s (3,35x) y SVG animado a 68,7 tokens/s (4,87x), util para generadores de diagramas y documentacion programatica.
- Razonamiento matematico demostrativo: las derivaciones tipo Maclaurin alcanzan 92,2 tokens/s en un solo flujo (6,53x), siendo el escenario donde la decodificacion especulativa rinde mas.
- Procesado por lotes en prefill: con 1.326,7 tokens/s para prompts de 4K y 1.263 tokens/s para prompts de 12K-16K, el modelo es viable para tareas de resumen y analisis de documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles son mediciones de inferencia del autor sobre AX8860 / AX8860P con SDK V0.9.0+ (commits `03c686b01` / `6982c85`). Tabla por contenido, un solo flujo (`-np 1`), hasta 256 tokens, decodificacion voraz salvo indicacion, con razonamiento desactivado:

| Carga | Decodificacion plana (tok/s) | DFlash2 (tok/s) | Aceleracion |
|---|---:|---:|---:|
| Codigo (`1_code`) | 14,1 | 58,8 | 4,17x |
| Traduccion chino-ingles (`2_translate`) | 14,1 | 61,5 | 4,36x |
| Tabla Markdown (`3_table`) | 14,1 | 47,2 | 3,35x |
| Matematicas (`4_math`) | 14,1 | 55,9 | 3,96x |
| Ensayo chino, voraz (`5_zh_essay`) | 14,1 | 20,5 | 1,45x |
| Historia en ingles (`6_en_story`) | 14,1 | 32,8 | 2,33x |
| Codigo con muestreo recomendado (`7_code_rec`) | 14,1 | 39,1 | 2,77x |
| Ensayo chino con muestreo recomendado (`8_zh_essay_rec`) | 14,1 | 16,1 | 1,14x |
| SVG animado (`svg_pelican`) | 14,1 | 68,7 | 4,87x |
| Derivacion de Maclaurin (`maclaurin`) | 14,1 | 92,2 | 6,53x |

Concurrencia con DFlash2 (`block_size=8`, `--spec-draft-n-max 7`, `-c 262144 -kvu`):

| N | Carga | Por usuario (tok/s) | Agregado (tok/s) | End-to-end (tok/s) |
|---:|---|---:|---:|---:|
| 1 | Codigo Fibonacci, 128 tokens | 74,8 | 75,3 | 62,9 |
| 2 | Codigo Fibonacci, 128 tokens por via | 60,7 | 122,3 | 104,0 |
| 4 | Maclaurin, 256 tokens por via | 66,5 | 267,1 | 224,2 |
| 4 | Codigo Fibonacci, 128 tokens por via | 45,1-52,3 | 181,9-210,6 | 150,4-172,3 |
| 4 | Carga mixta (zh/en/codigo/mates), 256 tokens por via | 38,7 | 93,6 | 88,2 |
| 8 | Maclaurin, 256 tokens por via | 45,4 | 349,5 | 289,2 |
| 8 | Codigo Fibonacci, 128 tokens por via | 31,3-35,8 | 252,1-254,9 | 205,7-213,7 |
| 8 | Carga mixta, 256 tokens por via | 28,4 | 142,8 | 133,4 |
| 4 | 2 imagenes + 2 textos, 128 tokens por via | No disponible | No disponible | 57,6 |
| 4 | 4 imagenes, 128 tokens por via | No disponible | No disponible | 48,7 |

Concurrencia sin decodificacion especulativa (`NP=8`, `DFLASH=0`, 64 capas, `batch_decode_b8_dyn`, voraz, 128 tokens por via): `N=1` 13,9 por usuario y 14,0 agregado; `N=2` 13,6 y 27,4; `N=4` 12,4 y 49,8; `N=8` 10,3-10,5 por usuario y 80,5-84,4 agregado.

Prefill de contexto largo y memoria: 1.326,7 tokens/s con prompt de 4K; 1.263 tokens/s con prompts de 12K-16K; guardado de cache de prompt de 186 MiB en 16-18 ms; contextos de hasta 262.144 tokens con `NP=4..8 -c 262144 -kvu` consumen aproximadamente 26,7-27,9 GiB de CMM en pico.

## Requisitos de hardware

- Plataforma objetivo: NPU AXERA AX8860 o AX8860P. No se documenta ejecucion en GPU estandar con este paquete; el repositorio esta orientado a `ggml-axera`.
- Memoria: con contexto completo de 262.144 tokens y `NP=4..8` se miden 26,7-27,9 GiB de CMM en pico; por tanto se requiere un dispositivo con al menos ~28 GiB de memoria utilizable para el caso maximo.
- Contexto por defecto del servidor: CTX=32768, lo que reduce sensiblemente el consumo frente al caso de 256K.
- Tamano del repositorio: 23,7 GB de pesos en GGUF MXFP4.
- Opciones de despliegue documentadas: `run.sh` para generacion puntual, modo chat (`-c`), servidor compatible con OpenAI (`-s <puerto>`), variable `CTX` para contexto, `NP` para concurrencia, `DFLASH=0` para desactivar la decodificacion especulativa y `REASONING=auto` para activar el razonamiento.
- Versiones de software: `llama.cpp` con backend `ggml-axera`, SDK recomendado V0.9.0+, minimo V0.5.1+; commits de referencia `03c686b01` y `6982c85`.
- No cabe en GPU de consumo (RTX 4090, etc.) porque no hay soporte CUDA documentado para esta distribucion; el GGUF MXFP4 podria en principio cargarse en `llama.cpp` sobre otra plataforma, pero no se aportan mediciones al respecto.
- Latencia: no se publican latencias por token en milisegundos; a partir de los throughputs, 14,1 tokens/s implican aproximadamente 71 ms por token en decodificacion plana y 92,2 tokens/s implican aproximadamente 10,8 ms por token en el mejor caso con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B en AX8860 (este paquete, MXFP4) | 27B | Hasta 262.144 | 14,0-14,1 tok/s plana; hasta 92,2 tok/s con DFlash2; 349,5 tok/s agregados con `NP=8` | Apache 2.0 | Hugging Face, 11.356 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible en esta fuente | No disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 27B | Depende de la configuracion de `llama.cpp` | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |
| Otros modelos de ~27B con soporte multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion solido de esta fuente es el propio modelo base, que no aporta cifras publicadas en la informacion disponible; no se han encontrado datos de alternativas equivalentes en la documentacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano no esta medido. Las pruebas del autor muestran, ademas, una aceleracion mucho menor en chino (1,14-1,45x) que en codigo, matematicas o traduccion, lo que sugiere que la decodificacion especulativa es menos efectiva en generacion libre en chino.
- Dependencia de hardware y software propietarios: el paquete esta atado al backend `ggml-axera` y a los SDK V0.5.1+ (recomendado V0.9.0+); las cifras de rendimiento solo son validas en AX8860/AX8860P y en los commits concretos `03c686b01` / `6982c85`.
- Las mediciones se realizaron con el razonamiento desactivado (`--reasoning off`); activarlo mediante `REASONING=auto` previsiblemente reduce el throughput y anula parte del beneficio de la decodificacion especulativa, pero no se aportan cifras.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion, ni datos de sesgo.
- Diversidad del muestreo: la propia model card muestra que con muestreo recomendado el rendimiento cae (codigo de 58,8 a 39,1 tokens/s; ensayo chino de 20,5 a 16,1 tokens/s), por lo que los mejores numeros corresponden a decodificacion voraz.
- Aviso sobre los parametros: los metadatos del Hub reportan 1.924.404.480 parametros mientras el nombre del modelo indica 27B; no se explica la discrepancia, por lo que conviene no usar la cifra de metadatos como recuento real de parametros.
- Consumo de memoria: el caso de contexto maximo (262.144 tokens) con concurrencia 4-8 exige aproximadamente 26,7-27,9 GiB de CMM, lo que limita el despliegue a dispositivos con esa memoria disponible.
- Algunos datos de la model card estan truncados en la fuente original (por ejemplo, la seccion de inicio rapido se corta tras la variable `REASONING`), por lo que pueden faltar instrucciones de despliegue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo de uso, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B eslabon por eslabon.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio `llama.cpp`: no se proporciona enlace directo en la informacion disponible
- Articulo o paper sobre DFlash2: no disponible
- Demo o documentacion adicional del SDK AXERA: no disponible
