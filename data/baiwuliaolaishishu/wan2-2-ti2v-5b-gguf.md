# baiwuliaolaishishu/Wan2.2-TI2V-5B-GGUF

## Resumen

Wan2.2-TI2V-5B-GGUF es una conversion directa a formato GGUF del modelo Wan-AI/Wan2.2-TI2V-5B, un modelo de generacion de video a partir de texto e imagen (text-to-video e image-to-video) desarrollado originalmente por Wan-AI. La conversion ha sido publicada por el usuario baiwuliaolaishishu en Hugging Face bajo licencia Apache 2.0, manteniendo los terminos de la licencia original.

El modelo cuenta con aproximadamente 5.000 millones de parametros (4.999.787.712 segun los metadatos del Hub) y esta disenado para la sintesis de video condicionada por texto e imagen. La version GGUF permite su ejecucion en entornos de consumo mediante nodos personalizados de ComfyUI, lo que reduce la barrera de hardware frente a los pesos originales.

Es relevante porque facilita el despliegue local de un modelo de generacion de video de 5B en flujos de trabajo basados en ComfyUI, aunque la informacion disponible sobre la arquitectura interna, el contexto y los benchmarks es limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.999.787.712 (~5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Se trata de una conversion GGUF del modelo base Wan-AI/Wan2.2-TI2V-5B, orientado a la generacion de video a partir de texto e imagen. No se especifican el tipo de backbone (transformer, difusion, hibrido), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es la propia conversion a GGUF, que permite cargar el modelo en ComfyUI mediante el nodo personalizado ComfyUI-GGUF de city96, colocando los archivos en `ComfyUI/models/unet`.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), segun la denominacion TI2V del modelo.
- Soporte de los idiomas ingles y chino.
- Integracion con ComfyUI mediante el nodo ComfyUI-GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales adicionales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Generacion de clips de video para prototipado creativo: el modelo puede producir video a partir de prompts de texto o imagenes de referencia, adecuado para iterar rapidamente en conceptos visuales antes de una produccion final.
- Flujos de trabajo en ComfyUI: al estar en formato GGUF y ser compatible con ComfyUI-GGUF, se puede integrar en pipelines de nodos existentes para automatizar la generacion de video junto con otros modelos de imagen.
- Creacion de contenido para redes sociales: permite generar clips cortos a partir de descripciones textuales o imagenes base, util para equipos de marketing que necesitan variaciones visuales sin rodaje.
- Previsualizacion de escenas en produccion audiovisual: sirve para generar storyboards animados o animaticos a partir de imagenes clave y descripciones.
- Experimentacion en investigacion sobre generacion de video: el modelo de 5B en GGUF facilita pruebas en entornos con recursos limitados para estudiar el comportamiento de modelos text-to-video.
- Generacion de fondos y transiciones para videojuegos o aplicaciones interactivas: permite crear recursos visuales dinamicos a partir de texto o imagen sin depender de servicios en la nube.
- Demostraciones locales sin conexion: al ejecutarse en local con ComfyUI, es adecuado para entornos con requisitos de privacidad donde no se pueden usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio es de 45,4 GB, lo que sugiere que el conjunto de archivos GGUF ocupa ese espacio; la VRAM necesaria dependera del nivel de cuantizacion seleccionado y no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la conversion GGUF esta pensada para facilitar la ejecucion en entornos de consumo mediante ComfyUI, pero no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-GGUF (archivos en `ComfyUI/models/unet`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base Wan-AI/Wan2.2-TI2V-5B, del que esta version es una conversion GGUF.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-GGUF (esta ficha) | ~5B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Wan-AI/Wan2.2-TI2V-5B (base) | ~5B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de generacion de video, el riesgo se refiere a artefactos visuales o contenido inconsistente con el prompt, pero no hay datos especificos.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino como idiomas soportados; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0, pero la model card advierte de que, al ser un modelo cuantizado, se mantienen todos los terminos de licencia y restricciones de uso originales del modelo base.
- Caveats para produccion: la informacion sobre cuantizaciones concretas, requisitos de hardware y calidad de la conversion es limitada; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.
- La model card indica que el uso previsto es con ComfyUI-GGUF; no se documentan otras rutas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/baiwuliaolaishishu/Wan2.2-TI2V-5B-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- ComfyUI-GGUF (GitHub): https://github.com/city96/ComfyUI-GGUF
- ComfyUI-GGUF (autor): https://huggingface.co/city96
