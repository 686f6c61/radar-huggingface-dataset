# Langzaigg/moss_anime_turbo_aio

## Resumen

MOSS Anime Turbo AIO v2.0s es un ajuste fino no oficial de MOSS-Image, un transformer de difusion (DiT) para generacion de imagenes texto-a-imagen, orientado a estilo anime y publicado por el usuario Langzaigg. El modelo parte de `OpenMOSS-Team/MOSS-Image-SFT` y se distribuye como ficheros `safetensors` de un solo componente: unicamente los pesos del DiT, sin el codificador de texto ni el VAE.

La version v2.0s integra en los pesos, a fuerza completa, un adaptador turbo (modelo de pocos pasos) y un adaptador con sesgo NSFW, de modo que no requiere LoRA en tiempo de ejecucion ni parches de reasignacion QKV. Se ofrece en dos formatos: BF16 (9,47 GiB) e INT8 ConvRot (5,04 GiB), este ultimo con cuantizacion por filas y grupo de 256 para 168 proyecciones de las capas del transformer, manteniendo normas, embedders, capas de modulacion y cabezas de salida en BF16.

Su relevancia practica radica en que permite generar imagenes anime en 8 pasos con CFG 1.0 en ComfyUI, reduciendo coste de inferencia y memoria frente al modelo base, y se acompaña de un flujo de trabajo y una API HTTP en el repositorio ComfyUI-AnimaFlow del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de MOSS-Image, ajustado con full-finetune |
| Parametros totales | no disponible (el fichero BF16 del DiT ocupa 10.164.656.214 bytes, 9,47 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 e INT8 ConvRot (row-wise INT8 con escalas FP32, group size 256) |
| Idiomas soportados | no disponibles (prompts recomendados en ingles; el chino tambien funciona) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusion-single-file, solo componente DiT) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) derivado de MOSS-Image. El autor indica que v2.0s se construye sobre un ajuste fino comunitario de anime de MOSS-Image en BF16 con 379 tensores, al que se incorporan directamente en los pesos un adaptador turbo a fuerza completa y un adaptador orientado a NSFW. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion INT8 ConvRot: 168 matrices de proyeccion de las capas del transformer se almacenan en INT8 por filas con escalas FP32 y tamano de grupo 256, mientras que normas, embedders, capas de modulacion y cabezas de salida permanecen en BF16. Esto reduce aproximadamente a la mitad el tamano de descarga y la memoria del DiT respecto a BF16. El modelo funciona como few-step: el autor recomienda 8 pasos (rango 4-10) con sampler `euler`, scheduler `simple` y CFG 1.0, y advierte de no superar 10-12 pasos.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo anime, con prompts hibridos: bloque estructurado de etiquetas seguido de una frase en lenguaje natural (`nltags`).
- Generacion en pocos pasos (few-step): preset rapido de 4 pasos y calidad final recomendada en 8 pasos.
- Control de estilo e identidad mediante prefijos de artista, serie y personaje (`@<artist>, <series>, <character>`).
- Composicion de escenas con varios personajes, indicando posicion relativa (izquierda/derecha) y acciones en clausulas separadas.
- Modo Layout con `summary` e `items` en cajas para colocacion precisa y puntos de contacto, con marcado de pertenencia ("Belongs to the same person").
- Etiquetas de calificacion (`safe`, `sensitive`, `nsfw`, `explicit`) para modular el sesgo del resultado; el autor indica que la salida por defecto tiende mas a NSFW que el SFT oficial.
- Soporte de resoluciones alrededor de 1 MP con ancho y alto divisibles por 16.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones anime en produccion con ComfyUI: el flujo de tres componentes (`UNETLoader` + `CLIPLoader` con tipo `moss_image` + `VAELoader`) permite integrar el DiT en pipelines existentes; con 8 pasos y CFG 1.0 el coste por imagen es bajo.
- Prototipado rapido de conceptos visuales: el preset de 4 pasos sirve para explorar composiciones y paletas antes de lanzar la generacion final a 8 pasos.
- Automatizacion via API HTTP y MCP: el repositorio ComfyUI-AnimaFlow incluye API HTTP e integracion MCP, lo que permite exponer la generacion como servicio para herramientas de terceros o agentes.
- Ilustracion de personajes consistentes: el prefijo de identidad (`@<artist>, <series>, <character>`) y las clausulas separadas por personaje permiten mantener rasgos y estilo entre distintas imagenes de una misma serie.
- Escenas con interacciones y composicion controlada: el modo Layout con `summary` e `items` en cajas resulta adecuado para escenas donde importa la posicion de objetos y el contacto entre personajes (por ejemplo, servir te o atar una bufanda).
- Despliegue con memoria limitada: la variante INT8 ConvRot (5,04 GiB) reduce a la mitad la memoria del DiT respecto a BF16, lo que facilita ejecutar el modelo en equipos con GPU de gama alta de consumo.
- Generacion de material con sesgo NSFW controlado: el adaptador integrado permite obtener ese sesgo por defecto, y la etiqueta `safe` en el prompt se usa para forzar una salida mas conservadora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el DiT: aproximadamente 5 GiB en INT8 ConvRot y 9,5 GiB en BF16, segun el tamano de los ficheros. A esto hay que sumar el codificador de texto Qwen3.5-9B en INT8 (`mossImage_sft_txt_int8.safetensors`) y el VAE FLUX.2 (`flux2-vae.safetensors`), cuyos requisitos de memoria no se detallan en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: el autor no lo confirma explicitamente; por tamano de pesos, la variante INT8 ConvRot es la opcion indicada para entornos con memoria ajustada, mientras que BF16 se reserva para cuando prima la precision.
- Opciones de despliegue: ComfyUI con soporte MOSS-Image (flujo `UNETLoader` + `CLIPLoader` + `VAELoader`), y ComfyUI-AnimaFlow para flujo de trabajo, API HTTP y MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que 4 pasos es el preset rapido y 8 pasos el valor por defecto para calidad final, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Langzaigg/moss_anime_turbo_aio v2.0s | DiT texto-a-imagen (anime, few-step) | no disponible (DiT BF16 9,47 GiB) | no disponible | apache-2.0 | Adaptadores turbo y NSFW integrados; solo componente DiT |
| OpenMOSS-Team/MOSS-Image-SFT | DiT texto-a-imagen (base) | no disponible | no disponible | no disponible | Modelo base oficial; sin adaptador turbo integrado |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Es un ajuste fino no oficial: el autor lo declara explicitamente como derivado comunitario, no soportado por OpenMOSS.
- Sesgo NSFW: el adaptador NSFW esta integrado a fuerza completa y la salida por defecto tiende mas a NSFW que el SFT oficial; para uso comercial o publico conviene fijar la etiqueta `safe` en el prompt.
- Riesgo de alucinacion visual y de artefactos propios de modelos de difusion: no se documentan evaluaciones cuantitativas de fidelidad al prompt.
- El repositorio contiene solo el DiT: no funciona sin descargar por separado el codificador Qwen3.5-9B en INT8 y el VAE FLUX.2. No debe cargarse con `CheckpointLoaderSimple`.
- Requiere una version actual de ComfyUI con soporte MOSS-Image; versiones antiguas no son compatibles.
- Limite de pasos: no se recomienda superar 10-12 pasos en este peso few-step.
- Restricciones de resolucion: alrededor de 1 MP y dimensiones divisibles por 16.
- Licencia apache-2.0 en este repositorio, pero la licencia y condiciones del modelo base `OpenMOSS-Team/MOSS-Image-SFT` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Idiomas: no se declaran idiomas soportados; el autor recomienda prompts en ingles y acepta chino.
- El repositorio ocupa 56,9 GB porque conserva las versiones v1.2, v1.3 y v2.0s en BF16 e INT8; conviene descargar solo el fichero necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Langzaigg/moss_anime_turbo_aio
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio ComfyUI-AnimaFlow: https://github.com/Langzaigg/ComfyUI-AnimaFlow
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
