# FrugalSDCPP/Krea-2-Turbo-INT8-INT4

## Resumen

Krea-2-Turbo-INT8-INT4 es una version cuantizada a int4 del modelo de generacion de imagenes Krea 2 Turbo, publicada por FrugalSDCPP, un tercero no oficial. El modelo original, desarrollado por Krea, produce imagenes artisticas a partir de texto y funciona con los LoRA de estilo oficiales de Krea 2. Esta version comprime los pesos de 26,28 GB en bf16 hasta 6,42 GB en int4, permitiendo ejecutar el modelo en equipos con tarjetas graficas de poca memoria (2-6 GB) o incluso sin GPU.

El modelo esta pensado para el ecosistema stable-diffusion.cpp, en concreto para la aplicacion FrugalSDCPP, que gestiona la carga del modelo, el text encoder y el VAE. Segun el autor, se ha cuantizado directamente desde los pesos bf16 originales, no desde copias ya comprimidas en fp8. La relevancia de esta publicacion radica en que democratiza el acceso a un modelo de difusion de calidad en hardware modesto, aunque el repositorio es nuevo y, en el momento de la consulta, el autor indica que los archivos se estaban subiendo todavia (el tamano del repo figura como 0,0 GB).

La ficha se basa en la informacion disponible; muchos datos tecnicos del modelo subyacente (arquitectura, parametros, contexto, benchmarks) no se detallan en la model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto-a-imagen (arquitectura del modelo base Krea 2 Turbo; detalles no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo de generacion de imagen; la model card no define contexto de texto) |
| Tipos de cuantizacion | int4 (archivo `krea2_turbo_fsdcpp_int4.safetensors`, 6,42 GB); el autor menciona que FrugalSDCPP puede generar int8, mixto o int4, pero solo el int4 aparece listado en la tabla de archivos |
| Idiomas soportados | No disponible (la tarjeta indica "languages: no disponibles") |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors con layout `comfy_quant` (convrot) de ComfyUI |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Krea 2 Turbo ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si hubo RLHF/DPO. Lo que si se indica es que es un modelo de difusion para generacion de imagenes a partir de texto (pipeline `text-to-image`), que el original en bf16 pesa 26,28 GB y que esta version se ha cuantizado directamente a partir de esos pesos bf16 originales, no de una copia en fp8 u otra ya comprimida.

Los archivos cuantizados utilizan el layout `comfy_quant` (convrot) de ComfyUI y, segun el autor, solo se han verificado en FrugalSDCPP. La cuantizacion a int4 reduce el tamano a 6,42 GB, aproximadamente una cuarta parte del modelo original, conservando la composicion de la escena aunque con posibles diferencias en los detalles pequenos.

## Capacidades

- Generacion de imagenes artisticas a partir de descripciones de texto.
- Compatibilidad con los LoRA de estilo oficiales de Krea 2.
- Funcionamiento en hardware modesto: tarjetas graficas de 2-6 GB de VRAM o incluso equipos sin GPU.
- Resoluciones de 512 a 2048 pixeles.
- Generacion rapida: la configuracion recomendada es de 8 pasos (minimo 4), CFG 1, sampler euler, scheduler simple.
- Inferencia via stable-diffusion.cpp / FrugalSDCPP (Windows y Linux).
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de arte digital en equipos domesticos: un usuario con una GPU de 4-6 GB puede generar ilustraciones de 512x512 en segundos con el int4, sin depender de servicios en la nube, gracias a que los pesos ocupan solo 6,42 GB y el autor reporta 11 s en una RTX 5060 de 8 GB.
- Creacion de contenido artistico con estilo personalizado: el modelo funciona con los LoRA de estilo oficiales de Krea 2, por lo que se pueden aplicar estilos concretos a las generaciones para proyectos de ilustracion y branding.
- Prototipado de conceptos en entornos sin GPU: con 241 s por imagen en un Core i3-12100 con 16 GB de RAM y sin grafica, es viable generar bocetos de 512x512 para validar ideas antes de pasar a un flujo de produccion.
- Generacion de fondos y assets para videojuegos indie: la resolucion configurable de 512 a 2048 pixeles permite producir fondos y sprites artisticos en estaciones de trabajo con graficas integradas o GT 1030.
- Automatizacion de flujos de texto-a-imagen en local con FrugalSDCPP: al gestionar la aplicacion la carga del modelo, el text encoder (`qwen3vl_4b_fsdcpp_int8`) y el VAE (`qwen_image_vae`), se puede integrar la generacion por lotes en pipelines locales sin infraestructura cloud.
- Educacion y experimentacion con modelos de difusion: el bajo requisito de VRAM permite demostrar cuantizacion e inferencia de modelos de difusion en aulas o laboratorios con hardware limitado.
- Uso en portatiles y mini-PC: el modelo int4 puede ejecutarse en equipos de gama baja, ampliando el acceso a la generacion de imagenes en entornos no gamers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta tiempos de generacion por imagen a 512x512 con 8 pasos, incluyendo la carga del modelo:

| Equipo | Pasos | Tiempo |
|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 8 | 11 s; a 1024x1024: 18 s |
| GeForce GT 1030 2 GB, Core i3-12100F | 8 | 214 s |
| Sin tarjeta grafica, Core i3-12100, 16 GB RAM | 8 | 241 s |

## Requisitos de hardware

- VRAM estimada para inferencia: segun la model card, el int4 esta pensado para tarjetas graficas de 2-6 GB de memoria y para equipos con poca RAM.
- GPU recomendadas: GeForce RTX 5060 8 GB (11 s por imagen 512x512; 18 s a 1024x1024), GeForce GT 1030 2 GB (214 s por imagen 512x512).
- Funciona en equipos sin GPU: CPU Core i3-12100 con 16 GB de RAM, 241 s por imagen 512x512 con 8 pasos.
- Modelo original en bf16: 26,28 GB, adecuado para GPUs de gama alta (requisitos exactos no disponibles).
- Opciones de despliegue: FrugalSDCPP (version 0.3.0 o superior, Windows y Linux), basado en stable-diffusion.cpp. Los archivos usan el layout `comfy_quant` (convrot) de ComfyUI, aunque solo se han verificado en FrugalSDCPP.
- Archivos adicionales necesarios: text encoder `qwen3vl_4b_fsdcpp_int8.safetensors` (repositorio Text-Encoders-INT8-INT4 del autor) y VAE `qwen_image_vae.safetensors` (repositorio VAE del autor).
- Latencia y throughput: ver tabla de tiempos en la seccion de benchmarks (datos del autor a 8 pasos, 512x512).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo-INT8-INT4 (FrugalSDCPP) | 6,42 GB (int4) | No disponible | 11 s en RTX 5060 8 GB; 214-241 s en GPU de 2 GB o CPU (datos del autor, 8 pasos, 512x512) | krea-2-community-license | Hugging Face (tercero no oficial; archivos en subida segun la tarjeta) |
| Krea 2 Turbo original (krea/Krea-2-Turbo) | 26,28 GB (bf16) | No disponible | No disponible | krea-2-community-license | Hugging Face oficial (requiere inicio de sesion y aceptar licencia) |
| Versiones int8/mixtas del mismo modelo | No disponible | No disponible | No disponible | krea-2-community-license | Se pueden generar con FrugalSDCPP desde los pesos bf16 |

No se dispone de datos para comparar con otras alternativas de la misma categoria mas alla de las variantes del propio Krea 2 Turbo.

## Limitaciones y advertencias

- No es una publicacion oficial de Krea: es una cuantizacion de terceros (FrugalSDCPP) y no cuenta con el aval de los autores originales.
- Los archivos se estaban subiendo en el momento de la consulta; el tamano del repositorio figura como 0,0 GB, por lo que la disponibilidad efectiva de los pesos no esta confirmada.
- La cuantizacion int4 puede introducir diferencias en los detalles pequenos respecto al modelo original en bf16, aunque la composicion de la escena se mantiene segun el autor.
- Solo se ha verificado el funcionamiento en FrugalSDCPP; los archivos usan el layout `comfy_quant` de ComfyUI, pero no se ha comprobado en otras herramientas.
- La licencia Krea 2 Community License exige a quien despliegue el modelo usar filtros de contenido, y estos archivos no incluyen ninguno. Cualquier uso comercial o despliegue debe cumplir la licencia completa (enlazada en el repositorio).
- La licencia se proporciona "tal cual", sin garantia de ningun tipo; las limitaciones de responsabilidad de la licencia se aplican tambien a los autores originales.
- Riesgo de alucinacion: no aplica en sentido textual, pero la generacion de imagenes puede no reproducir fielmente la peticion en detalles finos con la cuantizacion int4.
- Idiomas soportados: no disponible; la descripcion de prompts en la tarjeta esta en ingles.
- No hay informacion sobre sesgos conocidos ni datos de evaluacion de calidad del modelo base en la informacion proporcionada.
- Restricciones de licencia: el uso comercial esta sujeto a la krea-2-community-license, cuyo texto completo esta en el PDF enlazado en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Krea-2-Turbo-INT8-INT4
- Licencia (PDF): https://huggingface.co/FrugalSDCPP/Krea-2-Turbo-INT8-INT4/blob/main/LICENSE.pdf
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Text encoders del autor: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE del autor: https://huggingface.co/FrugalSDCPP/VAE
- FrugalSDCPP (GitHub): https://github.com/Rogala/FrugalSDCPP
