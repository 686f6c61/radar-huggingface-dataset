# gmcobraz92/sd-class-butterflies-32

## Resumen

`gmcobraz92/sd-class-butterflies-32` es un modelo de difusion para generacion incondicional de imagenes, entrenado como parte del ejercicio practico de la Unidad 1 del curso Diffusion Models Class de Hugging Face. No es un modelo de lenguaje ni un generador de texto: es un UNet de difusion de pequeno tamano (18,5 millones de parametros) que aprende a sintetizar imagenes de mariposas a partir de ruido gaussiano puro, sin condicionamiento por texto ni por clase.

El modelo lo publica el usuario `gmcobraz92` como artefacto de aprendizaje, no como producto. Su valor es didactico: demuestra el flujo completo de entrenamiento de un DDPM (forward process, prediccion de ruido, muestreo con `DDPMPipeline`) sobre el dataset `huggan/smithsonian_butterflies_subset` a resolucion 32x32. Emplea la arquitectura UNet clasica de los DDPM originales de Ho et al. (2020), con bloques residuales y atencion, y un scheduler DDPM por defecto en la pipeline.

Su relevancia actual es limitada fuera del ambito educativo: no soporta prompts, no genera imagenes de alta resolucion y su calidad es la esperable de un entrenamiento corto en un dataset reducido. Resulta util como referencia minima para entender la API de `diffusers`, para pruebas de integracion de pipelines de difusion y como punto de partida para fine-tuning o experimentos de ablation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion DDPM (denoising diffusion probabilistic model) |
| Parametros totales | 18.536.323 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, resolucion de entrenamiento 32x32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (generacion de imagen incondicional, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura UNet de los DDPM: un encoder-decoder con conexiones residuales y bloques de atencion en las resoluciones mas bajas, entrenado para predecir el ruido anadido en cada paso del proceso de difusion. La pipeline publicada es `DDPMPipeline` con scheduler DDPM, lo que implica un muestreo de 1000 pasos por defecto (ajustable). No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de guidance; por el contexto del curso, se asume entrenamiento sobre el subconjunto de mariposas del Smithsonian a 32x32, con un numero de epochs corto y sin classifier-free guidance.

No hay innovaciones tecnicas destacables: es una implementacion canonica de DDPM con fines pedagogicos. No incorpora decodificacion especulativa, atencion lineal, SSM ni modulos hibridos. Tampoco se documentan etapas de RLHF, DPO ni fine-tuning posterior; el objetivo del ejercicio es unicamente el entrenamiento base del denoiser.

## Capacidades

- Generacion incondicional de imagenes de mariposas a resolucion 32x32.
- Muestreo con `DDPMPipeline` de `diffusers`, con scheduler DDPM configurable.
- No soporta prompts de texto ni condicionamiento por clase.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision por entrada, audio ni otras modalidades.
- Reentrenable y fine-tuneable como base para experimentos de difusion.

## Casos de uso

- Docencia y aprendizaje de difusion: sirve como ejemplo minimo y reproducible para explicar el forward process, la perdida de prediccion de ruido y el muestreo en `diffusers`, con un coste computacional minimo.
- Pruebas de integracion de pipelines: util para validar que una instalacion de `diffusers` + `torch` funciona correctamente antes de pasar a modelos grandes, dado su tamano de 0,1 GB y su descarga rapida.
- Benchmarking de hardware y latencia: al ser un UNet de 18,5 M de parametros, permite medir throughput de muestreo en CPU, GPU consumer y aceleradores sin cuello de botella de memoria.
- Fine-tuning sobre dominios propios: punto de partida para reentrenar el denoiser con un dataset pequeno de imagenes 32x32 (iconos, sprites, texturas) y estudiar el efecto del numero de epochs y del scheduler.
- Experimentos de ablation: comparar schedulers (DDPM, DDIM, Euler), pasos de muestreo y semillas manteniendo fija la arquitectura para aislar variables.
- Generacion de assets de baja resolucion para prototipos: sprites o texturas 32x32 en fases tempranas de diseno, asumiendo calidad limitada y necesidad de curado manual.
- Educacion en licencias y publicacion de modelos: ejemplo de publicacion con licencia MIT y estructura de model card del curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye FID, IS, CLIP score ni metricas de calidad, y no hay comparaciones cuantitativas con otros modelos de difusion.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (18,5 M de parametros, ~74 MB de pesos); en fp16, ~37 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer: GTX 1050, RTX 2060, RTX 3060, RTX 4090, integradas con soporte CUDA o ROCm, e incluso en Apple Silicon via MPS.
- Opciones de despliegue: `diffusers` con PyTorch (CPU, CUDA, MPS), `DDPMPipeline` como API Python; no hay variantes GGUF ni soporte nativo en llama.cpp u Ollama (no aplica a modelos de difusion de imagen).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, el muestreo de 1000 pasos en CPU puede tardar decenas de segundos, mientras que en GPU se reduce a pocos segundos, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gmcobraz92/sd-class-butterflies-32 | 18,5 M | 32x32 | incondicional | MIT | Hugging Face |
| google/ddpm-cifar10-32 | ~35 M (UNet DDPM) | 32x32 | incondicional | Apache 2.0 | Hugging Face |
| google/ddpm-celebahq-256 | ~113 M (UNet DDPM) | 256x256 | incondicional | Apache 2.0 | Hugging Face |
| runwayml/stable-diffusion-v1-5 | ~860 M (UNet) | 512x512 | texto (prompt) | CreativeML OpenRAIL-M | Hugging Face |

La comparativa se limita a arquitecturas DDPM de referencia y a un modelo texto-a-imagen para contextualizar la diferencia de escala y funcionalidad. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Calidad de imagen baja: resolucion 32x32 y entrenamiento corto, sin garantia de fidelidad ni diversidad.
- Sin control por prompt: no se puede dirigir la generacion; solo produce mariposas genericas.
- Riesgo de sobreajuste al dataset de mariposas del Smithsonian; puede reproducir patrones del conjunto de entrenamiento.
- Sesgos del dataset: la distribucion de especies, colores y morfologias refleja el subconjunto usado, no la diversidad real de mariposas.
- No apto para produccion: no hay evaluacion de calidad, seguridad ni sesgos publicada.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado en diciembre de 2026.
- No dispone de variantes cuantizadas ni de pesos en otros formatos, lo que limita su despliegue fuera de `diffusers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gmcobraz92/sd-class-butterflies-32
- Curso Diffusion Models Class (Hugging Face): https://github.com/huggingface/diffusion-models-class
- Documentacion de `DDPMPipeline`: https://huggingface.co/docs/diffusers/api/pipelines/ddpm
- Paper DDPM (Ho et al., 2020): https://arxiv.org/abs/2006.11239
- Libreria `diffusers`: https://github.com/huggingface/diffusers
