# ifever/moss-krea2-workflow

## Resumen

`ifever/moss-krea2-workflow` no es un modelo de lenguaje en sentido estricto, sino un repositorio de ComfyUI que empaqueta un flujo de trabajo completo de generación de imagen en dos etapas ("双采", doble muestreo) combinando los modelos de difusión MOSS y Krea2. El repositorio incluye el grafo JSON del workflow, los pesos de los modelos de difusión, codificadores de texto, VAE, varios LoRA de estilo y los nodos personalizados necesarios, con una estructura de directorios alineada directamente con ComfyUI.

El flujo principal (`MOSS+Krea2 双采MJ风格.json`) está configurado por defecto para generar imágenes en formato 16:9 con salida directa a 4K, 50 pasos de muestreo y CFG 3.5, con los campos de prompt y seed vacíos para que el usuario los rellene. El repositorio ocupa 39.9 GB, lo que refleja el conjunto de pesos incluidos (modelos de difusión en fp8/int8, codificadores Qwen3.5 9B y Qwen3-VL 4B, dos VAE y ocho LoRA).

Su relevancia radica en que ofrece un entorno reproducible "todo en uno" para desplegar un pipeline de generación de imagen de alta calidad con ComfyUI, evitando la búsqueda manual de pesos compatibles y nodos personalizados. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (modelos MOSS y Krea2) con codificadores de texto Qwen3.5 9B y Qwen3-VL 4B |
| Parametros totales | No disponible (repositorio de 39.9 GB con multiples modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8_scaled (krea2_turbo, qwen3vl_4b), int8_convrot (moss_image_sft, qwen3.5_9b) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelos, LoRA, VAE y codificadores); JSON para el workflow |

## Arquitectura y entrenamiento

El repositorio combina dos modelos de difusión: `krea2_turbo_fp8_scaled.safetensors` y `moss_image_sft_int8_convrot.safetensors`. El workflow aplica un esquema de doble muestreo ("双采") en el que ambos modelos intervienen en fases distintas del proceso de generación, lo que permite combinar las características de cada uno. El condicionamiento textual se realiza mediante dos codificadores: `qwen3.5_9b_int8_convrot.safetensors` y `qwen3vl_4b_fp8_scaled.safetensors`, lo que sugiere soporte de prompts textuales y posiblemente multimodales (Qwen3-VL es un modelo con capacidad de visión).

La decodificación a imagen utiliza dos VAE: `flux2-vae_small.safetensors` y `qwen_image_vae.safetensors`. Sobre los modelos base se aplican LoRA de estilo y aceleración: `KOOK-MOSS-SFT-观澜`, `Krea2-realism_engine_v2`, `TJFilmStyleKrea2_V2`, `krea2-Cc-MJ-影视柔光`, `krea2-Cc-MJ-风格滤镜`, `krea2-美学人像摄影`, `K2-MJ美学增强Afterlight_v1` y `MOSS_8_step_lora_latest` (este último orientado a reducir a 8 pasos el muestreo). No se dispone de información sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO en el entrenamiento de los modelos subyacentes.

## Capacidades

- Generación de imágenes a partir de prompts de texto mediante un pipeline de difusión en dos etapas.
- Salida configurada por defecto en 16:9 y resolución 4K directa.
- Muestreo de 50 pasos con CFG 3.5 por defecto; opción de aceleración a 8 pasos mediante el LoRA `MOSS_8_step_lora_latest`.
- Aplicación de múltiples LoRA de estilo (realismo, cine, fotografía de retrato, estética MJ).
- Condicionamiento con codificadores Qwen3.5 9B y Qwen3-VL 4B (este último con capacidad de visión, según el nombre del modelo).
- Integración nativa con ComfyUI mediante nodos personalizados incluidos (ComfyUI-Easy-Use, ComfyUI-KJNodes, rgthree-comfy, ComfyUI_Comfyroll_CustomNodes).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de código.

## Casos de uso

- Generación de ilustraciones 4K en formato 16:9: el workflow está preconfigurado para producir imágenes de alta resolución en una sola pasada, adecuado para fondos de pantalla, banners y material gráfico de formato panorámico.
- Creación de retratos fotorrealistas: el LoRA `krea2-美学人像摄影` y `Krea2-realism_engine_v2` permiten obtener retratos con estética fotográfica sin ajustar manualmente el grafo.
- Producción de imágenes con estética cinematográfica: los LoRA `TJFilmStyleKrea2_V2` y `krea2-Cc-MJ-影视柔光` están orientados a looks de cine y luz suave, útiles para storyboards y concept art.
- Prototipado rápido con 8 pasos: el LoRA `MOSS_8_step_lora_latest` permite iterar sobre prompts con un coste de muestreo mucho menor antes de lanzar la generación final a 50 pasos.
- Despliegue reproducible en Colab: el repositorio incluye comandos `hf download` para descargar modelos, workflow y nodos personalizados en un solo paso, lo que facilita montar el entorno en Google Colab o máquinas nuevas.
- Personalización de estilo mediante LoRA: al incluir ocho LoRA distintos, el usuario puede encadenar o sustituir estilos (realismo, MJ, cine, retrato) sin salir del mismo grafo de ComfyUI.
- Integración en pipelines de ComfyUI existentes: la estructura de directorios replica la de ComfyUI, por lo que los pesos pueden copiarse directamente a `models/` y reutilizarse en otros workflows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 39.9 GB en disco; los modelos de difusión están cuantizados a fp8 e int8, y los codificadores a int8/fp8, lo que reduce el requisito frente a pesos en fp16.
- GPU recomendadas: no disponible. Por el tamaño del conjunto (dos modelos de difusión, dos codificadores de 9B y 4B, dos VAE y LoRA), se requiere una GPU con VRAM suficiente para cargar el pipeline; no se especifica un modelo concreto.
- Cabe en GPU consumer: no disponible. El workflow está pensado para ejecutarse en ComfyUI, pero no se indica si cabe en tarjetas de 16 GB o 24 GB.
- Opciones de despliegue: ComfyUI (con los nodos personalizados incluidos en el repositorio), descarga mediante `hf download` y ejecución en Google Colab según las instrucciones de la model card.
- Latencia y throughput estimados: no disponibles. El workflow usa 50 pasos por defecto y ofrece un LoRA de 8 pasos como alternativa de aceleración.

## Comparativa con modelos similares

No disponible. El repositorio es un paquete de workflow de ComfyUI con modelos de difusión propios (MOSS, Krea2) y no se han proporcionado datos de modelos comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como LLM ni usarse para tareas de texto, código o razonamiento.
- La model card está redactada en chino y no documenta sesgos, datasets de entrenamiento ni evaluación de calidad.
- No se especifican requisitos mínimos de VRAM ni GPU recomendadas, lo que dificulta planificar el despliegue.
- El workflow viene con prompt y seed vacíos; el usuario debe rellenarlos antes de ejecutar.
- El tamaño del repositorio (39.9 GB) implica tiempos de descarga y espacio en disco considerables.
- La licencia Apache 2.0 cubre el repositorio, pero no se detallan las licencias individuales de los modelos base (MOSS, Krea2, Qwen3.5, Qwen3-VL, Flux2 VAE), que podrían tener restricciones adicionales para uso comercial.
- No hay información sobre idiomas soportados ni sobre el comportamiento del pipeline con prompts en castellano.
- Al tratarse de un workflow de difusión, existe riesgo de artefactos, sesgos visuales y contenido no deseado según el prompt; no se documentan mecanismos de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifever/moss-krea2-workflow
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
