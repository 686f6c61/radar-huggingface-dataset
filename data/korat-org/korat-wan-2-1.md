# korat-org/Korat-Wan-2.1

## Resumen

Korat-Wan-2.1 es un paquete de pesos en el formato propietario sin perdidas de Korat, un proyecto de codigo abierto que reempaqueta los ficheros de Wan 2.1 para que su propia herramienta los recupere bajo demanda. No es un modelo entrenado desde cero: agrupa el modelo de generacion de video imagen-a-video Wan-AI/Wan2.1-I2V-14B-480P, el codificador de texto google/umt5-xxl, el codificador de imagen CLIP ViT-H/14, el VAE de Wan 2.1 y un LoRA de destilacion de pasos de lightx2v. El repositorio ocupa 1,7 GB porque los tensores originales se han recodificado de forma reversible para reducir espacio.

La relevancia practica es limitada pero concreta: permite obtener un flujo completo de generacion de video 480p a partir de una imagen y un prompt de texto con menos descargas y menos almacenamiento, siempre que se use el cliente Korat. Los ficheros no son legibles por vLLM, llama.cpp, ComfyUI, diffusers ni ningun otro runtime estandar, por lo que su utilidad fuera de Korat es nula. La licencia declarada es Apache 2.0 y los pesos base provienen de Wan 2.1, tambien Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe en la model card; el modelo base es un difusor de video imagen-a-video) |
| Parametros totales | no disponible (el nombre del modelo base indica 14B para el difusor; el paquete incluye ademas umT5-XXL, CLIP ViT-H/14 y un VAE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros originales de referencia incluyen un umT5-XXL en int8) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | formato propietario Korat (extension `.safetensors.korat`), sin perdidas y reversible |

## Arquitectura y entrenamiento

La model card no documenta arquitectura ni entrenamiento propios: el repositorio es un reempaquetado, no un modelo nuevo. Los componentes subyacentes son el difusor Wan 2.1 I2V-14B-480P, el codificador de texto umT5-XXL de Google, el codificador de imagen CLIP ViT-H/14 tal como lo publica Wan, el VAE de Wan 2.1 y el LoRA `Wan21_I2V_14B_lightx2v_cfg_step_distill_lora_rank64` de lightx2v, orientado a destilacion de pasos y de CFG para generar con pocas iteraciones.

La unica innovacion atribuible al proyecto es el formato de compresion: los tensores originales se recodifican para ocupar menos y se garantiza la reconstruccion byte a byte del fichero de origen. La model card publica los SHA-256 de los cuatro ficheros originales (umT5 int8 de 5,69 GB, CLIP ViT-H/14 de 1,26 GB, VAE de 0,25 GB y LoRA rank 64 de 0,74 GB), lo que permite verificar la integridad tras la descompresion.

## Capacidades

- Generacion de video a partir de una imagen y un prompt de texto (tarea imagen-a-video) a resolucion 480p, heredada de Wan 2.1 I2V-14B.
- Codificacion de prompts en lenguaje natural mediante umT5-XXL.
- Codificacion de la imagen de entrada mediante CLIP ViT-H/14.
- Generacion en pocos pasos gracias al LoRA de destilacion de pasos y CFG de lightx2v.
- No es un modelo de lenguaje: no hace generacion de texto, razonamiento, codigo, matematicas, tool calling ni uso de agentes.
- No hay modo de razonamiento ni etiquetas think.
- No se declaran capacidades multilingues ni idiomas soportados.

## Casos de uso

- Prototipado de video imagen-a-video en local: el paquete reune difusor, codificadores y VAE en un solo repositorio, de modo que un flujo de Korat puede generar clips de 480p desde una imagen fija sin descargar cada componente por separado.
- Archivado y distribucion con menos ancho de banda: al reducir el peso total a 1,7 GB frente a los mas de 7,9 GB de los originales, resulta util para replicar el entorno de generacion en maquinas con almacenamiento o red limitados.
- Reproduccion verificable de un pipeline: los SHA-256 publicados permiten comprobar que los pesos reconstruidos coinciden exactamente con los originales de Comfy-Org y lightx2v antes de ejecutar la inferencia.
- Iteracion rapida con pocos pasos: el LoRA de destilacion incluido permite generar con un numero reducido de pasos, adecuado para pruebas de concepto de animacion de imagenes y storyboards.
- Integracion dentro de la herramienta Korat: un workflow que ya use Korat puede resolver estos pesos automaticamente sin configuracion manual de rutas.
- No es adecuado para despliegues en produccion con runtimes estandar (diffusers, ComfyUI, vLLM), porque ninguno de ellos lee el formato `.korat`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el difusor base es de 14B parametros y el codificador de texto umT5-XXL es de gran tamano, por lo que cabe esperar requisitos de GPU de gama alta, pero no hay cifras publicadas para este paquete.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: unicamente el cliente Korat (https://github.com/catblob-hash/Korat). No es compatible con vLLM, llama.cpp, Ollama, TGI, diffusers ni ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Korat-Wan-2.1 | no disponible (base 14B + umT5-XXL + CLIP + VAE) | no disponible | no disponible | apache-2.0 | solo cliente Korat, formato propietario |
| Wan-AI/Wan2.1-I2V-14B-480P | 14B (difusor) | no disponible | no disponible | apache-2.0 | safetensors estandar, compatible con diffusers y ComfyUI |
| lightx2v/Wan2.1-I2V-14B-480P-StepDistill-CfgDistill-Lightx2v | LoRA sobre Wan 2.1 I2V 14B | no disponible | no disponible | no disponible | safetensors, LoRA rank 64 |
| google/umt5-xxl | no disponible | no disponible | no disponible | no disponible | safetensors estandar |

La diferencia clave frente a los originales no es de calidad ni de arquitectura, sino de formato: Korat-Wan-2.1 empaqueta los mismos pesos en un contenedor propietario mas compacto y solo utilizable con Korat.

## Limitaciones y advertencias

- El formato `.safetensors.korat` es propietario: ningun runtime estandar puede cargarlo, lo que ata el uso del modelo a la herramienta Korat.
- El repositorio no es un modelo entrenado ni afinado; cualquier limitacion de Wan 2.1 I2V-14B-480P (resolucion maxima 480p, dependencia de la imagen de entrada, posibles artefactos en movimiento) se hereda integramente.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de los prompts en castellano.
- Riesgo de alucinacion visual y de incoherencias temporales propio de los difusores de video; no hay evaluaciones publicadas en este paquete.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar las condiciones de los componentes de terceros (umT5-XXL, CLIP ViT-H/14, LoRA de lightx2v) antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, sin historial de mantenimiento; no hay garantia de soporte ni de que el cliente Korat siga disponible.
- No se proporcionan datos de hardware, latencia ni requisitos de VRAM, por lo que el dimensionamiento en produccion requiere medirlo directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/korat-org/Korat-Wan-2.1
- Cliente Korat: https://github.com/catblob-hash/Korat
- Modelo base Wan 2.1 I2V 14B 480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Codificador de texto umT5-XXL: https://huggingface.co/google/umt5-xxl
- LoRA de destilacion de lightx2v: https://huggingface.co/lightx2v/Wan2.1-I2V-14B-480P-StepDistill-CfgDistill-Lightx2v
- Ficheros originales de Comfy-Org para Wan 2.1: https://huggingface.co/Comfy-Org/Wan-2.1
