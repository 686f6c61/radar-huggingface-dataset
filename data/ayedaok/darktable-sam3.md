# AyedaOk/darktable-sam3

## Resumen

`AyedaOk/darktable-sam3` es un paquete `.dtmodel` precompilado que contiene los pesos de SAM 3 (Segment Anything Model 3) de Meta AI convertidos a ONNX, empaquetados para su uso como modelo de segmentación interactiva de objetos dentro de darktable 5.8 o superior. Lo publica el usuario AyedaOk en Hugging Face y no está respaldado ni distribuido por Meta, Facebook Research ni el proyecto darktable.

El modelo base es `facebook/sam3`, un modelo de segmentación de imágenes de propósito general que, en esta conversión, se orienta a la generación de máscaras de objetos en el flujo de revelado fotográfico de darktable. El repositorio ocupa 2,2 GB y se distribuye bajo la SAM License personalizada de Meta. Su relevancia práctica radica en que permite ejecutar localmente un modelo de segmentación de última generación dentro de una aplicación de escritorio de fotografía, sin depender de servicios en la nube.

La información disponible sobre parámetros, contexto y datos de entrenamiento es limitada: la model card solo documenta el proceso de conversión, los requisitos de instalación y la licencia, y remite al repositorio y al paper originales de SAM 3 para los detalles técnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segment Anything Model 3 (SAM 3), convertido a ONNX; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se especifica precision) |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | SAM License (licencia personalizada de Meta; `license: other`, `license_name: sam-license`) |
| Formato de pesos | ONNX empaquetado en `.dtmodel` (`mask-object-sam3.dtmodel`) |
| Tamano del repositorio | 2,2 GB |
| Modelo base | facebook/sam3 |
| Pipeline | image-segmentation |
| Requisito de software | darktable 5.8 o superior |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo. Se trata de una conversión de los pesos de `facebook/sam3` a formato ONNX y su empaquetado como `.dtmodel` para darktable. El paper asociado (arXiv:2511.16719) y el repositorio `facebookresearch/sam3` son las fuentes indicadas para conocer los detalles de arquitectura y entrenamiento del modelo original.

El único dato técnico aportado por el autor es el formato de despliegue: pesos ONNX dentro de un paquete `.dtmodel`, instalable mediante el instalador local de modelos de IA de darktable. No se documentan innovaciones técnicas propias de esta conversión, ni procesos de ajuste fino, RLHF o DPO.

## Capacidades

- Segmentación de imágenes: generación de máscaras de objetos, orientada a la herramienta de enmascarado de objetos de darktable.
- Enmascarado interactivo: selección de objetos para aplicar máscaras en el flujo de revelado fotográfico.
- Ejecución local mediante ONNX dentro de darktable 5.8 o superior.
- Integración con el instalador local de modelos de IA de darktable (selección de `mask sam3` como modelo de enmascarado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el repositorio está etiquetado únicamente como `en`.
- Capacidades especiales (modo thinking, visión, audio): únicamente segmentación de imágenes; no se documentan otras.

## Casos de uso

- Enmascarado de sujetos en retrato dentro de darktable: el modelo genera una máscara del objeto seleccionado que se puede usar para ajustes locales de exposición, color o nitidez, aprovechando la integración nativa con la herramienta de enmascarado.
- Revelado selectivo de paisajes: segmentación de cielo, vegetación o agua para aplicar curvas de tono o gradientes locales sin máscaras dibujadas a mano.
- Flujos de trabajo fotográficos por lotes: al ejecutarse localmente vía ONNX, permite procesar imágenes sin enviar datos a servicios externos, lo que resulta adecuado para material sensible o con requisitos de privacidad.
- Edición no destructiva en darktable: las máscaras generadas se integran en el historial de edición de darktable, de modo que el fotógrafo puede revisar y ajustar la máscara posteriormente.
- Prototipado de herramientas de segmentación: el paquete `.dtmodel` sirve como referencia de cómo empaquetar pesos SAM 3 en ONNX para su uso en aplicaciones de escritorio.
- Documentación y formación: el autor publica un vídeo de YouTube con los pasos de instalación y uso, útil como material de aprendizaje para usuarios de darktable que quieran incorporar segmentación por IA.
- Segmentación de objetos en catálogos fotográficos: permite aislar productos o sujetos en imágenes para recortes, fondos o ajustes localizados sin salir de darktable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,2 GB, lo que da una cota superior aproximada del espacio en disco; el consumo en memoria durante la inferencia no se documenta.
- GPU recomendadas: no disponible. La model card no especifica requisitos de GPU ni de aceleración por hardware.
- Compatibilidad con GPU de consumo: no disponible. Al ejecutarse mediante ONNX dentro de darktable, la viabilidad depende del soporte de ONNX Runtime en la plataforma del usuario, que no se detalla.
- Opciones de despliegue: darktable 5.8 o superior mediante el instalador local de modelos de IA (archivo `mask-object-sam3.dtmodel`). No se documentan otros entornos de despliegue como vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este paquete que permitan una comparación cuantitativa con alternativas. A continuación se comparan únicamente los aspectos documentados frente al modelo base y a la categoría de segmentación de imágenes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyedaOk/darktable-sam3 | no disponible | no aplica (vision) | no disponible | SAM License | Hugging Face, paquete `.dtmodel` para darktable 5.8+ |
| facebook/sam3 | no disponible en la informacion proporcionada | no aplica (vision) | no disponible | SAM License | Hugging Face y GitHub de Facebook Research |
| Otras alternativas de segmentacion (p. ej. familia SAM 2) | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

La única diferencia documentada entre `AyedaOk/darktable-sam3` y `facebook/sam3` es el formato: el primero es una conversión a ONNX empaquetada para darktable; el segundo es el modelo original publicado por Meta.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al tratarse de una conversión de SAM 3, los sesgos del modelo original aplican, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la segmentación puede producir máscaras imprecisas en objetos ambiguos, ocluidos o de bajo contraste; no se documentan tasas de error.
- Limitaciones de idioma: el repositorio está etiquetado solo como `en`; no se documenta soporte multilingüe.
- Restricciones de licencia: la SAM License es una licencia personalizada de Meta; es obligatorio leerla antes de usar o redistribuir el paquete, y puede imponer condiciones al uso comercial.
- El paquete no está respaldado por Meta, Facebook Research, Hugging Face ni darktable, y darktable no distribuye ni respalda SAM 3.
- Requiere darktable 5.8 o superior; en versiones anteriores el `.dtmodel` no es utilizable.
- No se documentan requisitos de hardware ni tiempos de inferencia, por lo que el rendimiento en equipos concretos debe validarse empíricamente.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AyedaOk/darktable-sam3
- Repositorio de SAM 3 (Facebook Research): https://github.com/facebookresearch/sam3
- Modelo base en Hugging Face: https://huggingface.co/facebook/sam3
- Paper de SAM 3: https://arxiv.org/abs/2511.16719
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- Vídeo guía de instalación y uso: https://youtu.be/Tubz-noyfM4
