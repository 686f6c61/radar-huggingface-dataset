# DeVilDoNia/HaDeS-MOSS-Turbo

## Resumen

HaDeS-MOSS-Turbo es una coleccion de LoRAs de destilacion few-step para la familia de modelos de generacion de imagenes MOSS-Image, desarrollada por el usuario DeVilDoNia. Su funcion es reducir el numero de pasos de inferencia necesarios para generar una imagen de calidad, pasando de los 25 pasos con CFG 2.5 que requiere MOSS-Image Base a 4 u 8 pasos con CFG 1 o 2, manteniendo una fidelidad visual cercana al modelo original. Se trata, por tanto, de un acelerador de inferencia y no de un modelo generativo autonomo: requiere cargar MOSS-Image Base o MOSS-Image SFT como modelo principal.

El repositorio incluye varias versiones de LoRA con propositos distintos: Turbo Faithful v0.1 (8 pasos, CFG 2, la mas fiel a Base), Turbo Fast v0.1 (4 pasos, CFG 1, con mas detalle que la version anterior), Turbo 8-steps v2.0 y v1.0 (8 pasos sobre Base), Turbo 8-steps SFT v1.0 (8 pasos sobre SFT) y tres LoRAs anteriores para SFT (v0.6, Diverse v0.6 y v0.7). Los ficheros DMD ocupan unos 3,5 MB (rank 2, capas 24-41) y los Faithful/Fast unos 31,9 MB (rank 18, mismas capas).

La relevancia de esta publicacion radica en que permite ejecutar MOSS-Image en configuraciones de hardware mas modestas y con menor latencia, algo critico para flujos de trabajo interactivos en ComfyUI. Todas las LoRAs se entrenaron desde cero en una unica RTX 5090 y sin dataset de imagenes, segun declara el autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilacion few-step (DMD/PCM) sobre MOSS-Image (modelo base text-to-image) |
| Parametros totales | no disponible (LoRA de rank 2 o 18 sobre capas 24-41) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (los pesos LoRA se distribuyen en safetensors; el modelo base admite bf16) |
| Idiomas soportados | no disponible (el prompt textual depende del text encoder de MOSS-Image) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Las LoRAs se aplican sobre MOSS-Image, un modelo de difusion text-to-image de la familia MOSS. La tecnica de destilacion empleada combina DMD (Distribution Matching Distillation) y PCM, segun las etiquetas del repositorio, con el objetivo de colapsar el muestreo de 25 pasos a 4 u 8 pasos. Los adaptadores se insertan exclusivamente en las capas 24 a 41 del modelo base, con dos configuraciones de rango: rank 2 para los ficheros DMD (unos 3,5 MB) y rank 18 para Faithful y Fast (unos 31,9 MB). Esta restriccion a un subconjunto de capas reduce drasticamente el tamano del adaptador frente a LoRAs de rango completo como la de akhaliq (rank 128, todas las capas, 1,2 GB).

El autor indica que todas las LoRAs se entrenaron desde cero en una unica RTX 5090 y sin dataset de imagenes, lo que sugiere un proceso de destilacion sobre las salidas del propio modelo base en lugar de un ajuste supervisado con pares imagen-texto. La version v2.0 se entreno con el doble de prompts que v1.0, y la variante SFT se entreno especificamente sobre MOSS-Image SFT con la receta de v1.0. No se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, ya que no aplica a un adaptador de difusion.

## Capacidades

- Aceleracion de inferencia text-to-image: reduce el muestreo de 25 pasos a 4 u 8 pasos segun la variante.
- Fidelidad al modelo base: Turbo Faithful v0.1 reproduce con 8 pasos y CFG 2 una imagen cercana a la que genera Base con 25 pasos para la misma semilla.
- Generacion de texto en imagen: la variante v0.6 es la mas robusta en texto, con layout JSON 6/6 y poster a 16:9 de tres lineas 3/3 en las pruebas del autor.
- Control de sesgo de apariencia: v1.0 y v2.0 se entrenaron contra el sesgo de apariencia de turbos anteriores, reduciendo la proporcion de rostros de Asia Oriental en prompts neutros (de 19-22 de 48 a 10-12 de 48 en v2.0).
- Diversidad en prompts abiertos: Turbo Diverse v0.6 conserva mejor la variabilidad de SFT en rostros, poses y objetos.
- Compatibilidad con ComfyUI: se integra mediante `LoraLoaderModelOnly` y `KSampler` estandar, o mediante el nodo `MOSS Turbo LoRA` del HaDeS MOSS Suite.
- Soporte de negative prompt: Faithful v0.1 mantiene el funcionamiento del negative prompt como en Base.
- No soporta tool calling, agentes ni razonamiento multi-step: es un adaptador de generacion de imagenes, no un modelo de lenguaje.

## Casos de uso

- Prototipado rapido de imagenes en ComfyUI: con Turbo Fast v0.1 a 4 pasos y CFG 1 se obtiene una imagen en una fraccion del tiempo de Base a 25 pasos, lo que permite iterar sobre prompts y composiciones en segundos.
- Generacion de posters con texto: la variante v0.6, robusta en layout JSON y posters de tres lineas, sirve para crear carteles con texto estructurado sin reentrenar el modelo base.
- Produccion por lotes con restricciones de VRAM: al reducir pasos y mantener CFG 1, el consumo de computo baja y permite ejecutar MOSS-Image en GPUs de consumo como la RTX 5090 del autor.
- Ilustracion editorial fiel a una referencia: Turbo Faithful v0.1 a 8 pasos y CFG 2 reproduce la composicion de Base para la misma semilla, util cuando se necesita consistencia entre borrador y version final.
- Generacion de retratos de estudio: la variante SFT v1.0 ofrece sombras mas profundas y color mas saturado en pruebas de retrato, adecuada para avatares y fotografia sintetica.
- Exploracion creativa con diversidad: Turbo Diverse v0.6 mantiene la variabilidad de SFT en rostros y poses, util para brainstorming visual y generacion de variantes.
- Integracion en pipelines de automatizacion: mediante el HaDeS MOSS Suite se puede encadenar el nodo `MOSS Turbo LoRA` con `MOSS KSampler` para flujos reproducibles con ajustes predefinidos.

## Benchmarks y rendimiento

El autor publica comparaciones cualitativas a 1024 x 1024 con euler/simple, 4 pasos y CFG 1, frente a la LoRA de 4 pasos v2.0 de akhaliq (rank 128, todas las capas, 1,2 GB):

| Prueba | akhaliq 4-step v2.0 | Turbo v0.6 | Turbo Diverse v0.6 |
|---|---|---|---|
| Cartel y poster de tres lineas, 6 semillas cada uno | 12 / 12 | 12 / 12 | 12 / 12 |
| Layout JSON, 6 semillas: cadenas correctas | 5 / 6 | 6 / 6 | 5 / 6 |
| Layout JSON: titulo de dos lineas segun su `\n` | 0 / 6 | 4 / 6 | no disponible |

En la comparacion de color a 1024 x 1024 y superiores, Turbo y Turbo Diverse a 4 pasos dan entre un 6 y un 10 % menos de color (croma Lab, 20 prompts a 1024) y entre un 6 y un 14 % menos en 5 prompts a 2048, respecto a SFT a 25 pasos. A 8 pasos, Turbo alcanza 1,09 del color de SFT (1,03 a 2048) y Turbo Diverse 1,02 (0,91 a 2048). En revision ciega, v2.0 supero a v1.0 con menos errores. No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base MOSS-Image en bf16; las LoRAs anaden solo 3,5 MB (DMD) o 31,9 MB (Faithful/Fast), por lo que el requisito dominante es el del modelo base, no disponible en la informacion proporcionada.
- GPU recomendadas: el autor entreno las LoRAs en una RTX 5090; para inferencia se recomienda una GPU con VRAM suficiente para MOSS-Image Base o SFT en bf16 (no se especifica la cifra exacta).
- Cabe en GPU de consumo: si, segun el autor, que uso una RTX 5090 para el entrenamiento; la inferencia con LoRA de 4 u 8 pasos reduce el coste computacional frente a 25 pasos.
- Opciones de despliegue: ComfyUI con nodos estandar (`LoraLoaderModelOnly` + `KSampler`) o con el HaDeS MOSS Suite (`MOSS Turbo LoRA` + `MOSS KSampler`).
- Latencia y throughput estimados: no disponibles de forma numerica; cualitativamente, 4 pasos con CFG 1 ejecutan el modelo una vez por paso, mientras que CFG 2 ejecuta el modelo dos veces por paso, de modo que Turbo Fast a 4 pasos y CFG 1 es la configuracion mas rapida de la coleccion.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Rango / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaDeS-MOSS-Turbo (Faithful/Fast) | LoRA few-step para MOSS-Image Base | 4-8 | rank 18, 31,9 MB | Apache 2.0 | Hugging Face |
| HaDeS-MOSS-Turbo (DMD v0.6/v0.7) | LoRA few-step para MOSS-Image SFT | 4-8 | rank 2, 3,5 MB | Apache 2.0 | Hugging Face |
| akhaliq 4-step v2.0 | LoRA few-step para MOSS-Image | 4 | rank 128, todas las capas, 1,2 GB | no disponible | Hugging Face |
| lodestones Base / Kromoss 8-step | LoRA few-step para MOSS-Image | 8 | no disponible | no disponible | Hugging Face |

La comparativa se limita a las alternativas mencionadas en la model card; no se dispone de datos de otros adaptadores few-step para MOSS-Image.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere MOSS-Image Base o SFT como modelo principal; sin el, la LoRA no genera nada.
- Sesgo de apariencia: versiones anteriores mostraban una sobrerrepresentacion de rostros de Asia Oriental en prompts neutros; v1.0 y v2.0 lo reducen pero no lo eliminan por completo.
- Perdida de color a 4 pasos: entre un 6 y un 14 % menos de croma respecto a SFT a 25 pasos, especialmente a resoluciones de 2048; se recomienda subir a 8 pasos para compensar.
- Fidelidad limitada: Turbo Faithful se aproxima a Base a 25 pasos, pero no es identico; para maxima fidelidad conviene usar el modelo base sin LoRA.
- Dependencia de ajustes concretos: cada variante exige pasos, CFG y shift especificos (por ejemplo, Faithful: 8 pasos, CFG 2, shift 9); usar otros valores degrada el resultado.
- Entrenamiento sin dataset de imagenes: el autor declara haber entrenado desde cero sin dataset, lo que limita la trazabilidad del proceso y la reproducibilidad.
- Resultados medidos por el autor: las comparaciones son recuentos visuales, no benchmarks estandarizados; no hay FID ni CLIP score publicados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base MOSS-Image, que puede tener condiciones propias.
- Repositorio con 0 descargas en el momento de la consulta: ecosistema muy reciente y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Turbo
- Repositorio HaDeS MOSS Suite (resultados y herramientas): https://github.com/Devildonia/HaDeS-MOSS-Suite
- Tabla completa de resultados: https://github.com/Devildonia/HaDeS-MOSS-Suite/blob/main/tools/RESULTS.md
- Modelo base MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pesos bf16 para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Paper de referencia DMD (arXiv:2405.18407): https://arxiv.org/abs/2405.18407
