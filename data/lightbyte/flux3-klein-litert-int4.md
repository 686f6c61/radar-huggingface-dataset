# lightbyte/flux3-klein-litert-int4

## Resumen

FLUX 3 Image Klein para LiteRT (4 bits, 320 px) es una conversión no oficial del modelo de generación de imágenes FLUX 3 Image Klein de Black Forest Labs, adaptada para su ejecución en dispositivos móviles mediante el formato LiteRT (antiguo TensorFlow Lite). El autor de la conversión es el usuario lightbyte, que fusiona la parte de texto-a-imagen del modelo original con el complemento de pocos pasos de Muinez, reduce los pesos a 4 bits y los convierte a LiteRT. El resultado es un paquete de 4,5 GB orientado a inferencia en teléfonos.

La relevancia de esta ficha es doble: por un lado, documenta un caso de compresión agresiva (4 bits) y despliegue en hardware móvil de un modelo de difusión de última generación; por otro, advierte de que se trata de un artefacto modificado, no revisado ni respaldado por Black Forest Labs, con las implicaciones de licencia y calidad que ello conlleva. La información técnica disponible en la model card es muy escasa: no se detallan parámetros, arquitectura interna, contexto ni datos de entrenamiento, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

El modelo se distribuye bajo la FLUX Kommunity License, que exige filtrar contenido, y utiliza Qwen3-VL 4B (Apache 2.0) como codificador de texto, también reducido a 4 bits. La resolución de trabajo declarada es de 320 px, lo que sitúa el uso realista en prototipos, demos móviles y pruebas de concepto más que en producción de imagen de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (variante FLUX 3 Image Klein) con codificador de texto Qwen3-VL 4B; conversión a LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pesos reducidos a 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | FLUX Kommunity License (flux-kommunity-license), con requisito de filtrado de contenido |
| Formato de pesos | LiteRT (TFLite) |
| Resolucion de salida | 320 px |
| Tamano del repositorio | 4,5 GB |
| Codificador de texto | Qwen3-VL 4B (Apache 2.0), cuantizado a 4 bits |
| Complemento | few-step add-on de Muinez (pasos de muestreo reducidos) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original ni del convertido. Se sabe que se trata de un modelo de difusión texto-a-imagen de la familia FLUX 3 Image Klein, al que se le ha incorporado el complemento de pocos pasos de Muinez para reducir el número de pasos de muestreo necesarios. La conversión a LiteRT implica una reescritura del grafo computacional y una cuantización de pesos a 4 bits, pero no se detalla el método exacto de cuantización (por ejemplo, si es de escala por canal o por tensor, ni si se aplicó entrenamiento consciente de cuantización).

El codificador de texto es Qwen3-VL 4B de Alibaba Cloud, bajo licencia Apache 2.0, reducido igualmente a 4 bits. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a LiteRT y la reducción de pasos. Cualquier afirmación sobre calidad de entrenamiento o datos sería especulativa y no se incluye.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) a resolución de 320 px.
- Muestreo con pocos pasos gracias al complemento de Muinez, orientado a latencia baja en dispositivos móviles.
- Ejecución en formato LiteRT, pensada para inferencia en teléfonos y dispositivos con recursos limitados.
- Codificación de texto mediante Qwen3-VL 4B, lo que aporta comprensión de instrucciones en lenguaje natural (idiomas exactos no disponibles).
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.
- No se documentan capacidades multilingües específicas ni control fino de estilo o composición.

## Casos de uso

- Prototipado móvil de generación de imágenes: integración del paquete LiteRT en una app Android o iOS para validar flujos de texto-a-imagen sin depender de la nube, gracias a su formato optimizado para dispositivos.
- Demos educativas de difusión cuantizada: uso en talleres o cursos para mostrar cómo un modelo de difusión de gran tamaño se reduce a 4 bits y se ejecuta en un teléfono, con la resolución de 320 px como compromiso aceptable.
- Generación de miniaturas y avatares de baja resolución: creación de imágenes pequeñas para perfiles, listas o notificaciones donde 320 px es suficiente y la latencia importa más que el detalle.
- Pruebas de concepto de filtrado de contenido: la licencia exige filtrado, por lo que el modelo sirve para implementar y evaluar pipelines de moderación en el propio dispositivo antes de mostrar la imagen.
- Investigación sobre cuantización extrema: comparación de la calidad de salida a 4 bits frente al modelo original en flotante, dentro de un entorno controlado y con fines de estudio.
- Generación offline en entornos sin conectividad: aplicaciones de campo, kioscos o dispositivos aislados donde no se puede llamar a una API externa y se necesita una capacidad generativa local, aunque sea de baja resolución.
- Sustitución en flujos de trabajo con restricciones de memoria: uso como componente ligero en pipelines que ya consumen gran parte de la RAM del dispositivo, aprovechando el tamaño reducido del paquete LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,5 GB, por lo que se necesita al menos ese espacio de almacenamiento y una cantidad de memoria de trabajo no especificada; en móviles de gama alta con 8 GB o más de RAM es plausible, pero no está confirmado por el autor.
- GPU recomendadas: no disponibles. El formato LiteRT está pensado para aceleradores móviles (GPU integradas, NPU), no para GPU de escritorio.
- ¿Cabe en GPU de consumo? No se documenta soporte para GPU de escritorio (RTX 4090, etc.); el objetivo declarado es telefonos.
- Opciones de despliegue: LiteRT (TFLite) en Android/iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| lightbyte/flux3-klein-litert-int4 | no disponible | no disponible | 320 px | FLUX Kommunity License | LiteRT 4 bits | Hugging Face (0 descargas) |
| FLUX 3 Image Klein (original, Black Forest Labs) | no disponible | no disponible | no disponible | FLUX Kommunity License | safetensors (presumible) | Hugging Face / BFL |
| Modelos de difusion moviles tipo Stable Diffusion LiteRT | no disponible | no disponible | variable | variable | LiteRT | variable |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo modificado y no oficial: no ha sido revisado ni respaldado por Black Forest Labs; la calidad y la fidelidad al original no están garantizadas.
- Resolución limitada a 320 px, insuficiente para muchos casos de producción que requieren detalle fino.
- Cuantización a 4 bits sin documentar el método, lo que puede introducir degradación adicional no medida.
- Licencia FLUX Kommunity License: exige filtrado de contenido y puede imponer restricciones adicionales al uso comercial; es necesario revisar LICENSE.md y NOTICE.txt antes de desplegar.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base y del codificador Qwen3-VL, no evaluado en esta conversión.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Cero descargas y cero likes en el momento de la ficha: sin validación comunitaria ni informes de calidad.
- Sin benchmarks ni métricas de latencia publicadas; no apto para decisiones de producción sin evaluación propia.
- El tamaño de 4,5 GB puede ser excesivo para muchos dispositivos móviles de gama media.

## Enlaces

- Hugging Face: https://huggingface.co/lightbyte/flux3-klein-litert-int4
- Licencia FLUX Kommunity License: referenciada en LICENSE.md dentro del repositorio (no se proporciona URL externa en la informacion disponible).
- Black Forest Labs (autor del modelo original): no se proporciona URL en la informacion disponible.
- Qwen3-VL 4B (codificador de texto, Alibaba Cloud): no se proporciona URL en la informacion disponible.
- Complemento few-step de Muinez: no se proporciona URL en la informacion disponible.
