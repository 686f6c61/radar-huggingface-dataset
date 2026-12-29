# DerTraurigeHund/qwen-image-2.1-curated-v2.1-lora

## Resumen

`DerTraurigeHund/qwen-image-2.1-curated-v2.1-lora` es un adaptador LoRA de tipo PEFT derivado del modelo de difusion `Qwen/Qwen-Image-2.1`, publicado por el usuario DerTraurigeHund el 28 de diciembre de 2026. El adaptador esta pensado para ajustar el modelo base hacia estilos de ilustracion anime, arte antropomorfo (furry/protogen) y fotografia documental, combinando datasets curados de distinto signo.

El LoRA se entreno con SimpleTuner durante 2500 pasos sobre un unico proceso, con rango 64 y alpha 64, usando prediccion por *flow matching* y el optimizador AdamW en BF16. El repositorio ocupa 1,9 GB y se distribuye en formato compatible con `diffusers` y la etiqueta `template:sd-lora`, lo que permite cargarlo sobre el pipeline base sin reentrenar el codificador de texto.

Su relevancia es acotada pero util para la comunidad: es un ejemplo reproducible de ajuste fino de un modelo de difusion de gran tamano con LoRA estandar, e incluye la configuracion completa de entrenamiento y validacion, ademas de un aviso explicito de contenido no apto para todo publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, modo estandar) sobre modelo de difusion de flujo Qwen-Image 2.1 |
| Parametros totales | no disponible (adaptador LoRA: rango 64, alpha 64.0; ~1,9 GB de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (entrenamiento y carga en BF16 y bfloat16; precision base `no_change`) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia heredada del modelo base Qwen-Image 2.1) |
| Formato de pesos | safetensors vía `diffusers` (tag `template:sd-lora`) |

## Arquitectura y entrenamiento

El adaptador modifica un modelo base de difusion de la familia Qwen-Image 2.1 (pipeline `text-to-image` con soporte tambien de `image-to-image` segun las etiquetas). El LoRA es de **rango 64** con **alpha 64.0**, dropout 0.0 e inicializacion por defecto. La prediccion se realiza con **flow matching**, usando `FlowMatchEulerDiscreteScheduler` durante la validacion, con CFG 1.0, CFG rescale 0.0, 40 pasos, semilla 42 y resolucion 1024x1024. El codificador de texto del modelo base **no se entreno**, por lo que puede reutilizarse intacto en inferencia.

El entrenamiento corrio **2500 pasos** con tasa de aprendizaje **5e-05**, planificador coseno, 100 pasos de warmup, `max_grad_norm=1.0`, batch efectivo 8 (micro-batch 2, acumulacion 4) en una sola GPU, con gradient checkpointing activo y precision BF16 en los parametros entrenables. Se aplico un 5 % de caption dropout. Los datos provienen de seis contenedores: `curated-anime-sfw-pure` (9894 imagenes), `curated-anthro-sfw-pure` (4354), `curated-anthro-nsfw-pure` (9089) y tres sets de regularizacion Qwen-Image 2.1 a resoluciones 1024x1024, 768x1344 y 1344x768 (834, 833 y 833 imagenes respectivamente). Todos trabajan a ~1,05 megapixeles sin recorte, con 43 aspect buckets.

## Capacidades

- Generacion de imagenes **texto-a-imagen** en el estilo aprendido (anime, antropomorfo, fotografia documental).
- Soporte de **imagen-a-imagen** (segun tags del repositorio).
- Ajuste de estilo sobre el modelo base Qwen-Image 2.1 sin modificar el codificador de texto.
- Acepta **prompt negativo** en la plantilla de ejemplos (`blurry, cropped, ugly`).
- Compatible con el pipeline `diffusers` mediante `load_lora_weights`.
- No incluye tool calling, agentes ni razonamiento multi-paso: es un modelo generativo visual, no un modelo conversacional.

## Casos de uso

- **Ilustracion de personajes anime para produccion editorial**: el LoRA ajusta la estetica cel-shading, iluminacion calida y sombreado de la linea base Qwen-Image 2.1 hacia un estilo consistente, util para cubiertas, key art y fichas de personaje con prompts detallados.
- **Diseno de personajes antropomorfos (furry, protogen)**: los datasets `curated-anthro-sfw-pure` y `curated-anthro-nsfw-pure` empujan el modelo hacia rasgos especificos (hocico animal, pelaje, viseras LED, armaduras), escenario que el modelo base no cubre con la misma fidelidad.
- **Fotografia sintetica documental**: el ejemplo del panadero en Paris demuestra que el adaptador conserva la capacidad fotografica realista del modelo base, aplicable a banco de imagenes y moodboards.
- **Prototipado rapido de concept art para videojuegos**: con 40 pasos y semilla fija se pueden iterar variantes deterministas por prompt para explorar direcciones artisticas antes de encargar ilustracion final.
- **Flujos de imagen-a-imagen con control de estilo**: usando la capacidad `image-to-image`, el LoRA puede reestilizar bocetos o renders 3D hacia el look anime/furry entrenado.
- **Aplicaciones creativas para comunidades especificas**: fans de generos furry y anime que quieran un adaptador de uso local sin depender de servicios cerrados.
- **Investigacion sobre LoRA en modelos de difusion de gran tamano**: la model card documenta hiperparametros completos (rango, alpha, learning rate, planificador, batch, gradient checkpointing), lo que facilita reproducir o extender el experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente ajustes de validacion (CFG 1.0, 40 pasos, semilla 42, 1024x1024) y una galeria de imagenes de muestra generadas con prompts de ejemplo.

## Requisitos de hardware

- **VRAM estimada**: el adaptador pesa 1,9 GB en BF16; la inferencia exige cargar ademas el modelo base Qwen-Image 2.1 completo en bfloat16, por lo que se recomienda GPU con 24 GB o mas. Con offloading a CPU o cuantizacion del modelo base las necesidades bajan, pero esos datos no estan publicados.
- **GPU recomendadas**: A100 40/80 GB, H100 o L40S para produccion; RTX 4090 (24 GB) viable para inferencia en BF16.
- **Consumer GPU**: probablemente apto en RTX 4090 y graficas con 24 GB o mas; no se recomienda en GPUs con menos de 16 GB sin tecnicas de offload o cuantizacion.
- **Despliegue**: `diffusers` es la via documentada (`DiffusionPipeline.from_pretrained(..., torch_dtype=torch.bfloat16)` + `load_lora_weights`). No hay instrucciones para vLLM, TGI, llama.cpp ni Ollama (no aplicables a un pipeline de difusion con LoRA).
- **Latencia y throughput**: no disponible. La validacion se hizo a 40 pasos y 1024x1024, pero sin medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros LoRA | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DerTraurigeHund/qwen-image-2.1-curated-v2.1-lora | LoRA sobre Qwen-Image 2.1 | Rango 64 / alpha 64 | 1024x1024 (por validacion) | no disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion | no aplica | 1024x1024 | no disponible | no disponible | Hugging Face (oficial) |
| LoRAs SDXL anime/furry de la comunidad | LoRA sobre SDXL | rango tipico 16-128 | 1024x1024 y aspect ratios multiples | no disponible | varias | Civitai y Hugging Face |
| FLUX.1 LoRA de la comunidad | LoRA sobre FLUX | rango tipico 16-128 | 1024x1024 y multiples | no disponible | varias segun autor | Hugging Face |

No hay datos cuantitativos comparativos en la informacion disponible; la comparacion es estructural. La principal diferencia frente a LoRAs de SDXL o FLUX es que este adapta un modelo base distinto (Qwen-Image 2.1) y con hiperparametros de entrenamiento documentados de forma completa.

## Limitaciones y advertencias

- **Contenido no apto para todo publico**: el tag `not-for-all-audiences` y el dataset `curated-anthro-nsfw-pure` (9089 imagenes) indican que el adaptador puede generar contenido sexual explicito; no es adecuado para entornos productivos sin filtrado.
- **Licencia ambigua**: la licencia figura como `other` y hereda las condiciones del modelo base Qwen-Image 2.1, que no estan detalladas en la model card. Hay que revisar la licencia del modelo base antes de uso comercial.
- **Sin validacion cuantitativa**: no hay prompts de validacion durante el entrenamiento ni benchmarks; la calidad del ajuste solo puede evaluarse empi­ricamente.
- **Riesgo de sobreajuste a los estilos de los datasets**: los 14 000+ ejemplos de anime y antropomorfo pueden desplazar la distribucion del modelo base, degradando la generacion de imagenes fuera de esos dominios.
- **Riesgo de alucinacion visual**: como todo modelo de difusion, puede producir anatomias incorrectas, texto ilegible y artefactos, especialmente con prompts complejos.
- **Idiomas no declarados**: los idiomas soportados no estan disponibles; los prompts de ejemplo estan en ingles, y no hay garantia de buen rendimiento en castellano.
- **Calidad de los datos curada por un autor individual**: no se especifica procedencia, permisos ni filtros de los datasets, lo que introduce riesgo legal y etico.
- **Repositorio recien creado**: 0 descargas y 0 likes a la fecha de la ficha, sin validacion por la comunidad ni revision externa.
- **Entrenamiento en 1 GPU con 2500 pasos**: regimen corto y sensible al orden de los datos; podria requerir ajuste adicional en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DerTraurigeHund/qwen-image-2.1-curated-v2.1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Dataset `curated-anime-sfw-pure`: no se ha encontrado enlace publico en la informacion disponible.
- Dataset `curated-anthro-sfw-pure`: no se ha encontrado enlace publico en la informacion disponible.
- Dataset `curated-anthro-nsfw-pure`: no se ha encontrado enlace publico en la informacion disponible.
- Documentacion de `diffusers`: https://huggingface.co/docs/diffusers
- SimpleTuner: https://github.com/bghira/SimpleTuner
