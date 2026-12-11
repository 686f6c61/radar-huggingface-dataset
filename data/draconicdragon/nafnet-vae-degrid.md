# DraconicDragon/NAFNet-VAE-DeGrid

## Resumen

NAFNet-VAE-DeGrid es un modelo de restauración de imagen de tipo image-to-image desarrollado por el usuario DraconicDragon y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es muy concreto: eliminar o mitigar el patrón de rejilla (grid artifact) que introducen los VAE de Qwen y Wan al codificar y decodificar imágenes dentro de pipelines de difusión. Se basa en NAFNet-small, una arquitectura de restauración de imágenes sin mecanismos de atención no lineal, adaptada aquí a una tarea de eliminación de artefactos periódicos.

El modelo no genera imágenes ni comprende lenguaje: es un componente de posprocesado pensado para insertarse en flujos de trabajo de ComfyUI o en pipelines propios de PyTorch. Su relevancia práctica radica en que los artefactos de rejilla del VAE degradan visiblemente la calidad final de las imágenes generadas, y este modelo ofrece una alternativa aprendida a los filtros clásicos tipo notch en el dominio de la frecuencia, con la ventaja de preservar mejor el detalle fino.

El repositorio ocupa 0,5 GB e incluye checkpoints de PyTorch del preentrenamiento y de un ajuste fino posterior (v1.1). El modelo está entrenado exclusivamente con imágenes de pares sintéticos derivados de un VAE concreto, por lo que su ámbito de aplicación es estrecho y bien delimitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet-small (red de restauración de imágenes basada en bloques NAFNet, sin atención no lineal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (checkpoints en FP16) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch (carpeta `train/`, pasos 100k y 30k) |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una familia de redes para restauración de imágenes que sustituye las funciones de activación no lineales tradicionales por operaciones más simples y un diseño de bloques con normalización y atención simplificada, lo que reduce coste computacional manteniendo calidad. En este caso se emplea la variante small, orientada a un uso ligero en entornos de consumo. El modelo opera como un predictor de residuo: no devuelve la imagen restaurada directamente, sino la corrección que debe sumarse a la imagen original.

El entrenamiento se realizó en FP16 con precisión mixta automática durante 100.000 pasos, con parches de 256 px y batch de 8, en una GPU RTX 3060 de 12 GB, con un coste aproximado de 19-20 horas. El dataset está formado por pares de imágenes: la verdad de referencia en PNG y su versión degradada, obtenida al pasar la referencia por un ciclo de codificación-decodificación del VAE de Qwen. La composición se centra en pinturas, ilustraciones y obra de temática anime. Posteriormente se entrenó un ajuste fino de 30.000 pasos (v1.1) con ajustes distintos y un subconjunto filtrado para eliminar la mayoría de imágenes con grano de película intenso, lo que según el autor mejora el resultado y reduce un patrón repetitivo que aparecía en imágenes con muchos artefactos. No se documenta el uso de RLHF ni de DPO, algo esperable en un modelo de restauración de imagen.

## Capacidades

- Eliminación y mitigación de artefactos de rejilla introducidos por el VAE de Qwen en imágenes generadas.
- Funcionamiento sobre salidas del VAE de Wan 2.1, aunque con rendimiento probablemente algo inferior al no haberse entrenado explícitamente con esos artefactos.
- Predicción de residuo con control granular: modo completo (residuos positivos y negativos), solo píxeles oscuros (residuos positivos) o solo píxeles claros (residuos negativos).
- Integración con ComfyUI mediante nodos nativos (`Load Upscale Model`, `Upscale Image (using Model)`, `Image Blend`) o mediante el paquete de nodos ComfyUI NAFNet Residual.
- Parche de ComfyUI que permite usar el flujo estándar de upscale aplicando el residuo de forma automática, con modos seleccionables y opción de desactivación.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto, audio o vídeo.
- No imita ni reproduce grano de película: tiende a promediar, suavizar o difuminar ese tipo de textura.

## Casos de uso

- Posprocesado de imágenes generadas con modelos que usan el VAE de Qwen: aplicar el modelo tras la decodificación del VAE para eliminar la rejilla visible antes de entregar la imagen final al usuario.
- Limpieza de lotes en producción de ilustración y anime: integrar el modelo como paso fijo al final de un pipeline de generación por lotes, donde el artefacto de rejilla aparece de forma sistemática y uniforme en todas las salidas.
- Sustitución del filtro notch en el dominio de la frecuencia: emplear el modelo en lugar de shaders tipo Nyquist Notch cuando se busca preservar mejor el detalle fino en zonas de textura compleja, como hojas, pelo o telas.
- Restauración selectiva de zonas oscuras o claras: usar los modos "Dark Pixels Mainly" o "Bright Pixels Mainly" para corregir únicamente uno de los dos tipos de artefacto cuando el otro aporta información útil a la imagen.
- Flujos de trabajo en ComfyUI para artistas: incorporar el nodo NAFNet Residual en grafos existentes sin rehacer el pipeline, aplicando el residuo de forma automática sobre el resultado del upscale.
- Investigación sobre artefactos de VAE: utilizar los checkpoints y el código de entrenamiento publicados para reproducir el experimento, analizar la naturaleza del artefacto de rejilla o entrenar variantes sobre otros VAE.
- Preprocesado antes de etapas de escalado o edición: limpiar la rejilla antes de aplicar upscalers o modelos de edición que podrían amplificar el patrón periódico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye comparaciones visuales cualitativas en la carpeta `assets` del repositorio, sin métricas cuantitativas como PSNR, SSIM o LPIPS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,5 GB) y la arquitectura NAFNet-small, la huella debería ser inferior a 2 GB en FP16, aunque el dato no está confirmado por el autor.
- GPU de entrenamiento documentada: RTX 3060 de 12 GB, con parches de 256 px y batch de 8.
- Cabe en GPU de consumo: sí, con alta probabilidad en cualquier GPU con 4 GB o más de VRAM, dado el tamaño reducido del modelo.
- GPU recomendadas: no hay recomendaciones oficiales; cualquier GPU moderna de consumo es suficiente para inferencia.
- Opciones de despliegue: ComfyUI (nodos nativos o paquete ComfyUI NAFNet Residual), PyTorch directo con los checkpoints de `train/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| NAFNet-VAE-DeGrid | NAFNet-small con predicción de residuo | Eliminación de rejilla de VAE de Qwen/Wan | Apache 2.0 | Hugging Face, checkpoints PyTorch |
| Nyquist Notch shader | Filtro en dominio de frecuencia | Eliminación de rejilla mediante notch filtering | no disponible | Implementaciones en shaders y ComfyUI |
| NAFNet original (Megvii) | NAFNet completo | Restauración general (desenfoque, ruido, superresolución) | no disponible en la información | Repositorio GitHub de Megvii Research |

La comparación cuantitativa con alternativas no está disponible. La referencia más directa es el shader Nyquist Notch, que el propio autor cita como objetivo de rendimiento a igualar o superar, pero no se aportan métricas que permitan una comparación objetiva.

## Limitaciones y advertencias

- Ámbito de entrenamiento muy estrecho: solo se entrenó con artefactos del VAE de Qwen; no se entrenó con el VAE de Qwen 2.1 ni con el de Wan 2.2, y el autor duda de que funcione con ellos.
- El modelo solo corrige lo que el VAE modifica; no elimina ruido adicional generado por el modelo de difusión.
- No reproduce grano de película y tiende a suavizarlo o difuminarlo, lo que puede eliminar textura deseada en imágenes con grano intencionado.
- Rendimiento en imágenes fotorrealistas no verificado: el dataset se centra en ilustración y anime.
- El modo nativo de ComfyUI recorta los valores del modelo al rango de imagen, de modo que solo se aplican los residuos positivos; para control completo es necesario el paquete de nodos externo.
- El autor describe el proyecto como "quick and dirty", entrenado sin experiencia previa, lo que sugiere ausencia de validación sistemática.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de introducir artefactos o alteraciones no deseadas en zonas sin rejilla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los componentes de terceros (NAFNet, ComfyUI) empleados en el flujo.
- Sin métricas publicadas de calidad ni comparaciones cuantitativas, lo que dificulta evaluar su idoneidad en producción frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DraconicDragon/NAFNet-VAE-DeGrid
- Repositorio NAFNet original (Megvii Research): https://github.com/megvii-research/nafnet
- Paquete de nodos ComfyUI NAFNet Residual: https://github.com/DraconicDragon/ComfyUI-NAFNet-Residual
- Código de entrenamiento: https://github.com/DraconicDragon/NAFNet-c
