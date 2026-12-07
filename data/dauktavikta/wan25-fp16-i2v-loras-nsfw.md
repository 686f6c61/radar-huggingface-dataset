# DauktaVikta/wan25-fp16-i2v-loras-nsfw

## Resumen

Este repositorio, publicado por el usuario DauktaVikta, está concebido como un directorio de almacenamiento de adaptadores LoRA (Low-Rank Adaptation) en precisión FP16 para el modelo de generación de vídeo a partir de imagen (image-to-video o I2V) WAN 2.5, con especialización en contenido NSFW. No se trata de un modelo base completo, sino de un contenedor pensado para alojar adaptadores ligeros que modifican el comportamiento del modelo WAN subyacente sin necesidad de reentrenarlo por completo.

Según la propia model card, el repositorio se encuentra en estado inicial: la estructura de directorios está creada pero los archivos de pesos todavía no se han publicado. Es decir, en el momento de redactar esta ficha no hay adaptadores descargables, solo la documentación de lo que el autor prevé alojar (control de cámara, mejora de movimiento, iluminación, estilo y calidad).

La relevancia de este tipo de repositorios radica en que los LoRA permiten especializar modelos de difusión de vídeo con un coste computacional y de almacenamiento muy reducido (del orden de 100 a 500 MB por adaptador), lo que facilita flujos de trabajo modulares donde se apilan varios adaptadores para combinar efectos. No obstante, la ausencia de pesos y de datos de entrenamiento publicados limita por ahora su utilidad práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo base de difusión de vídeo WAN 2.5 (image-to-video) |
| Parametros totales | no disponible (depende de cada adaptador; no se publican recuentos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la generación se define por número de fotogramas, p. ej. 49) |
| Tipos de cuantizacion | FP16 (half precision); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | other (no se especifican términos concretos en la model card) |
| Formato de pesos | safetensors (previsto), con archivos JSON de configuración y TXT de metadatos |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino adaptadores LoRA destinados a un modelo base de difusión de vídeo WAN 2.5 en su variante image-to-video. Los LoRA introducen matrices de bajo rango que ajustan las capas del modelo base para inducir comportamientos específicos: control de cámara (pan, tilt, zoom, dolly), mejora de la consistencia del movimiento, coherencia de iluminación, transferencia de estilo y mejoras de calidad temporal. Al ser adaptadores, no modifican la arquitectura del modelo base, sino que se cargan sobre él mediante la librería diffusers.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos, la composición de los datos ni si se emplearon técnicas de ajuste fino supervisado o preferencias. La model card únicamente describe el propósito de los adaptadores y ejemplos de uso con la API de diffusers, incluyendo la carga individual y el apilado de varios LoRA con pesos configurables (`set_adapters` y `adapter_weights`). Tampoco se documenta ninguna innovación técnica más allá del uso estándar de LoRA en FP16.

## Capacidades

- Generación de vídeo a partir de una imagen estática (image-to-video) mediante el modelo base WAN 2.5, con adaptadores que modulan el resultado.
- Control de cámara: movimientos de pan, tilt, zoom y dolly sobre la escena de entrada.
- Mejora de movimiento: mayor consistencia y calidad del movimiento generado a partir de la imagen fija.
- Mejora de iluminación: coherencia lumínica en la secuencia de vídeo.
- Transferencia de estilo: aplicación de estéticas visuales concretas.
- Mejora de calidad: mayor detalle y coherencia temporal.
- Apilado de múltiples LoRA con pesos ajustables por adaptador (rango típico de 0.0 a 1.2 o superior).
- Especialización en contenido NSFW (adulto), según declara el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Control cinematográfico de cámara en postproducción: cargar el LoRA de control de cámara sobre WAN 2.5 I2V para generar movimientos de dolly o zoom coherentes a partir de una fotografía fija, útil en previsualización de planos.
- Animación de fotografías para redes sociales: aplicar el LoRA de mejora de movimiento para convertir una imagen en un clip corto (por ejemplo, 49 fotogramas a 480x832) con movimiento natural.
- Creación de contenido para adultos: el repositorio declara especialización NSFW, por lo que se orienta a estudios que generen vídeo adulto con controles de estilo e iluminación.
- Prototipado de pipelines de vídeo generativo: usar los adaptadores como módulos intercambiables en un flujo diffusers para comparar efectos de cámara, luz y estilo sin reentrenar el modelo base.
- Efectos visuales modulares en producción audiovisual: apilar varios LoRA (cámara, movimiento, iluminación) con pesos distintos para obtener un look concreto en una secuencia de planos.
- Investigación sobre adaptadores de bajo rango: emplear la estructura del repositorio como referencia para estudiar cómo afectan distintos pesos de LoRA a la coherencia temporal en modelos de difusión de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima indicada por el autor: 12 GB (modelo base WAN + 1 o 2 LoRA).
- VRAM recomendada: 24 GB (modelo base + varios LoRA apilados).
- RAM del sistema: 32 GB mínimo, 64 GB recomendado.
- Espacio en disco: 2-5 GB para la colección de LoRA, 10 GB para la colección completa.
- GPU mínima: NVIDIA RTX 3060 de 12 GB o superior.
- GPU recomendadas: NVIDIA RTX 4090 o A6000.
- Cada LoRA añade aproximadamente 100-500 MB de sobrecarga de VRAM, acumulable al apilar varios.
- Opciones de despliegue: librería diffusers (con `load_lora_weights` y `set_adapters`); no se documentan otras herramientas como vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DauktaVikta/wan25-fp16-i2v-loras-nsfw | LoRA sobre WAN 2.5 I2V | no disponible | 49 fotogramas, 480x832 en los ejemplos | other | Pesos no publicados (repositorio vacio) |
| LoRA I2V genericos para WAN (otros autores) | LoRA sobre WAN | no disponible | depende del base | variable | no disponible |
| Modelos I2V completos (p. ej. variantes de difusion de video) | Modelo base | no disponible | variable | variable | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene archivos de pesos: la sección de contenido indica "model files pending", por lo que no es utilizable tal cual.
- No se documentan datos de entrenamiento, número de pasos ni procedencia de los adaptadores, lo que impide evaluar su calidad o reproducibilidad.
- La licencia "other" no especifica términos de uso comercial; es necesario contactar con el autor o revisar documentación adicional antes de un uso en producción.
- Contenido NSFW: el repositorio está marcado como no apto para todas las audiencias; su uso implica riesgos legales y de política de plataforma según la jurisdicción.
- Riesgo de sesgos y de alucinación visual (artefactos, inconsistencias temporales) inherente a los modelos de difusión de vídeo; no se han publicado evaluaciones al respecto.
- Los ejemplos de código de la model card incluyen rutas locales de Windows (`E:\huggingface\...`) y referencian un modelo base (`genmoai/wan-video-1.5b`) que puede no corresponderse con el WAN 2.5 real; conviene verificar la compatibilidad.
- No se documentan idiomas soportados ni limitaciones de contexto, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DauktaVikta/wan25-fp16-i2v-loras-nsfw
- Modelo base referenciado en los ejemplos: https://huggingface.co/genmoai/wan-video-1.5b
- Documentación de diffusers sobre LoRA: https://huggingface.co/docs/diffusers
