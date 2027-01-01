# FrugalSDCPP/Boogu-Image-Turbo-INT8-INT4

## Resumen

Boogu-Image-Turbo-INT8-INT4 es una cuantizacion no oficial del modelo de difusion texto-a-imagen Boogu/Boogu-Image-0.1-Turbo (revision `hotfix-20260625`), publicada por FrugalSDCPP el 26 de diciembre de 2026. El objetivo es reducir los 20,59 GB de los pesos bf16 originales a versiones de 11,37 GB (int8) y 6,76 GB (int4) para que el modelo pueda ejecutarse en ordenadores convencionales, incluso sin GPU dedicada.

Los ficheros se generaron directamente desde los pesos bf16 originales, no desde copias ya comprimidas en fp8, y emplean el formato de cuantizacion `comfy_quant` de ComfyUI (convrot). Se distribuyen en `safetensors` y estan pensados para el motor FrugalSDCPP (version 0.3.0 o superior), una aplicacion libre para Windows y Linux.

La relevancia practica es la reduccion de requisitos: con 4 pasos de inferencia, CFG 1 y sampler euler se obtienen imagenes de 512x512 en 151 segundos en un equipo con GeForce GT 1030 de 2 GB, Core i3-12100F y 64 GB de RAM usando el fichero int4. El proyecto es de la comunidad y no cuenta con el respaldo de los autores originales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (detalle arquitectonico no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo generativo de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | INT8 y INT4; pesos bf16 originales de 20,59 GB como referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout `comfy_quant` de ComfyUI (convrot); requiere text encoder `qwen3vl_8b_fsdcpp_int8.safetensors` (10,43 GB) o `qwen3vl_8b_fsdcpp_int4.safetensors` (6,88 GB) y VAE `ae.safetensors` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se trata de un modelo de difusion para generacion de imagenes a partir de texto, derivado de Boogu/Boogu-Image-0.1-Turbo en la revision `hotfix-20260625`. No se documentan datos de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO.

La contribucion tecnica de esta ficha es la cuantizacion: los ficheros se crearon desde los pesos bf16 completos mediante las utilidades de FrugalSDCPP, con layout `comfy_quant` (convrot). La model card advierte de una limitacion concreta del motor: las versiones 0.3.1 y anteriores de FrugalSDCPP calculan la mayoria de capas int4 en la CPU. En una RTX 5060 se midieron 59 segundos por paso con int4 frente a 2 segundos con int8 en Boogu Image Edit Turbo, modelo construido de forma equivalente, por lo que con GPU se recomienda int8 hasta que el motor soporte int4 en la tarjeta.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante 4 pasos de muestreo, CFG 1 y sampler euler.
- Resolucion de trabajo indicada por los autores: 1024x1024; la model card muestra un ejemplo generado a 512x512 con semilla 0.
- Dos variantes de precision: int8 (mas fiel al original) e int4 (menor huella de memoria, con posibles diferencias en detalles pequenos).
- Ejecucion local en PCs sin GPU dedicada con la variante int4.
- Compatibilidad con el ecosistema stable-diffusion.cpp a traves de FrugalSDCPP.
- Soporte de texto y mensajes (prompts) en ingles: el ejemplo de la model card esta redactado en ingles.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones en un PC domestico sin GPU: la variante int4 (6,76 GB) permite generar imagenes de 512x512 en unos 151 segundos en un equipo con GeForce GT 1030 de 2 GB y Core i3-12100F, un escenario inaccesible para los pesos bf16 de 20,59 GB.
- Prototipado rapido de assets para videojuegos o aplicaciones: con 4 pasos y CFG 1 se obtienen imagenes en pocos segundos por paso en GPU usando int8, util para iterar sobre prompts antes de un render final.
- Educacion y demostraciones de IA generativa: el modelo cabe en 16 GB de RAM combinado con el text encoder int4 (6,88 GB), lo que permite montar talleres en portatiles sin GPU dedicada.
- Integracion en pipelines locales con ComfyUI: los ficheros usan el layout `comfy_quant` (convrot) de ComfyUI, lo que facilita cargarlos desde herramientas basadas en stable-diffusion.cpp.
- Generacion de imagenes por lotes en entornos con RAM limitada: la reduccion de 20,59 GB a 6,76 GB permite lanzar un proceso de generacion en maquinas virtuales o contenedores con memoria acotada.
- Evaluacion de cuantizacion en investigacion: al publicarse los SHA256SUMS y partir de los pesos bf16 originales de Comfy-Org, el repositorio sirve para medir la perdida de calidad de int8 e int4 frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido es el tiempo de inferencia de la variante int4:

| Configuracion | Resolucion | Pasos | Tiempo |
|---|---|---|---|
| GeForce GT 1030 2 GB, Core i3-12100F, 64 GB RAM, int4 | 512x512 | 4 | 151 s |
| RTX 5060, int8 (referencia en Boogu Image Edit Turbo) | No disponible | No disponible | 2 s por paso |
| RTX 5060, int4 (referencia en Boogu Image Edit Turbo) | No disponible | No disponible | 59 s por paso |

La model card indica que no se midio el rendimiento sin tarjeta grafica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 6,76 GB (int4) y 11,37 GB (int8), a los que hay que sumar el text encoder (6,88 GB en int4 o 10,43 GB en int8) y el VAE.
- RAM recomendada por el autor: 32 GB de RAM o una GPU potente para int8; int4 para equipos sin GPU y con poca RAM; text encoder int4 para sistemas con 16 GB de RAM o menos.
- GPU verificada en el ejemplo de rendimiento: GeForce GT 1030 de 2 GB (junto a Core i3-12100F y 64 GB de RAM).
- GPU de referencia para comparar velocidades: RTX 5060, donde el motor actual penaliza int4 (59 s por paso frente a 2 s con int8 en un modelo similar).
- Caben en GPU de consumo: si, con la salvedad de la penalizacion de int4 en versiones de FrugalSDCPP 0.3.1 o anteriores; se recomienda int8 cuando hay GPU.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux, libre), sobre stable-diffusion.cpp; el layout `comfy_quant` es compatible con ComfyUI, aunque el autor solo verifico los ficheros en FrugalSDCPP.
- Latencia: 151 s por imagen a 512x512 y 4 pasos con int4 en el equipo de referencia; el resto de combinaciones no esta medido.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Hardware de referencia | Licencia | Notas |
|---|---|---|---|---|
| Boogu-Image-Turbo bf16 (Comfy-Org) | safetensors, 20,59 GB | Requiere GPU o RAM abundante | Apache 2.0 | Pesos oficiales en un unico fichero; referencia de calidad |
| Boogu-Image-Turbo INT8 (este repo) | safetensors, 11,37 GB | 32 GB de RAM o GPU potente | Apache 2.0 | Mas fiel al original; recomendado con GPU |
| Boogu-Image-Turbo INT4 (este repo) | safetensors, 6,76 GB | Equipos sin GPU o con poca RAM | Apache 2.0 | Menor tamano; detalles pequenos pueden variar |
| Otros modelos de difusion texto-a-imagen | No disponible | No disponible | No disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no esta respaldada por los autores de Boogu/Boogu-Image-0.1-Turbo, y cualquier problema derivado del proceso de cuantizacion no tiene soporte del autor original.
- La variante int4 puede divergir del original en detalles pequenos, como advierte la model card.
- Con GPU, el motor FrugalSDCPP 0.3.1 y anteriores ejecuta la mayoria de capas int4 en CPU, con una penalizacion muy fuerte (59 s frente a 2 s por paso en la medicion sobre Boogu Image Edit Turbo con RTX 5060).
- La compatibilidad solo se verifico en FrugalSDCPP; no se garantiza el funcionamiento en ComfyUI u otros motores, pese a usar el layout `comfy_quant`.
- Requiere descargar por separado text encoder y VAE; los ficheros de text encoder pesan 10,43 GB (int8) o 6,88 GB (int4), lo que eleva el espacio total en disco.
- Las imagenes se generan con prompts en ingles segun el ejemplo publicado; el soporte multilingue no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo de difusion, cabe esperar sesgos heredados del modelo original y de sus datos de entrenamiento.
- Riesgo de alucinacion visual: no cuantificado; los modelos de difusion pueden producir detalles inconsistentes o artefactos, especialmente en int4.
- Licencia Apache 2.0, igual que el original; los ficheros se distribuyen "tal cual", sin garantia, y las clausulas de exencion de responsabilidad se aplican tambien a favor de los autores originales.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que existe poca validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Boogu-Image-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Boogu/Boogu-Image-0.1-Turbo
- Pesos bf16 originales (Comfy-Org): https://huggingface.co/Comfy-Org/Boogu-Image/blob/main/diffusion_models/boogu_image_turbo_hotfix_bf16.safetensors
- Text encoders INT8/INT4: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE: https://huggingface.co/FrugalSDCPP/VAE
- Aplicacion FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Imagen de ejemplo del repositorio: `example.png` en la pagina del modelo
