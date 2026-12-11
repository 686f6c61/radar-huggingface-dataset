# Evados/DiffSynth-Studio-Lora-Wan2.1-ComfyUI

## Resumen

DiffSynth-Studio-Lora-Wan2.1-ComfyUI es una coleccion de modelos destilados, LoRAs y nodos personalizados para ComfyUI creada por el usuario Evados sobre el modelo base Wan-AI/Wan2.1-T2V-1.3B, un modelo de generacion de video texto-a-video de 1.300 millones de parametros desarrollado por Alibaba. El repositorio no contiene un modelo fundacional nuevo, sino un conjunto de variantes optimizadas (distiladas, con "boost" y con edicion hires) que permiten generar video con tan solo 4 a 6 pasos de muestreo en lugar de los 20-50 habituales, reduciendo drasticamente el coste computacional en GPUs de consumo.

El autor tambien incluye LoRAs especificas, como una entrenada sobre mas de 10.000 imagenes para replicar patrones de ruido inicial y anadir detalle y movimiento, y conversiones de LoRAs de terceros (Wan2.1-Fun-1.3B-InP) para hacerlas compatibles con ComfyUI. Ademas, proporciona un nodo personalizado (ComfyUI-DG-Wan2_1-OX3D) que anade modos de transicion entre imagenes de inicio y fin para el modelo I2V (imagen-a-video).

El interes actual del repositorio radica en que demuestra tecnicas de destilacion y aceleracion aplicadas a un modelo de video open source de tamano contenido (1.3B), haciendolo viable en hardware consumer como una RTX 4070 Ti Super, y en que documenta de forma transparente las limitaciones de dichas tecnicas (conflictos con Tea Cache, perdida de movimiento, fallos en primeros y ultimos fotogramas en I2V). El repositorio ocupa 167 GB, lo que refleja la gran cantidad de variantes y pesos incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (base: Wan2.1-T2V-1.3B), con variantes destiladas y LoRAs |
| Parametros totales | 1.300 millones (modelo base Wan2.1-T2V-1.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizacion dependiente del runtime) |
| Idiomas soportados | no disponible (prompts en texto; el modelo base soporta principalmente ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRAs y modelos destilados); nodo personalizado en Python para ComfyUI |

## Arquitectura y entrenamiento

El modelo base Wan2.1-T2V-1.3B es un transformer de difusion para generacion de video a partir de texto, desarrollado por Alibaba. Sobre el, Evados aplica un proceso de destilacion por pasos (step distillation) combinado con edicion "hires" y refinamiento, produciendo variantes que generan video en 4, 5, 6, 8 o 10 pasos de muestreo, frente a los muchos mas pasos requeridos por el modelo original. El autor menciona niveles "medium" como los de mejor calidad dentro de lo experimental, y una version "stock" que preserva al maximo el estilo de renderizado original.

El entrenamiento de las LoRAs incluye una LoRA especial (dg_wan2_1_v1_3b_lora_extra_noise_detail_motion.safetensors) entrenada sobre mas de 10.000 imagenes, no para reproducirlas graficamente sino para replicar sus patrones de ruido inicial, anadiendo realismo, detalle y movimiento con intensidades bajas (0,01-0,35). El autor indica que sus modelos "boosted" son compatibles con la herramienta de entrenamiento Diffusion Pipe, que requiere WSL para algunas optimizaciones; entrenar una LoRA de caras con 20-30 imagenes requiere 6-12 epocas y unos 20-30 minutos en una RTX 4070 Ti Super. No se detalla la composicion del dataset de destilacion ni el numero de tokens o clips de video utilizados.

## Capacidades

- Generacion de video texto-a-video (T2V) con el modelo base Wan2.1-T2V-1.3B y sus variantes destiladas.
- Generacion de video imagen-a-video (I2V) mediante el modelo Wan 2.1 I2V v1.3b Fun Inp y el nodo personalizado del autor.
- Generacion acelerada con 4-6 pasos de muestreo por defecto (ampliable a 8, 10 o mas pasos con samplers alternativos como euler y distintos schedulers).
- Control de transiciones entre imagen inicial y final en I2V, con tres modos de transicion y soporte de uno o dos prompts para mezclar dos imagenes.
- Aplicacion de LoRAs para modificar estilo, detalle, movimiento y calidad de personajes o interiores.
- Compatibilidad con Tea Cache para aceleracion adicional (con advertencias de conflicto en ciertos valores).
- Entrenamiento de LoRAs propias sobre los modelos boosted mediante Diffusion Pipe.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla del propio pipeline de video.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: gracias a la destilacion a 4-6 pasos, un desarrollador puede iterar sobre prompts y estilos en una GPU consumer sin esperar minutos por cada generacion, lo que acelera la exploracion creativa.
- Produccion de clips cortos para redes sociales: el modelo T2V de 1.3B genera videos de corta duracion con un coste computacional bajo, adecuado para creadores que necesitan borradores rapidos de animaciones o escenas.
- Animacion de imagenes fijas (I2V): con el modelo Fun Inp y el nodo del autor, se puede animar un retrato o una ilustracion aportando una imagen inicial y otra final, con modos de transicion configurables, util para teasers o contenido promocional.
- Entrenamiento de LoRAs de personajes o estilos: el autor documenta que con 20-30 imagenes y 6-12 epocas se puede entrenar una LoRA de caras en unos 20-30 minutos en una RTX 4070 Ti Super, lo que permite personalizar el modelo para un cliente o proyecto concreto.
- Investigacion sobre destilacion de modelos de difusion: el repositorio sirve como referencia practica de como aplicar destilacion por pasos y tecnicas de "boost" a un modelo de video, con notas transparentes sobre los compromisos calidad/movimiento.
- Integracion en pipelines de ComfyUI para automatizacion: el nodo personalizado y los workflows permiten encadenar generacion, transiciones y aplicacion de LoRAs dentro de un grafo de ComfyUI, facilitando la automatizacion por lotes.
- Generacion de video con bajo presupuesto de VRAM: al partir de un modelo de 1.3B, es viable en GPUs de gama media-alta, a diferencia de modelos de video de decenas de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.3B en safetensors requiere varios GB, y el repositorio completo ocupa 167 GB (incluye muchas variantes y LoRAs, no necesarias todas simultaneamente).
- GPU recomendadas: el autor menciona una RTX 4070 Ti Super para entrenamiento de LoRAs (20-30 minutos para 20-30 imagenes, 6-12 epocas). Para inferencia, GPUs consumer de gama alta (RTX 3090, 4070 Ti Super, 4080, 4090) son suficientes dado el tamano de 1.3B.
- Cabe en GPU consumer: si, segun las referencias del autor a hardware consumer.
- Opciones de despliegue: ComfyUI (con el nodo personalizado ComfyUI-DG-Wan2_1-OX3D), Diffusion Pipe para entrenamiento de LoRAs (requiere WSL para algunas optimizaciones). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput estimados: no disponibles; el autor indica que con menos pasos la animacion puede ser "mas aleatoria" y con mas pasos es mejor pero mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Pasos tipicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffSynth-Studio-Lora-Wan2.1-ComfyUI (este) | 1.3B (base) | T2V/I2V destilado + LoRAs | 4-6 (hasta 10+) | Apache 2.0 | Hugging Face, ComfyUI |
| Wan-AI/Wan2.1-T2V-1.3B (base) | 1.3B | T2V | 20-50 (tipico) | Apache 2.0 | Hugging Face |
| Wan2.1-Fun-1.3B-InP | 1.3B | I2V (inpainting) | no disponible | no disponible | Hugging Face (LoRAs convertidas en este repo) |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor califica todo el trabajo como experimental y admite no haber probado todas las situaciones posibles.
- Las versiones anteriores reducian significativamente el movimiento del video; las nuevas intentan corregirlo, pero los resultados varian y no son identicos entre variantes.
- En I2V, la LoRA puede fallar en el primer o ultimo fotograma porque el sistema intenta mantener las imagenes de inicio y fin, generando conflicto.
- Tea Cache puede entrar en conflicto con los modelos boosted, produciendo ruido extrano en el video; se recomienda desactivarlo o ajustar su valor.
- Con pocos pasos la animacion puede ser mas aleatoria; con mas pasos mejora pero aumenta el tiempo de generacion.
- No se documentan sesgos especificos, pero al ser un modelo de video generativo hereda los sesgos del dataset de entrenamiento del modelo base, no detallado aqui.
- Riesgo de alucinacion visual (artefactos, incoherencias temporales) inherente a los modelos de difusion de video, especialmente en configuraciones de pocos pasos.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Wan2.1 y de las LoRAs de terceros convertidas.
- El repositorio es muy grande (167 GB), lo que puede dificultar su descarga y almacenamiento; no es necesario descargar todas las variantes.
- El nodo personalizado requiere instalacion manual de dependencias via pip y puede presentar problemas si el ZIP se descomprime con carpetas anidadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Evados/DiffSynth-Studio-Lora-Wan2.1-ComfyUI
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Video de ejemplo I2V: https://youtu.be/QZfqqMpai9Y
- Video de ejemplo: https://www.youtube.com/watch?v=bXUYkfybOCE
- Herramienta de entrenamiento Diffusion Pipe: https://github.com/tdrussell/diffusion-pipe
