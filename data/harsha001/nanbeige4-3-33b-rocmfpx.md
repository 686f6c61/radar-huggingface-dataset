# Harsha001/Nanbeige4.3-33B-ROCmFPX

## Resumen

Nanbeige4.3-33B-ROCmFPX es una cuantización en formato GGUF del modelo Nanbeige4.3-33B, un modelo denso de 33.118.977.024 parámetros orientado a razonamiento, generación de código y uso como agente, desarrollado originalmente por Nanbeige. Esta versión la publica el usuario Harsha001 y emplea los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp diseñado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención a hardware como Strix Halo.

El interés de esta ficha radica en que permite ejecutar un modelo de 33B en GPUs de consumo con 32 GB o más de VRAM, algo inviable en BF16 (unos 66 GB). El autor publica mediciones de calidad frente al modelo BF16 de referencia (perplejidad 21,52 en WikiText-2) usando divergencia KL y coincidencia de siguiente token, lo que permite elegir el nivel de cuantización con criterio. Se ofrece en cuatro variantes: 8 bits (34,2 GB), 6 bits (27,3 GB, recomendada), y dos de 4 bits (18,6 GB y 17,6 GB).

El modelo base soporta hasta 512K tokens de contexto, etiquetas think para razonamiento explícito y está entrenado principalmente en inglés y chino. La licencia es Apache-2.0. Es importante señalar que el autor advierte de que los archivos se eliminarán en las próximas semanas y que no se han probado todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nanbeige4.3-33B) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K tokens (modelo base); ejemplo de ejecución con 32.768 |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (etiquetado Q6_K_ROCMFPX, 6 bits), Q4_0_ROCMFP4_STRIX_O8 (4 bits, salida a 8 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf, fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer denso de 33.118.977.024 parámetros, ajustado para conversación, razonamiento y uso agéntico. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas como RLHF o DPO; esos datos corresponden al modelo original y no están disponibles en la información proporcionada. El modelo base incorpora un modo de razonamiento por defecto mediante etiquetas think, que puede desactivarse con el parámetro `enable_thinking=false` de la plantilla de chat.

El proceso de cuantización de esta versión sí está documentado: se convirtió el modelo BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork ROCmFPX, se generó una importance matrix sobre el texto de calibración `calibration_datav3` en bloques de 512 tokens, y se cuantizó con `llama-quantize --imatrix` en una pasada por tipo. La variante `_O8` añade `--output-tensor-type q8_0_rocmfpx` para mantener la capa de salida en 8 bits. No fueron necesarias escalas por tensor porque los pesos del modelo son lo bastante grandes para las escalas de bloque de ROCmFPX. La evaluación de calidad se hizo decodificando cada cuantización a F16 con el código CPU del fork y puntuando en la misma GPU que el BF16, de modo que los números miden solo los pesos; los kernels de GPU AMD pueden variar ligeramente los resultados por el orden de las operaciones.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito mediante etiquetas think, activable o desactivable con `enable_thinking=false`.
- Generación de código y tareas de programación (etiqueta `coding` en el repositorio).
- Modo agente y flujos de varios pasos, con recomendación del autor de temperatura 1.0 y top-p 0.95 para uso agéntico y de herramientas.
- Uso de herramientas y function calling según las etiquetas del modelo base (`agent`, `tool use` mencionado en la model card).
- Contexto largo de hasta 512K tokens en el modelo original.
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente de programación local en estación de trabajo: con la variante Q6 (27,3 GB) en una GPU de 32 GB o un Strix Halo, el modelo puede generar y revisar código sin salida a la nube, usando el modo de razonamiento para depuración y el modo agéntico para editar varios archivos.
- Agente autónomo de varios pasos: el modelo base está etiquetado como `agent` y la model card recomienda temperatura 1.0 y top-p 0.95 para tool use; se puede integrar en bucles de planificación y ejecución de herramientas con contexto de hasta 512K tokens.
- Atención al cliente bilingüe inglés-chino: el soporte de ambos idiomas y el contexto largo permiten mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta.
- Análisis de documentos extensos: los 512K tokens de contexto del modelo base permiten resumir o consultar contratos, informes técnicos o bases de código completas en una sola ventana.
- Evaluación de cuantizaciones para despliegue en AMD: los datos de KLD y coincidencia de siguiente token publicados por el autor sirven para decidir entre 6 y 4 bits según la VRAM disponible, con la referencia de que un Q4_K_M estándar (KLD 0,0716) supera en fidelidad a las variantes ROCmFP4 de 4 bits.
- Prototipado en hardware de consumo: la variante FAST de 17,6 GB permite probar el modelo en GPUs de 24 GB o menos, aceptando una pérdida de fidelidad mayor (KLD 0,1822, coincidencia de siguiente token 79,61 %).
- Razonamiento matemático y lógico en local: el modo think por defecto está pensado para tareas que requieren cadena de razonamiento antes de responder, con la posibilidad de desactivarlo para respuestas directas de baja latencia.

## Benchmarks y rendimiento

El autor publica mediciones de calidad de cuantización frente al modelo BF16 de referencia (perplejidad 21,52 en WikiText-2 test, 40 bloques de 512 tokens). La perplejidad sobre texto crudo de Wikipedia tiene un margen de error de aproximadamente ±0,8 y apenas varía entre archivos, por lo que la métrica relevante es la divergencia KL (KLD, menor es mejor) y la coincidencia de siguiente token con BF16 (mayor es mejor).

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX | 34,2 GB | 21,711 | 0,0192 | 94,91 % | 8 bits |
| Q6_K_ROCMFPX (Q6_0_ROCMFPX) | 27,3 GB | 21,848 | 0,0220 | 93,83 % | Recomendada, casi tan fiel como 8 bits |
| Q4_0_ROCMFP4_STRIX_O8 | 18,6 GB | 21,397 | 0,1114 | 86,56 % | 4 bits con capa de salida en 8 bits |
| Q4_0_ROCMFP4_FAST | 17,6 GB | 22,247 | 0,1822 | 79,61 % | 4 bits, una escala por bloque, prioridad a velocidad |
| Referencia: Q4_K_M estándar de llama.cpp | ~20 GB | no disponible | 0,0716 | 89,97 % | Claramente más fiel que ambas ROCmFP4 |

Mediciones adicionales no publicadas en la tabla, citadas en la model card: Q4_0_ROCMFP4_STRIX sin salida a 8 bits (KLD 0,1744), FAST con salida a 8 bits (0,1169), STRIX con atención y salida a 8 bits (~22 GB, 0,0824) y Q3_0_ROCMFPX (0,2193). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 34,2 GB (Q8), 27,3 GB (Q6, recomendada), 18,6 GB (Q4 STRIX_O8) y 17,6 GB (Q4 FAST), más el margen para caché KV según la longitud de contexto.
- GPU recomendadas: el autor apunta a Strix Halo (128 GB unificados) o GPUs de 32 GB o más para la Q6; el ejemplo de compilación HIP usa `gfx1151` (Strix Halo) y menciona `gfx1100` (RX 7900). No se detallan modelos concretos de NVIDIA para esta cuantización.
- Cabe en GPU de consumo: sí, las variantes de 4 bits (17,6-18,6 GB) caben en GPUs de 24 GB; la Q6 requiere 32 GB o memoria unificada.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`. llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Ejemplo de ejecución: `llama-server -m Nanbeige4.3-33B-Q6_K_ROCMFPX.gguf -ngl 999 -fa on --jinja -c 32768 --temp 0.6 --top-p 0.95`.
- Latencia y throughput: no disponibles; el autor indica que los archivos no se han probado en hardware AMD real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-ROCmFPX Q6 (esta ficha) | 33B denso | Hasta 512K (base) | KLD 0,0220; same top 93,83 % (27,3 GB) | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| Nanbeige4.3-33B Q4_K_M estándar | 33B denso | Hasta 512K (base) | KLD 0,0716; same top 89,97 % (~20 GB) | Apache-2.0 | GGUF estándar, compatible con llama.cpp |
| Nanbeige4.3-33B BF16 (base) | 33B denso | Hasta 512K | Referencia, PPL 21,52 (~66 GB) | Apache-2.0 | Safetensors/GGUF BF16 |
| Nanbeige4.3-33B-ROCmFPX Q4 FAST | 33B denso | Hasta 512K (base) | KLD 0,1822; same top 79,61 % (17,6 GB) | Apache-2.0 | GGUF ROCmFPX, requiere fork |

La comparación con modelos de otros fabricantes de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los archivos se eliminarán en una o dos semanas según el aviso del 13 de diciembre de 2026; el repositorio y el README permanecerán como documentación. Hay que descargar los pesos antes de esa fecha.
- Los archivos no se han probado en hardware AMD real; los resultados en GPU AMD pueden diferir ligeramente de las mediciones publicadas.
- Requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Las variantes ROCmFP4 de 4 bits son menos fieles al BF16 que un Q4_K_M estándar de llama.cpp (KLD 0,1114 y 0,1822 frente a 0,0716), por lo que el autor recomienda Q6 o, si se necesita menos de 20 GB, un Q4_K_M estándar.
- El archivo etiquetado Q6_K_ROCMFPX usa en realidad el tipo Q6_0_ROCMFPX del fork, no un Q6_K estándar de llama.cpp.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La perplejidad sobre texto crudo de Wikipedia es alta para un modelo ajustado para chat y tiene un margen de error de ±0,8, por lo que no sirve para discriminar entre cuantizaciones.
- No es una publicación oficial de Nanbeige; el crédito del modelo corresponde a sus autores.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son inherentes a un modelo de lenguaje de este tipo y deben evaluarse antes de usarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Nanbeige4.3-33B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Fork ROCmFPX (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Modelo citado en el aviso del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
