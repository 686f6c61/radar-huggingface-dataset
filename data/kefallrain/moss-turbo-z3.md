# kefallrain/moss-turbo-z3

## Resumen

MOSS-Image-Base Turbo v1.1 es un conjunto de pesos de destilación (LoRA e INT8) que permite ejecutar el modelo de difusión text-to-image MOSS-Image-Base dentro de ComfyUI en 6 a 10 pasos en lugar de los 50 pasos nativos. Lo publica el usuario kefallrain como fine-tuning del modelo base OpenMOSS-Team/MOSS-Image-Base, con licencia Apache 2.0 y distribución orientada a ComfyUI.

El paquete ofrece dos variantes: v1.1 (calidad, 10 pasos) y v1.1-Fast (8 pasos para uso diario, 6 pasos para borradores), con archivos LoRA en safetensors y una variante INT8 fusionada de 5,06 GiB. La propuesta es relevante porque reduce el coste de inferencia del DiT entre un 16 % y un 32 % manteniendo (y en algunas métricas mejorando) la similitud estructural respecto a la generación base a 50 pasos, lo que facilita flujos de generación interactiva en GPU de consumo.

El repositorio ocupa 29,5 GB e incluye los artefactos de v1 y v1.1, además de métricas objetivas (SSIM por semilla frente a Base 50 pasos) y tiempos medidos en RTX 5080 de 16 GB y RTX 4060 Ti de 16 GB. La información disponible no detalla el número de parámetros del DiT base ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image con DiT y flow matching (fine-tuning destilado del base MOSS-Image-Base); no se detalla la arquitectura interna del DiT base |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes); el prompt se codifica con Qwen3.5-9B según la model card |
| Tipos de cuantizacion | INT8 fusionada (variante `int8_convrot`, 5,06 GiB); LoRA en precisión no especificada junto a pesos base; v1 incluye un archivo bf16 estocástico |
| Idiomas soportados | No disponible (prompts textuales; el autor publica documentación en inglés y chino, sin lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss_base_turbo_v1.1_int8_convrot.safetensors`, `moss_base_turbo_v1.1_comfy_fused_qkv.safetensors`, `moss_base_turbo_v1.1_split_qkv.safetensors`, `moss_base_turbo_v1.1_fast_comfy_fused_qkv.safetensors`, `moss_base_turbo_v1.1_fast_split_qkv.safetensors` y archivos v1) |

| Artefacto | Tamaño | Variante | Pasos recomendados |
|---|---:|---|---:|
| `moss_base_turbo_v1.1_int8_convrot.safetensors` | 5,06 GiB | v1.1 (calidad, INT8) | 10 |
| `moss_base_turbo_v1.1_comfy_fused_qkv.safetensors` | 1,48 GiB | v1.1 (LoRA, QKV fusionado) | 10 |
| `moss_base_turbo_v1.1_split_qkv.safetensors` | 1,11 GiB | v1.1 (LoRA, QKV separado) | 10 |
| `moss_base_turbo_v1.1_fast_comfy_fused_qkv.safetensors` | 1,48 GiB | v1.1-Fast (LoRA, QKV fusionado) | 8 o 6 |
| `moss_base_turbo_v1.1_fast_split_qkv.safetensors` | 1,11 GiB | v1.1-Fast (LoRA, QKV separado) | 8 o 6 |

## Arquitectura y entrenamiento

Se trata de un proceso de destilación aplicado sobre el modelo base de generación de imágenes MOSS-Image-Base, que utiliza flow matching y un bloque DiT (Diffusion Transformer). La model card menciona explícitamente destilación y DMD (Distribution Matching Distillation) entre sus etiquetas, aunque no detalla la función objetivo exacta, el número de pasos de entrenamiento ni los datos empleados. El resultado son adaptadores LoRA que se cargan sobre MOSS-Image-Base y una variante INT8 fusionada (convrot) que integra la adaptación en los pesos cuantizados.

El scheduler empleado en la destilación se denomina "tail-dense p=1.4" en la documentación. Las mediciones del autor comparan las salidas de cada variante con las de MOSS-Image-Base a 50 pasos (CFG 3.0 y SLG-22) usando la misma semilla, con dos conjuntos de 32 prompts: uno abierto (retratos, manos, tipografía y LoRA de estilo/personaje no vistas) y otro de test retenido. El autor advierte explícitamente que los pesos de aceleración de Base y de SFT no deben mezclarse; para checkpoints derivados de MOSS-Image-SFT recomienda utilizar `kefallrain/moss-sft-turbo-v1`.

## Capacidades

- Generación de imágenes text-to-image de alta resolución (mediciones a 1024×1024 y a 896×1280 / 1280×896).
- Aceleración de la inferencia del DiT: 10 pasos (v1.1), 8 pasos (v1.1-Fast diario) y 6 pasos (v1.1-Fast borrador) frente a 50 pasos del base.
- Compatibilidad con LoRA de estilo y de personaje no vistas en el entrenamiento, apiladas junto al LoRA Turbo.
- Render de tipografía y cartelería legible en las variantes v1.1 y v1.1-Fast según la documentación del autor.
- Integración nativa con ComfyUI mediante archivos safetensors con QKV fusionado o separado.
- Codificación del prompt con el codificador de texto Qwen3.5-9B, según las mediciones end-to-end del autor.
- No se declaran capacidades de control espacial, inpainting, vídeo, audio ni tool calling.

## Casos de uso

- Iteración rápida de prompts en ComfyUI: con v1.1-Fast a 6 pasos el tiempo de muestreo del DiT cae un 32 % frente a v1.1 a 10 pasos en RTX 4060 Ti 16 GB (3,90–4,05 s frente a 5,72–5,94 s), lo que permite probar decenas de variantes de composición por sesión.
- Render final de producción: v1.1 a 10 pasos ofrece el mejor SSIM frente al base de 50 pasos (0,568 en el conjunto abierto y 0,541 en test retenido) y está indicado para escenas con tonos oscuros y máxima fidelidad estructural.
- Generación de cartelería y tipografía: la model card señala que v1.1 y v1.1-Fast preservan texto legible en rótulos, adecuado para maquetas de anuncios y previsualizaciones de packaging.
- Aplicación de LoRA de personaje o estilo: el modelo base admite pilas de LoRA de estilo sobre el adaptador Turbo; el benchmark incluye explícitamente LoRA de personaje y estilo no vistas, con mediciones end-to-end que añaden codificación, VAE y guardado en PNG.
- Flujos de trabajo con presupuesto de GPU limitado: la variante INT8 de 5,06 GiB permite ejecutar el pipeline en GPUs consumer de 16 GB, con un compromiso de mayor grano visual frente a los LoRA sobre pesos base.
- Superresolución en cadena: el autor publica `comfyui-moss-sr` (1K a 4K) como complemento del conjunto MOSS, de modo que las salidas de Turbo pueden escalarse a 4K dentro del mismo flujo.
- Generación interactiva en tiempo casi real en GPU de gama alta: en RTX 5080 16 GB, v1.1 a 10 pasos completa el muestreo en 1,72–1,74 s y el end-to-end con LoRA apilado a 896×1280 en 4,17 s (3,17 s con v1.1-Fast a 8 pasos).

## Benchmarks y rendimiento

Muestreo del DiT aislado, 1024×1024, medianas sobre 32 prompts:

| GPU | Variante | Pasos | Tiempo de muestreo del DiT |
|---|---|---:|---:|
| RTX 5080 16 GB | v1.1 (calidad) | 10 | 1,72–1,74 s (v1: 1,72–1,78 s; ~2,0 s end-to-end en caliente) |
| RTX 4060 Ti 16 GB | v1.1 (calidad) | 10 | 5,72–5,94 s |
| RTX 4060 Ti 16 GB | v1.1-Fast (diario) | 8 | 4,84–5,01 s (−15 % a −16 %) |
| RTX 4060 Ti 16 GB | v1.1-Fast (borrador) | 6 | 3,90–4,05 s (−32 %) |

Pipeline completo end-to-end con LoRA de estilo apilado (896×1280 / 1280×896, codificación fresca con Qwen3.5-9B, LoRA Turbo, LoRA de estilo, decodificación VAE y guardado en PNG, medianas en caliente):

| GPU | Variante | Pasos | Tiempo end-to-end |
|---|---|---:|---:|
| RTX 5080 16 GB | v1.1 | 10 | 4,17 s |
| RTX 5080 16 GB | v1.1-Fast | 8 | 3,17 s |
| RTX 4060 Ti 16 GB | v1.1 | 10 | 9,44 s |
| RTX 4060 Ti 16 GB | v1.1-Fast | 8 | 7,96 s (−15,7 %) |

Conjunto abierto de 32 prompts (medianas frente a Base 50 pasos, misma semilla):

| Version | Pasos | Tiempo relativo | SSIM |
|---|---:|---:|---:|
| v1 | 10 | 1,00× | 0,534 |
| v1.1 (calidad) | 10 | 1,00× | 0,568 |
| v1.1-Fast (diario) | 8 | 0,84× | 0,546 |
| v1.1-Fast (borrador) | 6 | 0,68× | 0,556 |

Conjunto de test retenido de 32 prompts (medianas frente a Base 50 pasos, misma semilla):

| Version | Pasos | Tiempo relativo | SSIM |
|---|---:|---:|---:|
| v1 | 10 | 1,00× | 0,510 |
| v1.1 (calidad) | 10 | 1,00× | 0,541 |
| v1.1-Fast (diario) | 8 | 0,84× | 0,516 |
| v1.1-Fast (borrador) | 6 | 0,68× | 0,531 |

No se han publicado resultados de benchmarks estándar (FID, CLIP Score, MMLU u otros) en la información disponible; las métricas reportadas son SSIM frente a la generación base y tiempos de ejecución medidos por el autor.

## Requisitos de hardware

- GPU medidas por el autor: RTX 5080 de 16 GB y RTX 4060 Ti de 16 GB. No se reportan pruebas en A100, H100 ni RTX 4090.
- El archivo INT8 fusionado ocupa 5,06 GiB; los LoRA pesan 1,48 GiB (QKV fusionado) y 1,11 GiB (QKV separado), y se cargan sobre los pesos de MOSS-Image-Base, cuyo tamaño no se detalla en la información disponible.
- El pipeline completo requiere además el codificador de texto Qwen3.5-9B y el VAE, según los tiempos end-to-end publicados, por lo que la VRAM total excede la de los propios adaptadores.
- Opciones de despliegue documentadas: ComfyUI (librería declarada), con archivos específicos "comfy_fused_qkv" y "split_qkv". No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican o no están documentados para este tipo de modelo).
- Latencia y throughput: muestreo DiT de 1,72 s (RTX 5080) y 5,72 s (RTX 4060 Ti) con v1.1 a 10 pasos; end-to-end de 4,17 s y 9,44 s respectivamente con LoRA de estilo apilado.

## Comparativa con modelos similares

La información disponible no incluye datos de otros modelos de aceleración por destilación para MOSS-Image-Base aparte de las propias versiones del autor. Comparativa interna del conjunto publicado:

| Modelo | Pasos | Tamaño de los archivos | Contexto/modelo base | Rendimiento (SSIM, conjunto abierto) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| MOSS-Image-Base (50 pasos) | 50 | No disponible | Referencia de comparación | Referencia (base de la comparación) | No disponible | Hugging Face (OpenMOSS-Team) |
| MOSS-Image-Base Turbo v1 (10 pasos) | 10 | Repo 29,5 GB (incluye bf16, LoRA e INT8) | MOSS-Image-Base | 0,534 | Apache 2.0 | Hugging Face, Civitai, ModelScope |
| MOSS-Image-Base Turbo v1.1 (10 pasos) | 10 | INT8 5,06 GiB; LoRA 1,11–1,48 GiB | MOSS-Image-Base | 0,568 | Apache 2.0 | Hugging Face, Civitai, ModelScope |
| MOSS-Image-Base Turbo v1.1-Fast (8 pasos) | 8 | LoRA 1,11–1,48 GiB | MOSS-Image-Base | 0,546 | Apache 2.0 | Hugging Face, Civitai, ModelScope |
| MOSS SFT Turbo v1 | 8 | No disponible | MOSS-Image-SFT | No disponible | No disponible en la información proporcionada | Hugging Face (kefallrain) |

## Limitaciones y advertencias

- Las imágenes de v1.1 salen más brillantes que las de Base a 50 pasos y que las de v1: media de +4,7 frente a +2,1 en una escala de 0 a 255.
- v1.1-Fast a 8 pasos mantiene una luminancia media más cercana al base (+1,00 / +1,15), pero eleva más los negros del 5 % más oscuro (luma q05 +5,11 en el conjunto retenido, con 17 de 32 escenas por encima de +5).
- No se debe ejecutar v1.1-Fast a 10 pasos o más: el autor indica que el exceso de pasos empeora el levantamiento de brillo y reduce el SSIM.
- Techo de la destilación a 10 pasos: v1.1 no iguala a la generación de Base con CFG 3.0 y SLG-22 en todas las semillas; se han observado fallos de geometría y de físicas con objetos complejos en la mano y con interacciones de varias personas y armas, y fallos en primeros planos (texto de la model card truncado en este punto).
- La variante INT8 única produce imágenes ligeramente más granulosas que los LoRA sobre pesos base.
- Los pesos de aceleración de Base y de SFT no deben mezclarse: para checkpoints derivados de MOSS-Image-SFT hay que usar `kefallrain/moss-sft-turbo-v1`.
- No se documentan sesgos conocidos ni límites idiomáticos; la lista de idiomas soportados no está disponible.
- Uso comercial: la licencia declarada es Apache 2.0, pero no se detalla la licencia ni las condiciones del modelo base OpenMOSS-Team/MOSS-Image-Base en la información proporcionada, por lo que conviene verificarlas antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/moss-turbo-z3
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio GitHub: https://github.com/lepetitprince716-prog/moss-turbo-z3
- README en chino: https://github.com/lepetitprince716-prog/moss-turbo-z3/blob/main/README.zh-CN.md
- Showcase interactivo: https://lepetitprince716-prog.github.io/moss-turbo-z3/
- ModelScope: https://modelscope.cn/models/mypr1nce/moss-turbo-z3
- Checkpoint en Civitai: https://civitai.com/models/3079834
- LoRA en Civitai: https://civitai.com/models/3079814
- DOI Zenodo: https://zenodo.org/badge/DOI/10.5281/zenodo.25059596.svg (DOI 10.5281/zenodo.25059596)
- Informe técnico v1: MOSS_Image_Base_Turbo_v1_TechReport.pdf (referenciado en la model card)
- Colección MOSS Suite: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- MOSS SFT Turbo v1: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Superresolución ComfyUI: https://huggingface.co/kefallrain/comfyui-moss-sr
- Figuras de benchmarks: https://huggingface.co/kefallrain/moss-turbo-z3/resolve/main/figures/fig_v11_metrics.png
