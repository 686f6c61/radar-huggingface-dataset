# koolara/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-Q6_K-Basalt

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-Q6_K-Basalt es un paquete de pesos en formato `.basalt` publicado por el usuario koolara el 1 de enero de 2027. Se trata de una conversion independiente (no oficial) del fine-tune Turbo Brilliance V2.0 NEO de DavidAU, basado a su vez en el modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) multimodal de 35 000 millones de parametros totales con 3 000 millones activos y una ventana de contexto de 1 048 576 tokens.

El paquete conserva los pesos cuantizados en Q6_K, incluye el proyector de vision en BF16 y anade un borrador de bloques DFlash2 de RadixArk para decodificacion especulativa. Es relevante porque demuestra una via de despliegue de un MoE multimodal de contexto de un millon de tokens en hardware de consumo con 8 GB de VRAM y 62 GB de RAM, a costa de depender de un runtime especifico (Basalt-Ampere) que no es compatible con llama.cpp ni con transformers.

La ficha describe las caracteristicas tecnicas conocidas del paquete y de sus modelos fuente; los datos no documentados en la informacion proporcionada se indican de forma explicita como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto), identificador de arquitectura `qwen4exp`; 40 capas principales, 256 expertos enrutados, 8 expertos activos |
| Parametros totales | 35 000 millones (35B) segun la denominacion del modelo |
| Parametros activos | 3 000 millones (3B) por token, segun la denominacion del modelo |
| Longitud de contexto | 1 048 576 tokens (1M) |
| Tipos de cuantizacion | Q6_K en los pesos enrutados y otras secciones; proyector de vision en BF16; borrador DFlash2 en el paquete |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y DFlash2 procedente de RadixArk, tambien Apache 2.0) |
| Formato de pesos | `.basalt` (paquete unico de 45 468 430 341 bytes, 42,346 GiB, 15 secciones); no es GGUF y no se carga con llama.cpp ni transformers; fuentes originales en GGUF (Q6_K, 2 ficheros de 29 548 509 664 y 14 080 315 584 bytes) y safetensors para el borrador DFlash2 |

Otros datos del paquete:

| Elemento | Detalle |
|---|---|
| Proyector de vision | BF16, 902 822 048 bytes |
| Borrador especulativo DFlash2 | 5 capas, bloques de 8 tokens, ventana deslizante 2048, capas objetivo 19/23/27/31/35, rango de selector 256, top-16; 421 022 208 bytes (0,392 GiB) |
| Capa next-n (MTP) | Omitida por el conversor; no presente en el paquete |
| Plantilla de chat | `davidau-chat-template.jinja`, 253 174 bytes (248 216 caracteres), con sistema `help` y modos Turbo Brilliance; debe pasarse con `--chat-template-file` |
| Runtime requerido | Basalt-Ampere v0.12.0-ampere.4 (Linux x86-64, NVIDIA Ampere sm_86) |
| Repositorio | 45,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El paquete envuelve un MoE multimodal denominado `qwen4exp` con 40 capas principales, 256 expertos enrutados y 8 expertos activos por token. La seccion de vision es un proyector BF16 extraido del `mmproj` de DavidAU. La capa 41 del GGUF original corresponde a la capa next-n (MTP) y es descartada por el conversor de Basalt-Ampere, por lo que la prediccion de tokens multiples no esta disponible en esta distribucion. La decodificacion especulativa se cubre con el borrador DFlash2, seleccionado automaticamente por el runtime y desactivable con `--spec 0`.

Sobre el entrenamiento del modelo fuente (numero de tokens, composicion del dataset, uso de RLHF o DPO, ajuste fino Turbo Brilliance) no hay informacion en la documentacion proporcionada, salvo que DavidAU es autor del fine-tune Turbo Brilliance V2.0 NEO y de su plantilla de chat con sistema de ayuda y modos de comportamiento. No se dispone de datos sobre la innovacion tecnica del preentrenamiento de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento de instrucciones, segun las etiquetas del repositorio (`reasoning`, `instruct`).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`, etiqueta `vision`).
- Llamada a herramientas y funciones (`tools`) y uso en modo agente (`agent`) segun las etiquetas declaradas.
- Conversacion multi-turno y rol (`conversational`, `roleplay`).
- Ventana de contexto de 1 048 576 tokens, con gestion de KV fuera de la VRAM.
- Decodificacion especulativa mediante el borrador DFlash2 integrado.
- Modos de comportamiento y menu `help` mediante la plantilla de chat de DavidAU, que requiere el parche de plantilla Jinja externa.
- Soporte multilingue: no disponible (el repositorio no declara idiomas).

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo admite hasta 1 048 576 tokens de contexto y entrada visual, por lo que puede procesar contratos, informes o manuales escaneados junto con su texto completo en una sola ventana.
- Agentes con uso de herramientas: las etiquetas `agent` y `tools` indican soporte de llamada a funciones, util en orquestadores que encadenan busqueda, ejecucion de codigo o consultas a API.
- Asistencia conversacional de dominio: con la plantilla de chat y los modos Turbo Brilliance se pueden definir personalidades o modos de ayuda para atencion al usuario en varios turnos.
- Razonamiento sobre tablas e imagenes de dashboards: la combinacion de vision y contexto largo permite extraer conclusiones de capturas de paneles y series de datos adjuntas.
- Generacion de codigo asistida con contexto de repositorio: la ventana de 1M tokens permite incluir muchos ficheros en el prompt para tareas de refactorizacion o revision.
- Despliegue en estaciones de trabajo modestas: con 8 GB de VRAM y 62 GB de RAM se puede servir el modelo cuantizado Q6_K con KV en memoria fijada, apto para entornos de laboratorio o prototipado local sin GPU de centro de datos.
- Experimentacion con decodificacion especulativa: el paquete permite medir el efecto de DFlash2 frente a la decodificacion sin borrador (`--spec 0`) en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion solo aporta datos de capacidad en un equipo concreto (RTX 3070 Laptop de 8 GB de VRAM, 62 GB de RAM, CUDA 13.5): con `--kv nvfp4 --kv-resident 131072` se alcanza el contexto de 1M tokens, mientras que con `--kv int8` la capacidad reportada fue de aproximadamente 786 176 tokens.

## Requisitos de hardware

- VRAM: el paquete completo ocupa 42,346 GiB en disco; en el equipo de prueba (RTX 3070 Laptop, 8 GB) se ejecuta con KV parcialmente residente (`--kv nvfp4 --kv-resident 131072`) y el resto en RAM fijada. No hay cifras oficiales de VRAM minima para contexto corto.
- RAM: 62 GB en la configuracion probada; el Qwen4 y el paquete NemoChonk no pueden cargarse simultaneamente en esa maquina.
- GPU recomendadas: NVIDIA Ampere `sm_86` (probado en RTX 3070 Laptop). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: si cabe en una RTX 3070 Laptop de 8 GB con 62 GB de RAM del sistema, segun la documentacion.
- Opciones de despliegue: exclusivamente Basalt-Ampere v0.12.0-ampere.4 (Linux x86-64); no es compatible con llama.cpp, Ollama, vLLM, TGI ni transformers.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: parche de plantilla Jinja externo del repositorio koolara/basalt-turbo-brilliance para que funcione `--chat-template-file` y el menu `help`; perfil de expertos `qwen4exp-40x256.prof`; opciones `--ple-io direct --vision dynamic`.

## Comparativa con modelos similares

| Aspecto | Este paquete (Q6_K `.basalt`) | DavidAU Qwen4-35B-A3B Turbo Brilliance V2.0 NEO GGUF | Qwen4-35B-A3B (base) |
|---|---|---|---|
| Formato | `.basalt`, 15 secciones | GGUF Q6_K en 2 ficheros | no disponible |
| Runtime | Basalt-Ampere | llama.cpp (formato GGUF) | transformers (presumible) |
| Contexto | 1 048 576 tokens | no disponible | no disponible |
| Vision | Proyector BF16 incluido | `mmproj` BF16 separado | no disponible |
| Decodificacion especulativa | DFlash2 integrado (5 capas, bloques de 8) | no disponible | no disponible |
| Capa MTP | omitida | presente en el GGUF (capa 41) | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |

Alternativas comparables en tarea y tamano: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete `.basalt` solo funciona con Basalt-Ampere; no puede cargarse con llama.cpp ni con transformers, lo que restringe la portabilidad frente al GGUF original.
- La conversion es independiente y no esta respaldada por DavidAU, Qwen, RadixArk ni los mantenedores de Basalt.
- La capa MTP se descarta, por lo que no hay prediccion next-n disponible.
- La plantilla de chat de 248 216 caracteres solo se activa aplicando un parche externo de Jinja; sin el, el servidor funciona pero el menu `help` y los modos Turbo Brilliance no se activan.
- El contexto de 1M tokens depende de la configuracion de KV (`--kv nvfp4`, `--kv-resident 131072`); con `--kv int8` la capacidad cae a unos 786 176 tokens.
- En el equipo de referencia el Qwen4 y el paquete NemoChonk no pueden cargarse a la vez.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible en la documentacion; debe evaluarse por separado en produccion.
- Idiomas soportados: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion y avisos (`NOTICE.md`, `LICENSE-DFlash2`) deben conservarse.
- El modelo no ha reportado descargas ni valoraciones en el momento de la ficha; no hay datos de calidad medidos.

## Enlaces

- Hugging Face: https://huggingface.co/koolara/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-Q6_K-Basalt
- Modelo base (fine-tune): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- GGUF NEO de DavidAU: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Repositorio con parches y scripts: https://github.com/koolara/basalt-turbo-brilliance
