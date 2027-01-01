# cusiman/Krea2_Collection

## Resumen

Krea2_Collection es un repositorio de pesos cuantizados en FP8 del transformer de generacion de imagenes Krea 2 OSS (variante Turbo), publicado por el usuario cusiman en Hugging Face. El modelo original ha sido desarrollado por KREA.ai y esta disenado para la generacion de imagenes a partir de texto (text-to-image) mediante una arquitectura DiT (Diffusion Transformer).

La aportacion principal de este repositorio es una cuantizacion selectiva weight-only a float8_e4m3fn que reduce el peso del transformer de 24,76 GiB (BF16) a 12,01 GiB, lo que permite ejecutarlo en GPUs de consumo de 16 y 24 GB de VRAM sin degradar la calidad de salida. El modelo se integra de forma nativa en ComfyUI 0.25.0 o superior y es compatible con la libreria diffusers.

Es relevante ahora porque facilita el acceso a un modelo de difusion de ultima generacion en hardware asequible, con un flujo de trabajo ya documentado (text encoder Qwen3-VL 4B en FP8 y VAE Qwen-Image) y una licencia especifica de Krea que el usuario debe revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) |
| Parametros totales | No disponible (tamano en disco: 24,76 GiB en BF16; 12,01 GiB en FP8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) weight-only selectiva; BF16/FP32 en capas sensibles |
| Idiomas soportados | No disponible (prompts de texto; idioma no especificado) |
| Licencia | krea-2-license (KREA 2 License Agreement) |
| Formato de pesos | safetensors (ComfyUI), diffusers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura DiT (Diffusion Transformer) orientada a generacion de imagenes a partir de texto. El repositorio no detalla el numero de parametros, el numero de tokens de entrenamiento ni la composicion del dataset. La variante Turbo esta optimizada para inferencia con pocos pasos (por defecto 8 pasos, CFG 1.0, sampler `er_sde`, scheduler `simple` y resolucion 1280x720).

La innovacion tecnica destacable de esta publicacion es la estrategia de cuantizacion "quality-first": solo se cuantizan a `torch.float8_e4m3fn` las matrices de pesos 2D (claves `.weight` con `ndim >= 2` y mas de 1024 elementos), lo que supone 266 tensores cuantizados, mientras que 166 tensores (vectores 1D, sesgos, escalas de normalizacion y capas de modulacion sensibles como `LastLayer.modulation.lin`) se mantienen en precision nativa (float32/bfloat16). Esto evita errores de promocion numerica entre BFloat16 y Float8 en PyTorch y preserva la fidelidad de salida original. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con la variante Turbo en 8 pasos.
- Soporte nativo en ComfyUI 0.25.0 o superior, sin nodos personalizados.
- Compatible con la libreria diffusers.
- Flujo de trabajo documentado con text encoder Qwen3-VL 4B (FP8) y VAE Qwen-Image.
- Ejecucion en GPUs de consumo de 16 GB y 24 GB gracias a la cuantizacion FP8.
- Capacidad de generar estilos diversos segun las muestras oficiales: 3D, anime, cel shading, retratos, paisajes, animales y objetos.
- No se documentan capacidades de vision, audio, tool calling ni agentes (el modelo es exclusivamente de generacion de imagenes).

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: el modelo permite iterar rapidamente sobre conceptos visuales con 8 pasos de inferencia y resolucion 1280x720 en una GPU de 16 GB, lo que acelera la validacion de ideas de diseno.
- Creacion de assets para videojuegos indie: con estilos como anime, cel o 3D documentados en las muestras, un estudio pequeno puede generar concept art y sprites base sin infraestructura de datacenter.
- Produccion de contenido para redes sociales: el flujo con ComfyUI permite automatizar la generacion por lotes de imagenes a partir de prompts, integrándose en pipelines de publicacion.
- Generacion de fondos y escenarios para maquetas web: la resolucion 1280x720 y la calidad de paisajes (playa, arboles, cielo) permiten producir imagenes de fondo reutilizables en prototipos.
- Educacion y demostraciones de difusion: al ser un modelo abierto con cuantizacion FP8 y workflow reproducible, es adecuado para ensenar el funcionamiento de DiT y tecnicas de cuantizacion en cursos tecnicos.
- Investigacion en cuantizacion de modelos generativos: el repositorio documenta la estrategia selectiva (266 tensores en FP8, 166 en precision nativa), lo que lo convierte en un caso de estudio replicable para experimentos de compresion.
- Exploracion creativa en local: usuarios con una RTX 4090 o similar pueden ejecutar el modelo en ComfyUI sin depender de servicios en la nube, manteniendo los prompts y las imagenes en su propio equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB para los pesos FP8 del transformer, mas la memoria del text encoder Qwen3-VL 4B (FP8), el VAE y los buffers de activacion. El modelo original en BF16 requiere unos 24,76 GiB solo para el transformer.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB) y GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en GPUs de 16 GB y 24 GB segun la model card del repositorio.
- Opciones de despliegue: ComfyUI 0.25.0 o superior (soporte nativo, sin nodos personalizados), diffusers.
- Latencia y throughput estimados: no disponibles. La generacion Turbo por defecto usa 8 pasos, CFG 1.0, sampler `er_sde` y scheduler `simple`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de generacion de imagenes en la informacion proporcionada (no hay cifras de benchmarks ni de rendimiento de alternativas). Datos disponibles de este repositorio para comparar en el futuro: 12,01 GiB en FP8, arquitectura DiT, licencia krea-2-license y 6353 descargas en el momento de la consulta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea2_Collection (FP8) | No disponible (12,01 GiB FP8) | No aplica | No disponible | krea-2-license | Hugging Face, ComfyUI nativo |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; los modelos text-to-image pueden reflejar sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero si existe riesgo de artefactos visuales o interpretaciones erroneas de prompts ambiguos, especialmente con la cuantizacion FP8.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados para los prompts; no hay datos sobre longitud de prompt o contexto del text encoder.
- Restricciones de licencia: los pesos estan sujetos a la KREA 2 License Agreement (https://www.krea.ai/krea-2-licensing). Es obligatorio revisar los terminos antes de cualquier uso comercial; la licencia figura como "other" con el identificador krea-2-license.
- La publicacion es una contribucion de la comunidad (usuario cusiman) y no la del creador original KREA.ai; la model card indica que no se reclama propiedad del modelo original.
- La model card cita como origen de los pesos una ruta distinta (AlperKTS/Krea2_FP8) en la tabla de descarga, lo que puede generar confusion sobre la procedencia exacta de los ficheros; conviene verificar el origen antes de desplegar.
- La cuantizacion selectiva preserva 166 tensores en precision nativa, por lo que el ahorro real de VRAM puede ser inferior al 51,5 % nominal una vez sumados text encoder, VAE y activaciones.
- El modelo requiere dependencias externas (text encoder Qwen3-VL 4B FP8 y VAE Qwen-Image) alojadas en repositorios de terceros, lo que anade pasos de descarga y verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/cusiman/Krea2_Collection
- Licencia Krea 2: https://www.krea.ai/krea-2-licensing
- KREA.ai: https://www.krea.ai
- Repositorio de pesos referenciado en la model card: https://huggingface.co/AlperKTS/Krea2_FP8
- Text encoder Qwen3-VL (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen3-VL/tree/main/text_encoders
- VAE Qwen-Image (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/vae
