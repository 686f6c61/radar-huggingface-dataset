# AbrahamPJ/nightmare-moss-image

## Resumen

`AbrahamPJ/nightmare-moss-image` es un repositorio de cuantizaciones GGUF del transformer de difusion de `OpenMOSS-Team/MOSS-Image-SFT`, orientadas a la ejecucion de generacion de imagenes en la NPU Hexagon de telefonos Snapdragon mediante la aplicacion Nightmare Mobile. El autor, AbrahamPJ, publica cuatro variantes en formato GGUF: Q4_0 calibrada con GPTQ, Q4_0 heredada, Q8_0 y una Q4_0 con un LoRA de 4 pasos ya fusionado. El modelo base es un modelo de difusion de OpenMOSS-Team publicado bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en la optimizacion extrema para hardware movil: reduce el transformer de difusion a unos 3,26 GB en Q4_0, con las capas de modulacion, primera y ultima en Q8_0 y los pesos de normalizacion en F16, lo que permite ejecutar generacion de imagenes en dispositivos con NPU Hexagon. El repositorio ocupa 21,9 GB en total (sumando todas las variantes) y acumula 15.814 descargas, lo que indica un uso activo pese a tener un unico like.

El modelo no es un modelo de lenguaje sino un difusion transformer para generacion de imagenes texto-a-imagen, acompanado de un codificador de texto externo (Qwen3.5-9B en GGUF Q4_0) y un VAE (FLUX.2 VAE). No se dispone de datos sobre parametros totales, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (base: MOSS-Image-SFT), 42 bloques y 252 matrices segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GPTQ-calibrada), Q4_0 (plain), Q8_0, Q4_0 con LoRA de 4 pasos fusionado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) de 42 bloques y 252 matrices, segun los detalles de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La model card indica que el modelo base `OpenMOSS-Team/MOSS-Image-SFT` fue entrenado por OpenMOSS-Team, pero sin detalles de su pipeline de entrenamiento.

La innovacion principal de esta conversion reside en la cuantizacion: la variante `moss-image-sft-q4_0-gptq.gguf` aplica redondeo calibrado con GPTQ a las 252 matrices de los 42 bloques, minimizando el cambio de salida en entradas reales (diez prompts, 14 pasos cada uno). El error de un paso guiado frente a los pesos originales es de 0,0116, frente a 0,0463 de una Q4_0 simple con normas conservadas. Las capas de modulacion, primera y ultima se mantienen en Q8_0, y los pesos de normalizacion en F16. La variante Q8_0 se genera directamente desde los pesos BF16 del modelo base (commit `f972bd4b`), con las 252 matrices en Q8_0 y el resto en F16 (con `rope.bands` en F32). La variante de 4 pasos fusiona el LoRA `akhaliq/MOSS-Image-SFT-4-steps` (`moss_image_sft_4step_v2.0.safetensors`, strength 1.0) sobre los pesos Q8_0 antes de cuantizar a Q4_0. En tiempo de ejecucion, Nightmare Mobile aplica el LoRA DMD de 8 pasos de `lodestones/MOSS-Image-SFT-8-steps-dmd` sin fusionar, porque su cambio en cada peso es aproximadamente una milesima de un paso de redondeo Q4_0.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante un diffusion transformer (MOSS-Image-SFT).
- Ejecucion en NPU Hexagon de Snapdragon mediante Nightmare Mobile (variantes Q4_0 y Q8_0).
- Generacion en pocos pasos: la variante fusionada permite 4 pasos a CFG 1; el flujo con LoRA DMD permite 8 pasos a CFG 1; las variantes generales soportan 4, 8 y 50 pasos.
- Codificacion de texto mediante Qwen3.5-9B en GGUF Q4_0 (externo, no incluido en el repositorio).
- Decodificacion de imagenes mediante el VAE de FLUX.2 (externo).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues del modelo de difusion.

## Casos de uso

- Generacion de imagenes en telefonos Snapdragon: la variante Q4_0 (3,26 GB) esta pensada para ejecutarse en la NPU Hexagon de dispositivos moviles con 4, 8 o 50 pasos, permitiendo crear imagenes on-device sin conexion a servidores.
- Aplicaciones de edicion y creacion visual movil: Nightmare Mobile integra el modelo para ofrecer generacion de imagenes en tiempo real en el telefono, con la variante fusionada de 4 pasos para reducir latencia.
- Prototipado de pipelines de difusion cuantizada: la comparativa entre las variantes Q4_0 calibrada, Q4_0 simple, Q8_0 y con LoRA fusionado permite evaluar el impacto de la cuantizacion en la calidad de imagen.
- Investigacion en cuantizacion de diffusion transformers: los datos de error (0,0116 frente a 0,0463) sirven como referencia para evaluar metodologias de redondeo calibrado en modelos de difusion.
- Demostraciones de generacion en pocos pasos: el uso del LoRA DMD de 8 pasos a CFG 1 permite generar imagenes con pocos pasos de denoising, adecuado para aplicaciones con restricciones de latencia.
- Integracion en pipelines de aplicaciones moviles: al ser GGUF con nombres y layout de tensores compatibles con stable-diffusion.cpp, puede integrarse en aplicaciones que usen esa libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada es el error de un paso guiado frente a los pesos originales:

| Variante | Error de un paso guiado |
|---|---|
| Q4_0 calibrada (GPTQ) | 0,0116 |
| Q4_0 simple con normas conservadas | 0,0463 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. La variante Q4_0 ocupa 3.255.889.824 bytes (unos 3,26 GB) en disco; el repositorio completo ocupa 21,9 GB.
- GPU recomendadas: no disponible. El destino principal es la NPU Hexagon de Snapdragon (ruta Nightmare Mobile) y la ejecucion con stable-diffusion.cpp.
- Cabe en hardware movil: si, las variantes Q4_0 y Q8_0 estan disenadas para Snapdragon (la Q8_0 para la ruta Snapdragon 8 Gen 1).
- Opciones de despliegue: Nightmare Mobile (repositorio del autor) y stable-diffusion.cpp (`sd-cli`); la model card menciona la compatibilidad con GGUF estandar. No se menciona vLLM, llama.cpp ni Ollama (no aplican directamente a un diffusion transformer).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AbrahamPJ/nightmare-moss-image (esta ficha) | no disponible (transformer de 42 bloques) | no disponible | Apache 2.0 | GGUF en HF |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | Apache 2.0 | safetensors en HF |
| realrebelai/MOSS-Image_GGUFs | no disponible | no disponible | no disponible | GGUF en HF |
| akhaliq/MOSS-Image-SFT-4-steps | LoRA (no transformer) | no disponible | Apache 2.0 | safetensors en HF |

No se dispone de informacion sobre benchmarks comparativos entre estas variantes ni de otros modelos de difusion con los que contrastar experimentalmente. La tabla recoge los modelos mencionados en la model card como fuentes o componentes del flujo.

## Limitaciones y advertencias

- El modelo es un diffusion transformer de generacion de imagenes, no un modelo de lenguaje; no genera texto ni codigo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en imagenes: no se reporta informacion especifica; en modelos de difusion se traduce habitualmente en artefactos visuales, pero no hay datos en la model card.
- Limitaciones de idioma: no disponibles; el codificador de texto se apoya en Qwen3.5-9B Q4_0, pero la model card no documenta cobertura de idiomas.
- Restricciones de licencia: el modelo es Apache 2.0, pero el codificador de texto (Qwen3.5-9B), el VAE (FLUX.2 VAE) y los LoRA externos tienen sus propias licencias que deben revisarse antes de uso comercial.
- La variante `moss-image-sft-q4_0.gguf` conserva las normas en 4 bits, lo que produce imagenes con excesivo contraste a muchos pasos; se recomienda la variante GPTQ-calibrada.
- El LoRA DMD de 8 pasos no debe fusionarse, ya que su magnitud es menor que un paso de redondeo Q4_0 y la fusion lo eliminaria.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La model card indica que los nombres y el layout de tensores se mantienen compatibles con stable-diffusion.cpp (salvo `layers.N.proj.q/k/v`), lo que puede requerir ajustes en herramientas de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-moss-image
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Nightmare Mobile (GitHub): https://github.com/AbrahamPaulJ/nightmare-mobile
- conversor Q8 del autor: https://github.com/AbrahamPaulJ/nightmare-mobile/blob/moss-q8-choice/engines/moss/make_q8.py
- GGUFs de terceros: https://huggingface.co/realrebelai/MOSS-Image_GGUFs
- LoRA de 4 pasos: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- Codificador de texto: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- tokenizer.json del base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
