# Harsha001/Nanbeige4.3-33B-ROCmFPX

## Resumen

Nanbeige4.3-33B-ROCmFPX es una cuantizacion en formato GGUF del modelo denso Nanbeige4.3-33B, un modelo de 33.118.977.024 parametros desarrollado por Nanbeige y orientado a tareas de agente, generacion de codigo y razonamiento. La cuantizacion la publica el usuario Harsha001 y utiliza los tipos de peso de baja precision ROCmFPX, un fork de llama.cpp disenado para GPUs AMD mediante Vulkan y HIP/ROCm, con especial atencion a equipos como Strix Halo.

El interes de esta ficha no esta en el modelo base, sino en el proceso de cuantizacion y en las metricas de fidelidad publicadas: el autor mide la divergencia KL respecto al modelo BF16 original (perplejidad 21.52 en WikiText-2) y demuestra que el fichero de 6 bits (27,3 GB) se mantiene muy cerca del original (KLD 0,0220, 93,83 % de coincidencia en el siguiente token), mientras que los ficheros de 4 bits se alejan bastante mas que un Q4_K_M estandar de llama.cpp (KLD 0,0716).

Es relevante ahora porque permite ejecutar un modelo denso de 33B con contexto configurable de hasta 32.768 tokens en GPUs de consumo de 32 GB o en APUs Strix Halo, algo que el BF16 (unos 66 GB) no permite. La licencia Apache-2.0 y el soporte de tool calling y modo de razonamiento lo hacen apto para prototipos de agentes en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nanbeige4.3-33B) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 512K tokens en el modelo original; en la practica 32.768 tokens en el ejemplo de ejecucion del autor |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado Q6_K), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST, Q4_0_ROCMFP4_STRIX, Q3_0_ROCMFPX |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere el fork ROCmFPX, no compatible con llama.cpp, LM Studio u Ollama estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B parametros, ajustado para chat y para uso como agente (agentic coding and reasoning). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos corresponden a la model card oficial de Nanbeige/Nanbeige4.3-33B, que no se incluye aqui. El modelo incorpora un modo de razonamiento activado por defecto mediante etiquetas think, que puede desactivarse con el parametro `enable_thinking=false` de la plantilla de chat.

La innovacion tecnica de esta publicacion es la cuantizacion. El autor parte del GGUF BF16, genera una importance matrix con `calibration_datav3` en fragmentos de 512 tokens y ejecuta `llama-quantize --imatrix` una vez por tipo de cuantizacion con el fork ROCmFPX. Los tipos ROCmFPX usan escalas de bloque de baja precision pensadas para kernels Vulkan y HIP/ROCm; el fichero `_O8` anade `--output-tensor-type q8_0_rocmfpx` para mantener la capa de salida en 8 bits, lo que reduce la KLD de 0,1744 a 0,1114. Las metricas se calcularon decodificando cada cuantizacion con el codigo CPU del fork a F16 y evaluando en una GPU NVIDIA, de modo que miden solo los pesos; en GPU AMD los resultados pueden diferir ligeramente por el orden de las operaciones.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito mediante etiquetas think, activado por defecto y desactivable desde la plantilla de chat.
- Generacion de codigo y tareas de programacion (el modelo base se presenta como agentic coding and reasoning).
- Soporte de tool calling y function calling, con parametros de muestreo recomendados distintos (temperatura 1.0, top-p 0.95) frente a chat y razonamiento (0.6 / 0.95).
- Uso en flujos de agente y razonamiento multi-paso.
- Contexto largo: el modelo original admite hasta 512K tokens; en la configuracion de ejemplo se ejecuta con 32.768 tokens.
- Capacidades multilingues limitadas a ingles y chino; no se declara soporte de otros idiomas.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion en local: con 27,3 GB en 6 bits cabe en una GPU de 32 GB o en una APU Strix Halo, y el modo de razonamiento permite resolver tareas de refactorizacion y depuracion sin enviar codigo a la nube.
- Agente con tool calling sobre APIs internas: el modelo base esta disenado para function calling y razonamiento multi-paso, con temperatura recomendada de 1.0 y top-p 0.95 para uso agentico.
- Analisis de documentos largos en chino e ingles: la ventana original de hasta 512K tokens permite procesar expedientes o bases de codigo extensas, aunque en la practica conviene limitar a 32.768 tokens por coste de memoria KV.
- Atencion al cliente bilingue (en/zh): conversaciones multi-turno con contexto suficiente para historiales de sesion completos, desplegado con `llama-server` y API compatible con endpoints.
- Prototipado en hardware AMD: el formato ROCmFPX esta pensado para Vulkan y HIP/ROCm en GPUs AMD y APUs Strix Halo, lo que permite validar pipelines sin GPUs NVIDIA.
- Evaluacion de tecnicas de cuantizacion: los ficheros publicados con sus metricas de KLD y coincidencia de siguiente token sirven como referencia para comparar recetas de cuantizacion de baja precision en modelos de 33B.
- Generacion de codigo en pipelines de CI/CD: mediante la API de `llama-server` se puede integrar como paso de revision o generacion de tests, siempre que el entorno disponga del fork ROCmFPX.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion sobre WikiText-2 (40 fragmentos de 512 tokens), no benchmarks de tareas. La referencia es el modelo BF16 con perplejidad 21.52.

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 34,2 GB | 21,711 | 0,0192 | 94,91 % |
| Q6_0_ROCMFPX (recomendado) | 27,3 GB | 21,848 | 0,0220 | 93,83 % |
| Q4_0_ROCMFP4_STRIX_O8 | 18,6 GB | 21,397 | 0,1114 | 86,56 % |
| Q4_0_ROCMFP4_FAST | 17,6 GB | 22,247 | 0,1822 | 79,61 % |
| Q4_K_M estandar (referencia) | ~20 GB | no disponible | 0,0716 | 89,97 % |

Otras mediciones no publicadas citadas por el autor: Q4_0_ROCMFP4_STRIX plano (KLD 0,1744), FAST con salida en 8 bits (0,1169), STRIX con atencion y salida en 8 bits (~22 GB, 0,0824) y Q3_0_ROCMFPX (0,2193). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34,2 GB para 8 bits, 27,3 GB para 6 bits, 17,6-18,6 GB para las variantes de 4 bits, mas la memoria KV del contexto elegido.
- GPU recomendadas: cualquier GPU AMD con soporte Vulkan o HIP/ROCm (gfx1151 para Strix Halo, gfx1100 para RX 7900) y GPUs de 32 GB o mas. El autor menciona Strix Halo y GPUs de 32 GB+ como objetivo del fichero de 6 bits.
- Cabe en GPU de consumo: si, en modelos de 24-32 GB para las variantes de 4 y 6 bits; el fichero de 8 bits requiere 34 GB o mas.
- Despliegue: exclusivamente con el fork HarshaVardhan3002/ROCmFPX compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`; llama.cpp estandar, LM Studio y Ollama pueden no cargar estos ficheros.
- Ejemplo de ejecucion: `llama-server -m Nanbeige4.3-33B-Q6_K_ROCMFPX.gguf -ngl 999 -fa on --jinja -c 32768 --temp 0.6 --top-p 0.95`.
- Latencia y throughput: no disponibles. El autor advierte que los ficheros no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-ROCmFPX (6 bits) | 33,1B | hasta 512K (32K en ejemplo) | Apache-2.0 | GGUF ROCmFPX | KLD 0,0220 frente a BF16 |
| Nanbeige4.3-33B Q4_K_M estandar | 33,1B | hasta 512K | Apache-2.0 | GGUF llama.cpp | KLD 0,0716, compatible con llama.cpp, LM Studio y Ollama |
| Nanbeige4.3-33B BF16 | 33,1B | hasta 512K | Apache-2.0 | safetensors/GGUF | Referencia, PPL 21,52, requiere ~66 GB |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de 33B de la misma categoria (por ejemplo, variantes densas de Qwen o Llama); esos datos no estan disponibles.

## Limitaciones y advertencias

- Los ficheros requieren el fork ROCmFPX; no cargan en llama.cpp estandar, LM Studio ni Ollama, lo que limita su portabilidad.
- El autor indica explicitamente que los ficheros no se han probado en hardware AMD; el rendimiento y la correccion en GPU AMD no estan verificados.
- Las cuantizaciones de 4 bits de ROCmFPX se alejan mas del BF16 que un Q4_K_M estandar (KLD 0,1114-0,1822 frente a 0,0716); si se necesita un fichero por debajo de 20 GB, el autor recomienda usar Q4_K_M estandar.
- El fichero etiquetado Q6_K contiene pesos Q6_0_ROCMFPX, no un Q6_K de llama.cpp; no debe asumirse compatibilidad por el nombre.
- La perplejidad sobre texto crudo de Wikipedia es alta para un modelo ajustado a chat y varia menos que su margen de error (±0,8), por lo que no es una metrica fiable entre ficheros.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo o robustez en la informacion disponible.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- No es una publicacion oficial de Nanbeige; los creditos del modelo corresponden a sus autores.
- Licencia Apache-2.0, que permite uso comercial, pero debe verificarse la licencia y los terminos del modelo base en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Nanbeige4.3-33B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Fork ROCmFPX (codigo): https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX alternativo citado en la model card: https://github.com/charlie12345/ROCmFPX
