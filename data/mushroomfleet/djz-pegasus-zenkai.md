# mushroomfleet/djz-Pegasus-Zenkai

## Resumen

djz Pegasus Zenkai es un checkpoint de generacion de imagenes a partir de texto (text-to-image) obtenido mediante ajuste fino de Stable Diffusion 2.1-768. Lo desarrolla Drift Johnson (djz) y lo publica la organizacion mushroomfleet en Hugging Face. El modelo esta entrenado sobre los estilos Zenkai con un metodo nuevo de entrenamiento de conceptos en paralelo: incorpora 125 modelos de estilo nuevos ademas de los 230 originales del conjunto de datos Zenkai Beta1, con 7.500 imagenes y unos 225.000 pasos de entrenamiento.

El modelo esta pensado para generar imagenes en una gran variedad de estilos artisticos controlados mediante palabras clave de activacion (style triggers) o comodines de caption propios de la coleccion Zenkai. Por el nuevo metodo de entrenamiento, produce imagenes distintas de Johnson Diffusion Zenkai incluso con el mismo prompt. Se distribuye en formato safetensors (fp16, podado), en el .ckpt original y en cinco cuantizaciones GGUF destinadas a stable-diffusion.cpp.

Su relevancia practica radica en que ofrece un checkpoint SD 2.1-768 con cientos de estilos integrados y versiones cuantizadas de 1,74 a 2,04 GB, lo que permite ejecutarlo en equipos con recursos limitados de VRAM mediante stable-diffusion.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (Stable Diffusion 2.1-768, v-prediction, 768x768) |
| Parametros totales | 1.303.609.230 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_1, Q5_0, Q4_1, Q4_0; pesos originales en fp16 |
| Idiomas soportados | No disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (fp16, podado), ckpt (pickle PyTorch), GGUF |

## Arquitectura y entrenamiento

Es un modelo de difusion latente derivado de Stable Diffusion 2.1-768, con prediccion v (v-prediction) y resolucion nativa de 768x768. El checkpoint esta podado y en fp16. El ajuste fino se realizo con 7.500 imagenes durante aproximadamente 225.000 pasos, sobre los estilos Zenkai: 230 estilos originales del conjunto Beta1 mas 125 estilos nuevos, lo que da un total de 355 estilos integrados.

La innovacion destacada por el autor es un metodo nuevo de entrenamiento de conceptos en paralelo, que hace que el modelo genere imagenes diferentes de Johnson Diffusion Zenkai con el mismo prompt. El prompting se realiza igual que en el resto de checkpoints Zenkai: de forma normal, con palabras de activacion de estilo o con los comodines de caption de Zenkai. Las listas de disparadores, los conjuntos de captions y la guia completa de prompting estan en el repositorio de la coleccion Zenkai. No se informa de datos sobre el dataset de entrenamiento mas alla del numero de imagenes, ni de tecnicas de RLHF/DPO (no aplicables a un modelo de difusion).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 768x768 con SD 2.1-768.
- Control de estilo mediante palabras de activacion (style triggers) y comodines de caption Zenkai.
- Cobertura de 355 estilos (230 de Beta1 mas 125 nuevos) en un unico checkpoint.
- Prediccion v (v-prediction), lo que requiere muestreadores compatibles con v-prediction.
- Ejecucion en CPU o GPU con recursos limitados mediante las cuantizaciones GGUF de stable-diffusion.cpp.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de ilustraciones con estilo controlado: el modelo permite seleccionar uno de los 355 estilos mediante palabras de activacion, adecuado para producir series visuales coherentes con una identidad estetica concreta.
- Prototipado de conceptos artisticos: con un unico checkpoint se pueden explorar multiples estilos sin cambiar de modelo, lo que agiliza la iteracion en diseno grafico.
- Ejecucion en equipos con poca VRAM: las cuantizaciones GGUF (Q4_0 de 1,74 GB a Q8_0 de 2,04 GB) permiten generar imagenes con stable-diffusion.cpp en portatiles o GPUs de gama media.
- Creacion de material para proyectos personales o de investigacion sobre estilos: el modelo sirve como base para estudiar el efecto del entrenamiento de conceptos en paralelo frente a Johnson Diffusion Zenkai.
- Base para fusiones y apilado de LoRA: al ser un checkpoint SD 2.1-768 estandar, puede combinarse con LoRA o LyCORIS de la coleccion Zenkai, o con el LoRA LCM de 4 pasos del mismo autor para reducir pasos de inferencia.
- Generacion de imagenes en entornos sin GPU dedicada: la version GGUF en CPU ofrece una via de despliegue para demostraciones y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint original en fp16 ocupa aproximadamente 2,6 GB de pesos (1.303.609.230 parametros), por lo que se recomienda al menos 4-6 GB de VRAM para inferencia a 768x768 con el formato fp16.
- GPU recomendadas: no disponible. Al ser un modelo SD 2.1-768, funciona en GPUs consumer de gama media (por ejemplo, RTX 3060 o superiores) y en GPUs de datacenter (A100, H100) sin problema, pero el autor no especifica recomendaciones.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-6 GB de VRAM en fp16; con las cuantizaciones GGUF (1,74-2,04 GB) el requisito de memoria es menor.
- Opciones de despliegue: stable-diffusion.cpp para las versiones GGUF; PyTorch/diffusers para safetensors y ckpt; no se mencionan vLLM, Ollama ni TGI (no aplicables a modelos de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| djz Pegasus Zenkai | 1.303.609.230 | No aplica | Sin benchmarks publicados | Open RAIL++-M | Hugging Face (safetensors, ckpt, GGUF) |
| Johnson Diffusion Zenkai | No disponible | No aplica | Sin benchmarks publicados | Open RAIL++-M (heredada de SD 2.1) | Hugging Face |
| djz Chimera Zenkai | No disponible | No aplica | Sin benchmarks publicados | Open RAIL++-M (heredada de SD 2.1) | Hugging Face |
| Stable Diffusion 2.1-768 (base) | No disponible en la informacion | No aplica | Sin benchmarks publicados en la informacion | CreativeML Open RAIL++-M | Hugging Face (stabilityai/stable-diffusion-2-1) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Stable Diffusion 2.1 hereda los sesgos del modelo base, no detallados en la informacion.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero como modelo de difusion puede generar imagenes incoherentes o no fieles al prompt, especialmente con estilos poco representados.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados para los prompts; la guia de prompting esta en ingles.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye restricciones de uso (uso prohibido para determinados fines, como la generacion de contenido ilegal o danino); es necesario revisar los terminos antes de uso comercial.
- Caveat importante: el archivo .ckpt es un pickle de Python y cargarlo puede ejecutar codigo; el autor recomienda usar el .safetensors o cargar el .ckpt con opciones seguras como weights_only en PyTorch.
- Las cuantizaciones GGUF estan pensadas para stable-diffusion.cpp y no necesariamente son compatibles con otras herramientas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes: https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
