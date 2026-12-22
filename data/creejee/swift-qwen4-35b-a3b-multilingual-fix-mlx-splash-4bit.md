# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit es un modelo derivado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face y orientado a ejecución local en hardware Apple mediante la librería MLX. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura híbrida que combina atención clásica y capas Gated DeltaNet, con un tronco cuantizado en 8 bits y expertos enrutados en 4 bits, más módulos nativos de predicción multi-token (MTP) y visión.

El modelo resulta de una fusión (merge) de cuatro repositorios: el esqueleto cuantizado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, los pesos de razonamiento en BF16 de `ukisai/Swift-Qwen4-35B-A3B`, y dos LoRA de corrección multilingüe (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` sobre el tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` sobre `lm_head`). La versión 2.0 reconstruye el modelo desde cero para evitar la deriva de cuantización que provocaba bucles infinitos con etiquetas think y fugas de caracteres CJK en builds anteriores.

Su relevancia actual radica en que ofrece un checkpoint de 4 bits funcional para Apple Silicon con soporte de visión, razonamiento conciso y correcciones multilingües, bajo licencia Apache 2.0, con un tamaño de repositorio de 95,5 GB y unas 1.536 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet, hiper-conexiones, experto compartido, indexador disperso y MTP nativo |
| Parametros totales | No disponible (el nombre indica 35B-A3B, dato no verificado en la información proporcionada) |
| Parametros activos | No disponible (el nombre indica A3B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit en expertos MoE enrutados; 8-bit en tronco, hiper-conexiones, experto compartido, indexador disperso, embeddings, MTP y `lm_head` (group_size=64, affine, escalas y sesgos en bfloat16); variantes oQ6e y oQ8e publicadas aparte |
| Idiomas soportados | No disponible (etiquetas indican coreano y corrección multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 3.260 tensores en 7 shards, ~33 GiB de almacenamiento |

## Arquitectura y entrenamiento

El modelo parte de un esqueleto Qwen4-35B-A3B cuantizado con una receta mixta: los expertos MoE enrutados se mantienen en 4 bits, mientras que el resto de componentes críticos (hiper-conexiones, experto compartido, indexador disperso, embeddings, MTP nativo y `lm_head`) se conservan en 8 bits con `group_size=64`. Sobre ese esqueleto se transplantaron en BF16 puro 190 proyecciones del tronco (atención y DeltaNet: `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`, `q_proj`, `k_proj`, `v_proj`, `o_proj`) y el `lm_head`, procedentes de `ukisai/Swift-Qwen4-35B-A3B`.

Las correcciones multilingües se aplicaron como LoRA fusionados en float32 antes de la cuantización final: `Baguvics` (r=16, alpha=16, escala 1.0) sobre el tronco y `LPFchan v3.2` (r=37, alpha=37, escala 0.80) sobre `lm_head`. El autor reporta métricas de fidelidad de fusión: similitud coseno media de pesos completos de 0,999946 (mínimo 0,999883) en los 190 módulos del tronco, y similitud coseno media por fila de 0,998790 en las 223.789 filas activas del `lm_head`. No se proporcionan datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento con comportamiento conciso heredado de la línea Swift.
- Razonamiento matemático, con pruebas formales verificadas en coreano en los benchmarks del autor.
- Capacidad de visión: el pipeline declarado es image-text-to-text y el esqueleto incluye visión nativa.
- Predicción multi-token (MTP) nativa para decodificación especulativa.
- Soporte multilingüe con correcciones específicas para fugas de caracteres CJK y coreano.
- Compatibilidad con el runtime Splash y oMLX (verificado con oMLX 0.8.6rc1 y Splash 1.7.6).
- Etiquetas think para modo de razonamiento extendido, con mitigación de bucles infinitos respecto a builds anteriores.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en MLX con ~33 GiB en disco y ~20,9 GiB residentes con offload a SSD activado, lo que permite ejecutarlo en equipos Apple con 64 GB de memoria unificada sin GPU dedicada.
- Razonamiento matemático y demostraciones formales: los benchmarks del autor incluyen una prueba matemática en coreano con 3.304 tokens generados a 290 tok/s, lo que lo hace adecuado para asistencia en demostraciones paso a paso con modo think.
- Análisis técnico de sistemas distribuidos: el caso de prueba "Distributed 2PL vs OCC" con más de 5.000 tokens generados muestra su uso para comparativas técnicas extensas con razonamiento estructurado.
- Aplicaciones multilingües con coreano y CJK: las dos LoRA de corrección reducen las fugas de caracteres y los bucles de razonamiento, útil en pipelines de traducción o generación de contenido en coreano.
- Tareas de imagen y texto: al declarar pipeline image-text-to-text, puede emplearse en descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Prototipado de agentes con decodificación especulativa: el MTP nativo y la integración con Splash/oMLX permiten experimentar con generación acelerada en local antes de escalar a despliegues en servidor.

## Benchmarks y rendimiento

El autor publica una comparativa en Apple M5 Max 64GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, frente a un baseline de tronco 4-bit con `lm_head` en 8 bits, bajo muestreo anti-bucle (temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7):

| Caso de prueba | Baseline 4-bit + lm_head 8-bit | v2.0 oQ4e Hybrid (este repo) |
|---|---|---|
| Prueba matemática en coreano (seed=42, max_tokens=4096) | stop, 1.899 tok, 308,94 tok/s, 0 caracteres Han | stop, 3.304 tok, 290,11 tok/s, 0 caracteres Han |
| Distributed 2PL vs OCC (seed=43) | stop, 5.262 tok, 129,61 tok/s | Datos truncados en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~33,0 GiB en disco para el checkpoint de 4 bits; el repositorio completo ocupa 95,5 GB por incluir variantes y assets.
- Memoria residente: ~20,9 GiB con offload a SSD activado, según el autor.
- Hardware de referencia: Apple M5 Max con 64 GB de memoria unificada, donde se midieron 290 tok/s en generación matemática y 129 tok/s en razonamiento técnico largo.
- No cabe en GPUs consumer con menos de 24 GB de VRAM en su configuración completa; la cuantización de 4 bits y el offload a SSD están pensados para memoria unificada de Apple Silicon.
- Despliegue: exclusivamente vía MLX (librería `mlx`), con runtime oMLX 0.8.6rc1 y Splash 1.7.6; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 290,11 tok/s en el caso matemático y 129,61 tok/s en el caso de sistemas distribuidos (baseline), medidos en M5 Max 64GB.

## Comparativa con modelos similares

| Modelo | Cuantización | Almacenamiento | Memoria residente | Licencia |
|---|---|---|---|---|
| Este repo (oQ4e-mtp) | 4-bit expertos / 8-bit tronco | ~33,0 GiB | ~20,9 GiB | Apache 2.0 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 6-bit expertos / 8-bit tronco | ~45,4 GiB | ~28,7 GiB | Apache 2.0 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 8-bit expertos / 8-bit tronco | ~57,8 GiB | ~36,3 GiB | Apache 2.0 |

Las tres variantes comparten esqueleto, correcciones LoRA y licencia, diferenciándose solo en la precisión de los expertos MoE y, por tanto, en el equilibrio entre calidad y consumo de memoria. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del nombre (35B-A3B) no está verificado en la información proporcionada; no debe inferirse VRAM a partir de él.
- Los benchmarks publicados son escasos (dos casos de prueba) y provienen del propio autor, sin evaluación independiente.
- El modelo depende exclusivamente del ecosistema MLX y de runtimes concretos (oMLX, Splash), lo que limita su portabilidad a otros entornos.
- Los builds anteriores presentaban bucles infinitos con etiquetas think y fugas de caracteres CJK; aunque la v2.0 declara resolverlos, persiste el riesgo en contextos de generación muy larga.
- El pipeline image-text-to-text sugiere capacidad de visión, pero no se detallan evaluaciones específicas de tareas visuales.
- No se especifican idiomas oficialmente soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución deben verificarse también respecto a los modelos base fusionados.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Esqueleto cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- LoRA de corrección del tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección del head: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
