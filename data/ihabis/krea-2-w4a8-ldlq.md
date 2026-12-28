# IHaBiS/Krea-2-W4A8-LDLQ

## Resumen

Krea-2-W4A8-LDLQ es un conjunto de checkpoints cuantizados del modelo de difusion Krea-2, publicados por el usuario IHaBiS y derivados del repositorio base Comfy-Org/Krea-2. La cuantizacion emplea el esquema nativo `asym_w4a8_int8` de ComfyUI (pesos en 4 bits asimetricos, activaciones en int8) combinada con la tecnica LDLQ (Low-Density Low-Rank Quantization) sobre una base ConvRot con transformada de Hadamard regular.

El objetivo es reducir la huella de memoria del modelo de difusion para que pueda ejecutarse en GPUs de consumo con poca VRAM (el autor reporta pruebas en una RTX 3050 de 4 GB) manteniendo una calidad de reconstruccion superior a la cuantizacion por redondeo simple (RTN). Segun la model card, la mejora medida de extremo a extremo frente a RTN es de 21,69 dB a 23,09 dB de PSNR (+1,40 dB) y una reduccion del 25,4 % en MAE, sin coste adicional en tiempo de ejecucion.

Su relevancia practica radica en que los checkpoints son 100 % compatibles con ComfyUI nativo (layout `AsymW4A8Int8Layout` de `comfy-kitchen`), de modo que basta con copiarlos en `ComfyUI/models/diffusion_models/` sin necesidad de nodos personalizados. El repositorio ocupa 17,0 GB e incluye checkpoints de aproximadamente 8,21 GiB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (base: Comfy-Org/Krea-2); cuantizacion W4A8 asimetrica con LDLQ y base ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (`asym_w4a8_int8`, pesos 4 bits asimetricos, activaciones int8) con LDLQ y transformada de Hadamard regular (ConvRot) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors nativos de ComfyUI (`AsymW4A8Int8Layout` de `comfy-kitchen`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Krea-2 ni sobre sus datos de entrenamiento; la informacion proporcionada solo describe el proceso de cuantizacion. Los checkpoints se generan con la herramienta ComfyUI-FITQ aplicando LDLQ (Low-Density Low-Rank Quantization) sobre una base ConvRot obtenida con transformadas de Hadamard regulares, con el esquema de cuantizacion asimetrica `asym_w4a8_int8` (4 bits para pesos, 8 bits para activaciones).

La model card distingue dos checkpoints: `krea2_turbo-w4a8_ldlq.safetensors` (aproximadamente 8,21 GiB, ConvRot-LDLQ, el unico con metricas publicadas) y `krea2_raw-w4a8_ldlq.safetensors`, que segun el autor estaba en proceso de cuantizacion y subida junto con una rejilla de mapas de diferencias lado a lado. No se indica si el modelo base recibio RLHF, DPO u otro tipo de ajuste posterior.

## Capacidades

- Generacion de imagenes mediante difusion, usando el checkpoint cuantizado dentro de ComfyUI.
- Sustitucion directa de checkpoints de difusion en ComfyUI sin nodos personalizados, gracias al layout nativo `AsymW4A8Int8Layout`.
- Ejecucion en GPUs de consumo con VRAM limitada: el autor reporta funcionamiento en RTX 3050 de 4 GB.
- Integracion con los modelos companeros indicados en la model card: text encoder `qwen3vl_4b_int8_convrot.safetensors` y VAE `qwen_image_vae.safetensors`, ambos de Comfy-Org/Krea-2.
- Reduccion de perdida de calidad frente a cuantizacion RTN, con +1,40 dB de PSNR y -25,4 % de MAE medidos por el autor.
- Soporte de tool calling, agentes, razonamiento multimodal o capacidades multilingues: no disponible en la informacion proporcionada (es un modelo de difusion para imagenes).

## Casos de uso

- Despliegue de Krea-2 en equipos con GPU de bajo consumo: usar `krea2_turbo-w4a8_ldlq.safetensors` en una RTX 3050 de 4 GB permite generar imagenes con el modelo cuantizado sin sobrepasar la VRAM disponible.
- Prototipado en local con ComfyUI: al ser un layout nativo, se copia el archivo en `ComfyUI/models/diffusion_models/` y puede ejecutarse en flujos de trabajo existentes sin instalar extensiones.
- Pipelines de generacion de imagenes en estaciones de trabajo sin GPUs de datacenter: la cuantizacion 4 bits reduce la huella del checkpoint a unos 8,21 GiB, lo que facilita su inclusion en entornos con memoria limitada.
- Evaluacion comparativa de tecnicas de cuantizacion: el par de checkpoints (LDLQ frente a RTN) permite reproducir las metricas PSNR y MAE reportadas y validar el impacto de ConvRot-LDLQ en la calidad final.
- Ajuste fino de flujos creativos en produccion ligera: puede integrarse como nodo de difusion en aplicaciones de edicion o generacion asistida que ya usen los companeros qwen3vl_4b_int8_convrot y qwen_image_vae.
- Despliegue offline o en entornos con conectividad restringida: al distribuirse como safetensors autocontenido bajo licencia Apache 2.0, puede instalarse en maquinas locales sin dependencias de servicios externos.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de reconstruccion reportadas por el autor frente a la cuantizacion RTN, medidas de extremo a extremo en una RTX 3050 de 4 GB con `krea2_turbo-w4a8_ldlq.safetensors` (8,21 GiB):

| Metrica | RTN | ConvRot-LDLQ | Diferencia |
|---|---|---|---|
| PSNR | 21,69 dB | 23,09 dB | +1,40 dB |
| MAE | no disponible | no disponible | -25,4 % |
| Sobrecoste en tiempo de ejecucion | no disponible | no disponible | 0 % (segun autor) |

No se han publicado resultados de benchmarks de generacion (FID, CLIP score, evaluaciones comparativas con otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el checkpoint ocupa aproximadamente 8,21 GiB en disco y el autor reporta ejecucion completa en una RTX 3050 de 4 GB, lo que sugiere un uso de memoria inferior a 4 GB con su configuracion.
- GPU recomendadas: RTX 3050 4 GB (verificada por el autor); no se indican otras.
- Compatibilidad con GPU de consumo: si, confirmada en RTX 3050 de 4 GB.
- Opciones de despliegue: ComfyUI nativo (layout `AsymW4A8Int8Layout` de `comfy-kitchen`), sin nodos personalizados. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles; el autor afirma que no hay sobrecoste de velocidad en tiempo de ejecucion frente a RTN.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IHaBiS/Krea-2-W4A8-LDLQ | Difusion cuantizada W4A8 | no disponible | no disponible | 23,09 dB PSNR en reconstruccion (RTX 3050) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Comfy-Org/Krea-2 (base) | Difusion | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |
| Krea-2 turbo W4A8 RTN | Difusion cuantizada W4A8 por redondeo | no disponible | no disponible | 21,69 dB PSNR | no disponible | Referencia de comparacion en la model card |

No hay informacion suficiente para comparar con modelos de difusion alternativos de terceros.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad frente al modelo original; incluso el checkpoint LDLQ se queda en 23,09 dB de PSNR en la medicion del autor.
- Las dos metricas reportadas (PSNR y MAE) corresponden a reconstruccion extremo a extremo, no a metricas perceptuales o de calidad generativa; no hay evidencia publicada de calidad subjetiva de las imagenes generadas.
- El repositorio tiene 0 descargas y 0 likes y fue creado en la misma fecha que la consulta (2026-12-28), por lo que no hay validacion comunitaria independiente.
- El checkpoint `krea2_raw-w4a8_ldlq.safetensors` aparece como pendiente de cuantizacion y subida en la model card; puede no estar completo.
- Licencia Apache 2.0 en el repositorio; no se detalla si el modelo base Comfy-Org/Krea-2 impone condiciones adicionales que puedan afectar a un uso comercial.
- No se dispone de informacion sobre sesgos, idiomas de los prompts soportados ni limitaciones del text encoder companero.
- Requiere los modelos companeros especificos (`qwen3vl_4b_int8_convrot.safetensors` y `qwen_image_vae.safetensors`) para funcionar correctamente; no se ha verificado compatibilidad con otras combinaciones.

## Enlaces

- Repositorio del modelo: https://huggingface.co/IHaBiS/Krea-2-W4A8-LDLQ
- Modelo base: https://huggingface.co/Comfy-Org/Krea-2
- Herramienta de cuantizacion (repositorio del autor): https://github.com/IHaBiS02/ComfyUI-FITQ
