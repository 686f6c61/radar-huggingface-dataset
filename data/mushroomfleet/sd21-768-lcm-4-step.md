# mushroomfleet/sd21-768-LCM-4-step

## Resumen

`mushroomfleet/sd21-768-LCM-4-step` es un LoRA de difusion de texto a imagen publicado por el usuario mushroomfleet (Drift Johnson, djz) el 19 de diciembre de 2026. Convierte cualquier checkpoint de Stable Diffusion 2.1-768 en un modelo de consistencia latente (LCM) capaz de generar imagenes en 4 pasos de muestreo, en lugar de los 25-50 habituales. El repositorio ocupa 0,1 GB y contiene un unico archivo fp16 en formato safetensors.

El LoRA se extrajo de la UNet de `jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1`, un LCM destilado con guiado por recompensa (modelo HPSv2.1) a partir de Stable Diffusion 2.1-768, calculando la diferencia respecto al modelo base SD 2.1-768. Al expresar esa diferencia como LoRA en lugar de como checkpoint completo, el comportamiento de 4 pasos se puede aplicar sobre otros checkpoints SD 2.1-768 sin sustituirlos.

Su relevancia es practica: reduce el coste de inferencia en un factor aproximado de 6 a 12 frente a la generacion estandar de SD 2.1, manteniendo la compatibilidad con el ecosistema de checkpoints de 768x768. El modelo tiene 0 descargas y 0 likes en el momento de consulta, por lo que es una publicacion reciente y poco evaluada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre la UNet de Stable Diffusion 2.1-768, con destilacion Latent Consistency Model |
| Parametros totales | No disponible (el repo ocupa 0,1 GB en fp16; no se publica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagen; resolucion de entrenamiento 768x768) |
| Tipos de cuantizacion | El archivo publicado es fp16 safetensors; el autor indica compatibilidad con checkpoints SD 2.1-768 convertidos a GGUF para stable-diffusion.cpp |
| Idiomas soportados | No disponible (los prompts de SD 2.x se entrenaron principalmente en ingles) |
| Licencia | openrail++ (CreativeML Open RAIL++-M, la de SD 2.x); los pesos LCM de origen son CC-BY-4.0 |
| Formato de pesos | safetensors (fp16, solo UNet, sin codificador de texto) |

Detalles adicionales del adaptador: rango 64, alpha 64, rango convolucional 64, con diferencias de normalizacion y sesgo incluidas. No incluye text encoder.

## Arquitectura y entrenamiento

El LoRA actua sobre la UNet de Stable Diffusion 2.1-768, que trabaja con prediccion en espacio v (`v-prediction`) y resolucion de 768x768. El mecanismo LCM destilado permite conectar el estado de ruido con la imagen final en muy pocos pasos, funcionando con el muestreador LCM y una guia libre de clasificador (CFG) cercana a 1.

El entrenamiento del que procede este adaptador no fue directo: parte de `jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1`, un LCM destilado de SD 2.1-768 guiado por el modelo de recompensa HPSv2.1 (reward-guided). De su UNet (`rg-lcm-sd21-768-hpsv21.unet.safetensors`), el autor resta la UNet del modelo base SD 2.1-768 y empaqueta esa diferencia como LoRA rango 64. No se publican datos sobre numero de tokens, composicion del dataset, ni uso de RLHF o DPO; los datos disponibles solo describen la procedencia de la destilacion.

Segun el autor, el adaptador se ha probado con el modelo base SD 2.1-768 y con los checkpoints SD 2.1-768 convertidos a GGUF por el mismo autor.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en 4 pasos de muestreo con el muestreador LCM.
- Compatibilidad con cualquier checkpoint SD 2.1-768, ya que es un adaptador superpuesto y no un modelo completo.
- Funcionamiento con CFG bajo (en torno a 1), lo que reduce el coste computacional frente a SD estandar.
- Integracion con stable-diffusion.cpp mediante `--lora-model-dir`, `--sampling-method lcm`, `--steps 4` y `--cfg-scale 1`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video: es exclusivamente un adaptador de difusion de imagen.
- No se documenta un modo de pensamiento ni capacidades multilingues especiales.

## Casos de uso

- Generacion de imagenes en lotes en produccion: al requerir solo 4 pasos, se puede generar un volumen alto de imagenes 768x768 con un coste de GPU reducido frente a SD 2.1 estandar, usando el checkpooint base o cualquier derivado.
- Prototipado rapido de ideas visuales: con 4 pasos el tiempo de respuesta es bajo, lo que permite iterar sobre prompts y composiciones en una sesion interactiva sin esperar a muestreos de 30 pasos.
- Integracion en pipelines con stable-diffusion.cpp sobre CPU o GPU de gama baja: el autor documenta el uso con `--sampling-method lcm --steps 4 --cfg-scale 1`, lo que facilita desplegar generacion en entornos con recursos limitados.
- Personalizacion de checkpoints existentes: al ser un LoRA, un equipo que ya use un checkpoint SD 2.1-768 propio (estilos, personajes, dominios) puede incorporar la aceleracion de 4 pasos sin descartar ese checkpoint.
- Generacion de assets para videojuegos o prototipos de interfaz: la baja latencia permite producir variaciones de bocetos y recursos visuales en ciclos cortos de diseno.
- Experimentacion academica con destilacion consistente: sirve como ejemplo reproducible de extraccion de un comportamiento destilado (LCM guiado por recompensa) desde una UNet completa a un adaptador de bajo rango.
- Entornos con VRAM reducida: al no incluir text encoder y aplicar solo el LoRA sobre la UNet, el consumo de memoria extra del adaptador es muy pequeno respecto a un checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico rendimiento declarado es cualitativo: el autor indica que el adaptador funciona con el modelo base SD 2.1-768 y con sus checkpoints convertidos a GGUF, pero no se aportan metricas como FID, CLIP score ni comparaciones cuantitativas frente al modelo sin LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador en si ocupa 0,1 GB en fp16; el grueso de la memoria corresponde al checkpoint SD 2.1-768 sobre el que se aplique (no se proporciona estimacion en la informacion disponible).
- GPU recomendadas: no se especifican en la ficha del autor. Por ser un modelo SD 2.1-768 de 4 pasos, cabe esperar que sea mas ligero que el muestreo estandar, aunque la informacion disponible no concreta modelos de GPU.
- Cabe en GPU de consumo: no disponible como dato del autor; el uso documentado con stable-diffusion.cpp sugiere despliegue en equipos modestos, pero no se indican GPU concretas.
- Opciones de despliegue: stable-diffusion.cpp con checkpoints GGUF y el flag `--lora-model-dir`; el autor indica `--sampling-method lcm --steps 4 --cfg-scale 1`. No se documentan vLLM, Ollama ni TGI, que no aplican a un adaptador de difusion.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | 4 pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mushroomfleet/sd21-768-LCM-4-step | LoRA sobre SD 2.1-768 | No disponible (repo de 0,1 GB) | 768x768 | Si (LCM, 4 pasos) | openrail++ | Publicado en Hugging Face, 0 descargas |
| jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1 | Checkpoint LCM completo | No disponible | 768x768 | Si (origen de este LoRA) | CC-BY-4.0 | Publicado en Hugging Face (referenciado) |
| stabilityai/stable-diffusion-2-1 | Checkpoint base | No disponible | 768x768 | No (requiere 25-50 pasos) | openrail++ | Modelo base publico de Stability AI |

El LoRA se diferencia del checkpoint RG-LCM completo en que no sustituye al modelo base, sino que se superpone a cualquier checkpoint SD 2.1-768, lo que permite conservar estilos y ajustes previos. Frente al SD 2.1 base, el cambio principal es el paso de decenas de pasos de muestreo a 4. No hay datos comparativos de calidad entre los tres modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de SD 2.1, hereda el perfil de sesgos de ese modelo base, pero el autor no lo analiza.
- Riesgo de alucinacion: no aplica en el sentido de texto; en imagen, la destilacion a 4 pasos puede penalizar el detalle fino frente a un muestreo completo, aunque no se aportan datos que lo cuantifiquen.
- Limitaciones de contexto o idioma: los prompts de la familia SD 2.x se entrenaron principalmente en ingles; no se documenta rendimiento en otros idiomas. La resolucion de trabajo es 768x768.
- Restricciones de licencia: el LoRA se distribuye bajo openrail++ (CreativeML Open RAIL++-M), que incluye restricciones de uso (entre ellas, prohibiciones de uso ilicito o danino y requisitos de comparticion de restricciones). Los pesos LCM de origen son CC-BY-4.0 y requieren atribucion a `jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1`. Hay que revisar ambas condiciones antes de uso comercial.
- Configuracion de inferencia obligada: debe usarse el muestreador LCM con 4 pasos y CFG en torno a 1; con otros muestreadores o valores de CFG altos no se garantiza la calidad.
- Peso del LoRA fijado en 1.0: el autor recomienda aplicarlo a 1.0, sin documentar el efecto de otros valores.
- Soporte no verificado de terceros: no hay evaluaciones externas, descargas ni likes que acrediten la reproducibilidad aparte del testimonio del autor.
- El adaptador no incluye text encoder, por lo que no modifica la tokenizacion ni la codificacion de prompts del checkpoint subyacente.

## Enlaces

- [Ficha del LoRA en Hugging Face](https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step)
- [Modelo origen RG-LCM-SD-2.1-768-HPSv2.1](https://huggingface.co/jiachenli-ucsb/RG-LCM-SD-2.1-768-HPSv2.1) (referenciado en la model card)
- [Stable Diffusion 2.1 base](https://huggingface.co/stabilityai/stable-diffusion-2-1) (referenciado en la model card)
- [Johnson Diffusion Zenkai Collection](https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection)
- [djz Pegasus Zenkai](https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai)
- [djz Chimera Zenkai](https://huggingface.co/mushroomfleet/djz-chimera-zenkai)
- [DJZ Liminal Space](https://huggingface.co/mushroomfleet/djz-liminalspace)
- [RealJuggsXL](https://huggingface.co/mushroomfleet/RealJuggsXL)
- [Danger Zoo negative embeddings](https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings)
- [DJZ 4X Landscapes](https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler)
