# f0ld-dev/Qwen4-35B-A3B-UD-Q4_K_XL-qkvssm-Q6K-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), distribuido bajo licencia Apache-2.0. La designacion "35B-A3B" indica aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia pese a su tamano bruto. El repositorio aqui documentado no es el modelo original, sino una recuantizacion no oficial en formato GGUF publicada por el usuario f0ld-dev.

La modificacion parte de la cuantizacion `UD-Q4_K_XL` de Unsloth y recuantiza 90 tensores densos (proyecciones `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`) de q8_0 a q6_K, con el objetivo de acelerar la generacion de tokens en GPUs limitadas por ancho de banda de memoria, como iGPUs y APUs. El resto de tensores, incluidos todos los expertos, embeddings, capa de salida y la capa MTP, son copias identicas byte a byte del fichero de Unsloth.

La relevancia de esta ficha radica en que documenta una practica de optimizacion concreta y medible: en una Radeon 890M la generacion de tokens pasa de 18,49 a 19,90 tok/s (+7,6%) con un coste de calidad medido en KLD de +0,0012 en codigo y +0,0009 en prosa respecto al original. Es, por tanto, un artefacto orientado a despliegue local en hardware de gama integrada, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas GDN (gated delta net) y atencion, segun los nombres de tensores de la model card; detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (dato del repositorio base en safetensors); la nomenclatura comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (8 de 256 expertos por token, segun la model card) |
| Longitud de contexto | No disponible (la medicion de retrieval usa un prompt de 61k tokens, pero no se declara el maximo) |
| Tipos de cuantizacion | GGUF Q4_K_M como tipo base del fichero, con tensores densos seleccionados en q6_K y el resto segun el esquema UD-Q4_K_XL de Unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 36,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el entrenamiento del modelo base. La model card de esta recuantizacion describe una arquitectura MoE con 256 expertos de los que se activan 8 por token, e incluye capas denominadas GDN (30 capas con tensores `attn_qkv_gate`), 10 capas de atencion con proyecciones q/k/v/o, tensores de hiperconexion (`hc_*`), expertos compartidos y una capa MTP (multi-token prediction) que permite decodificacion especulativa. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica documentada en este repositorio es puramente de cuantizacion: el autor observa que en `UD-Q4_K_XL` las proyecciones densas representan cerca del 7% del fichero pero aproximadamente el 60% de los bytes leidos por token generado (1,86 de 3,10 GB), de modo que en GPUs limitadas por ancho de banda son el cuello de botella real. Recuantizando solo los dos grupos de tensores densos mas rentables en calidad por byte se obtiene el 58% del ahorro posible con menos de un tercio del coste de calidad de recuantizar todo. Los tensores de hiperconexion se mantienen en q8_0 por ser los mas sensibles por byte. La recuantizacion se hizo con `llama-quantize --allow-requantize` y un fichero de tipos por tensor, sin importance matrix para los 90 tensores modificados.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso con modo thinking, segun la referencia a "thinking off" en las pruebas de retrieval.
- Generacion de codigo: las mediciones de KLD y de retrieval se hicieron sobre codigo Rust, lo que sugiere uso previsto en ese dominio.
- Recuperacion de informacion en contextos largos: 6 de 6 hechos recuperados correctamente en un prompt de 61k tokens.
- Decodificacion especulativa mediante la capa MTP incluida en el modelo.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- Capacidades multilingues: no disponibles.
- Vision, audio y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en portatiles con APU o iGPU: el modelo esta optimizado para GPUs limitadas por ancho de banda como la Radeon 890M, donde alcanza unos 20 tok/s, suficiente para asistentes interactivos sin GPU dedicada.
- Asistencia de programacion en local: con un fichero de codigo de 61k tokens en contexto y recuperacion verificada de 6 de 6 hechos, es adecuado para tareas de comprension y edicion sobre repositorios medianos sin enviar codigo a la nube.
- Generacion de codigo con decodificacion especulativa: la capa MTP permite activar `--spec-type draft-mtp` en llama-server y elevar el rendimiento a 26,6-27,3 tok/s, util para autocompletado en editores.
- Prototipado e investigacion con presupuesto de hardware ajustado: al caber en 36 GB de fichero y requerir un solo archivo, simplifica el despliegue en estaciones de trabajo con memoria unificada.
- Procesamiento de documentacion tecnica: el KLD medido sobre prosa tecnica en ingles (+0,0009) indica que la recuantizacion apenas degrada la generacion de texto descriptivo, apto para resumenes y extraccion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el compromiso entre velocidad y calidad al recuantizar tensores densos en modelos MoE, con metodologia KLD reproducible.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos en una Radeon 890M con Vulkan y llama.cpp b13005. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Metrica | UD-Q4_K_XL original | Este fichero |
|---|---|---|
| Generacion de tokens, tg128 (Radeon 890M) | 18,49 tok/s | 19,90 tok/s (+7,6%) |
| Con MTP, 2 tokens draft, prompt de codigo | 25,8-26,0 tok/s | 26,6-27,3 tok/s |
| KLD frente a Q8_0, codigo | 0,0122 | 0,0134 |
| KLD frente a Q8_0, prosa | 0,0142 | 0,0151 |
| Mismo token top-1 que Q8_0, codigo | 97,64% | 97,57% |
| Mismo token top-1 que Q8_0, prosa | 96,17% | 96,19% |
| Retrieval, 6 hechos en prompt de 61k tokens | 6/6 | 6/6, respuesta identica |
| Tamano de fichero | 36,2 GB (2 partes) | 36,0 GB (1 fichero) |

Como referencia de escala, el autor indica que cambiar solo el micro-batch (`-ub 1024` frente a `2048`) en el modelo original produce un KLD de aproximadamente 0,0068 sobre los mismos textos, lo que contextualiza el orden de magnitud de las diferencias.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 36,0 GB; con overhead de contexto y cache KV se recomienda al menos 40-48 GB de memoria total (VRAM o memoria unificada).
- GPU recomendadas: el autor valida Radeon 890M (RDNA3.5) con memoria LPDDR5X de unos 120 GB/s teoricos. Para GPU dedicada se requiere una unidad con 48 GB o mas, como A6000, L40S o A100 80GB; no hay mediciones publicadas en estas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 sin offloading parcial a RAM del sistema, lo que reducira drasticamente el rendimiento.
- Opciones de despliegue: llama.cpp (version b13005 o superior para las mediciones), llama-server con `--spec-type draft-mtp` para decodificacion especulativa, y backend Vulkan con RADV/Mesa 26.2.8. Compatible con endpoints.
- Latencia y throughput: 19,90 tok/s en Radeon 890M sin MTP y 26,6-27,3 tok/s con MTP y 2 tokens draft. En hardware no limitado por ancho de banda la mejora sera menor, segun advierte el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (f0ld-dev, qkvssm-Q6K) | 35B-A3B (56,4B en safetensors) | No disponible | 19,90 tok/s en Radeon 890M; KLD 0,0134 codigo | Apache-2.0 | GGUF, 36,0 GB, 1 fichero |
| unsloth/Qwen4-35B-A3B-GGUF UD-Q4_K_XL | 35B-A3B | No disponible | 18,49 tok/s en Radeon 890M; KLD 0,0122 codigo | Apache-2.0 | GGUF, 36,2 GB, 2 partes |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | No disponible | No disponible | Apache-2.0 | Safetensors |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Recuantizacion no oficial: no es una publicacion de Qwen ni de Unsloth; el autor lo declara explicitamente.
- Perdida de calidad medible: el KLD sube de 0,0122 a 0,0134 en codigo y de 0,0142 a 0,0151 en prosa respecto al UD-Q4_K_XL original. Es una degradacion pequena pero real.
- Mediciones limitadas: un solo GPU (Radeon 890M), dos textos (codigo Rust y documentacion tecnica en ingles) y Q8_0 como referencia en lugar de BF16, lo que infravalora ligeramente todos los valores de KLD.
- La mejora de velocidad depende del hardware: en GPUs no limitadas por ancho de banda el incremento sera menor que el 7,6% reportado.
- Sin importance matrix en los 90 tensores recuantizados, a diferencia de los esquemas UD de Unsloth.
- Idiomas soportados no declarados; el modelo base podria tener cobertura multilingue, pero no esta documentada aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las limitaciones habituales de un modelo de 3B parametros activos.
- Sesgos: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto derivado conviene verificar las condiciones del modelo base y de la cuantizacion de Unsloth.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/f0ld-dev/Qwen4-35B-A3B-UD-Q4_K_XL-qkvssm-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
