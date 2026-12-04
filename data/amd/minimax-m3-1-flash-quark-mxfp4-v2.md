# amd/MiniMax-M3.1-Flash-Quark-MXFP4-V2

## Resumen

MiniMax-M3.1-Flash-Quark-MXFP4-V2 es una versión cuantizada del modelo multimodal MiniMax-M3.1-Flash de MiniMaxAI, publicada por AMD mediante su herramienta de optimización AMD-Quark. Se trata de un modelo de arquitectura MoE dispersa (MiniMaxM3SparseForConditionalGeneration) que acepta texto, imagen y vídeo como entrada y genera texto, con 220.490.854.016 parámetros totales según los pesos en safetensors. La cuantización se aplica exclusivamente a los expertos enrutados (routed experts) en formato OCP MXFP4, manteniendo el resto de capas en la precisión del checkpoint de origen.

El interés de esta ficha reside en que es un artefacto de cuantización orientado a hardware AMD Instinct MI350/MI355 con ROCm 7.2, no un modelo base nuevo. Su propósito es reducir el coste de memoria y cómputo de los expertos enrutados de un MoE de gran tamaño preservando la precisión del modelo original, con una recuperación declarada superior al 98% en los benchmarks evaluados. Emplea la técnica GPTAQ (con alpha 0,25) para calibrar los pesos cuantizados.

La relevancia actual es doble: por un lado, documenta un flujo de cuantización MXFP4 sobre un MoE multimodal de más de 220.000 millones de parámetros; por otro, sirve como referencia de despliegue en vLLM sobre ROCm con backend AITER, parsers de tool calling y razonamiento específicos de MiniMax M3 y soporte de contexto extremadamente largo (hasta 524.288 tokens en las recetas de evaluación de agentes). El repositorio ocupa 239,5 GB y la licencia es minimax-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMaxM3SparseForConditionalGeneration (transformer MoE disperso, multimodal texto/imagen/video) |
| Parametros totales | 220.490.854.016 |
| Parametros activos | no disponible (la model card indica top-4 routing y `num_experts_per_tok = 4`, pero no publica el recuento de parametros activos) |
| Longitud de contexto | hasta 524.288 tokens segun la receta de evaluacion (`--max-model-len 524288`); longitud nativa no disponible |
| Tipos de cuantizacion | MXFP4 (OCP MX) estatico en pesos de expertos enrutados; MXFP4 dinamico en activaciones de expertos enrutados; resto de capas en precision del checkpoint de origen; KV cache en NVFP4 en la receta de vLLM |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (license: other) |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 `amd/MiniMax-M3.1-Flash-Quark-Experts-BF16`, cuyos expertos enrutados fueron a su vez desconvolucionados del checkpoint NVFP4 original `MiniMaxAI/MiniMax-M3.1-Flash`. Solo se cuantizan los expertos enrutados: pesos en OCP MXFP4 estatico y activaciones en OCP MXFP4 dinamico, con el algoritmo GPTAQ y alpha 0,25. La atencion, los expertos compartidos (shared experts), las tres primeras MLP densas, las compuertas del router (router gates), el `lm_head` y la torre de vision se mantienen en la precision del checkpoint fuente. No se ha reentrenado el modelo; es un proceso de optimizacion post-entrenamiento.

La calibracion presenta dos decisiones tecnicas destacables. Primero, la recoleccion de estadisticas Hessianas usa `calib_all_experts`: durante la calibracion cada token se enruta a todos los expertos (top-k = 128), de modo que cada experto construye su Hessiano con todos los tokens y no solo con los pocos que le asigna el router con top-4. Las salidas que pasan a la capa siguiente conservan el enrutamiento top-4 real del modelo, y la configuracion exportada mantiene `num_experts_per_tok = 4`. Segundo, las estadisticas de la ruta cuantizada se recogen a partir de entradas ya cuantizadas en activaciones (cuantizadores MXFP4 dinamicos habilitados), de forma que los pesos se calibran sobre lo que veran en inferencia. El motor de inferencia de referencia es vLLM con backend AITER sobre ROCm 7.2, PyTorch 2.13.0 y Transformers 5.20.2.

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada de texto, imagen y video, salida de texto.
- Razonamiento multi-paso con modo de pensamiento, expuesto mediante el parser de razonamiento `minimax_m3` en vLLM.
- Tool calling / function calling nativo, con parser dedicado `minimax_m3` y `--enable-auto-tool-choice`.
- Uso como agente de codigo: evaluado en DeepSWE con mini-SWE-agent y Pier sobre trayectorias de varios cientos de miles de tokens.
- Razonamiento matematico de competicion: evaluado en AIME26.
- Comprension visual y razonamiento sobre documentos e imagenes: evaluado en MMMU Pro en modo estandar y modo vision.
- Contexto muy largo: soporte de hasta 524.288 tokens en la configuracion de despliegue documentada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de ingenieria de software autonomo: el modelo puede resolver tareas de reparacion y desarrollo sobre repositorios reales, como demuestra la evaluacion DeepSWE con mini-SWE-agent; su ventana de hasta 524.288 tokens permite mantener trayectorias de agente con historial de comandos, diffs y salidas de tests sin truncar.
- Asistente de codigo con acceso a herramientas: gracias al tool calling nativo y al parser `minimax_m3`, se puede integrar en pipelines de CI/CD para consultar APIs, ejecutar tests y proponer parches dentro de un bucle de agente.
- Analisis de documentos tecnicos con componentes visuales: la torre de vision intacta y el rendimiento en MMMU Pro lo hacen apto para extraer informacion de diagramas, capturas de pantalla y figuras tecnicas junto a texto.
- Razonamiento matematico y verificacion formal asistida: el rendimiento en AIME26 (94,37 en esta version) lo situa como candidato para tutoria matematica avanzada y generacion de demostraciones paso a paso.
- Procesamiento de video para resumen y descripcion: al aceptar video como entrada, puede generar descripciones, resumenes o respuestas sobre el contenido de clips, util en monitorizacion o catalogacion de medios.
- Despliegue en clústeres AMD Instinct: pensado para servir en MI350/MI355 con tensor-parallel-size 4 y backend AITER, adecuado para equipos con infraestructura ROCm que quieran evitar dependencia de CUDA.
- Evaluacion comparativa de cuantizacion: sirve como referencia reproducible para medir la perdida de precision de MXFP4 frente a BF16 y NVFP4 en un MoE multimodal de gran escala.

## Benchmarks y rendimiento

| Benchmark | MiniMax-M3.1-Flash (base) | Este modelo (MXFP4) | Recuperacion |
|---|---|---|---|
| DeepSWE (mean@3) | 73,45 | 72,57 | 98,80% |
| AIME26 (mean@16) | 93,54 | 94,37 | 100,89% |
| MMMU Pro, standard (mean@1) | 79,19 | 79,54 | 100,44% |
| MMMU Pro, vision (mean@1) | 76,99 | 76,59 | 99,48% |

Notas: las cifras del modelo base proceden de la model card de `amd/MiniMax-M3.1-Flash-Quark-MixedPrecision` (expertos re-cuantizados de NVFP4 a MXFP8 en carga) y no se remidieron para esta version. AIME26 tiene 30 problemas con temperatura de muestreo 1,0, por lo que los resultados pueden variar entre ejecuciones. La decodificacion especulativa no se activo durante la evaluacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 239,5 GB en safetensors; con KV cache en NVFP4 y contexto largo el consumo adicional crece de forma significativa. No se publica una cifra exacta de VRAM por configuracion.
- GPU recomendadas: AMD Instinct MI350 y MI355 son el hardware objetivo declarado; la receta de evaluacion usa tensor-parallel-size 4 sobre MI355X.
- GPU de consumo: no disponible; el tamano y el requisito de ROCm 7.2 con AITER hacen improbable su ejecucion en GPUs consumer sin cuantizacion adicional no documentada.
- Software: ROCm 7.2, PyTorch 2.13.0, Transformers 5.20.2, vLLM con backend AITER (imagen `vllm/vllm-openai-rocm:minimax-m31-flash`), AMD-Quark 0.14 para la cuantizacion.
- Opciones de despliegue: vLLM es el motor documentado, con variables `VLLM_ROCM_USE_AITER=1`, `VLLM_ROCM_USE_AITER_FUSION_SHARED_EXPERTS=0` y `VLLM_ROCM_USE_AITER_MOE=1`, ademas de `--moe-backend aiter`, `--block-size 128` y `--disable-hybrid-kv-cache-manager`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| amd/MiniMax-M3.1-Flash-Quark-MXFP4-V2 | 220.490.854.016 | hasta 524.288 tokens (receta) | MXFP4 en expertos enrutados | minimax-community | AMD MI350/MI355, ROCm |
| amd/MiniMax-M3.1-Flash-Quark-MixedPrecision | no disponible | no disponible | expertos re-cuantizados NVFP4 a MXFP8 en carga | minimax-community | AMD Instinct |
| amd/MiniMax-M3.1-Flash-Quark-Experts-BF16 | no disponible | no disponible | BF16 en expertos enrutados | minimax-community | AMD Instinct |
| MiniMaxAI/MiniMax-M3.1-Flash | no disponible | no disponible | NVFP4 (checkpoint original) | minimax-community | no disponible |

No se dispone de datos de benchmarks de los modelos comparables salvo los del MixedPrecision usados como linea base en la tabla anterior. No se han identificado en la informacion disponible alternativas de otros fabricantes directamente comparables en tamano y modalidad.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion: no incorpora mejoras de capacidad respecto al modelo base y su calidad esta acotada por la del checkpoint de origen.
- La cuantizacion MXFP4 solo cubre los expertos enrutados; el resto de capas conserva la precision del checkpoint fuente, por lo que el ahorro de memoria es parcial.
- El hardware soportado se limita a AMD MI350/MI355 con ROCm 7.2; no se documenta compatibilidad con GPUs NVIDIA ni con CUDA.
- La licencia `minimax-community` (license: other) debe revisarse antes de cualquier uso comercial; no se detallan en la informacion proporcionada las condiciones concretas.
- Los idiomas soportados no estan declarados, lo que impide garantizar calidad fuera de los idiomas cubiertos por el modelo base.
- Riesgo de alucionacion inherente a los modelos generativos; no se documentan evaluaciones de factualidad ni de sesgo.
- Las cifras de AIME26 se basan en 30 problemas y temperatura 1,0, con variabilidad entre ejecuciones; la comparacion con el modelo base usa numeros no remedidos.
- El despliegue requiere configuracion especifica de vLLM (AITER, parsers `minimax_m3`, KV cache NVFP4); una configuracion incorrecta puede degradar el rendimiento o impedir el arranque.
- El uso como agente con contexto de cientos de miles de tokens exige `--max-model-len 524288` y memoria KV considerable, lo que eleva los requisitos de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/MiniMax-M3.1-Flash-Quark-MXFP4-V2
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Checkpoint BF16 de expertos: https://huggingface.co/amd/MiniMax-M3.1-Flash-Quark-Experts-BF16
- Version MixedPrecision (linea base de benchmarks): https://huggingface.co/amd/MiniMax-M3.1-Flash-Quark-MixedPrecision
- Documentacion de AMD-Quark: https://quark.docs.amd.com/latest/index.html
- Recetas de vLLM: https://recipes.vllm.ai/
- Receta de vLLM para MiniMax-M3.1-Flash en MI355X (variante MXFP4): https://recipes.vllm.ai/MiniMaxAI/MiniMax-M3.1-Flash?hardware=mi355x&variant=mxfp4
- Repositorio DeepSWE: https://github.com/datacurve-ai/deep-swe
- Pier (framework de evaluacion de agentes): https://github.com/datacurve-ai/pier
