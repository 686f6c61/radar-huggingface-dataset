# kascade/z-image-turbo-int4-ov

## Resumen
z-image-turbo-int4-ov es una conversion no oficial del modelo de generacion de imagenes Z-Image-Turbo (desarrollado por Tongyi-MAI, laboratorio de Alibaba) al formato OpenVINO IR con cuantizacion de pesos INT4, publicada por el usuario kascade. El modelo original es un DiT (Diffusion Transformer) de flujo unico de 6B parametros, destilado para generar imagenes en 8 pasos sin CFG, y combina dicho transformer con un codificador de texto Qwen3-4B y un VAE.

La relevancia de esta variante radica en la reduccion de peso: pasa de 20,35 GB en fp16 a 5,63 GB en INT4, lo que permite ejecutar generacion de imagenes de 1024x1024 en GPU integradas Intel Arc con 32 GB de RAM del sistema en torno a 18,3 segundos por imagen. Es un formato pensado para despliegue en hardware Intel mediante OpenVINO GenAI, no para entrenamiento ni modificacion del modelo.

Se trata de un repositorio comunitario sin vinculacion con el autor original, con licencia Apache-2.0 heredada del modelo base. La model card advierte de que el autor original podria solicitar su retirada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flujo unico (S3-DiT / Single-Stream DiT) con text encoder Qwen3-4B y VAE; grafo OpenVINO IR |
| Parametros totales | 6,15B en el transformer (mas Qwen3-4B en el text encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrica (group_size=128, backup int8), INT8, fp16 |
| Idiomas soportados | No disponible oficialmente; la model card indica soporte de prompts en chino y renderizado de texto en chino e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

Desglose de componentes del repositorio:

| Componente | Precision | Tamano |
|---|---|---|
| transformer (6,15B) | INT4 asim, group_size=128, int8 backup | 3,20 GB |
| text_encoder (Qwen3-4B) | INT4 asim, group_size=128, int8 backup | 2,24 GB |
| vae_decoder / vae_encoder | fp16 | 0,10 / 0,07 GB |
| tokenizer (OpenVINO IR) | — | ~7 MB |
| Total | | 5,63 GB |

## Arquitectura y entrenamiento
El modelo base Z-Image-Turbo es un diffusion transformer de flujo unico (denominado S3-DiT en la model card) de 6,15B parametros, destilado para realizar inferencia en 8 pasos y sin classifier-free guidance (guidance_scale=0.0, sin prompt negativo). La generacion se apoya en un codificador de texto Qwen3-4B y un VAE que codifica y decodifica la imagen en el espacio latente.

Esta variante no entrena ni modifica la arquitectura ni la logica de muestreo: solo convierte los pesos de diffusers a OpenVINO IR y aplica compresion de pesos con NNCF (`INT4_ASYM`, group_size=128, ratio=1.0, backup int8 asimetrico y `group_size_fallback_mode=ADJUST` para capas con canales no multiplos de 64). La cuantizacion es weight-only y data-free (sin dataset de calibracion). El VAE se mantiene en fp16. No hubo RLHF, DPO ni reentrenamiento; no se dispone de informacion sobre el dataset de entrenamiento del modelo original.

## Capacidades
- Generacion de imagenes texto-a-imagen con resolucion recomendada de 1024x1024 (dimensiones multiplo de 16).
- Inferencia en 8 pasos de muestreo sin CFG (`guidance_scale=0.0`), lo que reduce coste computacional frente a modelos que requieren 20-50 pasos.
- Soporte de prompts en chino, con renderizado de texto en chino e ingles dentro de la imagen (ejemplo `assets/sample_text_zh.png`).
- Reproducibilidad mediante `rng_seed`.
- Ejecucion sobre dispositivos OpenVINO (`"GPU"` o `"CPU"`) a traves de `openvino-genai >= 2026.5.1`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision ni audio: es un pipeline puramente text-to-image.

## Casos de uso
- Generacion de ilustraciones en estaciones de trabajo con GPU integrada Intel Arc: el formato INT4 (5,63 GB) permite cargar el pipeline completo en equipos con 32 GB de RAM y ejecutar imagenes de 1024x1024 en ~18 s, sin necesidad de GPU dedicada.
- Prototipado rapido de assets para aplicaciones en local: con 8 pasos y sin CFG, cada iteracion cuesta menos de 20 s en Arc B370, lo que agiliza pruebas de estilo y composicion sin depender de servicios en la nube.
- Renderizado de texto en carteles y banners en chino o ingles: la model card documenta capacidad de renderizado de texto, util para generar rotulos o mockups con caracteres legibles.
- Despliegue en portatiles y mini-PC con CPU Intel: el pipeline funciona en `"CPU"` (sin datos de rendimiento publicados), lo que permite generar imagenes offline en entornos sin GPU.
- Integracion en pipelines de produccion de contenido con OpenVINO GenAI: el API de Python (`Text2ImagePipeline`) se integra en scripts y servicios que ya usan el stack de Intel, evitando dependencias de PyTorch.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye imagenes con el mismo prompt y seed en fp16, int8 e int4, lo que sirve para medir la perdida de calidad por cuantizacion antes de adoptar INT4 en produccion.
- Generacion de imagenes en entornos aislados o con requisitos de privacidad: al ser un modelo local de 5,63 GB, se puede distribuir y ejecutar sin conexion externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (FID, CLIP score, MMLU u otros) en la informacion disponible. Los unicos datos de rendimiento son tiempos de generacion medidos en Intel Arc B370 iGPU con 32 GB de RAM, 1024x1024 y 8 pasos:

| Variante | Tamano | Tiempo de generacion (Arc B370, 1024x1024, 8 steps) |
|---|---|---|
| fp16 | 20,35 GB | 27,6 s |
| int8 | 10,28 GB | 19,1 s |
| int4 (este repositorio) | 5,63 GB | 18,3 s |

## Requisitos de hardware
- VRAM/RAM: el pipeline INT4 ocupa 5,63 GB en disco; en Intel Arc B370 iGPU con 32 GB de RAM del sistema se ejecuta correctamente. No se especifica el consumo de VRAM exacto por componente.
- GPU recomendadas: la model card solo documenta pruebas en Intel Arc B370 iGPU. No hay datos para A100, H100, RTX 4090 u otras GPUs, dado que el formato esta orientado a OpenVINO.
- Cabe en GPU integrada Intel Arc; tambien se indica ejecucion en CPU (`"CPU"`), aunque sin mediciones de velocidad. El plugin NPU de OpenVINO no es compatible: requiere formas estaticas y este repositorio usa IR de formas dinamicas.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai >= 2026.5.1`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 18,3 s por imagen de 1024x1024 con 8 pasos en Arc B370 (INT4); throughput no disponible.
- Otros requisitos: el codigo de ejemplo usa `pillow` y `numpy`; la conversion reproducible requiere `openvino==2026.5.1`, `optimum-intel==2.4.1`, `nncf>=3.5.0`, `diffusers==0.42.0`, `transformers==5.15.1`, `torch` y `accelerate`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| z-image-turbo-int4-ov (esta variante) | 6,15B transformer + Qwen3-4B text encoder | No disponible | 18,3 s / 1024x1024 / 8 pasos en Arc B370 | Apache-2.0 | OpenVINO IR INT4, 5,63 GB, Hugging Face |
| Tongyi-MAI/Z-Image-Turbo (base original) | 6B DiT (según model card) | No disponible | No disponible en la informacion | Apache-2.0 | Pesos diffusers (fp16 20,35 GB en esta conversion) |
| Z-Image-Turbo fp16 en OpenVINO (misma conversion) | 6,15B transformer | No disponible | 27,6 s / 1024x1024 / 8 pasos en Arc B370 | Apache-2.0 | OpenVINO IR, 20,35 GB |
| Z-Image-Turbo int8 en OpenVINO (misma conversion) | 6,15B transformer | No disponible | 19,1 s / 1024x1024 / 8 pasos en Arc B370 | Apache-2.0 | OpenVINO IR, 10,28 GB |

No se dispone de datos sobre otros modelos de difusion comparables en la informacion proporcionada, ni de metricas de calidad objetivas (FID, CLIP score) para contrastar frente a alternativas como SDXL o Flux.

## Limitaciones y advertencias
- Conversion no oficial: no esta respaldada por Tongyi-MAI ni por Alibaba; el autor indica que eliminara el repositorio si el autor original lo solicita.
- Cuantizacion data-free: la compresion INT4 no usa datos de calibracion, por lo que puede degradar la calidad en prompts concretos; la model card indica que la apariencia general es cercana a fp16, pero la composicion puede variar ligeramente con el mismo seed.
- Sin metricas objetivas de calidad: no se aportan FID, CLIP score ni evaluaciones cuantitativas que respalden la afirmacion de calidad cercana a fp16.
- NPU no soportada: el plugin NPU de OpenVINO exige formas estaticas y este IR es dinamico.
- Rendimiento dependiente de hardware y drivers: solo se documenta Arc B370; en CPU no hay datos de velocidad.
- Idiomas: la model card solo menciona prompts en chino y renderizado de texto en chino e ingles; no hay declaracion de idiomas soportados en metadatos.
- Sin datos de sesgos ni de tasas de alucinacion visual; los modelos generativos de imagen pueden producir artefactos anatomicos, texto ilegible o contenido no solicitado, y no se documenta ningun filtro de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribucion y las condiciones del modelo base; el aviso de no oficialidad aplica a cualquier redistribucion.
- Requiere versiones muy recientes del stack (`openvino-genai >= 2026.5.1`) que incluyan soporte para `ZImageTransformer2DModel` y `Qwen3TextEncoder`; versiones anteriores no cargaran el pipeline.
- `guidance_scale=0.0` y prompt negativo no aplican: usar CFG o prompt negativo alterara el comportamiento esperado del modelo destilado.
- Descargas: 0 y 1 like en el momento de la consulta, lo que indica que no hay validacion comunitaria significativa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kascade/z-image-turbo-int4-ov
- Modelo base original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Licencia original (Anexo Apache-2.0 incluido en el repositorio): LICENSE del repositorio y del modelo base
- Scripts de conversion y cuantizacion: carpeta `scripts/` del repositorio (`zimage_export_parts.py`, `quantize_zimage_ov.py`)
- Imagenes de comparativa de precision: carpeta `assets/` (`sample_cat_fp16.png`, `sample_cat_int8.png`, `sample_cat_int4.png`, `sample_text_zh.png`)
- Entorno OpenVINO GenAI (referenciado en la model card): https://github.com/openvinotoolkit/openvino
- NNCF (cuantizacion): referencia en la model card dentro del ecosistema OpenVINO
