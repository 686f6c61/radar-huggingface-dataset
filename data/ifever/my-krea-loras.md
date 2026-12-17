# ifever/my-krea-loras

## Resumen

`ifever/my-krea-loras` no es un modelo de lenguaje, sino un repositorio de artefactos para ComfyUI orientado a generacion de imagen: incluye dos modelos de difusion (Krea2 Turbo en fp8 y MOSS Image SFT en int8), ocho LoRA de estilo y aceleracion, dos codificadores de texto (Qwen3.5 9B int8 y Qwen3-VL 4B fp8), dos VAE (Flux2 VAE small y Qwen Image VAE), un workflow JSON de doble muestreo en estilo Midjourney y el codigo fuente de cuatro paquetes de nodos personalizados.

El repositorio lo publica el usuario `ifever` bajo licencia Apache 2.0 y ocupa 39,9 GB. Su proposito es reproducir un pipeline completo de generacion de imagen de alta resolucion (por defecto 16:9, salida 4K, 50 pasos, CFG 3.5) con una sola descarga, evitando la busqueda manual de pesos, LoRA y nodos.

Es relevante para desarrolladores que despliegan flujos de difusion en ComfyUI porque empaqueta todas las dependencias con una estructura de directorios alineada con `ComfyUI/models` y proporciona comandos `hf download` listos para usar en entornos como Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos: modelos de difusion, LoRA, codificadores de texto y VAE para ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 scaled (krea2_turbo_fp8_scaled, qwen3vl_4b_fp8_scaled), int8 convrot (moss_image_sft_int8_convrot, qwen3.5_9b_int8_convrot), safetensors sin cuantizar en LoRA y VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelos de difusion, LoRA, codificadores de texto y VAE); JSON para el workflow |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas ni procesos de entrenamiento propios: agrupa pesos de terceros y un workflow. Los componentes de difusion son `krea2_turbo_fp8_scaled.safetensors` (variante Turbo de Krea2 en fp8 con escalado) y `moss_image_sft_int8_convrot.safetensors` (MOSS Image ajustado con SFT y cuantizado a int8 con rotacion de convolucion). Los codificadores de texto son `qwen3.5_9b_int8_convrot.safetensors` y `qwen3vl_4b_fp8_scaled.safetensors`, lo que sugiere un codificador de texto de 9B y otro multimodal de 4B con capacidad de vision. Los VAE son `flux2-vae_small.safetensors` y `qwen_image_vae.safetensors`.

El workflow `MOSS+Krea2 双采MJ风格.json` implementa un esquema de doble muestreo (dos etapas de denoising) con estetica de Midjourney, 50 pasos y CFG 3.5, con prompt y semilla vacios por defecto. Los LoRA incluidos cubren estilos realistas, cinematograficos y de filtro: `Krea2-realism_engine_v2`, `TJFilmStyleKrea2_V2`, `krea2-Cc-MJ-影视柔光`, `krea2-Cc-MJ-风格滤镜`, `krea2-美学人像摄影`, `KOOK-MOSS-SFT-观澜`, ademas de `K2-MJ美学增强Afterlight_v1` y `MOSS_8_step_lora_latest` como alternativas de aceleracion y estilo. No se dispone de informacion sobre datasets, numero de tokens de imagen, ni tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagen texto-a-imagen mediante modelos de difusion Krea2 Turbo y MOSS Image SFT.
- Doble muestreo en dos etapas para mejorar detalle y coherencia en resoluciones altas (hasta 4K segun la configuracion por defecto del workflow).
- Aplicacion de LoRA de estilo y aceleracion (realismo, cinematografico, retrato, filtros esteticos, version de 8 pasos).
- Codificacion de prompts con un modelo de lenguaje de 9B (Qwen3.5) y un modelo multimodal de 4B (Qwen3-VL), lo que habilita potencialmente prompts con imagen de referencia.
- Integracion con ComfyUI mediante nodos personalizados: ComfyUI-Easy-Use, ComfyUI-KJNodes, rgthree-comfy y ComfyUI_Comfyroll_CustomNodes.
- Descarga reproducible de todas las dependencias con la CLI `hf download` de Hugging Face.
- No se documentan capacidades de generacion de texto, codigo, tool calling ni razonamiento conversacional.

## Casos de uso

- Reproduccion de un pipeline de imagen 4K en ComfyUI: el repositorio incluye workflow, modelos, LoRA, VAE y nodos, de modo que basta ejecutar los comandos `hf download` para obtener un entorno funcional sin busqueda manual de pesos.
- Despliegue rapido en Google Colab: los comandos del README descargan los artefactos directamente en `/content/ComfyUI/models` y `/content/ComfyUI/user/default/workflows`, lo que permite levantar el flujo en una sesion.
- Generacion de imagenes con estetica Midjourney: el workflow `MOSS+Krea2 双采MJ风格.json` aplica doble muestreo con CFG 3.5 y 50 pasos, adecuado para ilustracion y concept art con acabado cinematografico.
- Retrato y fotografia estetica: los LoRA `krea2-美学人像摄影` y `Krea2-realism_engine_v2` permiten generar retratos con estilos fotograficos definidos sin reentrenar.
- Aceleracion de inferencia en produccion: el LoRA `MOSS_8_step_lora_latest` reduce el numero de pasos a 8, util para iteracion rapida o generacion en lote con menos presupuesto de computo.
- Estilizado por lotes con filtros: los LoRA `krea2-Cc-MJ-风格滤镜` y `TJFilmStyleKrea2_V2` permiten aplicar un look cinematografico consistente a series de imagenes.
- Base para personalizacion de flujos: al incluir el codigo fuente de los nodos personalizados, el repositorio sirve como plantilla para modificar el pipeline (cambiar VAE, sustituir LoRA o ajustar el esquema de doble muestreo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 39,9 GB en disco; la inferencia simultanea de dos modelos de difusion, dos codificadores de texto y dos VAE requiere una GPU con VRAM suficiente para cargar los pesos activos en cada etapa. Como referencia, los pesos en fp8/int8 reducen el requisito frente a fp16, pero no se proporcionan cifras de VRAM por etapa.
- GPU recomendadas: no disponible. Por el tamano de los componentes (codificador de texto de 9B y modelos de difusion en fp8/int8), se requiere una GPU de gama alta para ejecutar el flujo completo con comodidad.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: ComfyUI con los nodos personalizados incluidos (ComfyUI-Easy-Use, ComfyUI-KJNodes, rgthree-comfy, ComfyUI_Comfyroll_CustomNodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo individual sino un paquete de artefactos y un workflow; no se proporcionan datos de rendimiento ni referencias a alternativas comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para tareas de generacion de texto o codigo.
- La model card esta redactada en chino y no documenta sesgos, datos de entrenamiento ni evaluaciones de calidad de imagen.
- El workflow por defecto deja prompt y semilla vacios, por lo que no es reproducible sin configurarlos.
- Los modelos de difusion y codificadores incluidos provienen de terceros; la licencia Apache 2.0 del repositorio no garantiza que los pesos subyacentes compartan esa licencia. Conviene verificar las licencias originales de Krea2, MOSS, Qwen3.5, Qwen3-VL, Flux2 VAE y Qwen Image VAE antes de uso comercial.
- El repositorio no incluye informacion sobre idiomas soportados por los codificadores de texto ni sobre el comportamiento con prompts en castellano.
- El tamano de 39,9 GB implica requisitos de almacenamiento y ancho de banda considerables para la descarga.
- No se documentan requisitos minimos de VRAM, por lo que el despliegue en GPU consumer puede fallar por falta de memoria sin advertencia previa.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifever/my-krea-loras
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-Easy-Use: https://github.com/yolain/ComfyUI-Easy-Use
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- rgthree-comfy: https://github.com/rgthree/rgthree-comfy
- ComfyUI_Comfyroll_CustomNodes: https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes
- CLI de Hugging Face (`hf download`): https://huggingface.co/docs/huggingface_hub/guides/cli
