# flintdove/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una serie de LoRA para edición de imagen orientada a intercambio de caras y cabezas con alta fidelidad, desarrollada por el usuario flintdove y publicada en Hugging Face. El repositorio agrupa variantes entrenadas sobre varios modelos base de imagen: Qwen/Qwen-Image-Edit-2509/2511 y la familia Black Forest Labs FLUX.2-klein (4B y 9B, incluidas versiones fp8). El problema que resuelve es el de sustituir la identidad facial o la cabeza completa de una imagen objetivo conservando iluminación, tono de piel, pose y fondo de forma coherente.

El paquete incluye versiones diferenciadas por alcance (solo cara frente a cabeza completa) y por robustez de transferencia de expresión, con prompts recomendados y workflows para ComfyUI en Civitai. Su relevancia actual radica en que se apoya en modelos de edición de imagen de última generación (Qwen-Image-Edit 2511 y FLUX.2-klein) mediante adaptadores ligeros, lo que permite reutilizar checkpoints ya desplegados sin reentrenar el modelo base. El repositorio ocupa 10,9 GB y se distribuye bajo licencia MIT, con etiqueta de idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos base de difusion para edicion de imagen |
| Parametros totales | No disponible (depende del modelo base; los adaptadores se distribuyen en safetensors con rangos 16, 32, 64 y 128 segun variante) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no gestiona contexto textual de tokens) |
| Tipos de cuantizacion | Variantes fp16 y fp32 en los merges de Head V5 (rank 16 fp16 y rank 32 fp32); modelos base disponibles en fp8 (FLUX.2-klein-9b-fp8 y 4b-fp8) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA entrenados sobre modelos de edicion de imagen condicionada por instrucciones: Qwen-Image-Edit 2509/2511 y FLUX.2-klein en variantes de 4B y 9B (base y fp8). El uso es image-to-image con dos imagenes de control (cuerpo y cara, o cara y cuerpo segun la version) y un prompt textual que indica la operacion. Las variantes cubren desde el intercambio exclusivo de cara (BFS Face V1, que preserva pelo, iluminacion y fondo del objetivo) hasta el intercambio completo de cabeza con mezcla natural de tono de piel, alineacion de pose y consistencia anatomica (Head V1 a V5).

Segun la model card, BFS Head V5 se entreno durante mas de 5.500 pasos sobre Qwen-Image-Edit 2511; las versiones "merged" combinan BFS Head V4 (entrenado sobre 2509) con el original de 2511, y el autor reporta mejor rendimiento de las versiones fusionadas, especialmente en reproduccion de expresiones. Para FLUX.2-klein se publican adaptadores con checkpoints en step 3500 (rank 128) y step 3750 (rank 64) en la variante de 9B, mas una version para 4B. No se detallan en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Un detalle operativo relevante: las versiones Head V3, V4, V5 y la de FLUX.2-klein invierten el orden de entrada (primero cuerpo, despues cara), mientras que Face V1, Head V1 y Head V2 usan el orden estandar (cara, cuerpo).

## Capacidades

- Intercambio de cara (face swap) preservando pelo, iluminacion y fondo de la imagen objetivo.
- Intercambio completo de cabeza (head swap) con mezcla de tono de piel, sombras e iluminacion entre cabeza y cuerpo.
- Transferencia de expresion facial en las versiones mas recientes (Head V4 y V5), con preservacion de direccion de mirada, rotacion de cabeza y microexpresiones.
- Edicion de imagen guiada por prompt textual en flujos image-to-image con dos imagenes de control.
- Compatibilidad con workflows de ComfyUI y con la libreria diffusers.
- Integracion sobre multiples modelos base: Qwen-Image-Edit 2509/2511 y FLUX.2-klein 4B y 9B (tambien en fp8).
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo en ingles.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision generica ni audio.

## Casos de uso

- Produccion audiovisual y cine: sustitucion de la cara de un actor por la de un doble en planos concretos, manteniendo iluminacion y fondo de la toma original gracias a la variante Face V1.
- Postproduccion de fotografia publicitaria: reemplazo de una cabeza completa entre dos tomas con distinta pose, usando Head V3 o V5 para alinear proporciones anatomicas y tono de piel.
- Creacion de contenido con personajes consistentes: aplicar la misma identidad facial a series de imagenes generadas para mantener coherencia entre planos.
- Prototipado rapido en ComfyUI: montaje de flujos de edicion de imagen con los workflows publicados por el autor, sin entrenar adaptadores propios.
- Pruebas de doblaje o storyboard: transferir la expresion de una actuacion de referencia sobre otro cuerpo mediante Head V4 y V5.
- Investigacion en edicion de imagen: estudio de adaptadores LoRA sobre modelos de edicion condicionada, comparando rangos (16, 32, 64, 128) y precisiones (fp16, fp32).
- Integracion en pipelines de edicion por lotes: uso con diffusers sobre Qwen-Image-Edit 2511 como modelo base para procesar conjuntos de imagenes con prompts estandarizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, SSIM, identidad facial u otras); solo aporta valoraciones cualitativas del autor, que indica que las versiones fusionadas de Head V5 rinden mejor que el original de 2511 y que aun no son perfectas en reproduccion de expresiones.

## Requisitos de hardware

- El consumo de VRAM depende del modelo base, no del adaptador LoRA, que es ligero en comparacion con los checkpoints.
- Qwen-Image-Edit 2511 y FLUX.2-klein 9B en fp16 requieren aproximadamente 18-24 GB de VRAM en funcion de la resolucion y del pipeline; las variantes fp8 (FLUX.2-klein-9b-fp8) reducen el requisito a alrededor de 10-12 GB.
- FLUX.2-klein 4B y 4b-fp8 permiten inferencia en GPUs de consumo como RTX 4090 (24 GB) con margen, y en GPUs de 12-16 GB en fp8.
- GPUs recomendadas para produccion: A100 40/80 GB, H100 o L40S para lotes y resoluciones altas; RTX 4090 para uso individual.
- Opciones de despliegue: diffusers (libreria declarada), ComfyUI mediante los workflows publicados, y en general los runners que soporten FLUX.2-klein o Qwen-Image-Edit. No se documentan soportes especificos de vLLM, llama.cpp o TGI, que no son aplicables a modelos de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / rango | Contexto o condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS-Best-Face-Swap (este) | LoRA sobre Qwen-Image-Edit 2511 y FLUX.2-klein 4B/9B | LoRA rank 16-128 | Dos imagenes de control + prompt en ingles | MIT | Hugging Face, repo de 10,9 GB |
| Qwen/Qwen-Image-Edit-2511 | Modelo base de edicion de imagen | No disponible en la informacion | Edicion condicionada por instrucciones | No disponible en la informacion | Hugging Face |
| FLUX.2-klein 9B / 4B | Modelos base de generacion y edicion | 9B y 4B (fp8 disponible) | Condicionamiento por prompt e imagen | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base en la informacion proporcionada, por lo que la comparacion se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo elevado de uso indebido: la sustitucion de caras sin consentimiento puede vulnerar derechos de imagen y normativa de proteccion de datos; la licencia MIT no exime de estas obligaciones legales.
- El modelo esta etiquetado solo en ingles; los prompts en otros idiomas pueden degradar el resultado.
- Orden de entrada inconsistente entre versiones: Head V3, V4, V5 y FLUX.2-klein requieren cuerpo primero y cara despues, mientras que Face V1, Head V1 y Head V2 usan el orden inverso; un orden incorrecto produce resultados defectuosos.
- El autor reconoce que la reproduccion de expresiones en Head V5 "no es perfecta todavia", incluso en las versiones fusionadas.
- Riesgo de artefactos en bordes de cuello, lineas del pelo y coincidencia de piel cuando las condiciones de iluminacion entre las dos imagenes son muy dispares.
- Al ser adaptadores LoRA, la calidad final depende del modelo base elegido y de su cuantizacion; las variantes fp8 pueden introducir perdida adicional frente a fp16.
- El repositorio no incluye datos de evaluacion cuantitativa, por lo que no es posible verificar el rendimiento mas alla de los ejemplos del autor.
- El autor no documenta el dataset de entrenamiento ni posibles sesgos de representacion facial; conviene auditar resultados en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/flintdove/BFS-Best-Face-Swap
- Workflow Head/Face Swap para Qwen Image Edit 2509 (Civitai): https://civitai.com/articles/20190/headface-swap-workflow-qwen-image-edit-2509
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelos base FLUX.2-klein: https://huggingface.co/black-forest-labs (variantes 9B, 4B, base-4B, base-9B, 9b-fp8 y 4b-fp8)
