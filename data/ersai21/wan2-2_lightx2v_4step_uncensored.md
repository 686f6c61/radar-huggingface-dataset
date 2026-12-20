# ERSAI21/Wan2.2_LightX2V_4Step_Uncensored

## Resumen

Wan2.2_LightX2V_4Step_Uncensored es un par de LoRAs (adaptadores de bajo rango) para el modelo de generacion de video Wan2.2-I2V-A14B de Wan-AI, publicados por el usuario ERSAI21. Su proposito es acelerar la inferencia a 4 pasos mediante la tecnica LightX2V y, al mismo tiempo, eliminar las restricciones de contenido del modelo base (de ahi la etiqueta "uncensored"). El par se compone de dos ficheros safetensors diferenciados por nivel de ruido: uno para la etapa de alto ruido y otro para la de bajo ruido, que se aplican secuencialmente en el pipeline de difusion.

El interes practico del proyecto reside en que unifica los flujos de trabajo de image-to-video (I2V) y text-to-video (T2V) en un unico par de LoRAs, evitando cambiar de adaptador entre ambos modos. El autor indica que el LoRA esta ajustado para comprender mecanica y movimiento a partir de prompts explicitos, con una precision aproximada del 80-85 % en la representacion de cuerpos femeninos y masculinos en modo T2V. El repositorio ocupa 2,5 GB y se distribuye bajo licencia Apache 2.0, con integracion pensada para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan2.2-I2V-A14B, modelo de difusion para video |
| Parametros totales | No disponible (el repo ocupa 2,5 GB en safetensors; no se detalla el numero de parametros del adaptador) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la cuantizacion depende del pipeline anfitrion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: high noise y low noise) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA disenado para el modelo base Wan2.2-I2V-A14B, un modelo de difusion para generacion de video. La arquitectura subyacente es la de un modelo de difusion de video con un pipeline de dos etapas (high noise y low noise), en el que cada fichero del LoRA actua sobre una de esas etapas. La tecnica LightX2V reduce el numero de pasos de denoising a 4, lo que acelera notablemente la generacion frente a los pipelines estandar de mas pasos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes utilizadas, ni sobre si se emplearon tecnicas de RLHF o DPO. El autor menciona que el LoRA esta ajustado para entender prompts explicitos y que la parte de "apariencia" se ha atenuado intencionadamente para facilitar el apilamiento con otros LoRAs (se recomienda una fuerza de 0,55-0,65 para LoRAs adicionales bien entrenados). Tambien advierte que reducir la fuerza de este LoRA debilita el comportamiento de velocidad de LightX2V y puede producir salidas borrosas o con movimiento roto.

## Capacidades

- Generacion de video a partir de texto (T2V) y de imagen (I2V) mediante el modelo base Wan2.2.
- Aceleracion de la inferencia a 4 pasos gracias a la integracion de LightX2V.
- Comprension de prompts explicitos orientados a mecanica y movimiento.
- Representacion de cuerpos femeninos y masculinos con una precision aproximada del 80-85 % en T2V.
- Apilamiento con otros LoRAs (fuerza recomendada 0,55-0,65).
- Variantes "appearance-only enhancers" para reforzar la apariencia en T2V.
- Integracion con ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues (no aplica a un modelo de video).

## Casos de uso

- Generacion rapida de prototipos de video en T2V: el LoRA permite obtener clips en 4 pasos, ideal para iterar sobre ideas o pruebas de concepto sin esperar pipelines lentos.
- Animacion de imagenes fijas (I2V): a partir de una imagen de entrada se genera movimiento coherente, util para dar vida a ilustraciones o fotos en proyectos creativos.
- Creacion de contenido para redes sociales: generacion de clips cortos con prompts descriptivos, aprovechando la velocidad de 4 pasos para producir varias variantes en poco tiempo.
- Flujos de trabajo en ComfyUI: el par de LoRAs se integra directamente en grafos de ComfyUI, permitiendo encadenar generacion, apilamiento de LoRAs y postprocesado.
- Investigacion sobre aceleracion de difusion: el par sirve como referencia practica de como LightX2V reduce pasos de denoising en un modelo de video de 14B.
- Exploracion de contenido sin restricciones: el ajuste "uncensored" permite generar escenas explicitas para proyectos de arte o investigacion que lo requieran, siempre bajo responsabilidad del usuario.
- Apilamiento con LoRAs de estilo o movimiento: al atenuar la parte de apariencia, el LoRA deja espacio para combinar con otros adaptadores (fuerza 0,55-0,65) y personalizar el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base Wan2.2-I2V-A14B es un modelo de 14B parametros, por lo que la inferencia completa requiere GPUs de gama alta; el LoRA en si ocupa 2,5 GB en disco.
- GPU recomendadas: no disponible. Por el tamano del modelo base (14B) se intuye que se necesitan GPUs con bastante VRAM (A100, H100 o similares), pero no hay datos confirmados en la ficha.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (mencionado explicitamente en la model card); no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: no disponible; el autor solo indica que el LoRA reduce la generacion a 4 pasos, sin cifras concretas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion.

## Limitaciones y advertencias

- Contenido explicito: el modelo esta etiquetado como "uncensored" y ajustado para prompts explicitos; su uso debe cumplir la legislacion aplicable y las politicas de la plataforma donde se despliegue.
- Precision limitada en T2V: la representacion de cuerpos femeninos y masculinos es aproximadamente del 80-85 %, lo que implica errores frecuentes en anatomia.
- Dependencia de la imagen de entrada en I2V: los resultados varian mucho segun la calidad y claridad de la imagen; introducir personajes requiere prompts muy descriptivos.
- Fragilidad al reducir la fuerza del LoRA: bajar la fuerza debilita el comportamiento de velocidad de LightX2V y puede producir salidas borrosas o con movimiento roto.
- Apilamiento delicado: aunque se recomienda fuerza 0,55-0,65 para otros LoRAs, no hay garantia de compatibilidad con todos los adaptadores.
- Sin datos de sesgos, alucinacion ni limitaciones de idioma documentados (no aplica directamente a un modelo de video).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Wan2.2 y los LoRAs de terceros pueden tener sus propias condiciones que deben revisarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ERSAI21/Wan2.2_LightX2V_4Step_Uncensored
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- LightX2V: https://huggingface.co/lightx2v
- Wan-AI: https://huggingface.co/Wan-AI
- Demo de video: https://huggingface.co/rzgar/Wan2.2_LightX2V_4Step_Uncensored/resolve/main/demo/ComfyUI_00006.mp4
- Fichero high noise: https://huggingface.co/rzgar/Wan2.2_LightX2V_4Step_Uncensored/resolve/main/Wan2.2_LightX2V_high_n54vv.safetensors
- Fichero low noise: https://huggingface.co/rzgar/Wan2.2_LightX2V_4Step_Uncensored/resolve/main/Wan2.2_LightX2V_low_n54vv.safetensors
