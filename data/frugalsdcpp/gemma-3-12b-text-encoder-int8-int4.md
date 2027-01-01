# FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4

## Resumen

Gemma-3-12B-Text-Encoder-INT8-INT4 es un par de copias cuantizadas (INT8 e INT4) del modelo google/gemma-3-12b-it, reempaquetadas por FrugalSDCPP para su uso como codificador de texto ("text encoder") del modelo de vídeo LTX-2.3 dentro de la aplicación FrugalSDCPP, compatible con el ecosistema stable-diffusion.cpp. No es un modelo de chat: su función es convertir el prompt del usuario en representaciones que consume el modelo generativo de vídeo.

El modelo base Gemma 3 12B es un transformer denso de 12.000 millones de parámetros desarrollado por Google. Las conversiones se han generado directamente desde los pesos originales en bf16 (24,38 GB), sin partir de copias fp8 u otras ya comprimidas, lo que reduce la pérdida acumulada de calidad. El repositorio publica dos archivos: uno en INT8 de 13,50 GB y otro en INT4 de 8,05 GB, pensado este último para equipos con 32 GB de RAM.

La relevancia de esta ficha es acotada: se trata de una conversión no oficial, no avalada por Google, con 0 descargas en el momento de la consulta y verificada únicamente en FrugalSDCPP. Resulta útil para quienes despliegan LTX-2.3 en local con recursos limitados de memoria, pero no como sustituto de Gemma 3 12B en tareas de razonamiento o generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de google/gemma-3-12b-it); no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 12.000 millones (modelo base; no se detalla el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | INT8 (13,50 GB) e INT4 (8,05 GB); el autor indica que FrugalSDCPP tambien puede generar cuantizacion mixta |
| Idiomas soportados | No disponibles (el campo aparece vacio en la ficha de Hugging Face) |
| Licencia | Gemma Terms of Use (restricciones de la seccion 3.2 y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors con el layout `comfy_quant` de ComfyUI (convrot) |

## Arquitectura y entrenamiento

El archivo es una cuantizacion de google/gemma-3-12b-it, que emplea una arquitectura transformer densa de 12.000 millones de parametros. El autor no documenta cambios de arquitectura: el repositorio solo contiene pesos convertidos, sin modificaciones estructurales. La particularidad tecnica es el formato de serializacion: los tensores siguen el layout `comfy_quant` de ComfyUI con codificacion convrot, lo que exige un cargador compatible; el autor indica explicitamente que solo se han verificado en FrugalSDCPP.

Sobre entrenamiento no hay informacion propia en la model card: no se documentan tokens de entrenamiento, composicion del dataset, ni si el modelo base paso por RLHF o DPO. Lo unico indicado es el proceso de posentrenamiento aplicado por FrugalSDCPP: conversiones INT8 e INT4 realizadas directamente desde el archivo bf16 original `gemma_3_12B_it.safetensors` (24,38 GB, reempaquetado por Comfy-Org), con sumas de verificacion publicadas en `SHA256SUMS`. El autor recomienda el archivo INT8 por ser mas fiel al original y reserva el INT4 para equipos con 32 GB de RAM.

## Capacidades

- Codificacion de texto (text encoder): genera las representaciones vectoriales de un prompt que consume el modelo de video LTX-2.3. Esta es la unica funcion prevista.
- Integracion con LTX-2.3 Distilled INT8-INT4: el autor publica el modelo de video emparejado en el mismo perfil de Hugging Face.
- Autodeteccion en FrugalSDCPP: al seleccionar LTX-2.3, la aplicacion localiza el archivo dentro de `models/text_encoders` sin configuracion manual.
- Dos niveles de compresion seleccionables: INT8 para maxima fidelidad, INT4 para equipos con memoria limitada.
- No es un modelo de chat: la model card lo indica de forma explicita, por lo que no cabe esperar generacion conversacional fiable, tool calling ni razonamiento multi-paso en un puro sentido de uso.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Vision, audio y modo "thinking": no disponibles (el modelo base Gemma 3 es multimodal, pero esta conversion solo se publica como text encoder para un pipeline de video).

## Casos de uso

- Generacion de video local con LTX-2.3: colocar el archivo INT8 o INT4 en `models/text_encoders` de FrugalSDCPP y seleccionar LTX-2.3. Es el caso de uso para el que se ha publicado el modelo.
- Equipos con 32 GB de RAM: usar la variante INT4 (8,05 GB) para que el text encoder y el modelo de video caben simultaneamente en memoria en estaciones de trabajo sin GPU de gran memoria dedicada.
- Maquinas de gama alta con fidelidad maxima: usar la variante INT8 (13,50 GB) cuando el objetivo es minimizar la deriva semantica de la condicion de texto respecto al bf16 original.
- Revision de cuantizaciones antes de desplegar: el repositorio incluye `SHA256SUMS` y documenta el proceso desde el bf16 original, lo que permite auditar la integridad del artefacto y comparar con las conversiones generadas localmente.
- Integracion en stable-diffusion.cpp y ComfyUI: el formato `comfy_quant` (convrot) permite reutilizar los archivos en los cargadores ya adaptados del ecosistema, siempre que la herramienta soporte ese layout.
- Archivado y distribucion de un pipeline completo offline: al publicarse junto al modelo de video emparejado, el conjunto facilita reproducir localmente una demo de generacion de video sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se proporcionan tablas con MMLU, HumanEval, GSM8K ni metricas de calidad del pipeline de video (FVD, CLIP score u otras), ni comparativas de latencia o throughput.

## Requisitos de hardware

- Memoria para los pesos: 13,50 GB de archivo en la variante INT8 y 8,05 GB en la variante INT4; hay que sumar la memoria del modelo de video LTX-2.3 y el uso del runtime.
- RAM doble uso: el autor recomienda explicitamente la variante INT4 en equipos con 32 GB de RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un pipeline de stable-diffusion.cpp, cabe esperar soporte de GPUs de consumo y de aceleracion por CUDA o equivalente, pero no se especifican modelos (A100, H100, RTX 4090 u otros).
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux, gratuito) es la unica herramienta verificada por el autor. Por el layout `comfy_quant`, no hay confirmacion de compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. No se publican tiempos de inferencia ni tamanos de lote recomendados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idoneidad |
|---|---|---|---|---|---|
| FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4 | 12.000 M (base) | No disponible | safetensors `comfy_quant` (convrot), INT8/INT4 | Gemma Terms of Use | Text encoder para LTX-2.3 en FrugalSDCPP |
| google/gemma-3-12b-it | 12.000 M | No disponible en la informacion proporcionada | safetensors (pesos completos) | Gemma Terms of Use | Modelo oficial de chat y uso general |
| Comfy-Org/ltx-2 (text encoder bf16) | 12.000 M (base) | No disponible | safetensors bf16 (24,38 GB) | Gemma Terms of Use | Referencia sin cuantizar del mismo pipeline |
| LTX-2.3-Distilled-INT8-INT4 (modelo emparejado) | No disponible | No disponible | safetensors cuantizado | No disponible | Modelo de video que consume este text encoder |

No se dispone de otros modelos de cuantizacion del text encoder de LTX-2.3 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: no esta respaldado ni avalado por los autores de Gemma y puede no reflejar cambios futuros del modelo base.
- Uso restringido por licencia: los archivos quedan sujetos a las Gemma Terms of Use, en particular a las restricciones de la seccion 3.2 y a la Gemma Prohibited Use Policy; deben acompanarse `LICENSE` y `NOTICE`.
- Sin garantias: el autor los distribuye "as is", con descarte de garantias y limites de responsabilidad de la licencia aplicables tambien a favor de los autores originales.
- No es un modelo de chat: no cabe esperar respuestas conversacionales, razonamiento ni tool calling; su utilidad fuera del pipeline de video LTX-2.3 no esta demostrada.
- Compatibilidad no verificada fuera de FrugalSDCPP: el layout `comfy_quant` (convrot) solo se ha comprobado en FrugalSDCPP; otros cargadores pueden fallar o producir resultados incorrectos.
- Degradacion por cuantizacion: no se publican metricas de impacto en la calidad del video generado, por lo que el compromiso INT4 frente a INT8 o bf16 no esta cuantificado.
- Repositorio con 0 descargas: no existe validacion de terceros documentada, lo que incrementa el riesgo de artefacto defectuoso si no se verifica con `SHA256SUMS`.
- Sesgos y alucinacion: no documentados; al heredar los pesos de Gemma 3 12B conserva los sesgos del modelo base, relevante en prompts que afecten a personas o temas sensibles.
- Idioma: el campo de idiomas esta vacio en la ficha, por lo que el soporte multilingue del text encoder no esta garantizado en este pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Modelo de video emparejado: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4
- Text encoder bf16 original reempaquetado por Comfy-Org: https://huggingface.co/Comfy-Org/ltx-2/tree/main/split_files/text_encoders
- Aplicacion FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Terminos de uso de Gemma: https://gemma.ai/resources/terms/
