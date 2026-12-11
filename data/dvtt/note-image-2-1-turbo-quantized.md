# Dvtt/Note-Image-2.1-Turbo-Quantized

## Resumen

Note-Image-2.1-Turbo-Quantized es un paquete de cuantizaciones del modelo de generación de imágenes Qwen-Image-2.1-Turbo, publicado por el usuario Dvtt (con enlaces al repositorio original de abenzerps). No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos cuantizados del modelo base de Qwen, orientada a facilitar su ejecución en hardware de consumo mediante formatos GGUF, safetensors FP8/INT8/NVFP4 y MLX.

El modelo base es una arquitectura de generación visual de aproximadamente 7.115 millones de parámetros (7B) que genera imágenes a partir de texto con un esquema "turbo": 8 pasos de denoising y CFG = 1 por defecto, lo que reduce drásticamente el coste computacional frente a los pipelines de difusión tradicionales de 20-50 pasos. Según la model card, una generación de 1024 × 1024 tarda entre 10 y 20 segundos en GPU tras el calentamiento.

Su relevancia práctica reside en la disponibilidad de múltiples niveles de cuantización (desde Q4_0 de 4,13 GB hasta FP8 de 7,13 GB) y en el soporte para ComfyUI, stable-diffusion.cpp y MLX/MFLUX, lo que permite desplegar el modelo en GPUs de consumo y en Apple Silicon. La licencia es qwen-research, con implicaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagenes (text-to-image), base Qwen-Image-2.1-Turbo |
| Parametros totales | 7.115.124.736 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), safetensors FP8, INT8 ConvRot, NVFP4, MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible (el text encoder asociado es Qwen3-VL 8B) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors, GGUF, MLX safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen-Image-2.1-Turbo mas alla de su naturaleza de modelo de generacion de imagenes de 7B parametros. El pipeline declarado es text-to-image y el esquema de muestreo "turbo" emplea 8 pasos de denoising con CFG = 1.0, programador Euler y un schedule de sigma oficial. El text encoder asociado es Qwen3-VL 8B (en BF16, 17,53 GB, o INT8 ConvRot, 9,35 GB) y el VAE es qwen_image_2.1_vae_bf16 (0,68 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o destilacion por pasos. La model card menciona que el modelo base "soporta nativamente generacion de imagenes sin censura", sin verificador de seguridad ni filtro de contenido incorporado. Esta ficha no dispone de datos sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) mas alla del esquema turbo de pocos pasos.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) a resoluciones de 1024 × 1024.
- Generacion rapida con 8 pasos de denoising y CFG = 1.0, lo que reduce el tiempo de inferencia frente a pipelines de difusion convencionales.
- Generacion sin filtro de seguridad ni verificador de contenido incorporado, segun la model card del autor.
- Integracion con ComfyUI mediante plantilla oficial "Qwen Image 2.1 Turbo — Text to Image" y soporte del nodo GGUF de ComfyUI.
- Ejecucion en linea de comandos mediante stable-diffusion.cpp con pesos GGUF o safetensors compatibles.
- Ejecucion en Apple Silicon mediante MLX/MFLUX con cuantizaciones de 4, 6 y 8 bits.
- Soporte de cuantizaciones FP8, INT8 ConvRot y NVFP4 para GPUs modernas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplicable (modelo de imagen).

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: el modelo produce imagenes de 1024 × 1024 en 10-20 segundos, lo que permite iterar rapidamente sobre conceptos visuales en fases de diseno.
- Creacion de assets para videojuegos y contenido digital: con la cuantizacion Q4_K_M (4,42 GB) se puede ejecutar en GPUs de consumo y generar variaciones de personajes, entornos o iconos en lote.
- Automatizacion de pipelines de contenido en ComfyUI: el flujo oficial permite encadenar el modelo con otros nodos (upscaling, inpainting, postproceso) para producir imagenes finales sin intervencion manual.
- Despliegue en estaciones de trabajo Apple Silicon: las variantes MLX 4-bit (4,00 GB) y 6-bit (5,78 GB) permiten generar imagenes localmente en Macs con memoria unificada, sin GPU dedicada.
- Generacion de imagenes sin restricciones de contenido para investigacion: la ausencia de filtro incorporado lo hace util para estudiar sesgos y comportamientos de modelos generativos, siempre con las salvaguardas legales y eticas correspondientes.
- Servicios de generacion de imagenes bajo demanda en infraestructura propia: con stable-diffusion.cpp y pesos GGUF se puede montar un endpoint ligero sin depender de APIs externas.
- Experimentacion con cuantizacion extrema: las variantes NVFP4 (4,20 GB) y Q4_0 (4,13 GB) permiten evaluar la degradacion de calidad frente a FP8 en entornos con VRAM limitada.

## Benchmarks y rendimiento

La model card incluye una imagen de comparacion de benchmarks (`assets/Qwen-Image-2.1-Benchmark.png`) pero no se proporcionan los valores numericos en el texto disponible. No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generacion de imagenes y no de texto.

Datos de rendimiento declarados por el autor:

| Metrica | Valor |
|---|---|
| Resolucion de generacion | 1024 × 1024 |
| Pasos de denoising | 8 |
| CFG por defecto | 1.0 |
| Tiempo de generacion (GPU, tras calentamiento) | 10-20 segundos |
| Sampler recomendado | Euler con schedule de sigma oficial |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-8 GB para el modelo de difusion segun cuantizacion (Q4_0 4,13 GB, Q4_K_M 4,42 GB, Q5_K_M 5,35 GB, Q6_K 6,29 GB, Q8_0 7,69 GB, FP8 7,13 GB, NVFP4 4,20 GB).
- El text encoder Qwen3-VL 8B anade requisitos adicionales: 17,53 GB en BF16 o 9,35 GB en INT8 ConvRot. El VAE ocupa 0,68 GB en BF16.
- VRAM total recomendada: 16-24 GB para ejecutar el pipeline completo con text encoder en INT8; 24 GB o mas para BF16.
- GPUs recomendadas: A100, H100, RTX 4090, RTX 3090 para el pipeline completo. GPUs con 8-12 GB pueden ejecutar el modelo de difusion cuantizado si el text encoder se descarga o se ejecuta por separado.
- Cabe en GPU de consumo: si, con cuantizaciones Q4/Q5 y text encoder INT8 en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Apple Silicon: variantes MLX 4-bit/6-bit/8-bit para Macs con memoria unificada de 16 GB o superior.
- Opciones de despliegue: ComfyUI (GGUF y safetensors), stable-diffusion.cpp (GGUF), MLX/MFLUX (Apple Silicon).
- Latencia y throughput: 10-20 segundos por imagen de 1024 × 1024 en GPU tras calentamiento, segun el autor; no se especifica el hardware exacto de la medicion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Note-Image-2.1-Turbo-Quantized (este) | 7,1B | no disponible | qwen-research | GGUF, safetensors, MLX | Hugging Face (Dvtt) |
| Qwen-Image-2.1-Turbo (base) | 7B | no disponible | qwen-research | safetensors | Hugging Face (Qwen) |
| Stable Diffusion 3.5 Large | no disponible en esta ficha | no disponible | stabilityai community | safetensors, GGUF | Hugging Face |
| FLUX.1-dev | 12B | no disponible | non-commercial | safetensors, GGUF | Hugging Face |

La comparativa con alternativas concretas no esta disponible con datos verificables en la informacion proporcionada. Se recomienda consultar la imagen de benchmarks incluida en la model card del autor para comparaciones cualitativas.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial. Es imprescindible revisar los terminos completos antes de desplegar el modelo en produccion.
- Ausencia de filtro de seguridad: la model card indica que el modelo base no incorpora verificador de contenido ni filtro, lo que traslada toda la responsabilidad de moderacion al operador.
- Riesgo de sesgos: no se documentan los sesgos del dataset de entrenamiento; los modelos de generacion de imagenes suelen reproducir estereotipos de genero, raza y cultura.
- Alucinacion visual: como todo modelo generativo, puede producir imagenes incoherentes, anatomia incorrecta o texto ilegible en la imagen.
- Idiomas soportados no documentados: no se especifica que idiomas comprende el text encoder para los prompts.
- Cuantizaciones agresivas (Q4_0, NVFP4): pueden degradar la calidad visual y la fidelidad al prompt; se recomienda Q4_K_M o INT8 ConvRot como punto de partida.
- Dependencia de componentes externos: requiere descargar por separado el text encoder Qwen3-VL 8B y el VAE; el pipeline no funciona con el solo archivo de difusion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni reportes de calidad independientes.
- El autor del repositorio (Dvtt) no coincide con el autor original de las cuantizaciones (abenzerps) segun los enlaces de la model card; verificar la procedencia de los pesos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dvtt/Note-Image-2.1-Turbo-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio de cuantizaciones original (abenzerps): https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Plantilla oficial de workflow: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_turbo_t2i.json
- GitHub del autor: https://github.com/abenzerps
- Solicitud de modelos: https://abenzerps.com/request-a-model/
