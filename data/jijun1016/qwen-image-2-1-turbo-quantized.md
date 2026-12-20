# jijun1016/Qwen-Image-2.1-Turbo-Quantized

## Resumen

Qwen-Image-2.1-Turbo-Quantized es un paquete de versiones cuantizadas del modelo de generacion de imagenes Qwen-Image-2.1-Turbo, publicado por el usuario jijun1016 (el contenido de la model card referencia repositorios de abenzerps) sobre el modelo base oficial de Qwen. El objetivo es ofrecer copias ligeras y listas para consumir en ComfyUI, stable-diffusion.cpp y MLX/MFLUX, cubriendo formatos GGUF, safetensors en FP8/INT8 ConvRot/NVFP4 y MLX en 4, 6 y 8 bits.

El modelo base es una arquitectura de generacion visual de aproximadamente 7.115 millones de parametros (7B), con un pipeline text-to-image y un modo "Turbo" que reduce la generacion a 8 pasos de denoising con CFG = 1. Segun la model card, una generacion de 1024 x 1024 tarda aproximadamente entre 10 y 20 segundos en GPU tras el calentamiento, dependiendo del hardware. El paquete incluye tambien el text encoder (Qwen3-VL 8B) y el VAE empaquetados para ComfyUI.

Su relevancia practica es la distribucion de pesos en cuantizaciones agresivas: el archivo mas pequeno (Q4_0 GGUF) ocupa 4.13 GB y el NVFP4 safetensors 4.20 GB, lo que permite ejecutar generacion de imagenes de un modelo de 7B en GPUs de consumo. El repositorio completo ocupa 91.4 GB porque agrupa todos los formatos y los componentes auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion / generacion visual para text-to-image (detalles internos no disponibles) |
| Parametros totales | 7.115.124.736 (~7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), safetensors FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF, safetensors, MLX safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1-Turbo es una arquitectura de generacion visual de 7B orientada a text-to-image, con un modo Turbo que opera en 8 pasos de denoising y CFG = 1.0 usando el sigma schedule oficial. No se dispone de informacion detallada sobre el tipo exacto de backbone (por ejemplo, si es un transformer de difusion, un DiT o una variante hibrida), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF/DPO; estos datos no aparecen en la informacion proporcionada.

La contribucion de este repositorio es la cuantizacion, no el entrenamiento. Se ofrecen versiones GGUF con cuantizaciones K-quant (Q4_K_M, Q5_K_M, Q6_K) y Q8_0, safetensors en FP8, INT8 ConvRot y NVFP4, y pesos MLX en 4, 6 y 8 bits. Como componentes auxiliares se incluyen el text encoder Qwen3-VL 8B (en BF16 de 17.53 GB o Int8 ConvRot de 9.35 GB) y el VAE Qwen-Image 2.1 en BF16 de 0.68 GB. La model card indica que el modelo base soporta generacion de imagenes sin censura nativa, sin safety checker ni filtro de contenido integrado.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion de referencia 1024 x 1024.
- Modo Turbo con 8 pasos de denoising y CFG = 1.0, lo que reduce el coste de inferencia frente a modelos de difusion de 20-50 pasos.
- Compatibilidad con ComfyUI mediante los nodos de carga de diffusion models y los workflows oficiales de Qwen Image 2.1 Turbo.
- Compatibilidad con stable-diffusion.cpp para ejecucion en linea de comandos.
- Compatibilidad con MLX / MFLUX en Apple Silicon mediante los formatos MLX 4/6/8-bit.
- Empaquetado de text encoder Qwen3-VL 8B y VAE para un despliegue completo en ComfyUI.
- Generacion sin filtro de contenido integrado en el modelo base (segun la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio; son caracteristicas propias de modelos de lenguaje y no aplican a este pipeline text-to-image.

## Casos de uso

- Generacion rapida de imagenes en ComfyUI: usando el workflow oficial de Qwen Image 2.1 Turbo con Q4_K_M o INT8 ConvRot, se pueden producir imagenes de 1024 x 1024 en 8 pasos, lo que encaja en flujos de trabajo interactivos donde la latencia importa.
- Prototipado en GPUs de consumo: el archivo Q4_0 (4.13 GB) o NVFP4 (4.20 GB) permite cargar el modelo en GPUs con 8-12 GB de VRAM, facilitando pruebas locales sin infraestructura de datacenter.
- Despliegue en Apple Silicon: las variantes MLX 4/6/8-bit permiten ejecutar el modelo en Macs con MFLUX, util para equipos de diseno o desarrollo que trabajan en macOS.
- Integracion en pipelines de linea de comandos: stable-diffusion.cpp con los GGUF permite generar imagenes por lotes en servidores sin interfaz grafica, por ejemplo para previsualizaciones o assets de marketing.
- Generacion de assets para videojuegos o ilustracion: el modo Turbo y las cuantizaciones K-quant permiten iterar rapidamente sobre prompts y semillas fijas para explorar variaciones de estilo.
- Evaluacion de cuantizaciones: el repositorio agrupa multiples formatos, lo que permite comparar calidad y velocidad entre Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP8, INT8 ConvRot, NVFP4 y MLX para elegir el compromiso adecuado en produccion.
- Investigacion sobre cuantizacion de modelos de difusion: el paquete sirve como referencia para estudiar el impacto de NVFP4, INT8 ConvRot y MLX 4-bit en la fidelidad de la generacion.

## Benchmarks y rendimiento

La model card incluye una imagen de comparacion de benchmarks (`assets/Qwen-Image-2.1-Benchmark.png`), pero no se han publicado en la informacion disponible los valores numericos de dicha comparacion ni resultados de benchmarks concretos (por ejemplo, FID, CLIP score o evaluaciones humanas).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo de difusion: aproximadamente 4-5 GB con Q4_0/Q4_K_M/NVFP4, 5-6 GB con Q5_K_M, 6-7 GB con Q6_K, 7-8 GB con Q8_0/FP8/INT8 ConvRot/MLX 8-bit. A esto hay que sumar el text encoder (9.35 GB en Int8 ConvRot o 17.53 GB en BF16) y el VAE (0.68 GB).
- VRAM total recomendada en ComfyUI: alrededor de 12-16 GB usando text encoder Int8 ConvRot y una cuantizacion Q4_K_M o INT8 ConvRot del modelo de difusion; 20-24 GB o mas si se usa el text encoder en BF16.
- GPUs recomendadas: RTX 4090 (24 GB) para el flujo completo con text encoder BF16; RTX 3090/4080 (16-24 GB) para configuraciones intermedias; GPUs de 8-12 GB para Q4_K_M con text encoder Int8. En datacenter, A100/H100 permiten ejecutar el flujo completo con margen amplio.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_0, Q4_K_M o NVFP4 combinadas con el text encoder Int8 ConvRot.
- Opciones de despliegue: ComfyUI (GGUF o safetensors), stable-diffusion.cpp (GGUF o safetensors compatibles), MLX/MFLUX en Apple Silicon.
- Latencia y throughput estimados: segun la model card, 1024 x 1024 en aproximadamente 10-20 segundos en GPU tras el calentamiento, dependiendo del hardware, con 8 pasos de denoising y CFG = 1.0. No se especifican cifras de throughput por segundo ni latencia por paso.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria (text-to-image de ~7B con modo Turbo). Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-Quantized | ~7B | No disponible | No disponible | qwen-research | Hugging Face (jijun1016) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia qwen-research: es una licencia de investigacion, no una licencia permisiva comercial. Antes de usar el modelo en produccion o con fines comerciales hay que revisar los terminos exactos de la licencia del modelo base Qwen/Qwen-Image-2.1-Turbo.
- Ausencia de safety checker: la model card indica que el modelo base no aplica filtro de contenido ni safety checker, por lo que la responsabilidad de moderar las salidas recae en quien despliega el modelo.
- Calidad tras cuantizacion: las cuantizaciones agresivas (Q4_0, Q4_K_M, NVFP4, MLX 4-bit) pueden degradar la fidelidad de la generacion frente a los pesos originales; no se han publicado evaluaciones numericas que cuantifiquen esa perdida.
- Datos incompletos: no se documentan idiomas soportados, arquitectura interna detallada, contexto ni resultados de benchmarks en la informacion disponible.
- Repositorio de terceros: el paquete lo publica jijun1016 y la model card referencia repositorios de abenzerps; conviene verificar la procedencia y la integridad de los archivos antes de usarlos en produccion.
- Tamano del repositorio: 91.4 GB en total, lo que exige planificar el almacenamiento y descargar solo los archivos necesarios (un diffusion model, el text encoder y el VAE).
- Dependencia de plantillas: el uso correcto del modo Turbo requiere el workflow oficial de ComfyUI con el sigma schedule adecuado; usar otros schedules o valores de CFG puede degradar los resultados.
- No apto para tareas de lenguaje: es un modelo text-to-image, no un modelo de chat ni de razonamiento; no soporta tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jijun1016/Qwen-Image-2.1-Turbo-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio referenciado en la model card (abenzerps): https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized
- GitHub del autor referenciado: https://github.com/abenzerps
- Formulario de solicitud de modelos: https://abenzerps.com/request-a-model/
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Workflow oficial Qwen Image 2.1 Turbo: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_turbo_t2i.json
