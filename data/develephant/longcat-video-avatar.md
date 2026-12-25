# develephant/LongCat-Video-Avatar

## Resumen

LongCat-Video-Avatar es un modelo de difusion para generacion de video a partir de una imagen (pipeline image-to-video) desarrollado originalmente por meituan-longcat y republicado en este repositorio por el usuario develephant como paquete de archivos individuales (single-file) listos para usar en ComfyUI. El repositorio es un reempaquetado del modelo base meituan-longcat/LongCat-Video-Avatar-1.6, orientado a simplificar la instalacion manual de los pesos en la estructura de carpetas de ComfyUI.

El problema que resuelve es de despliegue y accesibilidad: agrupa en un unico punto los componentes necesarios para la inferencia (modelo de difusion en int8, dos LoRAs en bf16, text encoder UMT5-XXL en fp16 e int8 y el VAE Wan 2.1) de modo que el usuario no tenga que rastrear cada archivo en el repositorio original. El repositorio ocupa 37,1 GB.

Es relevante ahora por su encaje en el ecosistema ComfyUI y por su licencia MIT, que facilita tanto el uso comercial como la redistribucion. Se trata de un modelo especializado en avatar de video, no de un modelo de lenguaje: no dispone de arquitectura transformer autoregresiva ni de ventana de contexto en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (image-to-video), con text encoder UMT5-XXL y VAE Wan 2.1 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | int8 (modelo de difusion y text encoder en variante convrot), bf16 (LoRAs), fp16 (text encoder UMT5-XXL), fp8/GGUF no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para ComfyUI) |

Archivos incluidos en el repositorio:

| Archivo | Carpeta destino en ComfyUI | Precision |
|---|---|---|
| longcat-avatar-1.6_int8_convrot.safetensors | models/diffusion_models/ | int8 |
| longcat-avatar-1.6_dmd_lora_rank128_bf16.safetensors | models/loras/ | bf16, rango 128 |
| longcat-avatar-1.6_opsd_lora_rank128_bf16.safetensors | models/loras/ | bf16, rango 128 |
| umt5_xxl_fp16.safetensors | models/text_encoders/ | fp16 |
| umt5_xxl_int8_convrot.safetensors | models/text_encoders/ | int8 |
| wan_2.1_vae.safetensors | models/vae/ | no especificada |

## Arquitectura y entrenamiento

LongCat-Video-Avatar es un modelo de difusion para video, clasificado en el pipeline image-to-video: genera una secuencia de video a partir de una imagen de entrada, en el caso de un avatar a partir de una imagen de la persona junto con el condicionamiento correspondiente. El repositorio no documenta la arquitectura interna del denoiser (tipo de backbone, atencion, numero de capas o dimensiones) ni el proceso de entrenamiento (tokens, dataset, RLHF/DPO o tecnicas equivalentes), por lo que esos datos deben considerarse no disponibles en esta ficha.

Los componentes tecnicos visibles en el reempaquetado son: un text encoder UMT5-XXL (variante XXL, disponible en fp16 e int8) encargado de codificar el prompt; un VAE Wan 2.1 para codificar y decodificar el espacio latente de video; y dos LoRAs de rango 128 en bf16 (etiquetadas como DMD y OPSD) que actuan como aceleradores o adaptadores sobre el modelo de difusion. El modelo de difusion principal se distribuye en int8 con la etiqueta "convrot". El hecho de que se trate de un reempaquetado implica que no hay innovaciones propias en este repositorio: toda la arquitectura y el entrenamiento corresponden al modelo base de meituan-longcat.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video), orientada a avatar.
- Condicionamiento por texto mediante el text encoder UMT5-XXL.
- Uso de dos LoRAs de rango 128 (DMD y OPSD) para acelerar o adaptar la generacion.
- Integracion directa en ComfyUI mediante archivos single-file safetensors.
- Ejecucion en precision reducida (int8) para el denoiser y el text encoder.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplican (no es un modelo de lenguaje).

## Casos de uso

- Creacion de avatares animados para redes sociales: a partir de una foto de la persona y un prompt, el modelo genera clips de video con imagen coherente; encaja en flujos de ComfyUI donde se encadenan nodos de imagen, condicionamiento y guardado.
- Prototipado de contenido de video para marketing: iteracion rapida sobre avatares y escenarios usando los archivos ya preparados en las carpetas de ComfyUI, sin necesidad de configurar entornos Python complejos.
- Integracion en pipelines de generacion de video automatizada: el formato single-file safetensors permite cargar los pesos en nodos de ComfyUI y encadenarlos con otros modelos del ecosistema (VAE, text encoders, LoRAs).
- Experimentacion con LoRAs: las dos LoRAs de rango 128 incluidos (DMD y OPSD) permiten comparar variantes de aceleracion o estilo en el mismo repositorio y flujo.
- Generacion de video para personajes virtuales o doblaje visual: al ser un modelo especifico de avatar, es adecuado para animar retratos y mantener la identidad facial en la secuencia.
- Despliegue en entornos con memoria limitada: la disponibilidad de variantes int8 del denoiser y del text encoder reduce el requisito de VRAM frente a las versiones en punto flotante.
- Redistribucion o empaquetado en productos propios: la licencia MIT permite integrar los archivos en herramientas o distribuciones comerciales, respetando la atribucion y los avisos de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un reempaquetado de archivos para ComfyUI y no incluye metricas de calidad, FID, FVD ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en el repositorio. El tamano del repositorio es de 37,1 GB, lo que da una cota superior del conjunto de pesos; con el denoiser en int8 y el text encoder en int8 la inferencia puede requerir menos VRAM que la version en punto flotante, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponibles. No se indica hardware probado.
- Cabeza en GPU de consumo: no disponible. Dado el volumen de pesos (37,1 GB en el repositorio, aunque no todos los archivos se cargan simultaneamente), no se puede confirmar que encaje en tarjetas con 12-24 GB de VRAM sin datos adicionales.
- Opciones de despliegue: ComfyUI (formato single-file y estructura de carpetas documentada). Soporte para vLLM, llama.cpp, Ollama o TGI: no aplica, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La presencia de LoRAs DMD y OPSD sugiere mecanismos de aceleracion, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Parametros | Contexto |
|---|---|---|---|---|---|
| develephant/LongCat-Video-Avatar (reempaquetado) | image-to-video (avatar) | MIT | Hugging Face, single-file ComfyUI | No disponible | No aplica |
| meituan-longcat/LongCat-Video-Avatar-1.6 (modelo base) | image-to-video (avatar) | No disponible en esta ficha | Hugging Face | No disponible | No aplica |
| Otros modelos image-to-video de la misma categoria | image-to-video | No disponible | No disponible | No disponible | No aplica |

La unica comparativa directa documentada es frente al modelo base meituan-longcat/LongCat-Video-Avatar-1.6, del que este repositorio es un reempaquetado; la diferencia practica es la organizacion de los archivos para ComfyUI y el uso de cuantizacion int8 con etiqueta convrot. No se dispone de datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo entrenado por develephant; cualquier problema de calidad, sesgos o comportamiento del modelo debe atribuirse al modelo base meituan-longcat/LongCat-Video-Avatar-1.6.
- No se documentan sesgos conocidos ni del modelo ni de los datos de entrenamiento en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo de difusion para video, puede generar artefactos, incoherencias temporales o deformaciones de la identidad facial; no hay evaluaciones publicadas en este repositorio.
- No se especifican idiomas soportados, por lo que el rendimiento del text encoder UMT5-XXL con prompts en distintos idiomas no esta verificado en esta ficha.
- La licencia es MIT, lo que permite uso comercial y redistribucion; no obstante, conviene revisar la licencia del modelo base y de los componentes incluidos (VAE Wan 2.1, text encoder UMT5-XXL) por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.
- Los pesos se distribuyen en int8 y bf16; no se documentan efectos de la cuantizacion en la calidad del video generado.
- Las rutas de instalacion indicadas en la model card estan pensadas para ComfyUI; usarlas en otros entornos requiere adaptar la carga de safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/develephant/LongCat-Video-Avatar
- Modelo base original: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
