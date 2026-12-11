# Nekodeus/neko-korean5-zimage-turbo-v1

## Resumen

Nekodeus/neko-korean5-zimage-turbo-v1 es un LoRA de personaje (character LoRA) entrenado sobre el modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo. Lo desarrolla el usuario Nekodeus y su proposito es fijar la identidad visual del actor surcoreano Song Joong-ki en las generaciones del modelo base, activandolo mediante el token disparador `korean5` en el prompt. Forma parte del conjunto "Korean Top-10" del autor.

El artefacto no es un modelo fundacional, sino un adaptador de bajo rango (LoRA) que se carga junto al modelo base. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador de dimension de red 16 y no con pesos completos de difusion. La licencia declarada es Apache 2.0, heredada del marco del modelo base.

Es relevante para desarrolladores que necesiten generar retratos consistentes de una identidad concreta en pipelines de difusion, ya que el LoRA se integra directamente en diffusers y ComfyUI sin requerir reentrenamiento del modelo base. El entrenamiento se realizo en una unica GPU T4 en Kaggle con ostris ai-toolkit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (base Tongyi-MAI/Z-Image-Turbo, arch `zimage` en ai-toolkit) |
| Parametros totales | no disponible (adaptador LoRA, dimension de red 16 / alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | base entrenado en fp16 con cuantizacion de 8 bits; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | no disponible (los prompts se procesan en el idioma que soporte el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (adaptador LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango (network dim 16, alpha 16) acoplado a un modelo de difusion text-to-image. El entrenamiento se realizo con ostris ai-toolkit usando la arquitectura `zimage`, con buckets de resolucion 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch 1 y precision fp16 con gradient checkpointing y base cuantizado a 8 bits. Todo el entrenamiento se ejecuto en una GPU T4 en Kaggle.

El dataset consta de 30 imagenes curadas de Song Joong-ki, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme de tipo "a photo of korean5 person". El dataset publico asociado es `nekodeus/korean-top10-v2`, en la subcarpeta `korean5/`. No se documentan etapas de RLHF ni de ajuste por preferencias, algo que no aplica a un LoRA de personaje.

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompt, heredada del modelo base Z-Image-Turbo.
- Fijacion de identidad de personaje: reproduce el rostro de Song Joong-ki cuando se incluye el token `korean5` en el prompt.
- Integracion con pipelines diffusers y ComfyUI del modelo base.
- Compatibilidad con resoluciones de 512 y 768 pixeles, segun los buckets de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues de prompt: dependen exclusivamente del text encoder del modelo base; no se documentan idiomas concretos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de retratos consistentes de un personaje concreto: incluyendo `korean5` en el prompt se obtiene una identidad estable a lo largo de multiples generaciones, util para storyboards o fichas de personaje.
- Prototipado de ilustracion editorial: generar variaciones de un mismo personaje con distintas iluminaciones o encuadres (el ejemplo de la model card usa "portrait photo, studio lighting") para maquetas rapidas.
- Creacion de avatares y material promocional ficticio: el adaptador permite producir imagenes de estilo fotografico de estudio a partir de texto, integrable en flujos de diseno.
- Pruebas de concepto en pipelines ComfyUI: sirve como ejemplo funcional de como cargar un LoRA de personaje sobre Z-Image-Turbo y encadenar nodos de muestreo.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio documenta hiperparametros completos (dim/alpha, lr, pasos, optimizador), lo que lo hace util como referencia reproducible de un entrenamiento LoRA de personaje.
- Generacion de datasets sinteticos de identidad: para experimentos de reconocimiento facial o aumentacion de datos controlada, siempre con las cautelas legales sobre el uso de la imagen de una persona real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB, por lo que el requisito dominante es el del modelo base Z-Image-Turbo, no el del LoRA.
- El entrenamiento se realizo en una GPU T4 (16 GB) con base cuantizado a 8 bits y gradient checkpointing, lo que indica que la inferencia del modelo base es viable en GPUs de gama media.
- VRAM exacta de inferencia del modelo base: no disponible.
- GPUs recomendadas: no disponibles de forma especifica; una T4 se confirma como suficiente para el entrenamiento del adaptador.
- Despliegue: pipelines diffusers y ComfyUI, segun la model card; otros runners (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgo de dataset: solo 30 imagenes de una unica persona, con captions uniformes; la diversidad de poses, iluminacion y expresiones es limitada y puede producir sobreajuste.
- Riesgo de reproduccion inexacta: al ser un LoRA de baja dimension (16) y pocos pasos (2000), la fidelidad facial puede degradarse en prompts alejados del estilo de entrenamiento.
- Uso de la imagen de una persona real: generar retratos de Song Joong-ki plantea riesgos legales y eticos (derecho de imagen, posibles deepfakes); la licencia Apache 2.0 del adaptador no exime de esas obligaciones.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial debe respetar tambien la licencia y condiciones del modelo base Tongyi-MAI/Z-Image-Turbo.
- Idiomas de prompt no documentados: el comportamiento multilingue depende del text encoder del base y no esta verificado.
- Sin benchmarks publicados ni validacion de calidad objetiva; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- El token disparador `korean5` es imprescindible; omitirlo reduce drasticamente la probabilidad de activar el personaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/neko-korean5-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
