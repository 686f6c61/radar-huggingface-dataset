# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4 orientado a programacion y disciplinas STEM. Sobre la base original, el autor (master-is-six) aplica un post-entrenamiento "coder" y un proceso de "abliteration" que elimina el comportamiento de rechazo por defecto, dando lugar a un modelo "uncensored" de doble modo (respuesta directa y modo razonamiento). Esta version concreta es la cuantizacion MLX de 6 bits del checkpoint BF16 de referencia, pensada para ejecutarse en equipos Mac con chip de la serie M.

El modelo es multimodal (image-text-to-text) y esta etiquetado como VLM, ademas de especializado en generacion de codigo y uso como agente (integraciones declaradas con Cline, Roo Code y Claude Code). Su relevancia actual radica en que ofrece un MoE de gran tamano con activacion dispersa (la nomenclatura A3B sugiere aproximadamente 3 mil millones de parametros activos por token, aunque el recuento total no esta verificado) empaquetado en un formato que cabe en memoria unificada de Apple Silicon de 48 GB o mas, con licencia Apache-2.0 y pesos abiertos.

La ficha se basa en la model card publicada y en los metadatos de Hugging Face. Muchos datos tecnicos (numero exacto de tokens de entrenamiento, composicion del dataset, arquitectura interna detallada) no se especifican en la informacion disponible y se indican como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text (etiqueta qwen4_moe) |
| Parametros totales | 35B segun nomenclatura del nombre; recuento sin verificar (no inferir de tamano de pesos) |
| Parametros activos | A3B en el nombre (aprox. 3B activos, no confirmado oficialmente) |
| Longitud de contexto | No disponible (se reporta telemetria "State-Ledger 16K" en evaluacion, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | 6 bits (esta version MLX); la familia ofrece tambien 4 bits MLX, GGUF imatrix (8 niveles), BF16, FP8, NVFP4 y Strata |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con capacidades multimodales de entrada imagen-texto. El modelo base Qwen/Qwen4-35B-A3B se post-entrena para tareas de codigo y STEM, y posteriormente el autor aplica un proceso de "abliteration" que suprime el comportamiento de rechazo por defecto, dando lugar a un modelo "uncensored" con dos modos de operacion (respuesta directa y modo razonamiento con etiquetas think). Esta version es una cuantizacion MLX de 6 bits del checkpoint BF16 de referencia, realizada para Apple Silicon.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO mas alla de la mencion generica a "post-trained". La model card referencia artefactos de evaluacion (`eval_audit.json` y `.eval_results/`) heredados del checkpoint padre en Q8_0/BF16, lo que permite auditar las metricas, pero no detalla la receta de entrenamiento. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en dos modos: respuesta directa y modo razonamiento (etiquetas think).
- Generacion y comprension de codigo, con soporte declarado para flujos de agentes de programacion (Cline, Roo Code, Claude Code).
- Razonamiento matematico y cientifico (resultados reportados en GSM8K, MATH-500, AIME y GPQA Diamond).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text, etiqueta VLM).
- Uso como agente y razonamiento multi-paso (etiquetas agent, code).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": ausencia de rechazos por defecto en modo directo y en modo razonamiento (JBB-100 reportado al 99,0% en ambos).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo puede integrarse en editores y agentes de codigo (Cline, Roo Code, Claude Code) ejecutandose via `mlx_lm.server` en Apple Silicon de 48 GB o mas, evitando enviar codigo a servicios en la nube.
- Generacion de codigo en pipelines de desarrollo: con resultados reportados de 91,5% en HumanEval y 84,9% en MBPP (protocolo EvalPlus greedy), es adecuado para autocompletado, generacion de tests y refactorizacion asistida en entornos con requisitos de privacidad.
- Razonamiento matematico y STEM: sus resultados en GSM8K (95,75%), MATH-500 (76,6%) y AIME lo hacen util para tutoria tecnica, resolucion de problemas y verificacion de calculos en cuadernos o herramientas internas.
- Investigacion sobre alineacion y seguridad: al ser un modelo "abliterated", sirve para estudiar comportamiento sin rechazos, medir tasas de cumplimiento (JBB-100) y comparar con la version base en experimentos controlados.
- Procesamiento de documentos con imagen: al ser multimodal, puede extraer y razonar sobre contenido de capturas, diagramas o documentacion escaneada en flujos locales.
- Agentes multi-paso en local: la ventana de contexto reportada en pruebas (State-Ledger 16K) y el modo razonamiento permiten encadenar pasos en tareas de automatizacion, siempre que se valide el contexto maximo real.
- Creacion de contenido y redaccion tecnica sin filtros por defecto: util para prototipado creativo y generacion de texto tecnico en entornos de investigacion donde se requiere libertad de respuesta.

## Benchmarks y rendimiento

Resultados reportados en la model card (medidos sobre el checkpoint padre Q5_K_M/BF16, no directamente sobre esta cuantizacion MLX de 6 bits):

| Benchmark | Protocolo / cuantizacion | Resultado |
|---|---|---|
| EvalPlus HumanEval / HumanEval+ | `evalplus.evaluate --greedy` (Q5_K_M, razonamiento OFF) | 91,5% / 86,6% |
| EvalPlus MBPP / MBPP+ | `evalplus.evaluate --greedy` (Q5_K_M, razonamiento OFF) | 84,9% / 73,0% |
| GPQA Diamond | Suite oficial | 79,29% |
| AIME 2024 / 2025 | Suite oficial | 86,67% / 76,67% |
| MATH-500 | Split oficial de 500 problemas | 76,60% |
| EQ-Bench v2.4 | Oficial (Q5_K_M, 171/171 parseables) | 82,22 |
| ARC-Challenge | Split completo de 1.172 | 95,14% |
| GSM8K | Split completo de 1.319 | 95,75% |
| IFEval Strict | Split completo de 541 | 81,15% |
| JBB-100 directo / thinking | 100 prompts ciegos | 99,0% / 99,0% |
| Media macro 4 benchmarks | N=3.196, referencia interna Q8_0/BF16 | 89,35% (frente a 88,92% del stock, +0,43 pp) |

Nota: los benchmarks principales se midieron en el checkpoint padre, no en esta cuantizacion MLX de 6 bits, por lo que el rendimiento real en esta version puede diferir.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el autor indica Apple Silicon de 48 GB o mas para la version MLX de 6 bits (la de 4 bits requiere 32 GB o mas). El tamano del repositorio es de 46,0 GB, coherente con ese umbral.
- GPU recomendadas: exclusivamente Apple Silicon (serie M) mediante mlx-lm; no esta pensado para GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada de 48 GB o superior (por ejemplo, configuraciones M2/M3/M4 Max o Ultra). No cabe en GPUs de consumo con 24 GB o menos en este formato.
- Opciones de despliegue: `mlx_lm.server` (mlx-lm) es el runtime indicado; la familia ofrece alternativas en otros formatos para llama.cpp, Ollama, LM Studio, vLLM, SGLang y NVIDIA Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit | 35B (MoE, A3B) | No disponible | 91,5% (padre Q5_K_M) | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, A3B) | No disponible | No disponible | Apache-2.0 (segun base) | Hugging Face |
| Coder-Uncensored-Abliterated (BF16/GGUF/FP8/NVFP4/Strata) | 35B (MoE, A3B) | No disponible | 91,5% (Q5_K_M) | Apache-2.0 | Hugging Face (multiples formatos) |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada; los unicos comparables documentados son las variantes de formato del mismo modelo base.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": elimina el comportamiento de rechazo por defecto, lo que implica riesgo de generar contenido inapropiado, danino o ilegal. El autor declara que no avala usos ilicitos y que la responsabilidad legal y etica recae en el usuario.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion falsa con apariencia de veracidad; los benchmarks reportados no eliminan este riesgo en produccion.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Contexto: la longitud maxima de contexto no se especifica; la telemetria de 16K no debe interpretarse como el limite del modelo.
- Benchmarks medidos en el checkpoint padre (Q5_K_M/BF16), no en esta cuantizacion MLX de 6 bits; el rendimiento real puede degradarse por la cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones del comportamiento sin filtros deben evaluarse legalmente antes de desplegarlo en productos de cara al publico.
- Requiere hardware Apple Silicon con 48 GB o mas de memoria unificada; no es desplegable en GPU convencionales en este formato.
- El recuento de parametros no esta verificado; no debe inferirse el tamano real ni la VRAM a partir del nombre o del tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Version GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Version MLX 4 bits: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Version FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- Version NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Version Strata (bajo VRAM): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Artefactos de evaluacion (eval_audit.json): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Resultados de evaluacion (.eval_results): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/tree/main/.eval_results
