# auRose94/Qwen2.5-1.5B-Instruct-waeq-dct-4bit

## Resumen

Qwen2.5-1.5B-Instruct-waeq-dct-4bit es una version cuantizada a 4 bits del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el usuario auRose94. No se trata de una cuantizacion convencional (GPTQ, AWQ o GGUF), sino de una codificacion basada en el metodo "weights-as-equations" (waeq): los pesos no se almacenan como numeros, sino como pequenas curvas monotonas mas coordenadas empaquetadas en bits. El archivo resultante ocupa 0,78 GiB, un 3,76x menos que el checkpoint original en FP16.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-1.5B-Instruct original (1.540 millones de parametros) y se carga de vuelta en un modelo causal estilo HuggingFace capaz de generar texto. La relevancia de esta publicacion es experimental: demuestra una via alternativa de compresion de pesos basada en la transformada discreta del coseno (DCT) por bloques y curvas de Chebyshev, con una perdida de calidad medida pero acotada.

La licencia es Apache 2.0 (heredada del modelo base), mientras que el codigo de waeq es MIT. El modelo no incluye datos de benchmarks estandar (MMLU, HumanEval, etc.); la unica evaluacion publicada es de perplejidad y acuerdo de logits frente al original en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct), pesos codificados con waeq |
| Parametros totales | 1,54B (1.540 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | 4,25 bits por parametro; codec `dct_block` (DCT ortonormal 16x16 por pagina de 512 pesos, curva de cuantiles de Chebyshev de grado 7, coordenadas de 4 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (modelo); MIT (codigo waeq) |
| Formato de pesos | `.waeq` (archivo `v2_hybrid_dct16_4b.waeq`, 0,78 GiB); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54B parametros. Sobre el no se ha realizado ningun reentrenamiento ni ajuste fino: esta publicacion es exclusivamente una recodificacion de los pesos existentes. El codec `dct_block` divide cada matriz de pesos en paginas de 512 coeficientes, aplica una DCT ortonormal por bloques de 16x16, ajusta una curva de cuantiles de Chebyshev de grado 7 por pagina y almacena coordenadas de 4 bits. Ademas, cada grupo de capas incluye una trayectoria continua en profundidad (7 grupos de trayectoria y 142 tensores independientes).

La cuantizacion es round-to-nearest pura, sin compensacion de error tipo GPTQ/AWQ ni datos de calibracion. Los pesos se materializan por capa en tiempo de ejecucion, de modo que el ahorro es de almacenamiento y de huella en carga, no de ancho de banda de memoria por token. La validacion se realizo unicamente en CPU (la pila ROCm del equipo de desarrollo era inestable); la ruta de sintesis en GPU tiene una prueba unitaria pero no benchmarks publicados.

## Capacidades

- Generacion de texto autoregresiva en un modelo causal estilo HuggingFace tras la decodificacion del archivo `.waeq`.
- Razonamiento y respuesta a instrucciones heredados del Qwen2.5-1.5B-Instruct original (el checkpoint base esta afinado para seguir instrucciones).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base (no se aportan evaluaciones especificas en esta publicacion).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles; el modelo base es solo texto.
- Verificacion de integridad del archivo mediante `waeq inspect --verify` (SHA-256 del payload y del archivo en el manifiesto).

## Casos de uso

- Experimentacion con tecnicas de compresion de pesos: util para investigadores que quieran reproducir o comparar el codec `dct_block` frente a GPTQ, AWQ o GGUF en un modelo pequeno y bien conocido.
- Despliegue con restricciones severas de almacenamiento: el archivo de 0,78 GiB permite distribuir el modelo en entornos con poco espacio en disco o ancho de banda limitado, manteniendo la posibilidad de materializar los pesos por capa.
- Prototipado de asistentes conversacionales en local: al cargarse como un modelo causal estandar, sirve para probar pipelines de generacion de texto en CPU sin depender de GPUs.
- Evaluacion de degradacion por cuantizacion: el modelo publica perplejidad, coseno de logits y acuerdo top-1 frente al original, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion a 4 bits.
- Educacion y docencia: ejemplo practico de representacion de pesos como ecuaciones (curvas de Chebyshev y DCT) para explicar tecnicas de compresion en cursos de aprendizaje automatico.
- Pruebas de integracion de la libreria waeq: sirve como caso de prueba para validar `waeq inspect`, `waeq generate` y `waeq verify` en pipelines de CI.
- Generacion de texto de proposito general en entornos de bajos recursos: hereda las capacidades del Qwen2.5-1.5B-Instruct, aunque con una perdida de calidad medible que conviene evaluar por caso.

## Benchmarks y rendimiento

La unica evaluacion publicada es una comparacion teacher-forced sobre 8 pasajes fijos (1.006 tokens), en CPU y fp32, frente al original en FP16:

| Metrica | Original (FP16) | Archivo waeq | Diferencia |
|---|---:|---:|---|
| Perplejidad (PPL) | 3,7470 | 4,4946 | ratio 1,199x |
| dNLL vs original | — | — | +0,182 +/- 0,031 |
| Coseno de logits | — | 0,9319 | — |
| Acuerdo top-1 | — | 80,4% | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que el conjunto de evaluacion es pequeno y fijo, y que las diferencias inferiores a dos errores estandar deben interpretarse como "sin diferencia medida".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 0,78 GiB y los pesos se materializan por capa, por lo que la huella en memoria depende de la implementacion de waeq.
- GPU recomendadas: no disponibles en la informacion proporcionada; la validacion publicada es solo en CPU.
- Compatibilidad con GPU de consumo: no confirmada; la ruta de sintesis en GPU existe pero no tiene benchmarks publicados.
- Opciones de despliegue: exclusivamente la libreria `waeq` (v0.3.0 o superior), instalable via `pip install git+https://github.com/auRose94/waeq.git`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad medida |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-waeq-dct-4bit | 1,54B | no disponible | `.waeq` (4,25 bits/param) | Apache 2.0 | PPL 4,4946; coseno de logits 0,9319 |
| Qwen2.5-1.5B-Instruct (original) | 1,54B | no disponible en esta ficha | safetensors (FP16/BF16) | Apache 2.0 | PPL 3,7470 (referencia) |
| Otras cuantizaciones a 4 bits del mismo modelo (GPTQ/AWQ/GGUF) | 1,54B | no disponible | GPTQ, AWQ, GGUF | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa con cuantizaciones convencionales no puede completarse con datos de esta publicacion; el autor no incluye una comparacion directa frente a GPTQ, AWQ o GGUF.

## Limitaciones y advertencias

- Cuantizacion round-to-nearest sin compensacion de error (no usa GPTQ/AWQ) ni datos de calibracion, lo que explica la perdida de perplejidad de aproximadamente un 20%.
- Validacion exclusivamente en CPU; la ruta de GPU no tiene benchmarks publicados y podria comportarse de forma distinta.
- El ahorro es de almacenamiento y carga, no de ancho de banda de memoria por token, porque los pesos se materializan por capa en tiempo de ejecucion.
- Conjunto de evaluacion pequeno y fijo (8 pasajes, 1.006 tokens); los resultados no deben extrapolarse a dominios amplios.
- Acuerdo top-1 del 80,4% frente al original: en tareas sensibles a la precision (codigo, matematicas, extraccion de datos) la degradacion puede ser relevante.
- Requiere la libreria `waeq`, sin soporte documentado en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en produccion.
- Idiomas soportados no documentados en esta publicacion; deben asumirse los del modelo base, sin garantia.
- Riesgo de alucinacion y sesgos: no evaluados en esta publicacion; se heredan los del modelo base Qwen2.5-1.5B-Instruct.
- Uso comercial permitido por la licencia Apache 2.0, pero la falta de benchmarks y de validacion en GPU desaconseja su uso en produccion sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq-dct-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de la libreria waeq: https://github.com/auRose94/waeq
