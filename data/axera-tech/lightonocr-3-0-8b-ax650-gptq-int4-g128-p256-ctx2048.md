# AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048

## Resumen

LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048 es la version cuantizada y adaptada para el hardware AX650 de AXERA-TECH del modelo LightOnOCR-3-0.8B, desarrollado originalmente por LightOn (lightonai). Se trata de un modelo de vision-lenguaje especializado en OCR de extremo a extremo y comprension de documentos, construido sobre la arquitectura Qwen3.5 VL con 24 capas de atencion hibrida (intervalo de atencion completa de 4). El modelo es capaz de convertir documentos, tablas, facturas, formularios, formulas matematicas, maquetacion multicolumna y graficos directamente en contenido estructurado Markdown o HTML, ademas de generar etiquetas de clase y coordenadas de cajas delimitadoras de los elementos de la pagina.

Esta version concreta ha sido optimizada por AXERA-TECH para ejecutarse en los chips de la serie AX650 (AX650N, AX650A, AX8850), con soporte para backend en chip y backend AXCL PCIe. Incorpora cuantizacion GPTQ Int4 con tamano de grupo 128, tamano de bloque de prefill de 256 y una longitud maxima de contexto de 2048 tokens. El modelo base tiene 0.8 mil millones de parametros, lo que lo convierte en la variante mas ligera de la familia LightOnOCR-3.

La relevancia de esta ficha radica en que demuestra el patron de despliegue de modelos de vision-lenguaje especializados en OCR sobre hardware de borde (edge computing) de bajo consumo, manteniendo licencia Apache 2.0 y un formato de pesos optimizado para el runtime ax-llm. El repositorio ocupa 1.2 GB y esta pensado para entornos de produccion con restricciones de memoria y potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 VL (24 capas, atencion hibrida con `full_attention_interval = 4`) |
| Parametros totales | 0.8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`CTX2048`) |
| Tipos de cuantizacion | GPTQ Int4, Group Size = 128 (`G128`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | axmodel (runtime ax-llm), derivado de GPTQ Int4 |
| Plataforma objetivo | AX650 (AX650N / AX650A / AX8850), backend en chip y AXCL PCIe |
| Resolucion de entrada visual | 512 x 512 (`patch_size = 16`, `spatial_merge_size = 2`) |
| Tamano de bloque de prefill | 256 (`kv_block_size = 256`) |
| Modo de pensamiento | desactivado por defecto (`enable_thinking = false`) |
| Muestreo por defecto | Greedy (`enable_temperature = false`), `repetition_penalty = 1.15` (ventana 64), `frequency_penalty = 0.1` |
| Tamano del repositorio | 1.2 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 VL, un transformer de vision-lenguaje con 24 capas que emplea un esquema de atencion hibrida: solo una de cada cuatro capas utiliza atencion completa (`full_attention_interval = 4`), mientras que el resto emplea mecanismos de atencion mas eficientes. Esta configuracion reduce el coste computacional y de memoria del KV cache, algo critico para el despliegue en hardware de borde como el AX650. La torre de vision procesa imagenes de 512 x 512 pixeles con un tamano de parche de 16 y una fusion espacial de 2, lo que produce una representacion visual compacta.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card indica que el modelo fue entrenado exclusivamente para dos modos de prompt: el modo `grounding` (que produce etiquetas de clase y cajas delimitadoras normalizadas a 0-1000, ademas de descripciones de imagenes y extraccion de datos de graficos a tablas HTML) y el modo de transcripcion con prompt vacio (que produce la transcripcion Markdown de la pagina completa). Cualquier otra instruccion en texto libre se considera fuera de distribucion (OOD) y no se recomienda su uso.

La innovacion tecnica principal de esta version es la cuantizacion GPTQ Int4 con grupo de 128 y la adaptacion al runtime ax-llm de AXERA, que permite ejecutar el modelo en chips AX650 con un consumo de memoria reducido. El modelo base fue entrenado por LightOn y esta disponible en Hugging Face bajo licencia Apache 2.0.

## Capacidades

- OCR de extremo a extremo: transcripcion de paginas completas a Markdown con un solo paso, incluyendo texto, titulos, listas, cabeceras, pies de pagina, numeros de pagina, notas al pie, leyendas, formulas, codigo, tablas, imagenes y graficos.
- Grounding visual: salida de etiquetas de clase y cajas delimitadoras normalizadas a 0-1000 para cada bloque de la pagina, con sufijo `+` para indicar continuacion entre bloques.
- Comprension de documentos estructurados: extraccion de tablas, formularios, facturas y graficos a HTML o Markdown.
- Descripcion de imagenes: generacion de descripciones breves de las imagenes presentes en el documento.
- Extraccion de datos de graficos: conversion de graficos a tablas HTML.
- Soporte de formulas matematicas y codigo dentro del documento.
- Procesamiento de maquetacion multicolumna.
- Modo de pensamiento desactivado por defecto (se puede activar, aunque la model card indica que el modelo esta entrenado con `enable_thinking = false`).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de archivos administrativos: el modelo puede procesar lotes de documentos escaneados y convertirlos a Markdown estructurado, adecuado para pipelines de ingestion documental en entornos con hardware AX650 de bajo consumo.
- Extraccion de datos de facturas y recibos: gracias al modo `grounding`, el modelo identifica campos como importes, fechas y emisores con sus coordenadas, lo que permite alimentar sistemas de contabilidad automatizada.
- Procesamiento de formularios en el borde: al ejecutarse en chips AX650, puede desplegarse en dispositivos locales (por ejemplo, terminales de autoservicio o escaneres de oficina) sin depender de la nube, reduciendo la latencia y preservando la privacidad.
- Conversion de tablas y graficos a HTML: util para sistemas de gestion documental que necesitan reconstruir tablas de informes financieros o cientificos en formato web.
- Reconocimiento de formulas matematicas y codigo: adecuado para digitalizar articulos academicos, apuntes tecnicos o documentacion de software, preservando la estructura del contenido.
- Atencion al cliente con documentos adjuntos: el modelo puede transcribir y estructurar documentos enviados por usuarios (contratos, facturas, capturas) para que un sistema posterior los procese, aunque su ventana de contexto de 2048 tokens limita el tamano de documento por llamada.
- Indexacion de archivos historicos: la salida Markdown con etiquetas de estructura facilita la busqueda y el recuperacion de informacion en repositorios documentales.
- Verificacion de maquetacion: el modo `grounding` permite detectar elementos mal colocados o faltantes en documentos generados automaticamente, comparando las cajas delimitadoras con la plantilla esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo esta cuantizado a Int4 con grupo de 128 y el repositorio ocupa 1.2 GB, por lo que se espera un consumo de memoria reducido, pero no se especifica la VRAM exacta.
- GPU recomendadas: el modelo esta disenado especificamente para los chips AX650 (AX650N, AX650A, AX8850) de AXERA, no para GPU convencionales. No se mencionan GPU NVIDIA o AMD en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos axmodel no es compatible con runtimes estandar como CUDA o ROCm.
- Opciones de despliegue: runtime ax-llm (rama `axllm`) de AXERA-TECH, con modos `axllm run` (interactivo) y `axllm serve` (servicio compatible con la API de OpenAI). Se puede instalar mediante script de un solo paso o compilacion manual (`build_ax650.sh`, `build_axcl_x86.sh`, `build_axcl_aarch64.sh`), y tambien mediante imagenes Docker.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona que el prefill se realiza en bloques de 256 tokens y que el KV cache se gestiona con `kv_cache_size = 512` y `kv_cache_num = 2047`, pero no se ofrecen cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-AX650-GPTQ-Int4 (este) | 0.8B | 2048 | Apache 2.0 | AX650 (ax-llm) | Hugging Face |
| LightOnOCR-3-0.8B (base) | 0.8B | no disponible | Apache 2.0 | GPU convencional (formato original) | Hugging Face |
| Otros modelos OCR de la familia LightOnOCR-3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre benchmarks comparativos con otros modelos OCR en la informacion proporcionada. La comparativa se limita a la variante base del mismo modelo, que conserva la arquitectura y el tamano pero se distribuye en formato original para GPU, mientras que esta version esta optimizada para el hardware AX650 con cuantizacion Int4 y contexto limitado a 2048 tokens.

## Limitaciones y advertencias

- El modelo solo esta entrenado para dos modos de prompt: `grounding` y prompt vacio (transcripcion). Cualquier otra instruccion en texto libre se considera fuera de distribucion (OOD) y no se recomienda su uso, lo que limita su flexibilidad como asistente general.
- La longitud de contexto esta limitada a 2048 tokens, lo que restringe el tamano de documento que se puede procesar en una sola llamada; documentos extensos requeriran segmentacion previa.
- La resolucion de entrada visual es fija de 512 x 512 pixeles, lo que puede afectar a la legibilidad de documentos con texto muy pequeno o denso.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion o limitaciones idiomaticas en la informacion proporcionada.
- El formato de pesos axmodel es propietario del runtime ax-llm y no es compatible con frameworks estandar como PyTorch, TensorFlow o llama.cpp, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base LightOnOCR-3-0.8B y del runtime ax-llm, que pueden tener sus propias restricciones.
- El modelo tiene un modo de pensamiento desactivado por defecto y la model card indica que fue entrenado con `enable_thinking = false`; activarlo podria producir comportamientos no previstos.
- El muestreo por defecto es Greedy con penalizaciones de repeticion y frecuencia; cambiar estos parametros sin validacion puede degradar la calidad de la transcripcion.
- No se mencionan capacidades multilingues ni soporte de tool calling, por lo que no se debe asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Repositorio ax-llm: https://github.com/AXERA-TECH/ax-llm
- Documentacion de configuracion de ax-llm: https://github.com/AXERA-TECH/ax-llm/blob/axllm/docs/configuration.md
- Script de instalacion: https://raw.githubusercontent.com/AXERA-TECH/ax-llm/axllm/install.sh
- Paper (referencia arXiv): arxiv:2601.14251 (no se dispone de URL directa en la informacion proporcionada)
