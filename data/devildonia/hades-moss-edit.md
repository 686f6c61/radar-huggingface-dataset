# DeVilDoNia/HaDeS-MOSS-Edit

## Resumen

HaDeS-MOSS-Edit es un LoRA de edición de imagen para el modelo MOSS-Image, desarrollado por el usuario DeVilDoNia (HaDeS). Su primera versión pública, Anime2Photo SFT v0.1, convierte dibujos anime o cartoon en fotografías de acción real conservando las personas, la pose, el encuadre y la ropa del dibujo original. No es un modelo base, sino un adaptador de bajo rango (rank 4 en su versión final) que se aplica sobre OpenMOSS-Team/MOSS-Image-SFT mediante un pipeline de image-to-image en ComfyUI.

El adaptador se entrenó a partir de otro LoRA de edición (Anime2Real v2.0 de poke7887), con mezclas de SFT y Base, un LoRA de rango 8 extraído del checkpoint SFT para estabilidad en anime y el LoRA Bulle d'Encre Preview 2 a peso 0.1. El resultado es un fichero de 18,6 MB en formato safetensors, publicado bajo licencia Apache 2.0 y pensado para ejecutarse junto con el suite de nodos HaDeS MOSS Suite dentro de ComfyUI.

Es relevante ahora porque demuestra un flujo completo de conversión anime-a-foto con control de profundidad, prompt enhancer basado en Qwen y muestreo Turbo en pocos pasos (8 pasos + 2 de refinado), con métricas de fidelidad publicadas por el autor. La versión es beta (v0.1) y no cuenta aún con descargas ni validación de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image SFT; rank 4 en la versión final |
| Parámetros totales | no disponible (adaptador; el modelo base MOSS-Image SFT no reporta cifra en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantización | no disponible; el fichero se distribuye en safetensors de 18,6 MB |
| Idiomas soportados | no disponible (el prompt enhancer usa Qwen para describir la imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`HaDeS-MOSS-Edit-Anime2Photo-SFT-v0.1.safetensors`) |
| SHA256 | `3d6bba8d1bdc41f115a146c34cdb1f62f57ef4904cc7d339fcced18f2e5773c3` |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Pipeline | image-to-image |
| Librería | comfyui |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

Se trata de un LoRA de edición de imagen, no de un transformer de texto. El adaptador se aplica sobre MOSS-Image SFT y trabaja en un pipeline de image-to-image que combina varios componentes: un mapa de profundidad generado con Depth Anything V2 ViT-L, un prompt enhancer basado en Qwen que describe el dibujo como fotografía de acción real, el propio MOSS-Image SFT con un adaptador de control de color y profundidad, el LoRA de edición a peso 1.0 y un muestreo con el LoRA Turbo Faithful (8 pasos, CFG 3) seguido de una segunda pasada de refinado a denoise 0.3 con Turbo v0.7 (2 pasos).

El entrenamiento parte del LoRA Anime2Real v2.0 de poke7887 (cuya licencia permite derivados bajo otra licencia) y mezcla ejecuciones de SFT × 0.1 y Base × 1.0. A esa base se le añade un LoRA de rank 8 extraído del checkpoint MOSS-Image SFT (para estabilidad en anime) y el LoRA Bulle d'Encre Preview 2 a peso 0.1, y todo se fusiona a rank 4 con las herramientas de LoRA del HaDeS MOSS Suite. La innovación principal es el uso combinado de profundidad como control estructural (la pose y el encuadre provienen del mapa de profundidad) junto con una referencia de edición en formato Moss-Image-Edit a 0,75 MP.

## Capacidades

- Conversión anime/cartoon a fotografía de acción real conservando personas, pose, encuadre y ropa.
- Control estructural mediante mapa de profundidad (Depth Anything V2 ViT-L): la geometría del dibujo se mantiene.
- Edición image-to-image con referencia explícita en formato Moss-Image-Edit.
- Descripción automática del dibujo mediante prompt enhancer basado en Qwen (incluye párrafo sobre tono de piel y color de pelo).
- Muestreo acelerado con LoRA Turbo (8 pasos, CFG 3) más refinado de 2 pasos.
- Integración nativa en ComfyUI mediante el suite HaDeS MOSS Suite (ComfyUI Manager / Comfy Registry).
- Soporte de multi-LoRA (el adaptador y el adaptador de control se cargan por separado en MOSS Multi-LoRA).
- No soporta tool calling, agentes ni texto generativo: es un adaptador de imagen.

## Casos de uso

- Conversión de personajes anime a foto para preproducción audiovisual: el flujo conserva pose y encuadre gracias al mapa de profundidad, lo que permite generar referencias fotorrealistas de un storyboard dibujado sin redibujar la escena.
- Pruebas de vestuario y caracterización: al mantener la ropa y el encuadre del dibujo, sirve para visualizar cómo quedaría un diseño de personaje en acción real antes de producir el vestuario físico.
- Generación de key art y material promocional: a partir de un boceto cartoon se obtiene una imagen fotográfica del mismo personaje con la misma composición, útil para portadas, pósters o banners.
- Prototipado rápido en estudios de animación: el pipeline de 8 + 2 pasos con Turbo permite iterar decenas de variantes por personaje con coste de cómputo bajo, y el autor reporta unas 180 imágenes sin fallos con el flujo final.
- Creación de contenido para redes y comunidades de fan art: convierte ilustraciones propias en versiones fotorrealistas manteniendo la identidad visual del dibujo original, con la salvedad de que copia fielmente los defectos del dibujo.
- Docencia y demostración de pipelines ComfyUI: el workflow `HaDeS_MOSS_Anime_to_Photo.json` sirve como ejemplo didáctico de combinación de depth control, prompt enhancer, multi-LoRA y muestreo Turbo en un solo grafo.
- Exploración de adaptación de personajes 2D a 3D/render: el autor señala que algunas salidas parecen más un render 3D que una foto, lo que puede aprovecharse como paso intermedio hacia modelado o previsualización 3D.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad medidas sobre 6 referencias anime y cartoon con personajes claramente adultos, semillas 1200 y 1201, con dos figuras por imagen. Las métricas miden fidelidad estructural y de color, no realismo (el realismo se juzgó a ojo).

| Configuración | depth r (media / mínimo) | dE (media) |
|---|---|---|
| Flujo final (con LoRA de edición y referencia) | 0,981 / 0,953 | 16,2 |
| Mismo flujo sin LoRA de edición ni referencia (3 descripciones) | 0,976–0,978 (medias) | 19,5–21,0 |
| Turbo SFT v1.0 a CFG 1 en lugar de Turbo Faithful a CFG 3 | no disponible | 14,7 |

Observaciones del autor: sin el LoRA de edición el cartoon sigue siendo cartoon y las caras siguen siendo anime; con Turbo SFT v1.0 a CFG 1 los colores quedan algo más cerca (dE 14,7) pero las caras parecen muñecos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de imagen.

## Requisitos de hardware

- El LoRA en sí ocupa 18,6 MB; el coste real de VRAM lo determina el modelo base MOSS-Image SFT y el resto del pipeline (Depth Anything V2 ViT-L, Qwen3.5 como text encoder, Flux2 VAE). No se dispone de cifras de VRAM publicadas en la información.
- GPU recomendadas: no disponible en la información; el pipeline completo requiere cargar simultáneamente el modelo base, el text encoder, el VAE, el modelo de profundidad y varios LoRA, por lo que se recomienda una GPU con VRAM holgada (no se especifica modelo concreto).
- Compatibilidad con GPU de consumo: no confirmada en la información; el tamaño del LoRA no es limitante, pero el conjunto del pipeline sí condiciona el requisito.
- Despliegue: ComfyUI con el suite HaDeS MOSS Suite (disponible vía ComfyUI Manager / Comfy Registry). Los ficheros del modelo base, depth model y turbo LoRAs se pueden descargar desde los enlaces del propio workflow; el LoRA de edición y el adaptador de control deben descargarse a mano en `models/loras`.
- Latencia y throughput: no disponibles. El flujo usa 8 pasos con CFG 3 más 2 pasos de refinado, lo que reduce el número de pasos frente a muestreo convencional, pero no se publican tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Control estructural | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaDeS-MOSS-Edit (Anime2Photo SFT v0.1) | LoRA de edición image-to-image | MOSS-Image SFT | Profundidad (Depth Anything V2 ViT-L) | Apache 2.0 | Hugging Face + ComfyUI |
| [Moss Edit] Anime2Real v2.0 - SFT (poke7887) | LoRA de edición | MOSS-Image SFT | no disponible | permite derivados bajo otra licencia | Civitai |
| MOSS-Image SFT (OpenMOSS-Team) | Modelo base image-to-image | — | según adaptadores | no disponible en la información | Hugging Face / Comfy-Org |
| Bulle d'Encre Preview 2 (DeVilDoNia) | LoRA (usado a 0.1 en la mezcla) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la única comparación cuantitativa publicada es la del propio flujo con y sin el LoRA de edición (ver sección de benchmarks).

## Limitaciones y advertencias

- Versión beta (v0.1): es la primera versión pública y no cuenta con descargas ni validación de la comunidad en el momento de la ficha.
- Copia fielmente el dibujo, defectos incluidos: errores de anatomía o proporciones del original se trasladan a la foto.
- Un cartoon muy deformado (cabeza grande, cuerpo corto) conserva sus proporciones porque el mapa de profundidad las mantiene; no corrige la deformación.
- El prompt enhancer basado en Qwen tiende a describir el pelo plateado-lavanda como azul claro; hay que revisar la descripción en la previsualización y corregir la palabra del color.
- Algunas salidas parecen más un render 3D que una fotografía (observación del autor a ojo).
- Las métricas publicadas miden fidelidad (profundidad y color), no realismo; una imagen que sigue siendo un dibujo puntúa bien, así que no deben interpretarse como medida de calidad fotorrealista.
- Sin datos de sesgos, alucinación ni cobertura idiomática: no disponibles.
- Licencia Apache 2.0 para el LoRA; el modelo base y los componentes auxiliares (Depth Anything V2, Qwen, Flux2 VAE, adaptador de control de darask0, Turbo LoRAs) tienen sus propias licencias que deben verificarse antes de uso comercial.
- El LoRA deriva de Anime2Real v2.0 de poke7887, cuya licencia permite derivados bajo otra licencia; conviene conservar la atribución.
- Requiere el suite HaDeS MOSS Suite y una configuración manual de varios ficheros en `models/loras`, lo que añade fricción de despliegue frente a un modelo autocontenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Edit
- Repositorio del suite: https://github.com/Devildonia/HaDeS-MOSS-Suite
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Ficheros MOSS-Image en Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Adaptador de control color-depth: https://huggingface.co/darask0/MOSS-Image-color-depth-control
- Turbo LoRAs: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Turbo
- LoRA Bulle d'Encre: https://huggingface.co/DeVilDoNia/Bulle-d-Encre
- LoRA de origen Anime2Real v2.0: https://civitai.com/models/3009913?modelVersionId=3418510
- Tutoriales en YouTube: https://www.youtube.com/@Devildonia
