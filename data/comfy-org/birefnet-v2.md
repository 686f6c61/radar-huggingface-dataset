# Comfy-Org/BiRefNet-v2

## Resumen

BiRefNet v2 es un modelo de segmentación de imágenes y generación de máscaras (mask generation), concretamente especializado en segmentación de objetos destacados (salient object detection), matting de alta calidad y segmentación de objetos camuflados (COD, camouflaged object detection). El modelo original lo desarrolla ZhengPeng7, y esta ficha corresponde al reempaquetado oficial que Comfy-Org publica en Hugging Face para su uso dentro de ComfyUI como archivo único en formato safetensors.

El repositorio Comfy-Org/BiRefNet-v2 no introduce cambios arquitectónicos: es una conversión de pesos pensada para el nodo de eliminación de fondos (background removal) de ComfyUI. Agrupa varios checkpoints derivados del modelo base BiRefNet-V2 en sus variantes DIS5K, COD, HRSOD y la versión lite (BiRefNet-V2_lite-DIS5K), lo que permite elegir entre calidad máxima y un modelo más ligero según el caso de uso.

Su relevancia actual radica en que BiRefNet se ha consolidado como referencia en segmentación de alta resolución con bordes finos (pelo, pelaje, transparencias), y la versión v2 mejora la arquitectura con un backbone DINOv3, cuya licencia condiciona el uso comercial. Para desarrolladores que construyen pipelines de edición de imagen, generación de máscaras para difusión o recorte automático, este reempaquetado simplifica la integración en ComfyUI sin necesidad de manipular los repositorios originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación binaria basada en backbone DINOv3 (según licencia dinov3-license); detalles internos del bloque de decodificación no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors de precisión original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (heredada de DINOv3, ver enlace en la model card) |
| Formato de pesos | safetensors (archivo único para ComfyUI) |

## Arquitectura y entrenamiento

BiRefNet es una arquitectura de segmentación binaria de imagen completa que produce una máscara de primer plano a resolución nativa, con especial énfasis en la preservación de bordes de alta frecuencia. La versión v2 sustituye el backbone de extracción de características por DINOv3, un modelo de visión auto-supervisado de Meta, lo que explica que la licencia del reempaquetado sea la dinov3-license y no una licencia permisiva. El diseño combina un encoder jerárquico con módulos de decodificación multi-escala que refinan progresivamente la máscara; los detalles exactos de los bloques de decodificación no se especifican en la información disponible.

En cuanto al entrenamiento, el modelo base se distribuye en variantes entrenadas sobre distintos conjuntos de datos: DIS5K (segmentación de objetos destacados de alta calidad), COD (objetos camuflados), HRSOD (alta resolución) y la variante lite entrenada sobre DIS5K. No se dispone en la información proporcionada del número de tokens o imágenes de entrenamiento, la composición exacta de los datasets ni si se aplicaron etapas de refinamiento tipo RLHF (no aplicable en visión) o ajuste fino supervisado adicional. El reempaquetado de Comfy-Org no aporta información sobre el proceso de entrenamiento.

## Capacidades

- Generación de máscaras binarias de primer plano a partir de una imagen de entrada (pipeline mask-generation).
- Segmentación de objetos destacados con contornos finos, adecuada para pelo, pelaje, tejidos y bordes semitransparentes.
- Segmentación de objetos camuflados (variante COD), útil cuando el objeto apenas contrasta con el fondo.
- Procesamiento de imágenes de alta resolución (variante HRSOD).
- Variante lite para entornos con menos recursos, a costa de cierta precisión.
- Integración directa en ComfyUI mediante el nodo de background removal, colocando los archivos en `models/background_removal/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.

## Casos de uso

- Eliminación de fondos en producción gráfica: el modelo genera una máscara alfa de primer plano que se compone con un fondo nuevo; la variante de alta resolución (HRSOD) es la adecuada para material fotográfico de estudio.
- Generación de máscaras para pipelines de difusión: en flujos de inpainting o img2img en ComfyUI, la máscara producida por BiRefNet delimita con precisión la región a regenerar, reduciendo artefactos en los bordes.
- Recorte automático de producto en e-commerce: la variante DIS5K separa el producto del fondo uniforme o de atrezzo, permitiendo generar fichas de catálogo con fondo blanco de forma masiva.
- Segmentación de personas para videollamadas o streaming: la máscara de primer plano permite sustituir el fondo en tiempo real; la variante lite reduce la latencia cuando el hardware es limitado.
- Detección de objetos camuflados en imagen científica o de inspección: la variante COD está entrenada para localizar objetos que se confunden con el entorno, útil en tareas de conteo o control de calidad visual.
- Preprocesado para anotación y datasets: el modelo genera máscaras preliminares que un humano revisa, acelerando el etiquetado de segmentación en proyectos de visión artificial.
- Composición y montaje fotográfico: la calidad de borde en pelo y transparencias permite integrar sujetos en escenas nuevas sin halos, un caso donde los segmentadores de menor resolución fallan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del checkpoint concreto (las variantes completas con backbone DINOv3 son más exigentes que la variante lite).
- GPU recomendadas: no disponibles de forma explícita; por la naturaleza del backbone DINOv3, se recomienda al menos una GPU con 8-16 GB de VRAM para las variantes completas y menos para la lite.
- Compatibilidad con GPU de consumo: probable en tarjetas tipo RTX 3060/4060 en adelante para la variante lite; las variantes completas en alta resolución pueden requerir más memoria.
- Opciones de despliegue: ComfyUI (nodo de background removal, formato nativo de este reempaquetado); el modelo original puede ejecutarse con PyTorch y con los scripts del repositorio de ZhengPeng7. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet v2 (este reempaquetado) | Segmentación binaria con backbone DINOv3 | Alta resolución (variante HRSOD) | dinov3-license | Hugging Face, ComfyUI |
| BiRefNet v1 (ZhengPeng7) | Segmentación binaria | Alta resolución | no disponible en la información | Hugging Face |
| Segment Anything (SAM / SAM 2) | Segmentación promptable | Resolución variable | Apache 2.0 (SAM) | Hugging Face, Meta |
| RMBG-1.4 / RMBG-2.0 (BRIA) | Eliminación de fondos | Resolución variable | Licencia no comercial en versiones abiertas | Hugging Face |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. Como referencia cualitativa, BiRefNet se distingue por su calidad de borde en alta resolución, mientras que SAM ofrece segmentación guiada por prompts y RMBG está optimizado específicamente para recorte de fondos.

## Limitaciones y advertencias

- La licencia dinov3-license impone condiciones específicas de uso; es imprescindible revisar el enlace oficial antes de cualquier despliegue comercial, ya que puede restringir el uso en productos de pago.
- El reempaquetado es una conversión de pesos: no incluye código de inferencia propio más allá de la integración con ComfyUI, por lo que la reproducibilidad depende del nodo correspondiente.
- Es un modelo de una sola tarea (máscara binaria); no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de máscaras incorrectas en escenas con múltiples sujetos solapados, fondos complejos o imágenes de baja calidad; conviene validar con muestras reales del dominio de uso.
- La variante lite prioriza velocidad sobre precisión; no debe usarse como sustituto de las variantes completas en flujos donde el detalle de borde sea crítico.
- No se documentan sesgos específicos ni evaluación de robustez por tipo de piel, iluminación o composición; en producción conviene auditar el rendimiento en los subgrupos relevantes.
- No hay información sobre el proceso de entrenamiento ni sobre posibles datos con derechos de autor en los datasets originales, lo que añade incertidumbre legal más allá de la licencia del backbone.

## Enlaces

- Repositorio de este reempaquetado: https://huggingface.co/Comfy-Org/BiRefNet-v2
- Modelo base DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Modelo base COD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Modelo base HRSOD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Modelo base lite DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
