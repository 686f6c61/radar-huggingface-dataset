# AmaLS367/Wan2.1-T2V-1.3B-AmaFloat

## Resumen

Wan2.1-T2V-1.3B-AmaFloat es una version reempaquetada del modelo de generacion de video texto-a-video Wan2.1 T2V 1.3B de Wan-AI, distribuida por el usuario AmaLS367 en un formato propietario de compresion sin perdida denominado AmaFloat. No se trata de un modelo nuevo ni de un fine-tuning: los 825 tensores del checkpoint BF16 original de Comfy-Org se almacenan comprimidos y se restauran a sus valores BF16 exactos justo antes de ejecutar cada capa, de modo que las salidas son identicas a las del modelo de referencia.

El interes de esta publicacion radica en la eficiencia de memoria: el archivo ocupa 1,952 GB en disco (un 31,2 % menos que el BF16 original) y reduce el peso del denoiser en VRAM de 2.704 MiB a 1.922 MiB. Segun la model card, el modelo puede ejecutarse en una GPU de portatil con 4 GB de VRAM (RTX 3050 Laptop), generando clips de 832x480 con 49 fotogramas a 16 fps en unos 15 minutos.

La relevancia actual es practica: permite ejecutar modelos de difusion de video de 1,3B parametros en hardware de consumo, a costa de un formato propietario que solo es compatible con los nodos de ComfyUI de AmaFloat y no con diffusers ni con el cargador estandar de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser transformer) para generacion de video texto-a-video, base Wan2.1-T2V-1.3B |
| Parametros totales | 1.3B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; ventana de video no especificada) |
| Tipos de cuantizacion | Almacenamiento comprimido sin perdida AmaFloat con restauracion a BF16 exacto; 307 de 825 tensores comprimidos, el resto almacenados tal cual |
| Idiomas soportados | no disponible (prompts de texto gestionados por el text encoder UMT5-XXL externo) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf.safetensors` (formato propietario AmaFloat; no legible por diffusers ni por el cargador estandar de ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un reempaquetado del checkpoint BF16 de Wan2.1-T2V-1.3B publicado por Comfy-Org, que a su vez deriva de los pesos originales de Wan-AI. No se ha reentrenado: la model card indica explicitamente que "solo se ha cambiado el formato de almacenamiento". La arquitectura subyacente corresponde al denoiser transformer de Wan2.1 para texto-a-video, acompanado en el pipeline por el text encoder UMT5-XXL y el VAE `wan_2.1_vae`. No se proporcionan en la informacion disponible datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de esta distribucion es el propio formato AmaFloat: mantiene los pesos comprimidos en VRAM y descomprime cada capa a BF16 exacto justo antes de su ejecucion. La verificacion publicada compara los 825 tensores decodificados con el original (identicos) y reproduce el muestreo en ComfyUI 0.50.0 con dos semillas, obteniendo latentes identicos. El sobrecoste medido es de un 2,4 % por paso (1.829,6 ms frente a 1.873,2 ms), reducible al 1,0 % configurando `budget_mb` a 768 en lugar de 0.

## Capacidades

- Generacion de video a partir de prompts de texto (pipeline `text-to-video`).
- Resolucion de salida validada en los ejemplos: 832x480, 49 fotogramas a 16 fps.
- Muestreo con scheduler `uni_pc`, 30 pasos, CFG 6 y shift 8 en los clips de ejemplo.
- Integracion con ComfyUI mediante nodos propios (AmaFloat Load Compressed Model), sustituyendo al cargador estandar de modelo de difusion.
- Compatibilidad con LoRA segun la guia del repositorio.
- Ejecucion en GPU NVIDIA con driver 550 o superior, en Windows o Linux.
- No soporta tool calling, agentes, ni capacidades de lenguaje; esas funciones, si se necesitan, dependen del text encoder externo.

## Casos de uso

- Generacion de clips cortos en equipos modestos: con 4 GB de VRAM y una RTX 3050 Laptop se pueden producir clips de 832x480 y 49 fotogramas en unos 15 minutos, lo que permite prototipar ideas de video sin alquilar GPU en la nube.
- Creacion de material para redes sociales y pruebas de concepto: plano secuencia o travelling de pocos segundos (por ejemplo, un zorro corriendo en la nieve o un plano aereo de un faro al atardecer) generados localmente para validar guiones o estilos.
- Flujos de trabajo en ComfyUI para artistas tecnicos: al integrarse como nodo en el grafo estandar de Wan2.1, se puede encadenar con el text encoder UMT5-XXL y el VAE de Comfy-Org y reutilizar workflows existentes.
- Iteracion con LoRA sobre hardware de consumo: la guia del repositorio documenta el uso con LoRA, lo que facilita adaptar el modelo a estilos concretos sin salir de una GPU de gama de entrada.
- Demostraciones y formacion: la reduccion de 31,2 % en disco y de casi 800 MiB de VRAM en el denoiser facilita distribuir el modelo en entornos docentes o talleres con equipos limitados.
- Experimentacion con compresion sin perdida de modelos de difusion: el propio repositorio AmaFloat y su guia de difusion sirven como caso practico para medir el compromiso memoria/velocidad en pipelines reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (como VBench u otros) en la informacion disponible. Si se publican mediciones internas comparando BF16 frente a AmaFloat:

| Metrica | BF16 | AmaFloat |
|---|---:|---:|
| Peso del checkpoint en disco | no disponible | 1,952 GB (-31,2 %) |
| Peso del denoiser en VRAM | 2.704 MiB | 1.922 MiB |
| Pico de VRAM durante el muestreo | 3.370 MiB (benchmark) / 3.344 MiB (semilla) | 2.474 MiB |
| Tiempo por paso del transformer | 1.829,6 ms | 1.873,2 ms (+2,4 %) |
| Latentes frente al original (2 semillas) | referencia | identicos |

Las condiciones del benchmark son: clip mas corto y de menor resolucion que los ejemplos, ComfyUI 0.48.0 con VRAM dinamica, scheduler Euler, CFG 5 y acondicionamiento aleatorio en lugar de text encoder. Los tiempos por paso se miden con `budget_mb` a 0; con `budget_mb` a 768 el sobrecoste baja al 1,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el denoiser ocupa 1.922 MiB; el pico medido durante el muestreo es de 2.474 MiB con acondicionamiento aleatorio, lo que requiere sumar aparte el text encoder UMT5-XXL y el VAE.
- GPU recomendadas: no se indican modelos de gama alta; los ejemplos y benchmarks se han ejecutado en una RTX 3050 Laptop de 4 GB.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB de VRAM o mas, segun la model card.
- Opciones de despliegue: ComfyUI con los nodos AmaFloat (version 0.2.3 o superior, recomendada para GPUs pequenas); diffusers y el cargador estandar de ComfyUI no pueden leer el archivo `.amaf.safetensors`.
- Requisitos de software: GPU NVIDIA con driver 550 o superior, en Windows o Linux; instalacion de los nodos con un solo comando y sin compilacion.
- Latencia y throughput estimados: unos 15 minutos por clip de 832x480 y 49 fotogramas a 16 fps con 30 pasos en una RTX 3050 Laptop de 4 GB; 1.873,2 ms por paso del transformer en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / video | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B-AmaFloat | 1.3B | 49 fotogramas a 16 fps, 832x480 en ejemplos | Identico al BF16 original; 2,4 % mas lento por paso, pico 2.474 MiB | Apache-2.0 | Hugging Face, formato `.amaf.safetensors`, solo ComfyUI con nodos AmaFloat |
| Wan-AI/Wan2.1-T2V-1.3B (original) | 1.3B | no disponible en la informacion | Referencia de comparacion | Apache-2.0 | Hugging Face |
| Comfy-Org/Wan_2.1_ComfyUI_repackaged (BF16) | 1.3B | no disponible en la informacion | 1.829,6 ms por paso, 2.704 MiB en VRAM, pico 3.370 MiB | Apache-2.0 | Hugging Face, formato safetensors BF16 compatible con ComfyUI estandar |
| Sana-600M-1024px-AmaFloat | 600M (segun nombre) | no disponible | no disponible | no disponible | Hugging Face, mismo autor y formato AmaFloat |

## Limitaciones y advertencias

- Formato propietario: el archivo `.amaf.safetensors` no lo leen diffusers ni el cargador estandar de ComfyUI; obliga a instalar los nodos AmaFloat, dependientes del proyecto GitHub del autor.
- Dependencia de terceros: el nodo debe ser version 0.2.3 o superior; versiones anteriores pueden agotar la VRAM cuando cambia el prompt en GPUs pequenas.
- Rendimiento ligeramente inferior: un 2,4 % mas lento por paso con `budget_mb` a 0; solo baja al 1,0 % con `budget_mb` a 768, lo que implica renunciar al minimo de VRAM.
- Riesgo de alucinacion y calidad visual: no se proporcionan evaluaciones de calidad perceptiva ni benchmarks de video en la informacion disponible; las limitaciones del modelo base Wan2.1-T2V-1.3B remiten a la model card upstream.
- Idiomas: no disponibles; el manejo linguistico de prompts depende del text encoder UMT5-XXL externo.
- Licencia: Apache-2.0 para este reempaquetado; el uso comercial queda sujeto tambien a las condiciones de los pesos y del text encoder y VAE de Comfy-Org y Wan-AI.
- Integridad: la model card afirma que el archivo fuente coincidia con su SHA-256 upstream y que los latentes coinciden con el original en dos semillas; no obstante, no se han publicado verificaciones independientes.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad y el soporte son minimos.
- Aplicabilidad: al ser solo un cambio de almacenamiento, no aporta mejoras de calidad ni de velocidad respecto al BF16 original; su unico valor es la reduccion de disco y VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat
- Modelo base Wan-AI/Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Checkpoint BF16 de Comfy-Org: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Guia de instalacion en ComfyUI: https://github.com/AmaLS367/AmaFloat/blob/master/comfyui/README.md
- Guia de difusion y metodo de test: https://github.com/AmaLS367/AmaFloat/blob/master/docs/diffusion.md
- Pesos del modelo: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/wan2.1_t2v_1.3B_bf16.amaf.safetensors
- Clips de ejemplo: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/assets/fox.mp4 y https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/assets/sea.mp4
- Fotogramas originales de ejemplo: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/examples/fox_frames.zip y https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/examples/sea_frames.zip
- Manifiesto de hashes: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/manifest.json
- Modelo relacionado del mismo autor: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat
