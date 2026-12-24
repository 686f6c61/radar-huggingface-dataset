# AbrahamPJ/nightmare-moss-image

## Resumen

`AbrahamPJ/nightmare-moss-image` es un repositorio de pesos cuantizados en formato GGUF que contiene el transformer de difusion de 42 bloques de `OpenMOSS-Team/MOSS-Image-SFT`, un modelo de generacion de imagenes publicado bajo licencia Apache 2.0. El trabajo lo firma el usuario AbrahamPJ como parte de Nightmare Mobile, un proyecto movil; el repositorio ofrece dos cuantizaciones, Q4_0 y Q8_0, orientadas a ejecucion en la NPU Hexagon de telefonos con Snapdragon y en la ruta Snapdragon 8 Gen 1.

La cuantizacion Q4_0 se ha derivado a partir de los GGUF de terceros `realrebelai/MOSS-Image_GGUFs` mediante `stable-diffusion.cpp` (comando `sd-cli -M convert --type q4_0`), mientras que la Q8_0 se ha construido directamente desde los pesos BF16 del modelo base en el commit `f972bd4b4b9e3852133cc5da954d87bc32cd8fb9`, manteniendo las 252 matrices de los 42 bloques en Q8_0 y el resto en F16. No es un modelo nuevo, sino un artefacto de inferencia distribuible para movil.

El conjunto funcional se completa con el text encoder `unsloth/Qwen3.5-9B-GGUF` en Q4_0, el `tokenizer.json` de `OpenMOSS-Team/MOSS-Image-Base`, el VAE de FLUX.2 y el LoRA DMD de 8 pasos de `lodestones/MOSS-Image-SFT-8-steps-dmd`, que se aplica en tiempo de ejecucion (8 pasos, CFG 1) en lugar de fusionarse en los pesos. El repositorio ocupa 15,5 GB y acumula unas 6699 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de 42 bloques (derivada de OpenMOSS-Team/MOSS-Image-SFT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q8_0 (GGUF); en Q8_0, 252 matrices en Q8_0 y resto en F16, con `rope.bands` en F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`moss-image-sft-q4_0.gguf`, `moss-image-sft-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de diffusion transformer de `OpenMOSS-Team/MOSS-Image-SFT`, integrada por 42 bloques; el autor concreta que las 252 matrices proyectivas de esos bloques son las cuantizadas en Q8_0 (`layers.N.proj.q/k/v` entre otras), con los tensores restantes en F16 y `rope.bands` en F32. El autor indica que en la variante Q4_0 se preservan nombres de tensores y layout. No se dispone de detalles propios de etapa de entrenamiento de esta cuantizacion, ya que las modificaciones aplicadas son de conversion de precision.

El flujo de generacion caracteristico no es una simple cuantizacion aislada: la ficha del autor especifica que Nightmare aplica en tiempo de ejecucion el LoRA DMD de 8 pasos de `lodestones/MOSS-Image-SFT-8-steps-dmd` (8 pasos de muestreo, CFG 1). La razon se detalla: el cambio que introduce el LoRA en cada peso es del orden de una milesima parte de un paso de redondeo de Q4_0, por lo que fusionarlo los pesos borraria el efecto, y por eso se mantiene como LoRA separado. El ecosistema de textos y decodificacion utiliza Qwen3.5-9B (GGUF Q4_0) como text encoder, el tokenizer de MOSS-Image-Base y el VAE de FLUX.2.

## Capacidades

- Generacion de imagenes a partir de indicaciones textuales (text-to-image), heredada del modelo base MOSS-Image-SFT.
- Ejecucion en movil: las dos cuantizaciones estan orientadas al ecosistema Nightmare Mobile.
- Inferencia acelerada en NPU Hexagon de procesadores Snapdragon mediante la variante Q4_0.
- Variante Q8_0 pensada para la ruta Snapdragon 8 Gen 1 de Nightmare Mobile.
- Muestreo reducido a 8 pasos con CFG 1 cuando se combina con el LoRA DMD de `lodestones/MOSS-Image-SFT-8-steps-dmd`.
- El text encoder asociado (Qwen3.5-9B) aporta comprension y tokenizacion de la indicacion textual.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en aplicaciones Android sobre Snapdragon: el modelo se carga por `stable-diffusion.cpp` y utiliza la cuantizacion Q4_0 para ejecutar los 42 bloques en la NPU Hexagon, reduciendo la huella de memoria frente a BF16.
- Prototipado de pipelines de difusion en local: las dos variantes GGUF permiten validar el modelo base sin montar un entorno de pesos completos, y la Q8_0 actua como referencia de calidad frente a la Q4_0.
- Orquestacion de agentes con generacion multimodal (solo imagen): con el text encoder Qwen3.5-9B y el VAE de FLUX.2 se puede integrar un flujo de generacion en herramientas para usuarios finales.
- Investigacion experimental: si existen diferencias entre `stable-diffusion.cpp` y motores como diffusers, se puede comparar cuantizando de nuevo y usando la variante Q8_0 alineada con el commit `f972bd4b4b9e3852133cc5da954d87bc32cd8fb9` como referencia reproducible.
- Despliegue de 8 pasos en produccion: combinando esta cuantizacion con el LoRA DMD `lodestones/MOSS-Image-SFT-8-steps-dmd` (8 pasos, CFG 1) se reduce el nummero de iteraciones por imagen, lo que favorece latencias interactivas en scripts de generacion.
- Integracion en entornos con hardware heterogeneo: el repositorio redistribuye pesos GGUF bajo Apache 2.0 y se puede empaquetar en contenedores que carguen el Q8_0 para GPUs modestas o el Q4_0 para NPU/CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 15,5 GB en disco, lo que sirve como cota superior del espacio de almacenamiento para los dos GGUF y los artefactos auxiliares.
- VRAM estimada para inferencia: no disponible. No se ha indicado tamano de pesos y no debe inferirse de los recuentos de parametros del repositorio.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible en la informacion proporcionada.
- Dispositivos moviles objetivo declarados: NPU Hexagon de procesadores Snapdragon (ruta Q4_0) y Snapdragon 8 Gen 1 (ruta Q8_0) en Nightmare Mobile.
- Opciones de despliegue citadas: `stable-diffusion.cpp` mediante `sd-cli -M convert` para la conversion y el propio Nightmare Mobile para la inferencia; no se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Cuantizacion disponible | Formato | Observaciones |
|---|---|---|---|---|---|
| AbrahamPJ/nightmare-moss-image | Cuantizacion GGUF de MOSS-Image-SFT | apache-2.0 | Q4_0 y Q8_0 | GGUF | 15,5 GB en el repositorio; ejecucion en movil via Nightmare |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusion | apache-2.0 | no disponible | pesos originales BF16 | Origen de la cuantizacion; commit f972bd4b en la Q8_0 |
| realrebelai/MOSS-Image_GGUFs | GGUF de terceros del modelo base | no disponible | Q8_0 | GGUF | Fuente de la Q4_0 del repositorio analizado |
| lodestones/MOSS-Image-SFT-8-steps-dmd | LoRA de destilacion DMD | no disponible | LoRA | LoRA | Se aplica en tiempo de ejecucion con 8 pasos y CFG 1 |

## Limitaciones y advertencias

- Esta publicacion es una recetario de cuantizacion, no un modelo nuevo; los sesgos, idiomas y capacidades reales dependen de `OpenMOSS-Team/MOSS-Image-SFT` y Flash Attention, y no se detallan aqui.
- La model card no indica datos de entrenamiento, numero de parametros totales ni longitud de contexto; no se deben inferir de los recuentos de parametros del repositorio.
- El uso de GGUF Q4_0 introduce perdida de calidad frente a BF16, y la model card no aporta metricas de calidad o de fidelidad.
- El LoRA DMD no esta fusionado: si se distribuye o se carga el `moss-image-sft-q4_0.gguf` sin este LoRA ni los 8 pasos indicados, los resultados no seran los previstos por el autor.
- La variante Q8_0 se genero con un script propio del autor (`engines/moss/make_q8.py`) a partir del commit `f972bd4b...`; pequenos cambios en el modelo base o en el script pueden romper la replicabilidad si no se mantiene el mismo commit.
- El text encoder recomendado es Qwen3.5-9B y el VAE es FLUX.2; no se ha detallado la compatibilidad con alternativas.
- La model card no especifica terminos adicionales a la licencia Apache 2.0 del upstream; el texto del autor declara que la conversion se publica bajo la misma licencia Apache 2.0.
- El modelo esta orientado a movil/NPU; no hay informacion sobre rendimiento en GPU de servidor, cuantizacion menor a Q4_0 ni soporte de lotes grandes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-moss-image
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Text encoder: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- GGUF de terceros usados para Q4_0: https://huggingface.co/realrebelai/MOSS-Image_GGUFs
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- Proyecto Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Script de cuantizacion Q8_0: https://github.com/AbrahamPaulJ/nightmare-mobile/blob/moss-q8-choice/engines/moss/make_q8.py
- Tokenizer de MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
