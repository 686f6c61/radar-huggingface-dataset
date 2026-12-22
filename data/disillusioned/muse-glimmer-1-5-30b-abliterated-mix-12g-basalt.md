# disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-12G-Basalt

## Resumen

Muse-Glimmer-1.5-30B-abliterated-Mix-12G-Basalt es un empaquetado en formato Basalt de un modelo de lenguaje y vision de 30 000 millones de parametros, derivado de la version abliterated (sin mecanismos de rechazo) de Muse Glimmer 1.5 30B de OrcaRouter, a su vez basado en el modelo original de Meta. El paquete lo publica el usuario disillusioned y esta disenado para servir el modelo en una unica GPU NVIDIA Blackwell (RTX 5090) mediante el motor Basalt v0.10.0, con pesos de texto en NVFP4 (4 bits) y un drafter DFlash 2 para decodificacion especulativa.

La particularidad tecnica es que los pesos se han cuantizado dos veces: se parte del GGUF mixto Mix-12G de OrcaRouter, se descomprime y se redondea de nuevo a NVFP4, el unico formato de texto que acepta el motor de Muse Glimmer en Basalt. El propio autor advierte de que este pack ocupa lo mismo y requiere la misma VRAM que el pack Mix-18G, pero parte de un GGUF mas degradado, y que OrcaRouter reporta un deterioro claro en razonamiento largo y matematicas en Mix-12G. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), aunque la vision esta desactivada por defecto y se activa con `--vision dynamic`.

Por su tamano (30B) y su cuantizacion a 4 bits, el modelo cabe en una GPU de consumo de gama alta con aproximadamente 20,6 GB de VRAM en uso con cache KV int8 y contexto de 16K. Su licencia Apache-2.0, junto con la politica de uso de Meta incluida en el repositorio, lo hace relevante para entornos de investigacion, red team y despliegue local, si bien el aviso del autor recomienda usar el pack Mix-18G salvo que se quiera comparar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (pesos de texto en NVFP4, torre de vision NVFP4, drafter DFlash 2) |
| Parametros totales | 30B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 16 384 tokens en la configuracion de servicio documentada (max-context); capacidad maxima del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 / FP4 (4 bits) para texto y vision; cache KV int8; normas en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (con politica de uso de Meta incluida) |
| Formato de pesos | `.basalt` (formato propio del motor Basalt v0.10.0) |
| Tamano del repositorio | 19,3 GB |
| Modelo base | orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF (relacion: quantized) |
| Libreria | basalt |
| Hardware objetivo | NVIDIA Blackwell (RTX 5090) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal (image-text-to-text) de 30B con una torre de vision y un modulo drafter para decodificacion especulativa. La abliteration (edicion de pesos para eliminar comportamientos de rechazo) se aplico unicamente al modelo de texto; la torre de vision procede de la release NVFP4 original de Meta sin cambios. El drafter es el DFlash 2 assistant de Meta, no ajustado para los pesos abliterated.

El proceso de cuantizacion de este pack es de doble redondeo: las matrices de atencion, MLP, embeddings de tokens y cabeza de salida del GGUF Mix-12G se descomprimen y se redondean a NVFP4; las normas se mantienen en BF16; las escalas de activacion del MLP y la torre de vision vienen de la release NVFP4 de Meta. Segun el autor, el GGUF fuente tenia un KLD de 0,149 y un 88,0% de acuerdo top-1 frente al BF16 abliterated de OrcaRouter, y el segundo redondeo anade un error relativo de pesos de aproximadamente 7-9% frente al GGUF. En seis capas muestreadas, los pesos del pack estan a 9-28% del BF16 original de Meta (incluyendo las ediciones de abliteration), frente a ~9,5% del pack NVFP4 stock. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento de imagen y texto (image-text-to-text); la vision esta desactivada por defecto y se activa con `--vision dynamic`.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base se etiqueta como reasoning; el autor menciona etiquetas think en el modelo original).
- Decodificacion especulativa mediante el drafter DFlash 2, con longitudes de borrador de ~15 tokens.
- Modo abliterated/uncensored: pesos editados para reducir rechazos, orientado a red team y evaluacion de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Idiomas: solo ingles.

## Casos de uso

- Red team y evaluacion de seguridad de IA: el modelo esta etiquetado como ai-red-team y abliterated, por lo que sirve para generar prompts adversarios y analizar respuestas sin filtros de rechazo en entornos controlados.
- Servicio local en una sola GPU de consumo: con ~20,6 GB de VRAM en uso (cache KV int8, contexto 16K) cabe en una RTX 5090, lo que permite desplegar un modelo de 30B en una estacion de trabajo sin infraestructura de centro de datos.
- Descripcion y analisis de imagenes: con `--vision dynamic` activado, el modelo procesa entradas de imagen y texto, util para prototipos de captioning o inspeccion visual de bajo volumen.
- Generacion de texto estructurado de alta velocidad: en la prueba de decodificacion estructurada el pack alcanza 1 005 tok/s con 97,9% de aceptacion del drafter, adecuado para salidas JSON o formatos fijos en pipelines internos.
- Comparacion de cuantizaciones: el autor indica explicitamente que este pack sirve para comparar frente al Mix-18G; es util en estudios de impacto del doble redondeo NVFP4 sobre calidad.
- Investigacion sobre abliteration: permite estudiar el efecto de la edicion de pesos en un modelo multimodal de 30B, comparando con el BF16 y el GGUF de OrcaRouter.
- Prefill de contextos largos: con 12 130 tok/s a 16K y 9 058 tok/s a 65K en prefill, es viable para tareas de resumen o analisis de documentos largos en ingles dentro de la ventana de 16K configurada.

## Benchmarks y rendimiento

El autor no publica benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) para este pack; indica explicitamente que la tasa de rechazo, KLD, benchmarks de precision y calidad de video y contexto largo no se han medido en este empaquetado. Los datos disponibles son de velocidad con el preset `community-1` de Basalt v0.10.0 (pesos NVFP4, cache KV int8, RTX 5090 a 600 W, Ryzen 9 9950X3D, 64 GB RAM):

| Prueba | tok/s | Aceptacion del drafter | Longitud del borrador |
|---|---:|---:|---:|
| Prefill, 16 384 tokens | 12 130 | — | — |
| Prefill, 65 536 tokens | 9 058 | — | — |
| Decode — conversacion | 267 | 20,4% | 15,0 |
| Decode — estructurado | 1 005 | 97,9% | 15,0 |
| Decode — prosa | 191 | 12,5% | 14,8 |

Decodificacion combinada: 522 tok/s (ponderada por tokens sobre las tres pruebas). La verificacion `convert.py --verify` pasa en los 1673 tensores. No se han publicado resultados de benchmarks de precision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20,6 GB en uso con cache KV int8 y contexto de 16K, incluyendo el escritorio (medido en RTX 5090).
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 es el objetivo declarado); requiere GPU Blackwell por el soporte NVFP4.
- Cabe en GPU de consumo: si, en RTX 5090; no se documenta compatibilidad con GPUs anteriores (Ampere, Ada) por la dependencia de NVFP4.
- Opciones de despliegue: motor Basalt v0.10.0 (`basalt serve`), con archivo `basalt_config.json` para la imagen de contenedor de Basalt (montaje en `/models`, solo texto). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: prefill de 12 130 tok/s a 16K y 9 058 tok/s a 65K; decode de 522 tok/s combinado (267 en conversacion, 1 005 en estructurado, 191 en prosa).
- Memoria del sistema: 64 GB de RAM en el equipo de prueba; no se especifica minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-12G-Basalt (este) | 30B | 16K configurado | NVFP4, `.basalt` | Apache-2.0 | Hugging Face, 5 descargas |
| disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-18G-Basalt | 30B | no disponible | NVFP4, `.basalt` | Apache-2.0 | Hugging Face (recomendado por el autor) |
| orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF (Mix-12G) | 30B | no disponible | GGUF mixto | Apache-2.0 | Hugging Face |
| Meta Muse-Glimmer-1.5-30B NVFP4 (stock) | 30B | no disponible | NVFP4 | Apache-2.0 (con politica de uso) | Hugging Face |

El pack Mix-18G es la alternativa directa recomendada: mismo tamano y misma VRAM, pero parte de un GGUF menos degradado. El GGUF Mix-12G de OrcaRouter es el origen de este empaquetado y no requiere GPU Blackwell, pero no ofrece el rendimiento de decodificacion especulativa de Basalt. La release NVFP4 stock de Meta es la referencia sin abliteration y con menor desviacion respecto al BF16 original (~9,5% frente a 9-28% en este pack). No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Doble cuantizacion: los pesos se redondean dos veces (GGUF Mix-12G -> NVFP4), con un error relativo de ~7-9% frente al GGUF y 9-28% frente al BF16 original en las capas muestreadas.
- OrcaRouter reporta deterioro claro en razonamiento largo y matematicas en el GGUF Mix-12G de origen; el autor recomienda usar el pack Mix-18G salvo para comparacion.
- No se han medido tasa de rechazo, KLD, benchmarks de precision ni calidad de video y contexto largo en este pack; las tablas de evaluacion del modelo original describen los archivos BF16 y GGUF de OrcaRouter, no este empaquetado.
- El drafter DFlash 2 no esta ajustado para los pesos abliterated, lo que puede afectar la aceptacion en dominios distintos de los probados.
- La vision solo se verifico con una imagen simple; la calidad multimodal no esta evaluada en profundidad.
- Modelo abliterated/uncensored: puede producir contenido que otros modelos rechazarian; requiere politicas de uso y supervision en produccion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Restriccion de hardware: requiere GPU Blackwell y el motor Basalt v0.10.0; el convertidor usado incluye una modificacion local para GGUF de Muse Glimmer que no esta en la release upstream.
- Contexto de servicio documentado limitado a 16K tokens en la configuracion de referencia.
- La licencia Apache-2.0 se acompana de la politica de uso de Meta incluida en el repositorio (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-12G-Basalt
- Pack Mix-18G recomendado: https://huggingface.co/disillusioned/Muse-Glimmer-1.5-30B-abliterated-Mix-18G-Basalt
- Modelo base GGUF: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Drafter DFlash 2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Basalt: https://github.com/jesdga95/basalt
- OrcaRouter: https://www.orcarouter.ai
- OrcaPod (harnesses de pentesting y agentes): https://www.orcarouter.ai/pod
