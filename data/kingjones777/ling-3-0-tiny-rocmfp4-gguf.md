# kingjones777/Ling-3.0-tiny-ROCmFP4-GGUF

## Resumen

Ling-3.0-tiny-ROCmFP4-GGUF es una cuantización de 4 bits en formato GGUF del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario kingjones777. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada específicamente al hardware AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), con formatos de cuantización propietarios ROCmFP4 y ROCmFPX que no existen en llama.cpp upstream.

El modelo base emplea una arquitectura híbrida de atención lineal con mezcla de expertos (bailingmoe3), con 7.893.392.800 parámetros totales según los metadatos del Hub. El repositorio ofrece tres variantes: una de 4 bits (4,30 GiB, 4,67 bits por peso) y dos de 8 bits (entre 7,62 y 7,72 GiB), todas con protección por tensor de la LM head, embeddings, expertos compartidos y estado recurrente.

Su relevancia radica en que demuestra inferencia de un MoE híbrido de casi 8.000 millones de parámetros a más de 100 tokens por segundo en una APU consumer AMD, con un tamaño de 4,30 GiB que resulta menor que un Q4_K_M convencional (4,49 GiB). La contrapartida es que requiere compilar un llama.cpp parcheado con soporte para bailingmoe3, la ruta Q-LoRA y los tipos ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con atención lineal y Mixture of Experts (bailingmoe3, con Q-LoRA en atención, q_lora_rank 256) |
| Parametros totales | 7.893.392.800 (según metadatos del Hub); parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, dos escalas por cada 32 pesos), ROCmFPX 8 bits (8,25 bits), Q8_0 (8,5 bits); routers en FP32 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype Q4_0_ROCMFP4_COHERENT 102, y variantes 111 y 115) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny es un transformer híbrido que combina atención lineal recurrente con capas de mezcla de expertos, identificado en los tags como bailingmoe3. La configuración incluye compresión de consultas mediante Q-LoRA (q_a_proj, q_a_layernorm, q_b_proj, q_lora_rank 256), una característica ausente en Ling-3.0-flash, cuyo q_lora_rank es nulo. Esa diferencia es la causa de que varias implementaciones existentes de bailingmoe3 fallen al cargar tiny antes siquiera de alcanzar la rama Q-LoRA, típicamente con el error de tensor ausente blk.0.ssm_f.weight.

La cuantización se realizó a partir de un GGUF BF16 de 14,72 GiB, descrito como fuente sin pérdidas y no como recuantización. Para la variante de 4 bits se aplicó protección por tensor a la LM head, los embeddings de tokens, los expertos compartidos, el router y el estado recurrente del modelo híbrido. Los routers permanecen en precisión completa FP32. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés, con pipeline text-generation y uso conversacional.
- Razonamiento multietapa dentro del flujo de generación de texto, según los tags del modelo base.
- Soporte de arquitectura MoE híbrida con atención lineal, lo que reduce el coste de memoria del contexto frente a atención cuadrática.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada; existe una variante Q8_0_ROCMFPX_AGENT orientada a estos cargadores, pero la model card no detalla capacidades de function calling.
- Capacidades multilingües: limitadas al inglés según el campo language del repositorio.
- Capacidad especial: optimización específica para AMD gfx1151 mediante ROCmFP4 y ROCmFPX, con instrucciones de compilación para el fork charlie12345/ROCmFPX.

## Casos de uso

- Inferencia local en Ryzen AI MAX+ 395: la variante de 4 bits ocupa 4,30 GiB y alcanza 104,04 tokens por segundo de decodificación en una máquina con gfx1151 y ROCm 7.2.4, lo que permite ejecutar un MoE de 7,89 mil millones de parámetros en una APU sin GPU dedicada.
- Generación de texto en inglés en aplicaciones de escritorio: el tamaño de 4,30 GiB cabe en los 16 GB de memoria unificada de Strix Halo con margen para el sistema operativo y el contexto.
- Prototipado de modelos híbridos MoE con atención lineal: útil para probar cargas de trabajo que se benefician del estado recurrente y de la atención comprimida frente a transformers densos.
- Investigación en formatos de cuantización personalizados: la comparativa entre 4 bits ROCmFP4 (104,04 tok/s) y 8 bits ROCmFPX (88,82 a 89,51 tok/s) permite evaluar el impacto de la precisión en el rendimiento de decodificación.
- Despliegue en entornos de desarrollo con llama.cpp: los archivos GGUF se integran en el ecosistema de llama.cpp una vez aplicado el parche de patches/rocmfpx-2809dc5-add-bailingmoe3qlora-mellum-zaya.patch sobre el commit 2809dc5.
- Evaluación de la ruta Q-LoRA en implementaciones de bailingmoe3: este repositorio sirve como caso de prueba para validar el soporte de q_lora_rank en el PR #26608 de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de decodificación, medidos en una sola sesión con un único binario (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4, ROCmFPX-2809dc5), mediana de 3 ejecuciones con la máquina en reposo:

| Variante | ftype | Tamano | BPW | Decode (mediana, tok/s) | Rango (tok/s) |
|---|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 4,30 GiB | 4,67 | 104,04 | 104,00 – 104,24 |
| Q8_0_ROCMFPX_AGENT | 115 | 7,72 GiB | 8,40 | 88,82 | 88,80 – 88,83 |
| Q8_0_ROCMFPX | 111 | 7,62 GiB | 8,28 | 89,51 | 89,48 – 89,51 |

La model card también cita 101,08 tok/s en dos máquinas independientes con el mismo hardware gfx1151.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,30 GiB para la variante de 4 bits y entre 7,62 y 7,72 GiB para las de 8 bits, más overhead de contexto y del runtime.
- GPU recomendada: AMD Ryzen AI MAX+ 395 (gfx1151 / Strix Halo); no hay datos publicados para NVIDIA ni para otras arquitecturas.
- Compatibilidad con GPU consumer: sí, en APUs AMD con gfx1151 y memoria unificada; no se documenta compatibilidad con GPU consumer NVIDIA.
- Opciones de despliegue: llama.cpp o forks compatibles, obligatoriamente con soporte para bailingmoe3, la ruta Q-LoRA y los tipos ROCmFP4/ROCmFPX. vLLM, Ollama y TGI no están soportados en la información disponible.
- Proceso de compilación documentado: clonar charlie12345/ROCmFPX, hacer checkout del commit 2809dc5, aplicar el parche del repositorio y compilar con GGML_HIP=ON y AMDGPU_TARGETS=gfx1151.
- Latencia y throughput: 104,04 tok/s de decodificación con la variante de 4 bits; 88,82 a 89,51 tok/s con las variantes de 8 bits. No se proporcionan datos de prefill ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-ROCmFP4-GGUF (esta ficha) | 7.893.392.800 | no disponible | 104,04 tok/s en gfx1151 (4 bits) | MIT | Hugging Face, requiere llama.cpp parcheado |
| Ling-3.0-tiny (base, inclusionAI) | 7.893.392.800 | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face; no requiere Q-LoRA |
| Ling-3.0-tiny Q4_K_M (GGUF) | 7.893.392.800 | no disponible | no disponible | MIT | 4,49 GiB, según la model card |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye modelos de otras familias con datos verificables. La diferencia clave entre las variantes de 4 bits es el tamaño: 4,30 GiB de ROCmFP4 frente a 4,49 GiB de Q4_K_M.

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado: el soporte de bailingmoe3 sigue abierto en el PR #26608 y los tipos Q4_0_ROCMFP4_* no existen en upstream. Las instrucciones "Use this model" autogeneradas por Hugging Face no son válidas.
- La ruta Q-LoRA es imprescindible: los builds escritos contra Ling-3.0-flash fallan al cargar tiny con missing tensor 'blk.0.ssm_f.weight'.
- Comprobar los símbolos del binario con strings no es una verificación fiable de capacidad; hay que intentar la carga.
- Tras añadir archivos bajo src/models/, es necesario volver a ejecutar cmake -B build -S . porque el GLOB de models/*.cpp se resuelve en tiempo de configuración.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de calidad, seguridad ni sesgos en la información proporcionada.
- Idioma: solo inglés, según el campo language del repositorio.
- Licencia MIT en el repositorio de cuantización; las condiciones del modelo base inclusionAI/Ling-3.0-tiny no están detalladas en la información disponible para uso comercial.
- Hardware: solo verificado en AMD gfx1151; el rendimiento en otras GPU no está documentado.
- Formatos propietarios: Hugging Face no reconoce los tipos de tensor ROCmFP4/ROCmFPX, por lo que su etiqueta de tamaño puede no coincidir con el contenido real de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-ROCmFP4-GGUF
- Variante 8 bits AGENT: https://huggingface.co/kingjones777/Ling-3.0-tiny-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 8 bits: https://huggingface.co/kingjones777/Ling-3.0-tiny-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de soporte bailingmoe3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/26608
