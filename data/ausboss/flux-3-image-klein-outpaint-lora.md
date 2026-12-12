# ausboss/FLUX-3-Image-Klein-Outpaint-LoRA

## Resumen

FLUX-3-Image-Klein-Outpaint-LoRA es un adaptador LoRA de rango 32 desarrollado por ausboss (publicado bajo el seudónimo AusBoss) que añade capacidad de outpainting y uncrop al modelo de imagen base black-forest-labs/flux-3-image-klein-base. El problema que resuelve es concreto: el modelo base FLUX 3 Image Klein tiende a reencuadrar o desplazar la imagen de referencia en lugar de extenderla cuando se le pide ampliar el lienzo. Según las mediciones del autor, este fallo ocurría en 36 de 40 ejecuciones sin el LoRA. El adaptador corrige ese comportamiento y permite extender una imagen por cualquier lado o rellenar las esquinas grises de una imagen rotada.

El mecanismo de uso es directo: se rellena la imagen con gris plano #808080 en las zonas a generar, se entrega ese lienzo ampliado como referencia al modelo y el LoRA rellena el gris con una continuación coherente de la escena, manteniendo los píxeles originales en su sitio. El autor reporta que, con el LoRA activo, la parte original de la imagen se desplaza entre 0,1 y 1,5 píxeles en seis imágenes no vistas durante el entrenamiento, y se mantiene dentro de 2 píxeles en 15 de 16 imágenes adicionales a fuerza 1,5.

La relevancia práctica es alta para flujos de trabajo de edición de imagen en ComfyUI: el adaptador elimina la necesidad de una máscara de ruido para fijar la imagen original, un requisito del FLUX 3 base que provocaba cambios de brillo y cajas visibles alrededor de la imagen. El repositorio incluye el workflow de ComfyUI listo para usar y ocupa solo 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer de difusion FLUX 3 Image Klein |
| Parametros totales | no disponible (el adaptador ocupa 161 MB; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el encoder de texto es Qwen3-VL 4B) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se usa en INT8 o BF16 en ComfyUI |
| Idiomas soportados | no disponible |
| Licencia | FLUX Community License (flux-kommunity-license) |
| Formato de pesos | safetensors (flux-3-image-klein-outpaint.safetensors) |
| Rango del LoRA | 32 |
| Paso de entrenamiento publicado | 1.000 de una ejecucion de 2.000 pasos |
| Modelo base | black-forest-labs/flux-3-image-klein-base |
| Fuerza recomendada | 1,5 (1,0 tambien funciona, con mas fallos en ampliaciones grandes) |
| Herramienta de entrenamiento | ai-toolkit |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con ai-toolkit sobre el modelo base FLUX 3 Image Klein. El archivo publicado corresponde al paso 1.000 de una ejecucion de 2.000 pasos, lo que sugiere que el autor selecciono ese punto intermedio por calidad, no el final del entrenamiento. El LoRA se carga sobre los archivos de FLUX 3 Image Klein en ComfyUI, tanto en la variante INT8 como en BF16, y el autor lo probó sobre el modelo destilado (16 pasos, CFG 1) aunque lo entrenó sobre el base.

La innovación técnica principal es el uso del gris plano #808080 como señal de relleno y de un prompt de activación explícito que actúa como disparador: «Outpaint the image: replace the solid gray areas with a seamless continuation of the scene, keeping the existing picture unchanged.» Las captions de entrenamiento describían la imagen completa, por lo que el autor recomienda añadir opcionalmente «Scene: <descripción>» con el contenido de la imagen a extender. El workflow incluido evita la máscara de ruido que necesita FLUX 3 base para fijar la imagen, y en su lugar usa el nodo Stitch Inpaint para volver a pegar los píxeles originales encima del resultado. No se detalla la composición del dataset de entrenamiento ni el número de imágenes o tokens utilizados.

## Capacidades

- Outpainting en cualquier lado de la imagen: extensión del lienzo a izquierda, derecha, arriba o abajo rellenando el gris con continuación de la escena.
- Uncrop de imágenes rotadas: pintado de las esquinas grises que aparecen al girar una imagen (probado con una rotación de 8 grados).
- Preservación de píxeles originales: el autor mide desplazamientos de 0,1 a 1,5 píxeles en imágenes no vistas, y dentro de 2 píxeles en 15 de 16 pruebas adicionales a fuerza 1,5.
- Integración con ComfyUI: workflow listo para usar con nodos AusBoss (Image Crop + Rotate + Pad, Set Reference Multi Latent, Stitch Inpaint).
- Compatibilidad con el encoder de texto Qwen3-VL 4B de FLUX 3 para autogenerar la descripción de la escena.
- Funciona sobre el modelo destilado con 16 pasos y CFG 1, lo que reduce el coste de inferencia.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador exclusivamente de imagen.

## Casos de uso

- Ampliación de fotografías para formatos de impresión o redes sociales: se rellena el lienzo con gris #808080 hasta la relación de aspecto objetivo, se pasa como referencia al modelo con el LoRA a 1,5 y se obtiene una continuación coherente de la escena sin mover el sujeto original.
- Enderezado de fotos torcidas: se rota la imagen con el nodo Image Crop + Rotate + Pad, se rellenan las esquinas con gris y el LoRA pinta el contenido que falta (por ejemplo, más carretera y coche en una foto nocturna desde un vehículo).
- Restauración de recortes: cuando se dispone de una imagen recortada de un original mayor, el LoRA reconstruye el contexto perdido por los bordes manteniendo intacto el fragmento disponible.
- Preparación de assets para composición: generación de extensiones de fondo para integrar una foto en un layout mayor (web, cartelería) donde el fondo generado debe continuar la iluminación y la perspectiva de la imagen original.
- Flujos de edición por lotes en ComfyUI: el workflow incluido permite procesar varias imágenes con el mismo prompt y semilla, con unos 8 segundos por imagen en una RTX 5090 según el autor.
- Prototipado de pipelines image-to-image: al ser un LoRA ligero (161 MB) sobre un modelo destilado de 16 pasos, sirve para iterar rápidamente en la construcción de herramientas de edición sin reentrenar el modelo base.
- Corrección de encuadres en fotografía de producto: extensión del fondo de una imagen de catálogo para adaptarla a distintas proporciones sin repetir el producto ni generar copias fantasma, un fallo documentado del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor aporta métricas cualitativas y cuantitativas propias:

| Metrica | Sin LoRA | Con LoRA (fuerza 1,5) |
|---|---|---|
| Fallo de extensión (reencuadre o desplazamiento) | 36 de 40 ejecuciones | no reportado como fallo en las pruebas |
| Desplazamiento de la parte original | no disponible | 0,1 a 1,5 px en 6 imagenes no vistas |
| Imagenes dentro de 2 px de desplazamiento | no disponible | 15 de 16 a fuerza 1,5; 12 de 16 a fuerza 1,0 |
| Tiempo de inferencia | no disponible | unos 8 s por imagen en RTX 5090 (INT8, 16 pasos, CFG 1) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el LoRA añade solo 161 MB sobre el modelo base FLUX 3 Image Klein, cuyo consumo depende de la variante (INT8 o BF16).
- GPU recomendadas: el autor reporta unos 8 segundos por imagen en una RTX 5090 con los archivos INT8, 16 pasos y CFG 1. No se detallan requisitos para A100, H100 u otras GPU de datacenter.
- GPU de consumo: cabe en GPU de consumo de gama alta; la RTX 5090 está verificada por el autor. No se confirma el comportamiento en tarjetas con menos VRAM.
- Opciones de despliegue: ComfyUI 0.41 o superior con los nodos AusBoss 2.13.0 o superior; los archivos del modelo base están en Hugging Face tras aceptar la licencia (black-forest-labs/flux-3-image-klein-comfy). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen en este formato.
- Latencia y throughput: aproximadamente 8 segundos por imagen en RTX 5090 con INT8, 16 pasos y CFG 1, según las pruebas del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas con otros adaptadores de outpainting en la información proporcionada. La comparación más relevante es con el propio modelo base sin el LoRA:

| Modelo | Tipo | Funcion | Licencia | Resultado en outpainting |
|---|---|---|---|---|
| FLUX-3-Image-Klein-Outpaint-LoRA | LoRA rango 32 sobre FLUX 3 Image Klein | Outpainting y uncrop | FLUX Community License | Mantiene la imagen original; falla en 36 de 40 sin el adaptador |
| FLUX 3 Image Klein base | Modelo de difusion image-to-image | Edicion y referencia de imagen | FLUX Community License | Tiende a hacer zoom o desplazar la imagen en lugar de extenderla |
| Alternativas de outpainting de otros autores | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El LoRA se entrenó sobre el modelo base pero se probó sobre el destilado; el autor advierte que otros rellenos y prompts distintos al recomendado no están probados.
- A fuerza 1,0 aumentan los fallos cuando se amplía mucho el lienzo; la fuerza recomendada es 1,5.
- El gris de relleno debe ser exactamente #808080; otros colores o patrones de relleno no están validados.
- El prompt de activación debe ir primero; el autor no garantiza el comportamiento con instrucciones alternativas.
- Riesgo de que la escena generada no sea coherente con la original en ampliaciones muy grandes o con escenas complejas; las métricas de desplazamiento se basan en un conjunto reducido de imágenes de prueba (6 más 16 adicionales).
- Licencia FLUX Community License: el uso comercial está sujeto a los términos de dicha licencia, que incluyen restricciones y obligaciones de aviso (el repositorio incluye LICENSE.md y NOTICE.txt). Es imprescindible revisarla antes de un despliegue en producción.
- No se dispone de información sobre sesgos, idiomas ni comportamiento multilingüe, ya que es un adaptador de imagen y no un modelo de lenguaje.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.
- Requiere ComfyUI 0.41 o superior y los nodos AusBoss 2.13.0 o superior; versiones anteriores no son compatibles.
- El autor advierte de que el modelo base necesita una máscara de ruido para fijar la imagen, lo que provoca cambios de brillo y cajas visibles; el workflow con el LoRA evita ese problema, pero no se documentan alternativas fuera de ComfyUI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ausboss/FLUX-3-Image-Klein-Outpaint-LoRA
- Workflow de ComfyUI en Civitai: https://civitai.com/models/3003875
- LoRA en Civitai: https://civitai.com/models/3003865
- Edicion de imagen simple y multiple para FLUX 3 Klein: https://civitai.com/models/3004026
- Nodos AusBoss para ComfyUI: https://github.com/ausboss/ComfyUI-AusBoss
- Archivos de FLUX 3 Image Klein para ComfyUI: https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy
- Video del autor en YouTube: https://www.youtube.com/@ausbossdev
- Video comparativo con Qwen Image 2.1 y FIBO 2: https://youtu.be/GociGWQQDSs
