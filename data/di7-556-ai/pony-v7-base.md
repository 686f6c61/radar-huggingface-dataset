# di7-556-ai/pony-v7-base

## Resumen

Pony V7 Base es un modelo de generación de imágenes texto-a-imagen desarrollado por el equipo de Pony (di7-556-ai) y publicado en Hugging Face bajo el identificador `di7-556-ai/pony-v7-base`. Se trata de un modelo de difusión construido sobre la arquitectura AuraFlow, orientado específicamente a la generación de personajes de ficción en una amplia variedad de estilos y especies (humanoides, antropomórficos, ferales y otros), así como a interacciones entre personajes descritas mediante lenguaje natural.

El modelo se distribuye a través de la librería diffusers con el pipeline `AuraFlowPipeline` y cuenta con aproximadamente 6.858 millones de parámetros en formato safetensors. El repositorio ocupa 60,8 GB e incluye variantes en GGUF para inferencia con menor consumo de VRAM, además de recursos para entrenamiento de LoRAs con SimpleTuner y flujos de trabajo para ComfyUI.

La relevancia de esta versión radica en su salto cualitativo respecto a Pony V6: mejor comprensión de prompts (especialmente información espacial y múltiples personajes), soporte de fondos más sólido, mayor realismo por defecto, capacidad para generar imágenes muy oscuras y muy claras, y resolución de hasta 1536x1536 píxeles. El modelo se entrenó con aproximadamente 10 millones de imágenes seleccionadas estéticamente de un conjunto superior a 30 millones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | AuraFlow (modelo de difusión texto-a-imagen, pipeline `AuraFlowPipeline` en diffusers) |
| Parámetros totales | 6.858.605.568 (≈6,86 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantización | GGUF (Q8_0 recomendado por el autor para mejor equilibrio calidad/tamaño); safetensors de precisión completa |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el modelo no genera texto) |
| Licencia | pony-license (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors (archivo único), GGUF |
| Resolución soportada | 768 px a 1536 px |
| Pasos de inferencia recomendados | Al menos 30 |
| Tamaño del repositorio | 60,8 GB |

## Arquitectura y entrenamiento

Pony V7 se basa en la arquitectura AuraFlow, un modelo de difusión de tipo transformer (DiT) para generación de imágenes, integrado en diffusers mediante `AuraFlowPipeline`. El autor reconoce explícitamente al equipo de FAL.ai y a Simo Ryu como creadores de AuraFlow. El modelo se distribuye en formato safetensors de archivo único y en variantes GGUF cuantizadas para reducir el consumo de VRAM.

El entrenamiento se realizó sobre aproximadamente 10 millones de imágenes seleccionadas por ranking estético a partir de un superconjunto de más de 30 millones, con una proporción aproximada 1:1 entre datasets de anime, cartoon, furry y pony, y también 1:1 entre las clasificaciones safe, questionable y explicit. El 100 % de las imágenes se etiquetaron y describieron con captions detallados de alta calidad. Todas las imágenes se usaron tanto con captions como con tags. Se eliminaron los nombres de artistas y se filtró el material de origen según el programa opt-in/opt-out del proyecto; también se filtró contenido explícito inapropiado. El modelo combina entrenamiento con prompts en lenguaje natural y con tags, de modo que acepta ambos formatos.

## Capacidades

- Generación de imágenes texto-a-imagen de personajes de ficción en múltiples estilos y especies (humanoide, antropomorfo, feral y otros).
- Comprensión de prompts en lenguaje natural y de tags; admite plantilla de prompt con tags especiales, descripción factual, descripción estilística y tags adicionales.
- Reconocimiento de numerosos personajes y franquicias populares y poco conocidas, con el patrón recomendado `<species> <gender> <name> from <source>`.
- Generación de interacciones entre múltiples personajes y control de información espacial en la composición.
- Generación de fondos, tanto de escenarios como de fondos combinados con personaje.
- Soporte de realismo por defecto mejorado respecto a V6.
- Capacidad de generar imágenes muy oscuras y muy claras.
- Resolución de salida de hasta 1536x1536 píxeles.
- Soporte de entrenamiento de LoRAs mediante SimpleTuner.
- Compatibilidad con flujos de trabajo de ComfyUI, incluido un nodo personalizado PonyNoise para selección de ruido en GPU/CPU.
- No soporta generación de texto; de hecho, su capacidad de generar texto es degradada respecto a AuraFlow base.

## Casos de uso

- Generación de personajes para videojuegos y narrativa interactiva: el modelo permite describir personajes con el patrón especie/género/nombre/fuente y generar variaciones consistentes, lo que encaja con plataformas de personajes multimodales como Fictional, que lo integra junto a V6 y Chroma.
- Creación de ilustraciones de personajes antropomórficos y ferales: el entrenamiento equilibrado entre datasets de furry, pony, anime y cartoon lo hace adecuado para comunidades con esos estilos, donde otros modelos generalistas rinden peor.
- Composición de escenas con varios personajes: la mejora en comprensión espacial y en manejo de múltiples personajes permite generar ilustraciones de grupo o interacciones entre personajes descritas en el prompt.
- Generación de fondos y escenarios: el soporte reforzado de fondos permite crear entornos coherentes con el personaje o fondos independientes para composición posterior.
- Producción de arte conceptual con control de iluminación: la capacidad de generar imágenes muy oscuras y muy claras, junto con la descripción estilística de medio, plano e iluminación, sirve para explorar variantes de iluminación en preproducción.
- Personalización mediante LoRA: el repositorio incluye documentación y herramientas para entrenar LoRAs con SimpleTuner, lo que permite adaptar el modelo a un estilo de personaje o de dibujo concreto para un proyecto.
- Integración en pipelines de ComfyUI: los flujos de trabajo incluidos (estándar y GGUF) permiten desplegar el modelo en nodos de generación automatizada, por ejemplo para producir lotes de imágenes en un estudio pequeño.
- Generación en hardware con VRAM limitada: las variantes GGUF, con Q8_0 recomendado, permiten ejecutar el modelo en equipos que no pueden cargar los pesos completos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 6,86 mil millones de parámetros, los pesos en safetensors de precisión completa requieren del orden de decenas de GB; las variantes GGUF reducen sustancialmente ese requisito, y el autor recomienda Q8_0 como mejor equilibrio calidad/tamaño.
- GPU recomendadas: no disponible en la información proporcionada. El modelo se ha entrenado con recursos de cómputo externos (Runpod para captioning), pero no se detallan GPU concretas para inferencia.
- ¿Cabe en GPU de consumo? No confirmado. La existencia de variantes GGUF y de flujos de trabajo para ComfyUI con GGUF sugiere que se puede ejecutar en GPU de consumo con cuantización, pero no se especifican modelos ni VRAM mínima.
- Opciones de despliegue: diffusers (`AuraFlowPipeline`), ComfyUI (flujos estándar y GGUF, con nodo PonyNoise), GGUF (compatible con el ecosistema de cuantización de City96). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pony V7 Base | ≈6,86 mil millones | Hasta 1536x1536 px | pony-license | Hugging Face, diffusers, GGUF, ComfyUI |
| Pony V6 | No disponible en la información | No disponible en la información | No disponible en la información | Referenciado por el autor como versión anterior |
| AuraFlow (base) | No disponible en la información | No disponible en la información | No disponible en la información | Modelo base sobre el que se construye V7 |
| Chroma | No disponible en la información | No disponible en la información | No disponible en la información | Mencionado como modelo integrado en Fictional |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo no soporta generación de texto y su capacidad de generar texto está degradada respecto a AuraFlow base.
- Los tags especiales, incluidos los de calidad, tienen un rendimiento mucho más débil que en V6; por ejemplo, `score_9` no garantiza mejores resultados en algunos prompts. El autor anuncia una V7.1 para corregirlo.
- El prompting de V7 puede ser inconsistente; el autor lo advierte explícitamente y remite a un artículo de Civitai para más contexto.
- Los detalles pequeños, y en especial las caras, pueden degradarse significativamente según el estilo artístico.
- Riesgo de sesgos: el entrenamiento se apoya en rankings estéticos y en datasets de anime, cartoon, furry y pony, lo que puede favorecer ciertos estilos y composiciones; además, se eliminaron nombres de artistas y se filtró según opt-in/opt-out, lo que puede reducir el reconocimiento de algunos personajes de V6.
- Riesgo de alucinación visual: como modelo generativo, puede producir anatomía, texto o detalles incoherentes, especialmente en resoluciones bajas o con pocos pasos.
- Restricciones de licencia: la licencia pony-license es personalizada (`license: other`); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día, lo que indica que se trata de una publicación muy reciente y sin validación comunitaria todavía.
- No se especifican los idiomas soportados para los prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/di7-556-ai/pony-v7-base
- Artículo sobre el retraso de V7 y próximos lanzamientos: https://civitai.com/articles/19986
- Plataforma Fictional (iOS): https://apps.apple.com/us/app/fictional/id6739802573
- Plataforma Fictional (Android): https://play.google.com/store/apps/details?id=ai.fictional.app
- Servidor de Discord: https://discord.gg/pYsdjMfu3q
- Colab de captioning: https://colab.research.google.com/drive/19PG-0ltob8EynxUZSwOdjMFmqyJ7ZOCB
- Runpod: https://runpod.io/?utm_source=purplesmartai
- Piclumen: https://www.piclumen.com/
- City96 (soporte GGUF): https://github.com/city96
- Documentación de diffusers: https://huggingface.co/docs/diffusers/en/index
- Perfil de Simo Ryu en X: https://x.com/cloneofsimo
