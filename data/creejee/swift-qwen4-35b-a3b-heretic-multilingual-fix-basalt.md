# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un paquete de pesos en formato `.basalt` v2 (motor propietario Basalt, orientado a GPUs NVIDIA Blackwell con arquitectura `sm_120`) derivado de la familia Qwen4-35B-A3B. Lo publica el usuario CreeJee como una mezcla de cinco modelos base y LoRAs: el modelo Swift de ukisai, la variante Heretic sin censura de OS-Software, la variante Basalt de ukisai, el LoRA langleak-fix de Baguvics y el LoRA Multilingual-Fix v3.2 de LPFchan. El resultado es un modelo multimodal (image-text-to-text) con arquitectura MoE, 35B de parametros totales y 3B activos por token, segun la nomenclatura del nombre.

El objetivo del paquete es triple: eliminar los rechazos de seguridad integrados (mediante la tecnica de ortogonalizacion de rechazos Heretic v3, que modifica 44 tensores de proyeccion en las capas 18 a 39 sin tocar los expertos enrutados), corregir la fuga de contexto largo (langleak-fix) y mejorar el soporte multilingue (Multilingual-Fix v3.2, con mencion explicita al coreano). Se distribuye en dos packs cuantizados: NVFP4 calibrado con GPTQ (32,05 GiB) y GSQ-RCO IQ3_XXS (29,09 GiB), ambos con vision en BF16, decodificacion especulativa DFlash2 y cabezas MTP de 1207 tensores.

Es relevante ahora porque combina en un solo artefacto tres lineas de trabajo habitualmente separadas (abliteracion, correccion multilingue y cuantizacion de precision mixta para Blackwell), y porque el ecosistema Basalt esta emergiendo como alternativa a llama.cpp y vLLM para el despliegue nativo de FP4 en las GPUs RTX 50 y Blackwell de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con vision encoder BF16 (`mmproj`) y cabezas MTP |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura del modelo) |
| Longitud de contexto | Hasta 65 536 tokens en el ejemplo de despliegue (`--max-context 65536`); maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (GPTQ calibrado), GSQ-RCO `Q2_0`/IQ3_XXS, `Q8_0` (tronco), `dense_i8`, `head_i8`, `IQ4_NL` (PLE), BF16 (vision) |
| Idiomas soportados | Multilingue con correccion explicita para coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (packs propietarios del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos, perteneciente a la familia Qwen4. Sobre esa base se aplican tres intervenciones encadenadas en un solo paso en FP32: la ortogonalizacion de rechazos Heretic v3 (que modifica 44 tensores de proyeccion densa en las capas 18 a 39, sin alterar los 40 expertos enrutados), el LoRA langleak-fix de Baguvics para corregir la fuga de contexto largo y el LoRA Multilingual-Fix v3.2 de LPFchan. El paquete incluye ademas un encoder de vision en BF16 y cabezas de prediccion multi-token (MTP) de 1207 tensores, lo que habilita decodificacion especulativa.

La innovacion tecnica principal es la cuantizacion de precision mixta: el pack NVFP4 usa GPTQ calibrado para los expertos y `dense_i8` para las proyecciones densas, mientras que el pack GSQ-RCO emplea cuantizacion `Q2_0` de ISTA-DASLab con tronco `Q8_0` y verificacion SHA-256 por seccion. Ambos packs superan comprobaciones de coseno T1 (0,996829 a 0,999457) y verificacion completa post-escritura. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 65 536 tokens en el ejemplo de despliegue.
- Procesamiento de imagen y texto (`image-text-to-text`), con encoder de vision en BF16.
- Capacidades multilingues, con correccion especifica para coreano.
- Modo sin censura: los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados.
- Decodificacion especulativa mediante cabezas MTP (1207 tensores) y drafter DFlash2.
- Compatibilidad con el motor Basalt en GPUs Blackwell `sm_120`.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Escritura creativa sin restricciones: el modelo elimina los rechazos integrados, lo que permite generar narrativa adulta o temas sensibles sin bloqueos, siempre que se respeten las leyes aplicables.
- Investigacion en alineacion y seguridad: util para estudiar como responde un modelo abliterado frente a uno con salvaguardas, comparando el pack Heretic con el Clean del mismo autor.
- Evaluacion de tecnicas de abliteracion: los 44 tensores modificados en capas 18 a 39 permiten analizar el efecto de la ortogonalizacion de rechazos sobre el comportamiento del modelo.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas junto con el texto asociado.
- Despliegue local en GPU Blackwell: los packs NVFP4 (24-32 GB VRAM) e IQ3_XXS (12-16 GB VRAM) permiten ejecutar un MoE de 35B en hardware de consumo de gama alta.
- Traduccion y atencion al cliente multilingue: la correccion Multilingual-Fix v3.2 y el soporte de coreano lo hacen adecuado para mercados asiaticos, aunque la calidad por idioma no esta documentada.
- Prototipado de agentes con vision: la combinacion de `mmproj`, MTP y decodificacion especulativa permite iterar rapidamente en pipelines multimodales locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones internas de integridad: coseno T1 entre 0,996829 y 0,999457, y verificacion SHA-256 por seccion con 20/20 y 18/18 secciones correctas en los packs NVFP4 e IQ3_XXS respectivamente.

## Requisitos de hardware

- VRAM estimada: 24-32 GB para el pack NVFP4; 12-16 GB para el pack GSQ-RCO IQ3_XXS (segun la propia model card).
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (RTX 50 series y Blackwell de centro de datos). El motor Basalt no soporta arquitecturas anteriores segun la documentacion del repo.
- Cabe en GPU de consumo: si, en RTX 5090 para NVFP4 y en GPUs de 16 GB para IQ3_XXS, siempre que sean Blackwell.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`). Para otras plataformas existen variantes GGUF (llama.cpp, Ollama, LM Studio), MLX (Apple Silicon) y Strata del mismo autor.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 y MTP deberia reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic Basalt) | 35B totales / 3B activos | 65 536 (configurado) | Apache 2.0 | `.basalt` v2 | Sin censura, vision, MTP, solo Blackwell |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt (Clean) | 35B / 3B | 65 536 (configurado) | Apache 2.0 | `.basalt` v2 | Misma base sin abliteracion |
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF (IQ3_XXS, UD-Q4_K_XL) | Compatible con llama.cpp y Ollama |
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit | 35B / 3B | no disponible | Apache 2.0 | MLX (oQ4e-mtp) | Solo Apple Silicon |

## Limitaciones y advertencias

- Modelo sin censura: los rechazos de seguridad estan sustancialmente reducidos o eliminados, lo que implica riesgo de generar contenido danino, ilegal o sesgado. El autor lo restringe a investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad factual ni benchmarks de veracidad.
- Dependencia de hardware: el motor Basalt solo funciona en GPUs Blackwell `sm_120`; no hay soporte para Ampere, Hopper ni arquitecturas anteriores en este formato.
- Ecosistema inmaduro: Basalt es un motor propietario con poca comunidad, a diferencia de llama.cpp o vLLM, lo que limita el soporte y las integraciones.
- Idiomas: la lista completa no esta documentada; solo se confirma la correccion para coreano y el caracter multilingue generico.
- Procedencia de los datos de entrenamiento: no disponible, lo que impide evaluar sesgos de dataset.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el caracter abliterado puede incumplir las politicas de proveedores de API o plataformas de distribucion.
- Modelo derivado de multiples fusiones: la trazabilidad de cada componente (Heretic, langleak-fix, Multilingual-Fix) depende de la documentacion de repos de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante Basalt base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Version Clean (sin abliteracion): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Version GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Version MLX Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Version Strata Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Script de reconstruccion NVFP4 con PLE Q8_0: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt/blob/main/scripts/build_basalt_nvfp4_q8ple.py
