# fastforks/ben2-fp16

## Resumen

ben2-fp16 es una conversión a float16 de los pesos de BEN2 (Background Erase Network), un modelo de *matting* de imagen desarrollado por Prama LLC (Meyer y Spruyt) y publicado originalmente en float32 bajo licencia MIT. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red especializada en la extracción de primer plano y eliminación de fondo de imágenes, con aplicaciones directas en edición fotográfica, generación de máscaras alfa y pipelines de composición visual. La conversión la firma el proyecto fastforks, que se limita a reducir la precisión de los pesos sin reentrenamiento alguno.

El interés de esta ficha es doble. Por un lado, documenta un modelo de visión concreto y su variante cuantizada; por otro, sirve de ejemplo de conversión determinista y verificada bit a bit, algo poco habitual en el ecosistema de pesos cuantizados. El resultado ocupa 193,7 MB frente a los 380,6 MB del original, lo que facilita su despliegue en GPUs de consumo y en entornos con memoria limitada.

La información disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es escasa: la model card se centra en el proceso de conversión y verificación, no en las capacidades del modelo original. Por ello, varias filas de la ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de matting de imagen, no generativo de texto) |
| Parametros totales | no disponible (511 tensores flotantes en el archivo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (conversion desde float32); 175 de 511 tensores flotantes en float16, el resto permanece en float32 |
| Idiomas soportados | no disponible (no aplica a un modelo de vision) |
| Licencia | MIT (Copyright (c) 2025 Prama LLC) |
| Formato de pesos | safetensors (`ben2-fp16.safetensors`, 193.668.056 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de BEN2. Se sabe que es un modelo de *matting* (segmentación fina con canal alfa) y que el autor original lo denomina "Background Erase Network", con una variante abierta llamada BEN2_Base. El archivo contiene 511 tensores flotantes, de los cuales 175 se convierten a float16 y el resto se mantiene en float32 por motivos de estabilidad numérica.

El entrenamiento original, según la información upstream, se realizó sobre el conjunto DIS5K más datos propios de Prama LLC. No se detallan el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplica a un modelo de visión de esta naturaleza).

La innovación técnica de esta variante es la conversión determinista: el script `convert_fp16.py` produce los mismos bytes para la misma entrada, y se conservan en float32 los módulos `upsample1.` y `upsample2.` porque la ruta de kernels construye sus pesos de convolución transpuesta a partir de ellos en float32. La verificación se realizó comparando bit a bit 536 tensores en modo portable y 568 en modo kernels, con resultado idéntico en ambos casos sobre una RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Extracción de primer plano y eliminación de fondo en imágenes, con generación de máscara alfa.
- *Matting* de precisión: separación fina de bordes y detalles (pelo, transparencias, objetos finos), propia de los modelos de la familia BEN.
- Inferencia en float16 sobre CUDA, con pesos que caben en GPUs de consumo.
- Integración con la librería fastforks mediante `fastforks.matting.load("ben2", weights=path)`.
- Uso como safetensors estándar sin fastforks: `load_state_dict` castea los tensores float16 al dtype del modelo original.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera la máscara alfa que permite recortar el objeto y componerlo sobre fondos nuevos en un pipeline de catálogo e-commerce, con la ventaja de que los 193,7 MB de pesos caben en cualquier GPU consumer.
- Edición fotográfica semiautomática: sustitución de fondos en retratos o fotos de estudio, donde el *matting* fino preserva el detalle del pelo y los bordes; el modo float16 reduce el uso de VRAM frente al original float32.
- Composición en vídeo o imagen publicitaria: generación de máscaras por fotograma o por imagen para integrar sujetos en escenas sintéticas, con la conversión determinista garantizando resultados reproducibles entre ejecuciones.
- Preprocesado para modelos generativos: extracción del sujeto antes de pasarlo a un modelo de difusión o de *inpainting*, de modo que el fondo se regenere sin afectar al primer plano.
- Herramientas de escritorio o aplicaciones locales de retoque: al ocupar menos de 200 MB, el modelo puede distribuirse dentro de una app de escritorio y ejecutarse en GPUs de gama media sin depender de la nube.
- Investigación en segmentación: uso como *baseline* de matting en experimentos que comparan precisión float32 frente a float16, aprovechando que la model card certifica identidad bit a bit de las salidas.
- Automatización de *pipelines* de datos visuales: generación masiva de máscaras alfa para datasets de entrenamiento de otros modelos de visión, con despliegue vía fastforks o carga directa de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la verificación de identidad numérica entre la versión float32 y la float16 (salidas idénticas bit a bit en los modos portable y kernels), no métricas de calidad de *matting* como SAD, MSE o Grad/Conn en DIS5K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 193,7 MB, por lo que la VRAM necesaria es modesta y depende sobre todo de la resolución de entrada y del resto de buffers del *runner*.
- GPU recomendadas: cualquier GPU CUDA con soporte para float16; la verificación se realizó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido de los pesos.
- Opciones de despliegue: librería fastforks (`fastforks.matting.load`), o carga directa del safetensors con `load_state_dict` en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ben2-fp16 | no disponible (193,7 MB en float16) | no aplica | no disponible | MIT | Hugging Face, 25 descargas |
| PramaLLC/BEN2 (original) | no disponible (380,6 MB en float32) | no aplica | no disponible | MIT | Hugging Face |
| Otros modelos de matting (p. ej. familia BEN, RMBG) | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación relevante aquí es la del propio par original/conversión: misma salida, la mitad de tamaño en disco.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo; al ser un modelo de visión, los sesgos potenciales estarían en la composición del dataset de entrenamiento (DIS5K más datos propios), no detallada.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir máscaras incorrectas en imágenes fuera de distribución o con fondos muy complejos.
- La conversión a float16 mantiene en float32 los módulos `upsample1.` y `upsample2.`; sin esa retención, dos tensores repackados difieren en modo kernels, por lo que no debe modificarse el conjunto de claves conservadas.
- El archivo solo es válido para ejecución en float16 sobre CUDA según el flujo previsto por fastforks; su uso fuera de esa librería requiere castear manualmente los tensores.
- Licencia MIT permite uso comercial, pero el copyright de los pesos originales sigue siendo de Prama LLC; la conversión es de los mantenedores de fastforks.
- El repositorio tiene muy poca tracción (25 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantía de mantenimiento a largo plazo.
- No se especifican requisitos de resolución de entrada ni límites de tamaño de imagen; conviene validar el comportamiento en produccion con el caso de uso concreto.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/fastforks/ben2-fp16
- Modelo base BEN2: https://huggingface.co/PramaLLC/BEN2
- Revisión concreta del modelo base: https://huggingface.co/PramaLLC/BEN2/tree/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f
- Repositorio de código de BEN2: https://github.com/PramaLLC/BEN2
- Licencia del código de BEN2: https://github.com/PramaLLC/BEN2/blob/main/LICENSE
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (commit f1afffdf1): https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Paper de BEN2: no disponible en la información proporcionada.
- Demos: no disponibles en la información proporcionada.
