# bravikron/instant-film-anime-illustrious-lora

## Resumen
Instant Film Anime es un LoRA de estilo para generación de imágenes texto-a-imagen, desarrollado por Bravikron Labs y publicado en Hugging Face por el usuario bravikron. Se trata de un adaptador de bajo rango (LoRA) que se aplica sobre el modelo base Illustrious XL v1.1 de OnomaAI Research, un modelo SDXL orientado a ilustración anime. El LoRA no es un modelo autónomo: requiere cargar el checkpoint base para funcionar.

El adaptador reproduce la estética de una impresión de cámara instantánea aplicada a ilustración anime: colores desvaídos, negros levantados, foco suave y luces cálidas sobre una tarjeta blanca. Se entrenó con 30 imágenes generadas con Illustrious XL v1.1 y procesadas con un efecto de película propio del autor. Su relevancia es acotada: es una pieza de estilo muy específica, con cero descargas y cero likes en el momento de la consulta, pensada para flujos de trabajo en ComfyUI.

El repositorio ocupa aproximadamente 0,2 GB y contiene un único archivo de pesos en formato safetensors. La licencia es CreativeML Open RAIL++-M, la misma del SDXL base, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL; modelo base Illustrious XL v1.1 |
| Parametros totales | no disponible (el LoRA no publica recuento de parametros; el checkpoint base es SDXL) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos entregados en safetensors; el LoRA se aplica sobre el base sin cuantizacion propia documentada) |
| Idiomas soportados | no disponible (las etiquetas de prompt de los ejemplos están en inglés) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (`instantfilm_anime_v2.safetensors`) |

## Arquitectura y entrenamiento
El modelo es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base SDXL (Illustrious XL v1.1) para modificar su comportamiento sin reentrenar el checkpoint completo. La arquitectura subyacente es, por tanto, la de un diffusion transformer/U-Net de SDXL con codificador de texto CLIP, aunque la model card no detalla qué módulos concretos del U-Net se adaptaron ni el rango utilizado.

El entrenamiento se realizó con 30 imágenes generadas por Illustrious XL v1.1 y postprocesadas con un efecto de película propio del autor. No se documenta el número de pasos, la tasa de aprendizaje, el optimizador ni si hubo regularización o data augmentation. Tampoco se menciona RLHF ni DPO, algo esperable en un modelo de difusión. La innovación destacable no está en el LoRA en sí, sino en su combinación con el nodo Film Finish de Bravikron Nodes, que aporta el marco blanco, la mayor parte del desvanecimiento de color y la textura de papel.

## Capacidades
- Generación de imágenes anime con estética de fotografía instantánea: colores apagados, negros levantados, foco suave y luces cálidas.
- Aplicación de estilo mediante la palabra de activación `instantfilm_anime`, que debe preceder al prompt.
- Retratos de personajes (mujeres, hombres, personas mayores) con indicaciones de encuadre, vestuario, iluminación y expresión.
- Escenas sin humanos: animales (gato, cierva), paisajes (pueblo costero, carretera rural) y bodegones.
- Control de composición mediante etiquetas tipo Danbooru, habituales en el ecosistema Illustrious.
- Integración en flujos ComfyUI mediante el workflow `Instant Film Anime.json`, que requiere Bravikron Nodes 1.1.0 o superior.
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de los modelos de lenguaje: es un adaptador puramente visual.

## Casos de uso
- Ilustración editorial con aire nostálgico: aplicar el LoRA a retratos de personajes para portadas o artículos que busquen una estética analógica coherente, usando la palabra de activación y una fuerza de 1.0.
- Creación de fondos y escenarios para proyectos de animación o videojuegos: generar paisajes (pueblo costero, carretera rural) con luz suave y paleta desaturada que encajen con una dirección de arte concreta.
- Series de retratos consistentes: usar el mismo prompt base con variaciones de vestuario y estación para producir un conjunto de imágenes con unidad estilística, útil en redes sociales o merchandising.
- Pruebas de concepto rápidas en ComfyUI: el workflow incluido permite iterar con 28 pasos, CFG 6 y sampler euler_ancestral a 1024 px, un coste bajo para explorar variantes.
- Ilustración de bodegones y naturaleza: generar still lifes (girasoles en jarrón) o fauna (cierva en el bosque) con la textura de película, adecuado para decoración o material promocional.
- Prototipado de estilos para estudios de diseño: combinar el LoRA con el nodo Film Finish a fuerza 0.7 para evaluar cómo queda la estética instantánea antes de invertir en un pipeline de producción propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, comparativas automáticas) ni evaluaciones humanas más allá de las imágenes de ejemplo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; al depender de Illustrious XL v1.1 (SDXL), el requisito vendrá marcado por el checkpoint base, no por el LoRA, que añade una sobrecarga mínima.
- GPU recomendadas: no especificadas por el autor; para SDXL en general se suelen emplear GPU con 8-24 GB de VRAM, pero este dato no figura en la ficha del modelo.
- ¿Cabe en GPU de consumo? No confirmado por el autor; depende del base y de la resolución (los ejemplos usan 1024x1024).
- Opciones de despliegue: ComfyUI es el flujo documentado, con el workflow `Instant Film Anime.json` y Bravikron Nodes 1.1.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Instant Film Anime (este) | LoRA de estilo | Illustrious XL v1.1 | 1024 px (recomendado) | OpenRAIL++-M | Hugging Face y Civitai |
| Illustrious XL v1.1 | Checkpoint SDXL | — | 1024 px | no disponible en esta ficha | Hugging Face (OnomaAIResearch) |
| SDXL Base 1.0 | Checkpoint SDXL | — | 1024 px | OpenRAIL++-M | Hugging Face (Stability AI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a tipo, base, resolución y licencia.

## Limitaciones y advertencias
- El LoRA no dibuja el marco blanco: el marco, buena parte del desvanecimiento y la textura de papel provienen del nodo Film Finish, no del adaptador. Sin ese nodo, el resultado no reproduce la estética completa.
- Las manos y las escenas con varias personas pueden salir mal, según reconoce el propio autor.
- Se desaconseja un prompt negativo largo: en las pruebas del autor eliminaba gran parte del grano y la textura de película.
- No se documentan sesgos conocidos, pero al entrenarse sobre un modelo anime con etiquetas tipo Danbooru puede heredar los sesgos de representación de ese corpus.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía, texto o detalles incoherentes, especialmente en prompts complejos.
- Restricciones de licencia: CreativeML Open RAIL++-M impone las restricciones de uso del párrafo 5 y el anexo A; quien redistribuya el modelo o un derivado debe transmitir la licencia y esas restricciones.
- El modelo no es un producto oficial de Illustrious ni de Stability AI y no está avalado por ellos.
- El repositorio registra cero descargas y cero likes en la fecha de consulta, por lo que no hay validación comunitaria del resultado.

## Enlaces
- [Hugging Face: bravikron/instant-film-anime-illustrious-lora](https://huggingface.co/bravikron/instant-film-anime-illustrious-lora)
- [Civitai: Instant Film Anime](https://civitai.com/models/3082002)
- [Bravikron Labs](https://bravikron.com)
- [ComfyUI-Bravikron-Nodes](https://github.com/Bravikron/ComfyUI-Bravikron-Nodes)
- [Licencia CreativeML Open RAIL++-M (LICENSE.md)](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md)
- [Modelo base: OnomaAIResearch/Illustrious-XL-v1.1](https://huggingface.co/OnomaAIResearch/Illustrious-XL-v1.1)
