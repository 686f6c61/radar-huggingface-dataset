# dihazkawsar/Qwen4-35B-A3B-Merged

## Resumen

Qwen4-35B-A3B-Merged es un checkpoint multimodal de tipo image-text-to-text publicado por el usuario dihazkawsar el 25 de diciembre de 2026. No es un entrenamiento desde cero, sino un merge de pesos en BF16 que combina el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35B con 3B de parametros activos y contexto de 1M de tokens) con dos adaptadores LoRA aplicados a escala 1.0: el LoRA de abliteracion Heretic v2.1 de nchapman y el LoRA de correccion multilingue de LPFchan, ambos horneados sobre los pesos de bottlecapai/ThinkingCap-Qwen4-35B-A3B.

El resultado es un checkpoint independiente que se carga como un Qwen4-35B-A3B estandar, sin necesidad de cargar LoRAs por separado, con las trazas de razonamiento acortadas del modelo ThinkingCap, menos rechazos en las respuestas y una mejora declarada de la calidad de salida en mas de 60 idiomas. Incluye codificador de vision, tokenizador y plantilla de chat heredados del modelo base.

Es relevante para desarrolladores que quieran desplegar un VLM MoE de contexto largo (1M) sin gestionar adaptadores adicionales, y con comportamiento menos restrictivo. La ficha se basa unicamente en los metadatos del Hub y la model card; no hay informacion publicada sobre evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tag qwen4_moe), transformer multimodal con codificador de visión; incluye engram y MTP según tags |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | 3B (según nombre y model card) |
| Longitud de contexto | 1.000.000 tokens (según tags y model card) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF de 1, 2 y 4 bits con imatrix disponibles en repo separado |
| Idiomas soportados | 19 declarados en la model card: en, zh, de, fr, es, pt, it, nl, pl, ru, ja, ko, ar, hi, bn, vi, th, id, tr; el LoRA multilingüe declara cobertura de más de 60 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF para llama.cpp en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con unos 35.000 millones de parametros totales y 3.000 millones activos por token, codificador de vision integrado, contexto de un millon de tokens, y elementos tecnicos como engram y MTP (multi-token prediction) segun los tags del Hub. El pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.

No hay entrenamiento adicional con datos nuevos de este repositorio. El proceso es un merge en FP32, shard a shard, de dos LoRAs sobre ThinkingCap-Qwen4-35B-A3B, con posterior conversion a BF16. El LoRA Heretic v2.1 afecta a 93 proyecciones residuales internas; el LoRA Multilingual-Fix afecta unicamente a lm_head.weight, por lo que ambos son ortogonales y no se solapan. La model card no documenta volumen de tokens de entrenamiento de los modelos origen, composicion del dataset, ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking acortado, heredado de ThinkingCap.
- Capacidad multimodal de entrada (imagen y texto) mediante el codificador de vision del modelo base.
- Comprension de contexto largo, hasta 1.000.000 de tokens.
- Soporte multilingue declarado para 19 idiomas en la model card y mas de 60 en el adaptador de correccion.
- Respuestas menos restrictivas gracias a la abliteracion Heretic, con intencion de reducir rechazos.
- Compatibilidad con despliegue en vLLM y SGLang (según tags).
- Formato de chat y tokenizador propios de Qwen4.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni decodificacion especulativa.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de 1M tokens permite cargar informes, contratos o expedientes completos junto con capturas y graficos en una sola pasada, sin troceado.
- Revision de codigo y documentacion tecnica multilingue: el modelo cubre 19 idiomas declarados y mas de 60 con el adaptador, util para equipos con repositorios y documentacion en varios idiomas.
- Atencion al cliente automatizada: su comportamiento menos restrictivo y el razonamiento acortado reducen latencia percibida en conversaciones multi-turno.
- Generacion de descripciones y resumenes de imagenes en produccion: al ser un VLM image-text-to-text, sirve para alt-text, etiquetado y moderacion de contenido visual.
- Investigacion sobre abliteracion y seguridad de modelos: el checkpoint permite estudiar el efecto del LoRA Heretic en 93 proyecciones residuales sin cargar adaptadores externos.
- Evaluacion de despliegue MoE eficiente: con 3B parametros activos y 1M de contexto, es candidato para pruebas de throughput y coste en vLLM o SGLang.
- Procesamiento de corpus en bengali y otros idiomas de bajos recursos: la combinacion del modelo base con el LoRA multilingue y el tag bangladesh sugiere utilidad en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 114 GB solo de pesos (tamaño del repo 113.7 GB), mas overhead de KV cache y vision; en la practica requiere nodos multi-GPU.
- Con GGUF de 4 bits: entorno a 20-25 GB de pesos, viable en una GPU de 24 GB con contexto moderado.
- Con GGUF de 2 bits y 1 bit: menos de 12 GB de pesos, apto para GPUs de consumo como RTX 4090 o RTX 3090, con perdida de calidad no documentada.
- GPUs recomendadas para BF16: A100 80GB en pareja, H100 o H200; para cuantizaciones, RTX 4090, RTX 6000 Ada o L40S.
- Opciones de despliegue: vLLM y SGLang según tags; llama.cpp y Ollama mediante los GGUF del repo dihazkawsar/Qwen4-35B-A3B-Merged-GGUF.
- Latencia y throughput: no disponibles.
- El repositorio GGUF incluye BF16 mmproj para el modo multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Merged | 35B totales / 3B activos (metadatos Hub: 56,8B) | 1M | Si | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | 1M | Si | Apache 2.0 | Hugging Face |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B / 3B | 1M | Si | Apache 2.0 (heredada) | Hugging Face |
| nchapman/Qwen4-35B-A3B-Heretic-LoRA | Adaptador LoRA | N/A | N/A | Apache 2.0 | Hugging Face |

Comparativa de rendimiento: no disponible para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce rechazos a proposito: el modelo tiene mayor probabilidad de generar contenido sensible o inapropiado, y requiere filtros externos en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- No hay benchmarks publicados que respalden las mejoras declaradas del merge.
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56.823.261.843 parametros): conviene verificar el conteo real antes de planificar recursos.
- El adaptador multilingue solo modifica lm_head.weight; la calidad en idiomas distintos del ingles no esta medida.
- La calidad tras cuantizacion a 1 y 2 bits no esta documentada.
- La licencia Apache 2.0 se hereda del modelo base; el uso comercial esta permitido, pero el autor del merge no ofrece garantias.
- Modelo con solo 76 descargas y 1 like en el momento de la consulta: ecosistema de usuarios y soporte muy limitados.
- El tamaño de 114 GB en BF16 dificulta el despliegue en infraestructura modesta.

## Enlaces

- Hugging Face: https://huggingface.co/dihazkawsar/Qwen4-35B-A3B-Merged
- GGUF cuantizado: https://huggingface.co/dihazkawsar/Qwen4-35B-A3B-Merged-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- LoRA Heretic: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
