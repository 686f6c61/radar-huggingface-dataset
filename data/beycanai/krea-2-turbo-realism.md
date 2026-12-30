# beycanai/krea-2-turbo-realism

## Resumen

Krea 2 Turbo Realism es un checkpoint fusionado de un solo archivo del modelo de difusion DiT Krea 2 Turbo, publicado por el usuario beycanai en Hugging Face. Se trata de la base krea/Krea-2-Turbo (reempaquetada desde Comfy-Org/Krea-2) con un LoRA de realismo (Realistic Snapshot, en formato LoKr) horneado directamente en los pesos, de modo que no hace falta cargar ningun LoRA en inferencia.

El modelo resuelve un problema de flujo de trabajo para usuarios de ComfyUI: obtener resultados fotorrealistas sin gestionar dos archivos y sin depender de cargadores de LoRA. El autor verifico la fusion tensor a tensor contra la base: se modifican 256 de los 430 tensores (12,50 B de 12,82 B de parametros, un 97,5%), con una deriva global de norma del 1,97% y una fuerza efectiva recuperada de 0,9994 de media, coherente con la fuerza configurada de 1,0.

El checkpoint emplea una fuerza de 1,0 en lugar del 1,5 recomendado por el autor del LoRA, porque en sus pruebas 1,5 quemaba algunas imagenes (altas luces sobreexpuestas). Se distribuye en dos variantes: BF16 (~24,5 GiB) e INT8 ConvRot (~12,6 GiB), esta ultima compatible con el nodo UNETLoader de ComfyUI con soporte de comfy-kitchen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer), modelo de difusion de un solo archivo; no disponible el detalle interno de bloques |
| Parametros totales | 12.818.647.116 (~12,82 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de text-to-image, no disponible la longitud de prompt) |
| Tipos de cuantizacion | BF16 (con tensores F32 heredados de la base) e INT8 ConvRot con grupos de 256 y `weight_scale` F32 por fila |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (license_name: krea-2-community-license, license: other) |
| Formato de pesos | safetensors (un solo archivo); claves de tensor sin prefijo `model.diffusion_model.` |

## Arquitectura y entrenamiento

El modelo es un checkpoint de difusion DiT para ComfyUI en formato de archivo unico. Se construyo fusionando `krea2_turbo_bf16.safetensors` (base Krea 2 Turbo, repackaging de Comfy-Org/Krea-2) con el LoKr `RealisticSnapshotKrea2V2.safetensors` de MonoForever al 100% de fuerza. La fusion se realizo con el nodo stock `LoraLoaderModelOnly` de ComfyUI 0.48.2 (grafo `UNETLoader → LoraLoaderModelOnly → ModelSave`), y el grafo de fusion queda embebido en la cabecera `__metadata__.workflow` del safetensors.

Tras `ModelSave` se aplicaron dos correcciones: restaurar los 159 tensores F32 de la base (norm scales y capas de modulacion `mod.lin` / `last.modulation.lin`) que `ModelSave` habia guardado en BF16, y eliminar el prefijo `model.diffusion_model.` de las claves. Los 256 modulos modificados corresponden a los pesos de atencion (`wq/wk/wv/wo/gate`) y MLP (`up/gate/down`) de todos los bloques `blocks.*` y `txtfusion.*`; `first`, `last`, `tmlp`, `tproj`, `txtmlp`, normas y modulacion quedan bit-identicos a la base. La variante INT8 ConvRot se deriva del BF16 siguiendo la receta del archivo de referencia de Comfy-Org/Krea-2: rotacion ConvRot con Hadamard por bloques de grupo 256, busqueda sobre 80 ratios de recorte (0,55 a 1,0) para minimizar el error cuadratico y almacenamiento de 224 tensores en INT8 con escala F32; los 206 tensores restantes se mantienen en F32/BF16 segun la referencia.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con enfasis en fotorrealismo gracias al LoRA fusionado.
- Ejecucion directa en ComfyUI sin nodo de carga de LoRA: un unico archivo a descargar.
- Compatible con el nodo UNETLoader / Load Diffusion Model de ComfyUI.
- Variante INT8 ConvRot para cargar con el mismo nodo usando `weight_dtype` por defecto en versiones de ComfyUI con comfy-kitchen.
- Prompts en ingles (`language: en`).
- Sin capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un modelo de generacion de imagenes.
- No se documenta modo thinking ni decodificacion especulativa.

## Casos de uso

- Ilustracion fotorrealista en flujos de ComfyUI: el modelo se carga con UNETLoader y se conecta a los nodos de muestreo habituales; al llevar el LoRA integrado, se evita mantener una tuberia con LoraLoaderModelOnly y reduce el numero de archivos que gestionar en produccion.
- Generacion de imagenes de producto y bodegones: el ajuste de realismo favorece texturas y superficies creibles, adecuado para renderizar catalogos en lote con prompts en ingles.
- Retratos y personajes en proyectos creativos: la fusion de 1,0 evita la sobreexposicion de altas luces detectada con 1,5, lo que da un rango tonal mas seguro para piel y cielos.
- Despliegue en GPUs de consumo con VRAM limitada: la variante INT8 ConvRot (~12,6 GiB) permite cargar el modelo en tarjetas de 16 GiB o, con offloading, en tarjetas de 12 GiB, algo inviable con el BF16 (~24,5 GiB).
- Iteracion rapida en entornos de investigacion: la verificacion tensor a tensor y la deriva de 1,97% documentadas permiten reproducir y auditar la fusion, util si se necesita comparar contra la base o frente a otras fuerzas de LoRA.
- Migracion desde la base Krea 2 Turbo sin cambiar tuberias: al conservar el mismo layout de claves sin prefijo que el archivo de Comfy-Org, el checkpoint sustituye al base con un simple intercambio de archivo en el nodo UNETLoader.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Existe unicamente verificacion cuantitativa de la fusion:

| Metrica | Valor |
|---|---|
| Tensores modificados | 256 de 430 |
| Parametros modificados | 12,50 B de 12,82 B (97,5%) |
| Deriva global `‖ΔW‖_F / ‖W‖_F` | 1,97% |
| Fuerza efectiva recuperada (media) | 0,9994 (min 0,9957, max 1,0000) |
| Tensores INT8 ConvRot | 224 |
| Tensores no cuantizados | 206 (130 F32, 76 BF16) |

## Requisitos de hardware

- VRAM estimada: ~24,5 GiB para el archivo BF16 y ~12,6 GiB para el INT8 ConvRot, segun los tamanos de archivo publicados.
- GPU recomendadas: para BF16, A100 40/80 GiB, H100 o RTX 4090 (24 GiB, al limite); para INT8 ConvRot, RTX 3090/4090, L40S o RTX A6000.
- Cabe en GPU de consumo: la variante INT8 ConvRot cabe en RTX 3090 y RTX 4090 (24 GiB) con margen; en tarjetas de 16 GiB requerira offloading; el BF16 no cabe en una RTX 4090 con margen.
- Opciones de despliegue: ComfyUI es la unica plataforma documentada, con UNETLoader; la variante INT8 ConvRot exige una version de ComfyUI con soporte de comfy-kitchen INT8 ConvRot (conversion probada con comfy-kitchen 0.2.43). No se documenta soporte de vLLM, llama.cpp ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. El autor indica que la conversion INT8 se realizo en una RTX 3090 con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Krea 2 Turbo Realism (este) | 12,82 B | safetensors BF16 e INT8 ConvRot | krea-2-community-license | LoRA de realismo integrado al 1,0; solo un archivo |
| krea/Krea-2-Turbo (base) | 12,82 B | safetensors | no disponible en la informacion | Sin LoRA; requiere cargar el LoRA por separado |
| Comfy-Org/Krea-2 (reempaquetado) | 12,82 B | safetensors BF16 e INT8 ConvRot | no disponible en la informacion | Referencia de layout y de receta de cuantizacion |
| Krea 2 Raw (mencionado) | no disponible | no disponible | no disponible en la informacion | El LoRA no fue probado sobre la variante Raw |

## Limitaciones y advertencias

- El LoRA solo se probo sobre Krea 2 Turbo; no existe version para Krea 2 Raw.
- La fuerza de fusion se bajo de 1,5 a 1,0 por sobreexposicion de altas luces con 1,5; el realismo resultante es moderado frente a la fuerza recomendada por el autor del LoRA.
- La model card solo documenta prompts en ingles.
- Riesgo de alucinacion: no disponible informacion especifica sobre artefactos o sesgos del modelo de difusion.
- Licencia krea-2-community-license: conviene revisar el PDF enlazado antes de uso comercial, ya que las condiciones no se detallan en la model card.
- La variante INT8 ConvRot necesita ComfyUI con soporte de comfy-kitchen; en versiones antiguas no cargara correctamente.
- Los 44 tensores que la referencia guarda en BF16 pero que en la base son F32 quedan redondeados a BF16 en la variante INT8, lo que puede introducir diferencias minimas frente al BF16.
- El archivo BF16 ocupa ~24,5 GiB, por lo que el repo completo (39,8 GB) requiere espacio en disco considerable.
- No hay pruebas de calidad objetivas ni benchmarks publicados; las pruebas del autor son cualitativas sobre quemado de altas luces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beycanai/krea-2-turbo-realism
- Licencia (PDF): https://huggingface.co/beycanai/krea-2-turbo-realism/blob/main/LICENSE.pdf
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Reempaquetado de Comfy-Org: https://huggingface.co/Comfy-Org/Krea-2
- LoRA de realismo en Civitai: https://civitai.com/models/2268008/realistic-snapshot-moss-image-krea2-zit?modelVersionId=3371723
