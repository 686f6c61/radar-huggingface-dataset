# AI-KSK/ksk-video-153-comfyui-workflows

## Resumen

AI-KSK/ksk-video-153-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como episodio 153 de la serie AI-KSK. Contiene 23 archivos JSON que encadenan distintos modelos de generación de vídeo controlada por pose: desde la conversión de una descripción textual en animación esquelética FBX con HyMotion hasta la extensión de clips con SVI 2.0, pasando por transferencia de pose con AnyPose 2511, conducción de un personaje con SCAIL y guiado estructural mediante Wan 2.2 Fun VACE.

El interés del repositorio reside en que documenta, nodo a nodo, cómo combinar seis grafos para cerrar el circuito de texto a vídeo con identidad estable: generación de movimiento, retargeting sobre una imagen fija, extracción de pose con ViTPose y YOLOv10, condicionamiento con VACE y extensión en bucle con SVI 2.0. Todos los pesos referenciados son de terceros (Wan 2.1/2.2, Qwen-Image-Edit, HyMotion, Uni3C, LoRAs SVI y Lightning) y no se redistribuyen en el repositorio, cuyo tamaño declarado es de 0,0 GB.

La licencia declarada es Apache 2.0 y la model card indica los idiomas inglés y chino. El repositorio se creó el 15 de noviembre de 2026, se actualizó el 14 de diciembre de 2026 y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows JSON para ComfyUI que orquestan modelos de difusión de vídeo, editores de imagen y detectores de pose de terceros |
| Parámetros totales | No disponible (los pesos referenciados van desde un text encoder Qwen 2.5 VL 7B hasta modelos Wan de 14B y un módulo VACE A14B) |
| Parámetros activos | No disponible (aunque se referencian checkpoints Wan 2.2 Fun A14B, no se detalla la configuración MoE de los expertos) |
| Longitud de contexto | No disponible (no aplica a un repositorio de workflows; el horizonte lo marca el número de frames de los modelos de vídeo) |
| Tipos de cuantización | Los checkpoints referenciados se distribuyen en fp16, bf16 y fp8 escalado (`Wan2_1_VAE_bf16`, `umt5-xxl-enc-bf16`, `qwen_2.5_vl_7b_fp8_scaled`, `Wan2_2-Animate-14B_fp8_scaled_e4m3fn_KJ_v2`) |
| Idiomas soportados | Inglés y chino (según las etiquetas de la model card; los prompts de los grafos aparecen en chino) |
| Licencia | Apache 2.0 (para el repositorio; los pesos de terceros tienen sus propias licencias) |
| Formato de pesos | No se incluyen pesos; se referencian archivos `.safetensors`, `.onnx` (`vitpose-l-wholebody.onnx`, `yolov10m.onnx`) y salidas `.fbx` / MP4 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo nuevo. Su contenido son grafos de ComfyUI que comparan tres vías distintas de condicionamiento por pose. HyMotion es un generador de movimiento guiado por un LLM: un codificador de texto alimenta una red de movimiento que emite animación esquelética exportada como FBX, con previsualización dentro del propio grafo (`HYMotionPreviewAnimation`). AnyPose 2511 es un modelo de edición de imagen afinado para transferencia de pose, que emplea un checkpoint base (`2511-AnyPose-base-000006250.safetensors`), un checkpoint auxiliar (`2511-AnyPose-helper-00006000.safetensors`) y un LoRA de aceleración de 4 pasos (`Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`).

VACE funciona como rama de control acoplada a Wan 2.2 Fun InP: el vídeo de pose entra por el nodo `WanVaceToVideo` y la referencia del personaje como condicionamiento de imagen, por lo que el grafo carga dos UNET (alta y baja escala de ruido) y un módulo VACE independiente por cada mitad. SCAIL ocupa una posición intermedia: utiliza un ControlNet Uni3C sobre Wan 2.1 14B y recibe pose 3D más imagen de referencia para conducir a un único intérprete durante secuencias más largas sin deriva de identidad. El sexto grafo combina la detección de pose con ViTPose whole-body y YOLOv10 con Wan Animate para los casos en que no existe FBX y la pose debe extraerse de metraje.

Entre los detalles operativos documentados: AnyPose se ejecuta en 4 pasos con CFG 1, muestreador `euler` y programador `simple`, a resolución 928×1664; el grafo VACE usa `KSamplerAdvanced` con `sa_solver_pece` y CFG 6; el grafo SVI ejecuta cuatro pasadas de `WanVideoSampler` a 6 pasos con `dpm++_sde/beta`, siete selectores de LoRA y siete nodos `VHS_VideoCombine`, uno por etapa, de modo que cada fragmento del bucle queda revisable por separado.

## Capacidades

- Generación de animación esquelética FBX a partir de una frase de acción, con vista previa en ComfyUI para detectar acciones incorrectas antes de renderizar.
- Transferencia de pose sobre una imagen fija de personaje con control explícito del presupuesto de píxeles (`ImageScaleToTotalPixels`) y condicionamiento por latente de referencia en lugar de descripción textual de la pose.
- Conducción de un solo personaje con pose 3D más imagen de referencia sobre secuencias largas mediante ControlNet Uni3C.
- Guiado estructural de vídeo con un vídeo de pose y una imagen de referencia, con muestreo de dos expertos (alta y baja escala de ruido) y planificación `sa_solver_pece`.
- Extensión en bucle de un clip existente con SVI 2.0 de vídeo a vídeo, manteniendo la identidad a través del camino de referencia.
- Extracción de pose desde metraje real con ViTPose whole-body y detección de personas con YOLOv10, como alternativa cuando no hay FBX.
- Utilidades auxiliares de segmentación de subtítulos incluidas entre los 23 archivos del repositorio (archivos JSON que no son grafos de ComfyUI).
- Soporte de prompts en inglés y chino.

## Casos de uso

- Animación de personajes desde guion: escribir una frase de acción, ejecutar HyMotion, revisar la previsualización esquelética y exportar el FBX antes de renderizar, lo que evita consumir tiempo de GPU en secuencias mal descritas.
- Vídeo de personaje con identidad estable a partir de una sola imagen: usar el grafo de SCAIL con pose 3D e imagen de referencia para conducir a un intérprete durante secuencias más largas que un clip convencional sin deriva de identidad.
- Recreación de coreografías sobre material filmado: extraer la pose de un vídeo real con ViTPose y YOLOv10 y emplear el grafo `kj新Pose Detection + Wan Animate` para transferir el movimiento a otro personaje sin disponer de FBX.
- Posicionamiento de personajes en escenas de producción: usar AnyPose 2511 con 4 pasos y CFG 1 para colocar un personaje en una pose concreta sobre una imagen de referencia a 928×1664, con un coste de inferencia reducido gracias al LoRA Lightning.
- Extensión de clips en producción de vídeo generativo: encadenar la pasada VACE con el grafo SVI de 116 nodos para alargar un plano fragmento a fragmento, con siete nodos de combinación que permiten revisar y descartar tramos intermedios.
- Prototipado de tuberías de vídeo controlado por pose para equipos de investigación: el repositorio documenta tres rutas de condicionamiento (LLM de movimiento, editores de imagen y ControlNet) sobre los mismos insumos, lo que facilita comparar enfoques con una configuración reproducible.
- Integración de subtítulos y control de segmentos en flujos de postproducción: los grafos auxiliares de segmentación de subtítulos permiten trocear el material antes de alimentar los modelos de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FVD, SSIM, LPIPS, exactitud de transferencia de pose ni latencias comparadas) y el repositorio no aporta tablas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los grafos de vídeo cargan pares de UNET de escala alta y baja (Wan 2.2 Fun A14B), un módulo VACE por mitad, el VAE `Wan2_1_VAE_bf16` y el text encoder `umt5-xxl-enc-bf16`, además de LoRAs SVI, capas Lynx y módulos Pusa en la misma sesión del grafo SVI, lo que sitúa el consumo muy por encima de una GPU de consumo.
- GPU recomendadas: no disponible en la documentación. Por el tamaño de los checkpoints referenciados (modelos Wan de 14B y módulos VACE A14B), el repositorio está orientado a aceleradores de memoria amplia tipo A100 o H100, aunque el autor no da recomendaciones concretas.
- Cabida en GPU de consumo: no disponible. El LoRA Lightning de 4 pasos de AnyPose y las variantes fp8 escaladas de Wan Animate reducen el coste de la transferencia de pose y de la animación, pero la model card no confirma que ningún grafo completo quepa en tarjetas como RTX 4090.
- Opciones de despliegue: ComfyUI con `ComfyUI-WanVideoWrapper` (nodos `WanVideo*`), VideoHelperSuite (`VHS_VideoCombine`), KJNodes (`ImageResizeKJv2` y nodos puente) y el paquete de nodos de HyMotion. También requiere `vitpose-l-wholebody.onnx` y `yolov10m.onnx` en la carpeta de modelos de detección.
- Latencia y throughput estimados: no disponibles. Solo se documentan parámetros de muestreo: 4 pasos y CFG 1 para AnyPose; `KSamplerAdvanced` con CFG 6 y `sa_solver_pece` para VACE; cuatro pasadas de 6 pasos con `dpm++_sde/beta` en el grafo SVI.
- Espacio en disco: la model card advierte de que el grafo SVI por sí solo referencia capas Lynx, módulos VACE, Pusa y LoRAs SVI en una misma sesión, por lo que se necesita margen de almacenamiento considerable.

## Comparativa con modelos similares

| Elemento | AI-KSK/ksk-video-153-comfyui-workflows | ComfyUI-WanVideoWrapper | Repositorio de pesos Wan 2.2 Fun VACE |
|---|---|---|---|
| Tipo | Grafos de workflow JSON | Paquete de nodos de ComfyUI | Pesos de modelo |
| Qué aporta | Orquestación documentada de 6 grafos y 23 archivos | Implementación de los nodos `WanVideo*` | Modelo de difusión de vídeo con rama de control |
| Parámetros | No aplica (0,0 GB de repo) | No aplica | Modelos de la familia 14B con módulos A14B |
| Licencia | Apache 2.0 | No disponible en la información | No disponible en la información |
| Descargas / likes | 0 / 0 | No disponible | No disponible |

Como alternativa de la misma categoría se puede citar cualquier colección de workflows de ComfyUI para vídeo guiado por pose publicada en Hugging Face, pero la información disponible no permite establecer una comparación cuantitativa con ellas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar los checkpoints de terceros listados (Wan 2.1/2.2, AnyPose, HyMotion, Uni3C, SVI, LoRAs Lightning, VAE, text encoder y modelos ONNX de detección), los grafos no funcionan.
- Las licencias de los pesos de terceros no se documentan en la model card; la licencia Apache 2.0 del repositorio no cubre necesariamente esos modelos, por lo que hay que verificar cada uno antes de un uso comercial.
- Los grafos SVI y VACE esperan pares de checkpoints de alta y baja escala de ruido y fallan de forma explícita si solo se proporciona una de las dos mitades.
- Riesgo de deriva de identidad en secuencias largas si se altera el camino de referencia, aunque el objetivo declarado de SCAIL y SVI sea precisamente mantener la coherencia.
- La generación de movimiento con HyMotion depende de un LLM y de una red de movimiento; la model card no documenta tasas de acierto ni de error por tipo de acción, por lo que conviene validar con la previsualización antes de renderizar.
- No hay datos de sesgos, alucinación ni de calidad multilingüe en la documentación; las etiquetas de idioma solo citan inglés y chino.
- No se han publicado benchmarks ni requisitos de hardware verificados, de modo que las estimaciones de VRAM y rendimiento quedan pendientes de medición propia.
- El repositorio está orientado a ComfyUI: no se describen rutas de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI, que en cualquier caso no aplican a un grafo de difusión de vídeo.
- El grafo SVI combina 116 nodos y cuatro pasadas de muestreo en una sola sesión, lo que eleva el consumo de memoria y requiere margen en disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-153-comfyui-workflows
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
