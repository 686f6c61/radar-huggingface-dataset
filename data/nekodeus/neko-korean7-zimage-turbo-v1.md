# Nekodeus/neko-korean7-zimage-turbo-v1

## Resumen

neko-korean7-zimage-turbo-v1 es un LoRA de personaje entrenado sobre el modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo. Lo publica el usuario Nekodeus dentro de su conjunto "Korean Top-10", una serie de adaptadores de bajo rango dedicados a rostros conocidos del espectaculo surcoreano. En este caso el sujeto es la actriz Jun Ji-hyun, activada mediante el token `korean7` en el prompt.

Tecnicamente no es un modelo completo, sino un adaptador de rango 16 (dim/alpha 16) que se carga junto con los pesos base de Z-Image-Turbo en un pipeline de diffusers o ComfyUI. El entrenamiento se realizo con ostris ai-toolkit sobre una unica GPU T4 en Kaggle, con 2000 pasos, resoluciones en buckets de 512 y 768, precision fp16 y cuantizacion de 8 bits del modelo base.

Su relevancia es acotada: se trata de un artefacto de personalizacion de personaje, no de un modelo generalista. Resulta util para quien quiera generar retratos consistentes de esta actriz con Z-Image-Turbo, pero no aporta capacidades nuevas de generacion ni de razonamiento. La licencia Apache 2.0 facilita su reutilizacion, aunque la condicion de ser un LoRA de una persona real plantea consideraciones de derechos de imagen que el autor no aborda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (base Tongyi-MAI/Z-Image-Turbo) |
| Parametros totales | no disponible (adaptador de rango 16; el tamano del repo es de 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-image; no disponible la longitud de prompt soportada) |
| Tipos de cuantizacion | el adaptador se distribuye en fp16; el base se entreno con cuantizacion de 8 bits; no se documentan otras variantes |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para diffusers (repo de 0,1 GB, libreria diffusers) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 16 con alpha 16 aplicado sobre Z-Image-Turbo, un modelo de difusion de generacion de imagenes. El entrenamiento se realizo con la herramienta ostris ai-toolkit usando la arquitectura `zimage`, con buckets de resolucion de 512 y 768, 2000 pasos, learning rate de 1e-4, optimizador AdamW8bit, batch de 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Todo el proceso se ejecuto en una GPU T4 en Kaggle, lo que da una idea del coste moderado del ajuste.

El dataset consta de 43 imagenes curadas de Jun Ji-hyun, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean7 person`). Forma parte del conjunto publico `nekodeus/korean-top10-v2`, en la subcarpeta `korean7/`. No se documentan tecnicas adicionales como regularizacion por clase, balanceo de dataset o entrenamiento por etapas; la simplicidad del pipeline sugiere un ajuste directo de estilo "character LoRA" sin innovaciones destacables.

## Capacidades

- Generacion de retratos y escenas del personaje Jun Ji-hyun cuando se incluye el token `korean7` en el prompt.
- Integracion en pipelines de diffusers y ComfyUI junto al modelo base Z-Image-Turbo.
- Composicion con otros prompts de estilo: el LoRA actua como modificador de identidad y deja el control de iluminacion, encuadre y fondo al prompt de texto.
- Compatibilidad con el ecosistema de Z-Image-Turbo, incluyendo sus modos de generacion rapida propios de la variante "turbo".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente text-to-image.
- No se documentan capacidades multilingues en el prompt.

## Casos de uso

- Generacion de retratos de estudio: con el prompt `korean7 Jun Ji-hyun, portrait photo, studio lighting` se obtienen imagenes del personaje con control de iluminacion, util para pruebas de concepto de fotografia sintetica.
- Prototipado de personajes para narrativa visual: guionistas o disenadores pueden generar variaciones consistentes del rostro en distintas escenas antes de contratar produccion real.
- Creacion de avatares y material promocional ficticio: el LoRA mantiene la identidad del personaje entre generaciones, lo que simplifica lotes de imagenes coherentes.
- Experimentacion con Z-Image-Turbo: sirve como ejemplo de LoRA de personaje para quienes quieran replicar el pipeline de ai-toolkit con sus propios datasets.
- Pruebas de composicion y encuadre: al separar identidad (LoRA) y estilo (prompt), permite iterar rapidamente sobre planos y angulos sin reentrenar.
- Docencia y divulgacion sobre personalizacion de modelos de difusion: el repositorio incluye muestras del set de entrenamiento en `samples/`, lo que facilita explicar el efecto del token trigger y del rango del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa unos 0,1 GB, por lo que el requisito real lo marca el modelo base Z-Image-Turbo, no el LoRA.
- El entrenamiento se realizo en una unica GPU T4 con 16 GB de VRAM, cuantizando el base a 8 bits y usando gradient checkpointing; sirve como referencia de minimo para reentrenar.
- Para inferencia se recomienda una GPU con al menos 8-16 GB de VRAM segun la precision y las optimizaciones del pipeline base; no se dispone de cifras exactas en la informacion proporcionada.
- Cabe en GPUs de consumo como la RTX 4090 o la RTX 3090 si el base se ejecuta en fp16 o con offloading; en T4 funciona con cuantizacion.
- Opciones de despliegue: diffusers (libreria declarada) y ComfyUI, segun indica el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-korean7-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (rango 16, repo de 0,1 GB) | no aplica | apache-2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otros LoRA del set `nekodeus/korean-top10-v2` | LoRA de personaje | no disponible | no aplica | no disponible | Hugging Face (dataset publico) |

No se dispone de datos de rendimiento comparado con otros LoRA de personaje ni con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA de una persona real: el uso comercial o la difusion de imagenes generadas puede vulnerar derechos de imagen o de publicidad de la actriz, aunque la licencia del artefacto sea Apache 2.0.
- El dataset es muy pequeno (43 imagenes) y con captions uniformes, lo que limita la variedad de poses, expresiones y angulos que el adaptador reproduce con fidelidad.
- Riesgo de sobreajuste al set de entrenamiento: las muestras incluidas en `samples/` son del propio set, por lo que no garantizan generalizacion a prompts nuevos.
- El token `korean7` es obligatorio; sin el, el LoRA puede introducir sesgos sutiles en el rostro generado.
- No hay informacion sobre sesgos demograficos, de genero o culturales del adaptador ni del modelo base.
- No se documentan limitaciones de idioma en el prompt, pero los ejemplos estan en ingles y no hay evidencia de soporte en castellano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se especifican requisitos de atribucion adicionales ni clausulas de uso aceptable mas alla de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean7-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
