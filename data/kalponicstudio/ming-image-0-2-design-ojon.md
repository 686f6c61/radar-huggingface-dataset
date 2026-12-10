# KalponicStudio/Ming-Image-0.2-Design-Ojon

## Resumen

Ming Image 0.2 Design Ojon es un checkpoint de difusion cuantizado para generacion de imagenes de diseno grafico, derivado del modelo inclusionAI/Ming-Image-0.2-Design. Lo publica Kalponic Studio, que aplica su herramienta de compresion Ojon para reducir el peso del modelo original manteniendo los componentes sensibles intactos. El resultado es un unico fichero safetensors de 3,670 GB, un 24,03 % mas pequeno que el checkpoint W6A8 previo de 4,832 GB, con 150 capas recomprimidas en una mezcla de esquemas W4A8 y W6A8.

El modelo resuelve el problema de ejecutar localmente un generador de imagenes orientado a diseno grafico en hardware de consumo con ComfyUI, sin nodos personalizados ni pipeline de reescalado o reparacion. Se distribuye como libreria comfyui y requiere encoders y VAE oficiales descargados por separado desde Comfy-Org.

La relevancia es practica: es una alternativa comprimida de un modelo de difusion de diseno, con licencia MIT y flujo de trabajo basico incluido (resolucion 832 x 1248, seed 42, muestreador Euler, scheduler simple, 12 pasos). No hay datos publicados de benchmarks ni de calidad objetiva frente al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion (checkpoint cuantizado para ComfyUI); detalles de backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; longitud de prompt no especificada) |
| Tipos de cuantizacion | mixta W4A8/W6A8 (150 capas recomprimidas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de difusion); encoder de texto W4A8 y VAE BF16 separados |

## Arquitectura y entrenamiento

Se trata de un checkpoint de difusion cuantizado, no de un modelo entrenado desde cero por Kalponic Studio. El autor original es inclusionAI, que publica Ming-Image-0.2-Design como modelo base; Kalponic Studio aplica compresion con Ojon sobre ese modelo. La arquitectura interna (tipo de backbone, atencion, numero de bloques) no se detalla en la informacion disponible; solo se indica que 150 capas fueron recomprimidas y que los componentes sensibles se preservaron.

No hay informacion sobre el dataset de entrenamiento, numero de tokens, resolucion nativa de entrenamiento ni si hubo etapas de ajuste fino con preferencias. El flujo de trabajo de referencia usa 12 pasos de muestreo con Euler y scheduler simple a 832 x 1248, lo que sugiere un modelo de difusion por pasos discretos, pero no se confirma la familia arquitectonica. El encoder de texto asociado es Ling Mini 2.0 en W4A8, descargado por separado desde Comfy-Org.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) orientada a diseno grafico.
- Generacion de paneles de manga y composiciones multipanel: el workflow incluye un prompt de demostracion de seis paneles.
- Salida directa sin nodos personalizados, imagen de referencia, reparacion ni reescalado.
- Resolucion de trabajo documentada de 832 x 1248, modificable ajustando los dos nodos de tamano del workflow.
- Integracion nativa con ComfyUI mediante fichero de checkpoint de difusion.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de diseno grafico local: generar bocetos de carteles, portadas o composiciones a 832 x 1248 en ComfyUI, aprovechando el peso reducido de 3,670 GB para iterar en una estacion de trabajo de consumo.
- Ilustracion de manga y comic: el workflow de referencia produce un prompt de seis paneles, util para generar tiras o paginas de prueba sin pipeline adicional.
- Generacion de assets para maquetas web y editoriales: crear imagenes de relleno coherentes con un brief de diseno para presentaciones y mockups.
- Exploracion creativa por lotes: al caber en GPU de consumo y no requerir nodos extra, permite lanzar barridos de semillas y prompts en local sin coste por API.
- Educacion y demostraciones tecnicas: servir como ejemplo de cuantizacion mixta W4A8/W6A8 en charlas o talleres sobre optimizacion de modelos de difusion.
- Pruebas de integracion en ComfyUI: validar flujos de trabajo que dependen de checkpoints Ming antes de comprometer recursos en el modelo BF16 completo.
- Generacion de material visual para documentacion interna: ilustraciones de apoyo con licencia MIT, sin restricciones de uso comercial derivadas de la licencia del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva aportada es la reduccion de tamano: de 4,832 GB a 3,670 GB (24,03 % menos) respecto al checkpoint W6A8 previo. El autor advierte que sus resultados locales no reproducen el pipeline BF16 oficial ni el potenciador de prompts, y que no constituyen prueba de equivalencia de calidad con BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de difusion ocupa 3,670 GB en disco; a ello se suman el encoder de texto Ling Mini 2.0 W4A8 y el VAE BF16, por lo que se recomienda un margen de VRAM por encima de la suma de los tres componentes. Cifra exacta de VRAM pico no disponible.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU de consumo con suficiente VRAM; modelos concretos no confirmados.
- Cabe en GPU de consumo: previsiblemente si, dado el peso del checkpoint, aunque la VRAM pico real no esta documentada.
- Opciones de despliegue: ComfyUI (soporte de pesos Ming y mixtos W4A8/W6A8 en una build actual). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El workflow de referencia usa 12 pasos de muestreo con Euler y scheduler simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Ojon (este) | no disponible | no disponible | sin benchmarks publicados; 24,03 % mas pequeno que el W6A8 previo | MIT | Hugging Face (KalponicStudio) |
| inclusionAI/Ming-Image-0.2-Design (base) | no disponible | no disponible | referencia oficial en BF16, sin cifras en la informacion disponible | no disponible en esta ficha | Hugging Face (inclusionAI) |
| Checkpoint W6A8 previo de Kalponic Studio | no disponible | no disponible | 4,832 GB, sin benchmarks | no disponible | coleccion Ojon Image Models |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el publicador: es una recompresion del modelo de inclusionAI; los sesgos y limitaciones del original se heredan sin analisis independiente.
- La cuantizacion mixta W4A8/W6A8 puede degradar la calidad frente al BF16 original; el autor no demuestra equivalencia y reconoce que la galeria oficial rinde mejor que algunas de sus salidas.
- Los resultados dependen fuertemente del prompt y de la configuracion; el autor no reprodujo los prompts estructurados ni el potenciador de prompts oficiales.
- No se ha realizado una renderizacion desde una instalacion publica limpia: los node IDs y enlaces del workflow se verificaron contra un grafo archivado, no contra una ejecucion nueva.
- Requiere descargar por separado el encoder de texto y el VAE oficiales desde Comfy-Org; sin ellos el checkpoint no funciona.
- Necesita una build de ComfyUI que soporte Ming y pesos mixtos W4A8/W6A8; versiones antiguas pueden fallar.
- Idiomas soportados no documentados; el comportamiento multilingue de los prompts no esta verificado.
- Licencia MIT en el checkpoint, pero conviene revisar la licencia del modelo base y de los componentes auxiliares antes de uso comercial.
- Riesgo de alucinacion visual y de artefactos propio de modelos de difusion cuantizados; no hay evaluacion cuantitativa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KalponicStudio/Ming-Image-0.2-Design-Ojon
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Proyecto original y herramientas de prompt: https://github.com/inclusionAI/Ming-Image
- Ficheros oficiales de ComfyUI: https://huggingface.co/Comfy-Org/Ming-Image
- Coleccion Ojon Image Models: https://huggingface.co/collections/KalponicStudio/ojon-image-models-6b099f54450597ca8dbf7d5f
- Herramienta Ojon: https://github.com/jony100200/Ojon
- Encoder de texto Ling Mini 2.0 W4A8: https://huggingface.co/Comfy-Org/Ming-Image/resolve/main/text_encoders/ming_image_0.2_ling_mini_2.0_w4a8.safetensors
- VAE Ming BF16: https://huggingface.co/Comfy-Org/Ming-Image/resolve/main/vae/ming_image_vae_bf16.safetensors
