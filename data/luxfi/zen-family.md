# luxfi/zen-family

## Resumen

`luxfi/zen-family` es una edicion ("Lux Network Edition") derivada del modelo canonico `zenlm/zen-family`, publicada por el usuario `luxfi` en Hugging Face. Segun la model card, el modelo base es una familia de ocho generaciones de modelos fundacionales y especialistas de pesos abiertos (Zen 1 a Zen 8) desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation, con variantes que cubren desde modelos densos compactos (0.8B a 9B) hasta modelos MoE dispersos de gran tamano (35B-A3B, 80B-A3B y 235B-A22B).

La edicion Lux se presenta como una redistribucion de computo "soberano" derivada del maestro canonico para nodos L0/L1 de Lux Network, con atestacion post-cuantica e inferencia verificable on-chain. La model card describe formatos de servicio muy diversos: BF16, NVFP4 para NVIDIA Blackwell, MLX 4/8-bit para Apple Silicon, GGUF (`Q4_K_M`, `Q8_0`) y un formato ternario propio denominado `PTQ1_0` (GGML tipo `143`, 1,75 bits por peso).

La relevancia de esta publicacion es limitada pero tecnica: no aporta pesos nuevos propios, sino una reedicion con etiquetas de trazabilidad. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la informacion disponible no incluye especificaciones de un unico modelo concreto (contexto, parametros exactos de la variante servida ni benchmarks), por lo que las lagunas se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de variante; la familia incluye transformers densos y MoE dispersos (p. ej. 35B-A3B con 256 expertos y 8 activos, mas encoder de vision) |
| Parametros totales | No disponible para la edicion Lux; variantes de la familia: 0.8B, 2B, 4B, 7B, 8B, 9B, 27B, 35B-A3B, 80B-A3B, 235B-A22B |
| Parametros activos | 3B en Zen 7 35B-A3B (8 de 256 expertos); 22B en Zen Designer 235B-A22B; no disponible para otras variantes |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NVFP4 (group_size=16), MLX 3/4/6/8-bit (group_size=64), GGUF `Q4_K_M` y `Q8_0`, ternario `PTQ1_0` (1,75 bpw, GGML tipo 143) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16/NVFP4/MLX), GGUF, `PTQ1_0` GGUF, adaptadores LoRA |

## Arquitectura y entrenamiento

La model card describe una familia heterogenea organizada en tiers: Nano (modelos densos para inferencia local de baja memoria), Mini (cuantizacion ternaria verdadera `PTQ1_0`, con `W_ij = d_g · t_ij` y `t_ij ∈ {-1, 0, +1}`), Zen (fundacionales de proposito general), Coder (ingenieria de software), Cyber (ciberseguridad defensiva) y especialistas permanentes de modalidad (imagen, voz y audio).

El detalle arquitectonico mas concreto aparece en Zen 7 35B-A3B: 56,82B parametros totales (113,65 GB en BF16), de los cuales 20,50B son parametros auxiliares de Per-Layer Embedding (20,48B de tabla n-gram y 0,02B de proyecciones y normas PLE, con `ple_layer_ids=[2]`), y 36,32B corresponden al nucleo MoE mas vision (aproximadamente 35B de MoE hibrido disperso con 256 expertos y 8 activos, unos 3B activos, mas un encoder de vision de aproximadamente 1,3B). Existen adaptadores LoRA especificos ("Ternary Loop LoRA", "Coder Loop LoRA", "Cyber Loop LoRA") y variantes MLX de 3, 4, 6 y 8 bits.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones de decodificacion o atencion. La unica referencia a entrenamiento continuo es la "evolucion federada opt-in" de Zen 8 sobre `zoo.network`, sin detalles tecnicos publicados en la informacion proporcionada.

## Capacidades

- Generacion de texto y modelos fundacionales de proposito general en el tier Zen.
- Especializacion en ingenieria de software en la linea Coder (variantes NVFP4 y MLX 4-bit de Zen 7).
- Ciberseguridad defensiva en la linea Cyber (variantes NVFP4 y MLX 4-bit de Zen 7).
- Capacidad de vision en Zen 7 35B-A3B, que integra un encoder de vision de aproximadamente 1,3B parametros.
- Modo de razonamiento extendido en la variante Zen Designer 235B-A22B Thinking (etiquetas think segun la nomenclatura del autor).
- Generacion y edicion de imagen en la familia Zen Image (Image, Image Fast, Image SSD, Image Edit).
- Reconocimiento de voz en Zen ASR (variantes de 0,6B y 1,7B).
- Ejecucion en multiples backends de hardware mediante GGUF, MLX, NVFP4 y el formato ternario `PTQ1_0`.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue en nodos de validacion de Lux Network: el modelo se distribuye como edicion derivada para nodos L0/L1 con atestacion post-cuantica e inferencia verificable on-chain; encaja en escenarios donde la trazabilidad criptografica del modelo servido es un requisito.
- Inferencia en Apple Silicon: las variantes MLX 3/4/6/8-bit (group_size=64) permiten ejecutar modelos de 7B a 35B-A3B en memoria unificada de equipos Mac, utiles para desarrollo local y prototipado sin GPU dedicada.
- Servicio de baja memoria con cuantizacion ternaria: las variantes Mini `PTQ1_0` a 1,75 bits por peso reducen la huella de memoria de forma sustancial frente a BF16, adecuadas para entornos con presupuesto de VRAM muy ajustado o despliegue en CPU.
- Asistencia a la programacion: las variantes Coder de Zen 7 (NVFP4, MLX 4-bit, LoRA) estan orientadas a tareas de ingenieria de software; se usarian como modelo de autocompletado o generacion de codigo en pipelines internos.
- Analisis defensivo de seguridad: las variantes Cyber de Zen 7 estan disenadas para tareas de ciberseguridad defensiva, como triaje de alertas o analisis de registros en un SOC.
- Procesamiento multimodal: Zen 7 35B-A3B, con encoder de vision, permite tareas de comprension de imagen y texto en un unico modelo MoE de 3B parametros activos.
- Generacion y edicion de imagenes: la familia Zen Image (incluida la variante de edicion y la version SSD) cubre sintesis y retoque de imagen como especialista independiente.
- Transcripcion de audio: Zen ASR 0.6B y 1.7B permiten transcripcion de voz a texto en entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia aritmetica a partir de los tamanos declarados, el maestro BF16 de Zen 7 35B-A3B ocupa 113,65 GB; sus variantes MLX 3/4/6/8-bit y GGUF `Q4_K_M`/`Q8_0` reducen la huella, pero no se publican cifras exactas por variante. La cuantizacion ternaria `PTQ1_0` se declara a 1,75 bits por peso, lo que implica una reduccion de aproximadamente un orden de magnitud respecto a BF16 en los pesos.
- GPU recomendadas: NVIDIA Blackwell para las variantes NVFP4 (FP4 microscalado, group_size=16); Apple Silicon para las variantes MLX; CUDA, Metal, ROCm, Vulkan y CPU para GGUF.
- Compatibilidad con GPU de consumo: no disponible de forma explicita. Las variantes Nano (0.8B a 9B) y Mini en `PTQ1_0` son las candidatas razonables para GPU de consumo, pero la informacion no confirma requisitos concretos.
- Opciones de despliegue: `hanzo-engine` nativo para el formato ternario `PTQ1_0` en CUDA, Metal, ROCm, Vulkan y CPU; llama.cpp/GGUF para los formatos estandar; MLX para Apple Silicon; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen-family` (edicion Lux) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| `zenlm/zen-family` (maestro canonico) | Familia de 0.8B a 235B-A22B | 3B en 35B-A3B; 22B en 235B-A22B | No disponible | Apache-2.0 | Hugging Face |
| `zenlm/zen7-35b-a3b` | 56,82B totales (incluye 20,50B PLE) | Aprox. 3B | No disponible | Apache-2.0 | BF16, NVFP4, MLX, GGUF, `PTQ1_0` |
| `zenlm/zen-designer-235b-a22b-instruct` | 235B | 22B | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para contrastar con modelos de terceros de tamano equivalente.

## Limitaciones y advertencias

- La informacion disponible no incluye ficha tecnica de una variante concreta: no hay contexto, idiomas, datos de entrenamiento ni benchmarks verificables.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal (2027-01-01), lo que sugiere una publicacion automatizada sin validacion de la comunidad.
- La model card describe toda la familia Zen (1 a 8) en lugar de la variante concreta servida; es necesario consultar el repositorio canonico `zenlm/zen-family` para obtener especificaciones por modelo.
- La edicion Lux introduce afirmaciones de atestacion post-cuantica e inferencia verificable on-chain que no vienen acompanadas de documentacion tecnica en la informacion disponible.
- No se indica el idioma de entrenamiento, por lo que no puede asumirse un rendimiento fiable en castellano.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de las dependencias y del modelo base canonico antes de un despliegue en produccion.
- El formato ternario `PTQ1_0` (GGML tipo 143) requiere el motor `hanzo-engine` nativo; el ecosistema estandar de GGUF puede no ser compatible con este tipo de dato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen-family
- Modelo base canonico: https://huggingface.co/zenlm/zen-family
- Organizacion ZenLM en Hugging Face: https://huggingface.co/zenlm
- Colecciones: https://huggingface.co/zenlm/collections
- Web del proyecto: https://zenlm.io
- Catalogo de modelos: https://zenlm.io/models
- Hanzo AI: https://hanzo.ai
- Articulos de investigacion: https://papers.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
- Perfil del CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO: https://www.linkedin.com/in/zeekay/
