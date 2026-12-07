# draganjankovic1975/Krea2-Candid-Amateur-XXX

## Resumen

Krea2 Candid Amateur XXX es un checkpoint de generacion de imagenes (text-to-image) derivado de Krea 2 Turbo, publicado por el usuario draganjankovic1975 en Hugging Face. Se trata de un ajuste fino orientado a fotografia amateur realista, con soporte tanto para contenido SFW como NSFW, y con especial enfasis en anatomia, cuerpos naturales y escenas de pareja. El modelo base es krea/Krea-2-Turbo, un modelo de difusion del que hereda la licencia Krea 2 Community License.

El checkpoint se distribuye en multiples formatos y cuantizaciones (bf16, fp8, GGUF Q8_0, Q5_1, Q5_0 y Q4_0), lo que permite desplegarlo desde tarjetas graficas de 8 GB de VRAM hasta configuraciones de 32 GB o mas. La version actual es la v1.1, que incorpora un LoRA de poses del propio autor fusionado al 0.8, mejorando posiciones corporales y escenas de pareja respecto a la version anterior.

El modelo esta pensado para su uso en ComfyUI, con un text encoder Qwen3-VL-4B y el VAE qwen_image_vae, y funciona con muy pocos pasos de muestreo (8 pasos, CFG 1, sampler euler/simple). Su relevancia actual radica en la combinacion de un modelo turbo de alta calidad con un ajuste especifico para estetica amateur y anatomia realista, algo poco frecuente en checkpoints abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) derivado de Krea 2 Turbo; detalles internos no disponibles |
| Parametros totales | 12.820.073.036 (~12,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bf16, fp8, GGUF Q8_0, GGUF Q5_1, GGUF Q5_0, GGUF Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors (bf16, fp8) y GGUF |

## Arquitectura y entrenamiento

El modelo es un checkpoint de difusion para generacion de imagenes a partir de texto, construido sobre Krea 2 Turbo como modelo base. No se dispone de informacion detallada sobre la arquitectura interna (tipo de backbone, mecanismo de atencion o variantes de difusion) en la informacion proporcionada. El autor indica que la v1.1 incorpora un LoRA de poses propio fusionado al 0.8 sobre el checkpoint, lo que constituye la principal innovacion respecto a versiones anteriores.

El ajuste fino se centra en la estetica de fotografia amateur: cuerpos naturales, variedad corporal (delgada, curvilinea, mayor), anatomia correcta en escenas NSFW, manos y extremidades mejoradas, y escenas de pareja, trio y grupo con poses correctas (misionero, cowgirl, reverse cowgirl, doggy, cuchara, de pie, oral, sexo en coche, dogging, blowjob y POV). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que estos datos se consideran no disponibles.

## Capacidades

- Generacion de imagenes realistas a partir de descripciones textuales detalladas (text-to-image).
- Soporte de contenido SFW y NSFW, con enfasis en fotografia amateur y cuerpos naturales.
- Generacion de escenas de pareja, trio y grupo con poses anatomicamente correctas.
- Representacion de variedad corporal y edades (delgada, curvilinea, mayor).
- Vestimenta coherente cuando el prompt describe ropa (look amateur parcialmente vestido).
- Resoluciones soportadas: 1024x1280, 1024x1536 (retrato), 1536x1024 (paisaje) y 1024x1024.
- Inferencia rapida con 8 pasos, CFG 1 y sampler euler/simple.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio (es un modelo puramente generativo de imagen).

## Casos de uso

- Generacion de fotografia amateur realista: el modelo produce imagenes con estetica de foto cotidiana, util para proyectos creativos que buscan un look no profesional y natural.
- Ilustracion de escenas de pareja: gracias al LoRA de poses fusionado, permite generar escenas de pareja con posiciones y anatomia correctas, adecuado para narrativa visual adulta.
- Creacion de personajes con variedad corporal: la mejora en variedad de cuerpos y edades lo hace util para casting visual de personajes diversos en proyectos de ficcion.
- Prototipado rapido en ComfyUI: con 8 pasos y CFG 1, permite iterar prompts rapidamente en flujos de trabajo de ComfyUI, incluso en GPUs de gama media con cuantizaciones GGUF.
- Despliegue en hardware limitado: las versiones Q4_0 y Q5 permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM, lo que facilita su uso en estaciones de trabajo modestas.
- Contenido editorial adulto: para creadores que necesitan imagenes de ficcion con adultos ficticios, respetando las advertencias legales del autor.
- Experimentacion con estetica fotografica: util para estudiar como un ajuste fino sobre un modelo turbo altera la estetica hacia lo amateur y lo cotidiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - bf16 (~26 GB): 24-32 GB o mas de VRAM.
  - fp8 (~13 GB): 16-24 GB de VRAM.
  - GGUF Q8_0 (~13,5-14 GB): calidad cercana a bf16, util en Mac o con menos VRAM.
  - GGUF Q5_1 / Q5_0 (~9-10 GB): 10-12 GB de VRAM.
  - GGUF Q4_0 (~7,7 GB): 8 GB de VRAM.
- GPUs recomendadas: A100 o H100 para bf16; RTX 4090 (24 GB) para fp8 o bf16 ajustado; RTX 4080/4070 Ti (16 GB) para fp8; RTX 3060/4060 (8-12 GB) para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 4070 Ti, 3060 y similares, segun cuantizacion.
- Opciones de despliegue: ComfyUI con el nodo Load Diffusion Model para safetensors; para GGUF se requiere molbal/ComfyUI-GGUF (con soporte de Krea 2) y su nodo Unet Loader (GGUF); el ComfyUI-GGUF original de city96 no carga Krea 2.
- Componentes adicionales: text encoder Qwen3-VL-4B (tipo krea2, estandar o abliterated) y VAE qwen_image_vae.safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Krea2 Candid Amateur XXX | ~12,8 mil millones | No aplica | Krea 2 Community License | Hugging Face, ComfyUI | Ajuste fino NSFW/SFW sobre Krea 2 Turbo |
| Krea 2 Turbo (base) | No disponible | No aplica | Krea 2 Community License | Hugging Face | Modelo base sin ajuste amateur |
| Krea2 Candid Nude | No disponible | No aplica | Krea 2 Community License | Hugging Face | Version anterior del mismo autor, sin LoRA de poses fusionado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta disenado para generar contenido adulto explicito; su uso debe restringirse a adultos ficticios y cumplir la legislacion aplicable.
- Prohibicion de contenido ilegal: el autor prohibe explicitamente generar contenido de personas reales sin consentimiento, de menores o cualquier contenido ilegal.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir anatomia incorrecta, manos deformadas o incoherencias en escenas complejas, aunque la v1.1 mejora estos aspectos.
- CFG 1 ignora el prompt negativo: es necesario describir todo en el prompt positivo, lo que limita el control fino mediante negativos.
- Dependencia de ComfyUI y de un fork especifico de GGUF: las cuantizaciones GGUF requieren molbal/ComfyUI-GGUF, no el repositorio original de city96.
- Licencia restrictiva: la Krea 2 Community License Agreement puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio.
- Idiomas no documentados: no se especifica que idiomas soporta el text encoder para los prompts.
- Sesgos: no se documentan sesgos conocidos, pero el ajuste hacia estetica amateur y variedad corporal puede reflejar sesgos del dataset de entrenamiento.
- Repositorio de gran tamano (146,5 GB): requiere espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/draganjankovic1975/Krea2-Candid-Amateur-XXX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- ComfyUI-GGUF con soporte Krea 2: https://github.com/molbal/ComfyUI-GGUF
- ComfyUI-GGUF original (sin soporte Krea 2): https://github.com/city96/ComfyUI-GGUF
- Licencia Krea 2 Community License: ver archivo LICENSE en el repositorio del modelo
