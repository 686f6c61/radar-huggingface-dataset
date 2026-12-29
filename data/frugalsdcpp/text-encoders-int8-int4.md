# FrugalSDCPP/Text-Encoders-INT8-INT4

## Resumen

Text-Encoders-INT8-INT4 es un repositorio de pesos cuantizados publicado por FrugalSDCPP que contiene tres codificadores de texto (text encoders) derivados de modelos Qwen, preparados para su uso con la herramienta stable-diffusion.cpp dentro del proyecto FrugalSDCPP. No es un modelo de chat ni una generacion original: son copias reducidas en INT8 e INT4 de codificadores que acompañan a modelos de generacion de imagen, pensadas para reducir el consumo de memoria y disco en inferencia local.

El repositorio cubre tres piezas: `qwen_3_4b_fsdcpp_int8.safetensors` (4,42 GB frente a 8,04 GB del bf16 original de Qwen3-4B, destinado a Z-Image Turbo), `qwen3vl_4b_fsdcpp_int8.safetensors` (4,84 GB frente a 8,88 GB, para FLUX.3 Image klein y Krea 2 Turbo) y `qwen3vl_8b_fsdcpp_int4.safetensors` (6,88 GB frente a 17,53 GB, para Ideogram 4.6). Cada archivo sirve para un modelo de imagen concreto y basta con uno por pipeline.

Su relevancia es practica: los codificadores de texto basados en Qwen, en especial los variantes VL de 4B y 8B, son una de las partes mas pesadas de los pipelines de difusion modernos, y estas versiones cuantizadas rebajan el peso entre un 45 % y un 60 % manteniendo el formato de pesos que espera stable-diffusion.cpp. La licencia es Apache 2.0, igual que los modelos originales, y el autor declara explicitamente que no es una publicacion oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers Qwen3-4B y Qwen3-VL-4B/8B (derivados, cuantizados) |
| Parametros totales | No disponible en la informacion proporcionada (modelos base de 4B y 8B segun su nombre) |
| Parametros activos | No aplica (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (dos archivos) e INT4 (un archivo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `comfy_quant` de ComfyUI, convrot) |

Desglose de archivos del repositorio:

| Archivo | Tamano | Modelo de imagen asociado | Original bf16 |
|---|---|---|---|
| `qwen_3_4b_fsdcpp_int8.safetensors` | 4,42 GB | Z-Image Turbo | 8,04 GB |
| `qwen3vl_4b_fsdcpp_int8.safetensors` | 4,84 GB | FLUX.3 Image klein, Krea 2 Turbo | 8,88 GB |
| `qwen3vl_8b_fsdcpp_int4.safetensors` | 6,88 GB | Ideogram 4.6 | 17,53 GB |

Tamano total del repositorio: 47,4 GB. Se incluyen sumas de comprobacion en `SHA256SUMS` y el detalle de cambios en `NOTICE`.

## Arquitectura y entrenamiento

Los archivos son codificadores de texto basados en la familia Qwen3: un Qwen3-4B convertido a INT8 y dos Qwen3-VL (4B y 8B) cuantizados a INT8 e INT4 respectivamente. El autor no documenta el metodo exacto de cuantizacion (por ejemplo, si es GPTQ, AWQ, cuantizacion por grupo o calibracion propia), solo el resultado y el formato: pesossafetensors con el layout `comfy_quant` de ComfyUI y transformacion convrot.

No se ha realizado entrenamiento nuevo: se trata de una conversion de pesos de los modelos originales. El repositorio no describe el dataset ni el proceso de entrenamiento de los modelos base, ni innovaciones tecnicas adicionales mas alla de la propia cuantizacion. El proposito es exclusivamente servir como encoder de prompt para pipelines de difusion ejecutados con stable-diffusion.cpp y FrugalSDCPP.

## Capacidades

- Codificacion de prompts de texto para modelos de generacion de imagen (Z-Image Turbo, FLUX.3 Image klein, Krea 2 Turbo, Ideogram 4.6), sustituyendo a los codificadores originales en bf16.
- Los modelos base Qwen3-VL incorporan capacidad multimodal (vision) en su version original; el repositorio no detalla si esa capacidad se conserva o se usa en el pipeline de difusion.
- Integracion directa con stable-diffusion.cpp: los archivos se colocan en `models/text_encoders` y la herramienta selecciona el adecuado.
- Reduccion de huella de memoria y disco: entre un 45 % y un 60 % menos que los bf16 equivalentes.
- Verificacion de integridad mediante `SHA256SUMS`.
- No disponible: soporte de tool calling, agentes, modo de razonamiento o capacidades conversacionales; el propio autor indica que no son modelos de chat.

## Casos de uso

- Inferencia local de Z-Image Turbo en GPU de consumo: usar `qwen_3_4b_fsdcpp_int8.safetensors` reduce el encoder de 8,04 GB a 4,42 GB, lo que permite cargar el pipeline completo en tarjetas de 12-16 GB.
- Ejecucion de FLUX.3 Image klein o Krea 2 Turbo en equipos con VRAM limitada: el encoder Qwen3-VL 4B en INT8 ocupa 4,84 GB frente a 8,88 GB en bf16, liberando memoria para el modelo de difusion y los latents.
- Despliegue de Ideogram 4.6 en entornos con presupuesto de memoria ajustado: el encoder Qwen3-VL 8B en INT4 baja de 17,53 GB a 6,88 GB, una reduccion del 61 % que hace viable el pipeline en estaciones de trabajo de 24 GB.
- Servidores de generacion de imagen en contenedor con stable-diffusion.cpp: los archivos encajan en el layout `comfy_quant` y se colocan en `models/text_encoders` sin recompilar el binario.
- Pruebas y prototipado rapido en portatiles con GPU integrada o CPU: los pesos reducidos aceleran la carga y permiten validar prompts antes de pasar a produccion con bf16.
- Paneles o herramientas internas de generacion de imagenes con presupuesto de disco: alojar un solo archivo de encoder (uno por modelo) reduce el almacenamiento frente a mantener los tres originales bf16.
- Integracion con el ecosistema ComfyUI mediante el formato `comfy_quant`, si la herramienta destino soporta ese layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documentan metricas de latencia, throughput ni evaluacion de calidad de imagen tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para el encoder: aproximadamente 4,4 GB (Qwen3-4B INT8), 4,8 GB (Qwen3-VL-4B INT8) y 6,9 GB (Qwen3-VL-8B INT4), a los que hay que sumar el modelo de difusion y los latents del pipeline.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, los archivos de 4-5 GB encajan en GPUs de consumo de 12-16 GB (RTX 4070 Ti, 4080, 4090) y los de 6,9 GB en tarjetas de 24 GB (RTX 3090, 4090); para centros de datos, A100/H100 disponen de margen sobrado.
- Cabe en GPU de consumo: si para los dos encoders INT8 en tarjetas de 12-16 GB (dependiendo del modelo de difusion acompañante); el INT4 de 8B requiere al menos 16-24 GB segun el resto del pipeline.
- Opciones de despliegue: stable-diffusion.cpp con FrugalSDCPP es el entorno previsto; el formato `comfy_quant` apunta a compatibilidad con ComfyUI. No se indica soporte de vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Uso |
|---|---|---|---|---|---|
| Text-Encoders-INT8-INT4 (este repo) | Qwen3-4B, Qwen3-VL-4B, Qwen3-VL-8B cuantizados | safetensors INT8/INT4 | 4,42 / 4,84 / 6,88 GB | Apache 2.0 | Encoders para stable-diffusion.cpp |
| qwen_3_4b.safetensors (Comfy-Org) | Qwen3-4B | safetensors bf16 | 8,04 GB | Apache 2.0 | Encoder para Z-Image Turbo |
| qwen3vl_4b_bf16.safetensors (Comfy-Org, Krea-2) | Qwen3-VL-4B | safetensors bf16 | 8,88 GB | Apache 2.0 | Encoder para Krea 2 Turbo / FLUX.3 Image klein |
| qwen3vl_8b_bf16.safetensors (ideogram-ai) | Qwen3-VL-8B | safetensors bf16 | 17,53 GB | Requiere aceptar licencia | Encoder para Ideogram 4.6 |

No se dispone de datos de rendimiento comparativo entre las versiones cuantizadas y los bf16 originales.

## Limitaciones y advertencias

- Sesgos: no documentados; al ser derivados de Qwen3, heredan los sesgos de los modelos base, que no se detallan en el repositorio.
- Riesgo de alucinacion: no evaluado. La cuantizacion INT4 (especialmente en el 8B) puede degradar la fidelidad de la codificacion de prompts respecto a bf16, aunque no hay datos publicados.
- No son modelos de chat: el autor advierte explicitamente que son encoders de modelos de imagen y no deben usarse como asistentes conversacionales.
- Restricciones de licencia: Apache 2.0 para el repositorio y los modelos Qwen subyacentes; sin embargo, el encoder de Ideogram 4.6 original exige iniciar sesion y aceptar una licencia aparte, lo que puede condicionar el uso del archivo INT4 derivado.
- No es una publicacion oficial de Qwen ni esta respaldado por el equipo de Qwen; la calidad de la conversion corre a cargo del autor.
- Metodo de cuantizacion no documentado: no se indican numero de bits por grupo, calibracion ni perdida de precision; conviene validar visualmente los resultados frente a bf16 antes de usarlo en produccion.
- Disponibilidad: 0 descargas y 0 likes en el momento de la consulta; sin comunidad consolidada ni soporte garantizado.
- Requisito de layout especifico: los pesos usan el layout `comfy_quant` (convrot), por lo que no son intercambiables sin conversion en otros runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- Proyecto FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Codificador original para Z-Image Turbo: https://huggingface.co/Comfy-Org/Z-Image-Turbo/blob/main/split_files/text_encoders/qwen_3_4b.safetensors
- Codificador original para Krea 2 / FLUX.3 Image klein: https://huggingface.co/Comfy-Org/Krea-2/blob/main/text_encoders/qwen3vl_4b_bf16.safetensors
- Codificador original para Ideogram 4.6: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy
