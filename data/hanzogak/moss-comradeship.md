# hanzogak/Moss-Comradeship

## Resumen

Moss-Comradeship es un modelo de generacion de imagenes texto-a-imagen (text-to-image) orientado a estilo anime, publicado por el usuario hanzogak en Hugging Face. Se trata de un merge experimental construido a partir de varios puntos de control de la familia MOSS-Image (MOSS-Image-Base, MOSS-Image-SFT, sus variantes destiladas de 4 y 8 pasos, y MossYume v0.2), con modificaciones realizadas mediante lo que el autor describe como "vibe coding" y nodos personalizados de ComfyUI.

El objetivo del modelo es mejorar el conocimiento de personajes de anime y el rendimiento estetico respecto a sus bases, ofreciendo variantes con distintas caracteristicas: desde una version base (v1T1) hasta variantes Turbo de 6 pasos (v1T1H y v1T2H), pasando por versiones "Lite" obtenidas mediante Karcher-merge en proporciones 5:5. Es relevante como ejemplo de la practica comunitaria de fusionar modelos de difusion para especializarlos en dominios concretos, aunque su caracter experimental y la ausencia de documentacion tecnica detallada limitan su uso en produccion.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni datos de entrenamiento. El repositorio ocupa 124,6 GB e incluye los pesos y nodos personalizados de ComfyUI en la carpeta `Comfy_custom_nodes`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen de la familia MOSS-Image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles implicito en el uso de etiquetas de artista) |
| Licencia | Apache 2.0 (nodos personalizados derivados de KJNodes bajo GPLv3) |
| Formato de pesos | no disponible (repositorio de 124,6 GB; incluye carpeta `Comfy_custom_nodes`) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura del modelo base ni sobre procesos de entrenamiento o fine-tuning. La informacion disponible indica que Moss-Comradeship es un merge de puntos de control derivados de la familia MOSS-Image, en concreto MOSS-Image-Base, MOSS-Image-SFT, MOSS-Image-SFT-4-steps (akhaliq), MOSS-Image-Base-8-steps-dmd (lodestones) y MossYume v0.2 (duongve).

Existen varias versiones con tecnicas de fusion documentadas de forma parcial:

- **v1T1**: basada en MossYume_v02, modificada mediante "vibe coding" para mejorar el conocimiento de personajes de anime.
- **v1T2**: obtenida mediante la formula `(MOSS-Image-SFT - MOSS-Image-Base) × -1 + Moss-Comradeship-v1T1`. En modo de codificacion de texto L32 admite la funcionalidad de "artist tag", que debe empezar por el simbolo `@`.
- **v1T2 Lite**: fusion Karcher-merge de v1T1 y v1T2 en proporcion 5:5.
- **v1T3 y v1T4**: mejoras esteticas sobre v1T2, segun el autor todavia insuficientes.
- **v1T3 Lite**: fusion Karcher-merge de v1T2 Lite y v1T3 en proporcion 5:5.
- **v1T1H y v1T2H**: variantes Turbo obtenidas fusionando dos LoRAs Turbo sobre v1T1 y v1T2, con parametros recomendados CFG 1.0, sampler `euler_ancestral`, scheduler `simple` y 6 pasos.

El repositorio incluye dos nodos personalizados para ComfyUI en `Comfy_custom_nodes`: `ComfyUI-MossYume-L32`, que mejora significativamente el conocimiento sobre personajes de anime, y `ComfyUI-MossYume-PromptWeight`, que incorpora la funcionalidad "MOSS-Image Prompt Weight" de KJNodes.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo anime.
- Mejora del reconocimiento de personajes de anime mediante el nodo `ComfyUI-MossYume-L32`.
- Soporte de "artist tag" en modo L32 (etiquetas precedidas por `@`), necesario para obtener una calidad de estilo adecuada en v1T2.
- Soporte de ponderacion de prompts mediante el nodo `ComfyUI-MossYume-PromptWeight`.
- Generacion en pocos pasos (variantes Turbo H con 6 pasos y CFG 1.0).
- No se documentan capacidades de vision, audio, tool calling, generacion de codigo ni razonamiento.

## Casos de uso

- **Generacion de ilustraciones de fan art de anime**: el modelo esta optimizado para conocimiento de personajes de anime; con el nodo L32 se pueden generar imagenes de personajes concretos a partir de prompts descriptivos, reduciendo la necesidad de descripciones extensas.
- **Exploracion de estilos artisticos**: en v1T2 con modo L32, el uso de etiquetas de artista con `@` permite replicar estilos de ilustradores concretos, util para estudios de direccion de arte o prototipado visual.
- **Prototipado rapido con variantes Turbo**: las versiones v1T1H y v1T2H permiten generar imagenes en 6 pasos con CFG 1.0, adecuadas para iteracion rapida y lluvia de ideas antes de pasar a una version de mayor calidad.
- **Pipelines de ComfyUI para produccion creativa**: al integrarse con nodos personalizados y soportar PromptWeight, el modelo encaja en flujos de trabajo de ComfyUI para generacion por lotes con pesos ajustados por termino.
- **Investigacion sobre tecnicas de merge de modelos de difusion**: las formulas documentadas (resta de puntos de control, Karcher-merge 5:5, fusion de LoRAs Turbo) sirven como caso de estudio reproducible en investigacion sobre fusion de modelos generativos.
- **Generacion de imagenes para proyectos personales o no comerciales experimentales**: la licencia Apache 2.0 facilita el uso, aunque el caracter experimental del merge y la falta de garantias de calidad recomiendan no usarlo en produccion critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio pesa 124,6 GB, lo que sugiere pesos de gran tamano; no se especifica la cuantizacion minima.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible. El tamano del repositorio hace improbable la ejecucion en GPU de consumo sin cuantizacion, pero no hay datos confirmatorios.
- Opciones de despliegue: el modelo esta orientado a ComfyUI, con nodos personalizados incluidos en el repositorio (`ComfyUI-MossYume-L32` y `ComfyUI-MossYume-PromptWeight`). No se mencionan otros entornos (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo de difusion.
- Latencia y throughput: no disponibles. El autor recomienda 6 pasos con CFG 1.0 para las variantes Turbo, lo que reduce el coste frente a configuraciones estandar, pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Moss-Comradeship | Merge de difusion texto-a-imagen, estilo anime | no disponible | no disponible | Apache 2.0 | Experimental, basado en la familia MOSS-Image y MossYume |
| OpenMOSS-Team/MOSS-Image-Base | Difusion texto-a-imagen | no disponible | no disponible | no disponible | Modelo base de la familia |
| OpenMOSS-Team/MOSS-Image-SFT | Difusion texto-a-imagen | no disponible | no disponible | no disponible | Version SFT de la familia |
| duongve/MossYume | Difusion texto-a-imagen, estilo anime | no disponible | no disponible | no disponible | Base directa de v1T1 |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Caracter experimental**: el autor indica que las modificaciones se realizaron mediante "vibe coding" y que los nodos personalizados "pueden contener varios problemas".
- **Calidad estetica desigual**: el autor reconoce que v1T3 y v1T4 "todavia no son buenas" en rendimiento estetico.
- **Dependencia de etiquetas de artista**: en v1T2, en modo L32, si no se usan etiquetas de artista (prefijadas con `@`), la calidad del estilo generado sera pobre.
- **Repositorio de gran tamano**: 124,6 GB, lo que dificulta su descarga e inferencia en entornos con recursos limitados.
- **Riesgo de sesgos**: no documentados, pero al estar especializado en personajes de anime hereda los sesgos y estilos de sus bases.
- **Licencias mezcladas**: el modelo se distribuye bajo Apache 2.0, pero el nodo `ComfyUI-MossYume-PromptWeight` deriva de KJNodes y esta sujeto a GPLv3, lo que introduce obligaciones adicionales si se redistribuye.
- **Sin datos de benchmarks ni de cuantizacion**: dificil de evaluar objetivamente frente a alternativas.
- **Uso comercial**: la licencia Apache 2.0 lo permite en principio, pero la ausencia de documentacion sobre los modelos base y los nodos GPLv3 exige revision legal previa.

## Enlaces

- Hugging Face: https://huggingface.co/hanzogak/Moss-Comradeship
- OpenMOSS-Team/MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- OpenMOSS-Team/MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- duongve/MossYume: https://huggingface.co/duongve/MossYume
- akhaliq/MOSS-Image-SFT-4-steps: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- lodestones/MOSS-Image-Base-8-steps-dmd: https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
