# AmaLS367/Wan2.1-T2V-1.3B-AmaFloat

## Resumen

Wan2.1-T2V-1.3B-AmaFloat es una version recomprimida sin perdidas del modelo de difusion texto-a-video Wan2.1 T2V 1.3B de Wan-AI, publicada por el usuario AmaLS367 con el formato de compresion propio AmaFloat. No es un modelo nuevo ni un reentrenamiento: los pesos conservan exactamente sus valores BF16 originales y el objetivo es reducir el espacio en disco y en VRAM manteniendo salidas identicas bit a bit.

El repo pesa 1,952 GB en lugar de los 2,838 GB del checkpoint BF16 de origen (un 31,2 % menos). La compresion se aplica tensor a tensor y cada capa se decodifica en GPU justo antes de ejecutarse, de modo que el modelo permanece comprimido en memoria durante la inferencia. La validacion del autor indica que los 825 tensores se decodifican de forma identica al original y que los latentes generados en ComfyUI coinciden.

Su relevancia practica es que permite ejecutar un modelo de generacion de video de 1.300 millones de parametros en GPUs de gama baja: el autor lo ha ejecutado en una RTX 3050 Laptop con 4 GB de VRAM, con un pico de 2.474 MiB frente a 3.370 MiB del BF16. La contrapartida es que requiere nodos especificos de ComfyUI y no es legible por cargadores estandar ni por diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion texto-a-video (backbone transformer de Wan2.1) |
| Parametros totales | 1,3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; condicionado por prompt) |
| Tipos de cuantizacion | ninguno: pesos BF16 exactos, compresion sin perdidas AmaFloat; el text encoder aparte se distribuye en fp8_e4m3fn escalado |
| Idiomas soportados | no disponible (prompts de texto via text encoder UMT5-XXL) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf.safetensors` (formato AmaFloat, requiere nodos AmaFloat en ComfyUI) |

Datos adicionales: tamano del repo 2,0 GB (1,952 GB en GB decimales), 825 tensores, de los cuales 307 estan comprimidos; pipeline `text-to-video`; modelo base `Wan-AI/Wan2.1-T2V-1.3B`; checkpoint BF16 de referencia para ComfyUI de Comfy-Org; creado y actualizado el 2026-12-24; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se ha entrenado ningun modelo nuevo: el contenido es el modelo de difusion de Wan2.1 T2V 1.3B, un transformer de difusion de 1.300 millones de parametros para generacion de video a partir de texto, con checkpoint BF16 preparado por Comfy-Org para su uso en ComfyUI. La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en la model card upstream de Wan-AI.

La innovacion tecnica de esta publicacion es unicamente el formato de almacenamiento. AmaFloat es una compresion sin perdidas con decodificacion perezosa por capas en la GPU: el transformer no se descomprime entero al cargar, sino que cada capa se decodifica justo antes de su ejecucion y permanece comprimida en VRAM. El autor reporta que 307 de los 825 tensores estan comprimidos y el resto se almacenan tal cual. El sobrecoste medido es de un 2,4 % por paso de transformer (1.873,2 ms frente a 1.829,6 ms), que baja al 1,0 % configurando `budget_mb` a 768 en lugar de 0. La verificacion incluye comparacion tensor a tensor de los 825 tensores y comparacion de latentes en ComfyUI 0.50.0 con dos semillas, ambos identicos.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante difusion, con prompts descriptivos en lenguaje natural.
- Resoluciones y duraciones de ejemplo verificadas: 832x480, 49 fotogramas a 16 fps, 30 pasos, sampler uni_pc, CFG 6, shift 8.
- Compatible con flujos de trabajo de ComfyUI para Wan2.1 y con LoRA segun la guia del autor.
- Preserva exactamente el comportamiento del modelo original: no hay degradacion de calidad por cuantizacion.
- No incluye text encoder ni VAE: deben descargarse por separado (`umt5_xxl_fp8_e4m3fn_scaled.safetensors` y `wan_2.1_vae.safetensors` de Comfy-Org).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo.

## Casos de uso

- Generacion de video en equipos de gama baja: con un pico de 2.474 MiB de VRAM durante el muestreo, permite crear clips de 480p en GPUs consumer de 4 GB como una RTX 3050 Laptop, algo inviable con el checkpoint BF16 de 2,838 GB en disco y 3.370 MiB de pico.
- Prototipado de pipelines texto-a-video en ComfyUI: al sustituir el nodo estandar de carga por el nodo AmaFloat y mantener el resto del grafo de Wan2.1, se puede iterar sobre prompts, samplers y CFG sin cambiar la calidad respecto al modelo original.
- Automatizacion de clips cortos para redes sociales: 49 fotogramas a 16 fps equivalen a unos 3 segundos, utiles para fondos animados, b-roll generado o piezas verticales y horizontales.
- Pruebas de integracion de LoRA: la guia del autor documenta el uso de LoRA con este formato, lo que permite evaluar estilos o conceptos adicionales sobre Wan2.1 1.3B con el ahorro de memoria del formato comprimido.
- Investigacion sobre compresion de modelos de difusion: al ser verificable bit a bit, sirve como caso de estudio reproducible para medir el compromiso entre ahorro de memoria y latencia por paso en un modelo de difusion real.
- Despliegue en entornos con almacenamiento limitado: reduce el peso del checkpoint de 2,838 GB a 1,952 GB, relevante en imagenes de contenedor o equipos con disco pequeno donde se cachean varios modelos.
- Generacion de video offline en portatiles con Windows o Linux y driver NVIDIA 550 o superior, sin necesidad de compilar nada (los nodos AmaFloat se instalan con un comando).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (por ejemplo, evaluaciones de generacion de video) en la informacion disponible. Los unicos datos son de rendimiento y memoria en una RTX 3050 Laptop con 4 GB, segun el autor:

| Metrica (ComfyUI 0.48.0, 480x320, 17 frames, 10 steps, CFG 5, euler) | BF16 | AmaFloat |
|---|---:|---:|
| Pesos del denoiser en VRAM | 2704 MiB | 1922 MiB |
| Pico de VRAM durante el muestreo | 3370 MiB | 2474 MiB |
| Tiempo por paso de transformer | 1829,6 ms | 1873,2 ms (+2,4 %) |
| Latentes | — | identicos |

Medicion complementaria con ComfyUI 0.50.0, 5 pasos y condicionamiento aleatorio: latentes identicos en dos semillas; pico de VRAM de 2474 MiB frente a 3344 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,5 GB en pico para el denoiser durante el muestreo (2.474 MiB medidos), sin contar text encoder ni VAE; el text encoder UMT5-XXL en fp8 y el VAE anaden consumo adicional.
- GPU recomendadas: funciona en una RTX 3050 Laptop de 4 GB segun el autor; cualquier NVIDIA con driver 550 o superior deberia beneficiarse. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer de gama baja a partir de 4 GB de VRAM, con las limitaciones de resolucion y longitud de clip indicadas.
- Opciones de despliegue: exclusivamente mediante el nodo "AmaFloat Load Compressed Model" de ComfyUI con los nodos AmaFloat (version 0.2.3 o posterior en GPUs pequenas); el cargador estandar de ComfyUI y diffusers no pueden leer este archivo.
- Latencia y throughput: aproximadamente 15 minutos por clip de 832x480, 49 fotogramas y 30 pasos en una RTX 3050 Laptop de 4 GB, incluyendo text encoder y VAE; 1.873,2 ms por paso de transformer en la configuracion de benchmark.
- Requisitos de sistema: NVIDIA con driver 550 o mas reciente, Windows o Linux, sin compilacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B-AmaFloat | 1,3B | generacion de video; 49 frames a 16 fps en los ejemplos | `.amaf.safetensors`, 1,952 GB | Apache-2.0 | repo propio, requiere nodos AmaFloat |
| Wan-AI/Wan2.1-T2V-1.3B (original) | 1,3B | igual que el anterior | pesos originales, tamano no indicado en la informacion | Apache-2.0 | Hugging Face, ecosistema estandar |
| Wan2.1 T2V 1.3B BF16 (Comfy-Org repackaged) | 1,3B | igual que el anterior | safetensors BF16, 2,838 GB | Apache-2.0 | Hugging Face, cargador estandar de ComfyUI |

El modelo no tiene alternativas comparables en rendimiento dentro de la informacion disponible: no se han publicado metricas de calidad que permitan comparar con otros modelos texto-a-video. Respecto a las dos variantes del mismo modelo, la unica diferencia es el formato de almacenamiento y el ahorro de memoria.

## Limitaciones y advertencias

- Formato propietario: el archivo `.amaf.safetensors` no se puede cargar con diffusers ni con el cargador estandar de ComfyUI; exige los nodos AmaFloat y, en GPUs pequenas, la version 0.2.3 o posterior (versiones anteriores podian agotar la VRAM al cambiar el prompt).
- Dependencia de hardware: requiere GPU NVIDIA con driver 550 o superior; no hay soporte documentado para AMD, Apple Silicon ni CPU.
- Sobrecoste de latencia: 2,4 % por paso con `budget_mb` a 0, reducible a 1,0 % con `budget_mb` a 768.
- Componentes ausentes: no incluye text encoder ni VAE, que hay que descargar aparte y que anaden VRAM y tiempo.
- Sesgos y alucinacion visual: no hay informacion especifica en la model card; el autor remite a la card upstream de Wan-AI para uso previsto y limitaciones.
- Licencia Apache-2.0: permite uso comercial siempre que se cumplan las obligaciones de atribucion y aviso; los pesos originales son de Wan-AI y el repackaging BF16 de Comfy-Org.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no hay datos de calidad de generacion publicados, por lo que conviene validar en el propio caso de uso antes de llevarlo a produccion.
- El modelo base de 1,3B es la variante pequena de la familia Wan2.1; no hay datos en la informacion proporcionada que indiquen su calidad frente a variantes mayores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Checkpoint BF16 para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/tree/main/split_files
- Proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Guia de difusion de AmaFloat: https://github.com/AmaLS367/AmaFloat/blob/master/docs/diffusion.md#wan21-13b-in-comfyui
- Guia de nodos para ComfyUI: https://github.com/AmaLS367/AmaFloat/blob/master/comfyui/README.md
- Ejemplo de video (zorro): https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/assets/fox.mp4
- Ejemplo de video (olas): https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/resolve/main/assets/sea.mp4
- Manifiesto de hashes: https://huggingface.co/AmaLS367/Wan2.1-T2V-1.3B-AmaFloat/blob/main/manifest.json
