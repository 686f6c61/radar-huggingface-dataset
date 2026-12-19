# Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-v1.2-MLX es un port independiente a MLX del checkpoint NVIDIA Kimodo-SOMA-RP-v1.2, orientado a la generacion de movimiento humano a partir de prompts en ingles sobre Apple Silicon. El modelo no es un LLM: es un modelo de motion generation que representa el movimiento con una trayectoria de raiz suavizada y un desplazamiento de cadera separado, con 369 caracteristicas por fotograma y una salida de 77 articulaciones a 30 Hz. Lo publica Ch1ppyone como adaptacion del modelo base de NVIDIA, manteniendo su licencia NVIDIA Open Model License.

Su relevancia practica es acotada pero clara: permite ejecutar localmente en Macs con chip Apple (Metal) una alternativa al checkpoint original de NVIDIA, con exportacion a BVH, NPZ y JSON, visor en HTML y una extension para Blender. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere un empaquetado minimo o incompleto de los pesos en ese momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de movimiento; representacion de 369 caracteristicas por fotograma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion por pasos de difusion; ejemplos de 40 a 50 pasos para clips de 3 a 5 s) |
| Tipos de cuantizacion | BF16 y FP32 (texto en BF16 o FP32; movimiento en FP32 en los ejemplos) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license |
| Formato de pesos | no disponible (libreria mlx; salida exportable a BVH, NPZ y JSON) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La model card describe el esquema de representacion: SOMA RP codifica el movimiento mediante una trayectoria de raiz suavizada y un desplazamiento de cadera independiente, con 369 caracteristicas por fotograma, y produce 77 articulaciones a 30 Hz. El proceso de generacion funciona por pasos (los ejemplos usan entre 40 y 50 pasos para clips de 3 a 5 segundos), lo que es coherente con un modelo de difusion, aunque el documento no lo confirma explicitamente.

El port MLX es una implementacion independiente que carga el checkpoint original de NVIDIA y lo ejecuta sobre Metal en Apple Silicon. No se indica que haya reentrenamiento ni fine-tuning: los tags de Hugging Face lo marcan como finetune del modelo base, pero la model card lo describe como un port. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles.

## Capacidades

- Generacion de movimiento humano a partir de prompts en ingles ("A person waves their right hand", "A person runs and gradually stops", "A person jumps over a small obstacle", "A person dances energetically").
- Salida de 77 articulaciones a 30 Hz, exportable a BVH, NPZ y JSON.
- Visor HTML integrado en el flujo de demo (`outputs/demo.html`).
- Integracion con Blender mediante extension (ZIP separado del paquete pip), con importacion a escala 0.01 y 30 fps.
- Panel de contacto en Blender: superposicion de marcadores de pie activo (teal izquierdo, ambar derecho) y velocidad de deslizamiento maxima por fotograma.
- Pase opcional Foot Lock que genera un BVH separado con correccion de deslizamiento de pies.
- Reproduccion determinista: los ejemplos usan seeds concretas (21, 42, 13, 87, 95) y hashes de movimiento verificables.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Prototipado de animacion en Blender: el modelo genera clips de 3 a 5 segundos desde un prompt en ingles y la extension importa el BVH directamente en la escena, lo que permite iterar rapidamente sobre animaciones de caminar, correr, saltar o bailar sin captura de movimiento.
- Previsualizacion de movimiento en pipelines de videojuegos: la exportacion a NPZ y JSON facilita integrar el clip en un motor externo y usar el JSON de informe para validar contactos de pie antes de la integracion final.
- Correccion de deslizamiento de pies en animacion de personajes: el pase Foot Lock reduce la velocidad horizontal media durante el contacto predicho de 4,30 a 2,41 cm/s en el clip de caminar, de 4,09 a 1,25 cm/s en el de parar y de 5,78 a 2,80 cm/s en el de saltar, partiendo siempre del mismo take original.
- Generacion de datasets sinteticos de movimiento: las seeds fijas y los hashes de movimiento permiten reproducir exactamente los clips, util para construir conjuntos de entrenamiento o de evaluacion reproducibles.
- Investigacion sobre portabilidad de modelos de movimiento: la comparacion numerica entre MLX en Metal y el runtime de NVIDIA (13/50 clips dentro del objetivo de 1 mm con texto BF16; 50/50 con texto FP32) sirve como referencia para validar implementaciones alternativas.
- Demostraciones interactivas en Mac local: la instalacion via `pip install kimodo-mlx` y el comando `kimodo-mlx demo --model soma-rp-v1.2 --download` permiten ejecutar el modelo sin GPU dedicada, con una descarga inicial de unos 17 GB entre checkpoint y codificador de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion publicada es la comparacion numerica entre runtimes y la medicion de deslizamiento de pies:

| Metrica | Resultado |
|---|---|
| Acuerdo numerico MLX vs NVIDIA (texto BF16) | 13/50 clips dentro del objetivo de 1 mm |
| Acuerdo numerico MLX vs NVIDIA (texto FP32) | 50/50 clips dentro del objetivo de 1 mm |

Velocidad horizontal media durante el contacto predicho (cm/s):

| Movimiento | Original | Correccion nativa | Foot Lock |
|---|---:|---:|---:|
| Walk | 4,30 | 3,15 | 2,41 |
| Run | 5,38 | 3,14 | 2,67 |
| Stop | 4,09 | 2,56 | 1,25 |
| Jump | 5,78 | 3,19 | 2,80 |
| Dance | 4,60 | 4,77 | 2,75 |

## Requisitos de hardware

- Plataforma obligatoria: Mac con Apple Silicon y Metal; el port MLX no esta pensado para GPU NVIDIA ni CPU x86.
- Python 3.12 o 3.13 en entorno virtual.
- Espacio en disco: unos 17 GB para el checkpoint y el codificador de texto en la descarga inicial.
- VRAM estimada: no disponible; la model card no publica cifras de memoria unificada consumida.
- GPU recomendadas: no disponible; el requisito es un chip Apple Silicon con Metal, sin modelo concreto especificado.
- Despliegue: paquete `kimodo-mlx` desde PyPI, comando `kimodo-mlx demo`, script `scripts/pure_demo.py` para reproduccion y `kimodo-mlx blender` para exportar BVH con Foot Lock.
- Latencia y throughput: no disponible; solo se indica el numero de pasos por clip (40 a 50 pasos para clips de 3 a 5 segundos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-v1.2-MLX | no disponible | no disponible | 13/50 y 50/50 clips a 1 mm frente al original | nvidia-open-model-license | Hugging Face (0 descargas, 0 likes) |
| nvidia/Kimodo-SOMA-RP-v1.2 | no disponible | no disponible | referencia original | nvidia-open-model-license | Hugging Face (modelo base) |
| Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX | no disponible | no disponible | no disponible | no disponible | Hugging Face (variante ArdyRep del mismo autor) |

No se dispone de datos suficientes para comparar con otros modelos de generacion de movimiento de la misma categoria.

## Limitaciones y advertencias

- Solo acepta prompts en ingles; no hay soporte multilingue declarado.
- El acuerdo numerico con el runtime de NVIDIA es parcial con texto BF16 (13/50 clips dentro de 1 mm), aunque completo con texto FP32 (50/50).
- La correccion de deslizamiento de pies no elimina todos los errores: la propia model card advierte de que una media mas baja puede ocultar deslizamientos cortos.
- La superposicion de contacto en Blender muestra predicciones sin modificar el movimiento; no es una correccion automatica.
- La licencia NVIDIA Open Model License impone condiciones que deben revisarse antes de uso comercial; la model card remite a los terminos de NVIDIA y Meta en `ATTRIBUTION.md`.
- El repositorio figura con 0.0 GB y sin descargas ni likes, lo que puede indicar un empaquetado incompleto o un estado muy temprano de publicacion.
- Dependencia estricta de Apple Silicon y Metal: no es desplegable en infraestructura con GPU NVIDIA, AMD o CPU convencional.
- No hay informacion sobre sesgos del modelo, tasa de alucinacion ni limites de duracion mas alla de los clips de ejemplo (3 a 5 segundos).

## Enlaces

- Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Licencia: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2/blob/0e3c89024d896064b6851201373f7834784a386b/LICENSE
- Repositorio fuente: https://github.com/ch1ppyone/kimodo-mlx
- Notas de version v0.1.2: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.1.2
- Paquete PyPI: https://pypi.org/project/kimodo-mlx/
- Variante ArdyRep: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Extension Blender: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.1.2/kimodo_bvh-0.1.2.zip
- Guia de importacion en Blender: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.2/docs/BLENDER.md
- Protocolo y mediciones de deslizamiento: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.1.2/reports/blender/README.md
