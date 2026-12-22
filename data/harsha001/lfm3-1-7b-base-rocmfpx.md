# Harsha001/LFM3-1.7B-Base-ROCmFPX

## Resumen

LFM3-1.7B-Base-ROCmFPX es una cuantización GGUF de baja precisión del modelo base LiquidAI/LFM3-1.7B-Base, publicada por el usuario Harsha001. El modelo original es un transformer de 1.728.801.742 parámetros (aproximadamente 1,7 B) desarrollado por Liquid AI, orientado a despliegue en el borde (edge) y a tareas de generación de texto y fine-tuning. Esta versión concreta no es un lanzamiento oficial de Liquid AI: es un trabajo de la comunidad que adapta los pesos a ROCmFPX, un fork de llama.cpp con tipos de peso de baja precisión optimizados para GPU AMD, Vulkan y HIP/ROCm, con especial atención a Strix Halo.

La relevancia de esta ficha radica en que muestra una vía práctica para ejecutar un modelo de 1,7 B en hardware AMD con cuantizaciones de 8, 6 y 4 bits que, según el autor, igualan o superan a las cuantizaciones estándar de llama.cpp en el mismo tamaño. El repositorio ocupa 7,2 GB e incluye tres ficheros GGUF (1,80 GB, 1,43 GB y 1,06 GB). El autor advierte de que los ficheros se eliminarán en las próximas una o dos semanas para liberar espacio, aunque el README permanecerá como documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 1.728.801.742 (aproximadamente 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (`Q8_0_ROCMFPX`), ROCmFPX 6-bit (`Q6_0_ROCMFPX`), ROCmFP4-FAST 4-bit para Strix Halo (`Q4_0_ROCMFP4_STRIX_O8`); referencia stock Q8_0, Q6_K y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia `other`, `lfm1.0`) |
| Formato de pesos | GGUF (librería `gguf`), con escalas por tensor en los tipos ROCmFPX |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI y es un transformer de aproximadamente 1,7 B de parámetros en su versión pretrained (Base), sin ajuste conversacional. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor indica que LFM3-1.7B-Base está pensado para fine-tuning y completado de texto plano, no para chat; para conversación recomienda LFM3-1.7B.

La innovación técnica de esta publicación está en el proceso de cuantización. Se convirtió el modelo a BF16 GGUF con el script `convert_hf_to_gguf.py` del fork ROCmFPX, se generó una importance matrix sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens y se cuantizó con `llama-quantize --imatrix`. El fichero de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y con `--token-embedding-type q6_K`. El fichero de 4 bits emplea pesos ROCmFP4-FAST con capas de atención y salida en 8 bits. El soporte de LFM3 en el fork proviene del pull request #31252 de llama.cpp; LFM3-Omni y LFM3-Audio requieren trabajo adicional upstream.

## Capacidades

- Generación de texto y completado de texto plano (modelo base, sin plantilla de chat).
- Fine-tuning sobre el modelo base para tareas específicas.
- Razonamiento y código: capacidades heredadas de LFM3-1.7B-Base, aunque no se documentan métricas concretas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles para esta variante; el autor menciona que LFM3-Omni y LFM3-Audio existen en la familia pero requieren soporte adicional en llama.cpp.

## Casos de uso

- Completado de texto en el borde: el modelo puede ejecutarse en dispositivos con GPU AMD o Vulkan usando el fichero de 6 bits (1,43 GB), adecuado para autocompletado local en aplicaciones de escritorio o embebidas donde no hay conectividad.
- Fine-tuning de dominio específico: al ser un modelo base de 1,7 B, sirve como punto de partida para ajustar tareas como clasificación de texto, extracción de entidades o generación de resúmenes con datasets propios pequeños.
- Prototipado en Strix Halo: el fichero de 4 bits (1,06 GB) está optimizado para los kernels FP4 del fork ROCmFPX en AMD Strix Halo, lo que permite experimentar con inferencia local en equipos con memoria unificada.
- Generación de código asistida en local: con 1,7 B de parámetros y cuantización de 6 u 8 bits, puede integrarse en editores o pipelines de CI para sugerencias de bajo coste, siempre que se valide la calidad frente al modelo BF16.
- Evaluación de cuantizaciones: el repositorio incluye métricas de divergencia KL y coincidencia del token top frente a BF16, útil para investigar el impacto de la cuantización de baja precisión en modelos pequeños.
- Despliegue en entornos con restricciones de memoria: el fichero de 1,06 GB cabe en GPUs de gama media y en sistemas con poca VRAM, permitiendo inferencia local sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU:

| Fichero | Tamano | Divergencia KL vs BF16 | Coincidencia token top |
|---|---:|---:|---:|
| ROCmFPX 8-bit (`Q8_0_ROCMFPX`) | 1,80 GB | 0,0007* | 98,7 %* |
| ROCmFPX 6-bit (`Q6_0_ROCMFPX`, recomendado) | 1,43 GB | 0,0031 | 96,9 % |
| ROCmFP4-FAST 4-bit Strix | 1,06 GB | 0,040* | 89,7 %* |
| Stock Q8_0 (referencia) | 1,85 GB | 0,0006 | 98,7 % |
| Stock Q6_K (referencia) | 1,43 GB | 0,0039 | 96,6 % |
| Stock Q4_K_M (referencia) | 1,10 GB | 0,0267 | 92,0 % |

Los valores marcados con asterisco provienen de una ejecución de octubre con recetas casi idénticas; los ficheros nuevos pasaron una prueba corta de respuesta greedy. El fichero de 6 bits ROCmFPX supera al Q6_K estándar con el mismo tamaño. El fichero de 4 bits para Strix Halo se aleja más del BF16 que el Q4_K_M estándar (0,040 frente a 0,0267), por lo que el autor recomienda 6 u 8 bits cuando prima la calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el fichero de 4 bits, 1,5 GB para el de 6 bits y 1,9 GB para el de 8 bits, más el overhead del runtime y la caché KV.
- GPU recomendadas: AMD Strix Halo (gfx1151) para el fichero de 4 bits; RX 7900 (gfx1100) y otras GPU AMD con soporte HIP/ROCm para los ficheros de 6 y 8 bits; también Vulkan.
- Cabe en GPU de consumo: sí, con 2 GB o más de VRAM para los ficheros de 6 y 8 bits; el de 4 bits es el más ligero.
- Opciones de despliegue: fork HV3002/ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`); llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar los ficheros. El autor indica que los ficheros se comprobaron en CPU y no se han probado todavía en hardware AMD.
- Latencia y throughput: no disponibles. El autor menciona, como referencia externa, que DeepSeek-V4.1-Flash-1214 corre a unos 21 tokens por segundo en un Strix Halo de 128 GB, pero no hay cifras para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Base-ROCmFPX (esta ficha) | 1,7 B | No disponible | LFM Open License v1.0 | GGUF en Hugging Face; ficheros con eliminación anunciada |
| LiquidAI/LFM3-1.7B-Base (original) | 1,7 B | No disponible | LFM Open License v1.0 | Hugging Face, pesos BF16 |
| LFM3-1.7B (versión chat) | 1,7 B | No disponible | LFM Open License v1.0 | Hugging Face, ajustada para conversación |
| Stock Q6_K / Q8_0 de llama.cpp | 1,7 B | No disponible | LFM Open License v1.0 | Cuantizaciones estándar, compatibles con llama.cpp, Ollama y LM Studio |

La comparativa se limita a variantes de la misma familia LFM3 porque la información proporcionada no incluye otros modelos de referencia. Frente al base original, esta versión reduce el tamaño de 3,4 GB (BF16) a entre 1,06 y 1,80 GB, con una pérdida de fidelidad medida por divergencia KL. Frente a las cuantizaciones stock, el fichero de 6 bits ROCmFPX mejora ligeramente al Q6_K (0,0031 frente a 0,0039), mientras que el de 4 bits para Strix es menos fiel que el Q4_K_M (0,040 frente a 0,0267).

## Limitaciones y advertencias

- Es un modelo base, no ajustado para chat: no debe usarse directamente como asistente conversacional sin fine-tuning o sin la versión LFM3-1.7B.
- Los ficheros ROCmFPX requieren el fork HV3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- El autor indica que los ficheros se comprobaron en CPU y no se han probado en hardware AMD, por lo que el rendimiento real en GPU está por verificar.
- El fichero de 4 bits para Strix Halo presenta mayor deriva respecto al BF16 que el Q4_K_M estándar; no es recomendable cuando la calidad es prioritaria.
- Licencia LFM Open License v1.0: el uso comercial está permitido para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de esa cifra no está cubierto. Es necesario leer el fichero LICENSE.
- El autor anuncia que los ficheros se eliminarán en una o dos semanas (aviso del 13 de diciembre de 2026); el repositorio y el README permanecerán como documentación.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática; al ser un modelo de 1,7 B, cabe esperar una capacidad limitada en razonamiento complejo y conocimiento factual.
- No es un lanzamiento oficial de Liquid AI; todo el crédito del modelo corresponde a sus autores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-Base-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Modelo mencionado por el autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
