# Jugan1996/Qwen3.8-27B-WarpBit-v6

## Resumen

Qwen3.8-27B-WarpBit-v6 es una cuantificación de solo pesos del modelo denso Qwen/Qwen3.8-27B (aproximadamente 27.000 millones de parámetros, unos 54,0 GiB en BF16) publicada por el usuario Jugan1996 sobre el runtime WarpBit v0.6. El objetivo es reducir la huella de memoria del modelo hasta 8,14 GiB de pesos en GPU (un factor de compresión de 6,63x) mediante una representación de 2,50 bits por peso, sin emplear datos de calibración ni destilación.

La pieza técnica central es el esquema denominado 256-State De Bruijn Dual-Pipeline, que combina una pre-rotación ortogonal F2-Chirp con un pipeline dual residente en 32 KB de memoria compartida, y un libro de códigos ligado a una clave de 384 bytes (VaultKey). Con ello se consigue, según el autor, una SQNR ponderada de 13,945 dB y una tasa de decodificación de entre 20,85 y 22,42 tokens por segundo en una única GPU de consumo RTX 3060 de 12 GB bajo vLLM 0.34+.

El modelo está pensado para despliegue en el borde (edge) y para entornos con VRAM limitada, e incluye un componente complementario, WarpInf-F2, que amplía el contexto efectivo más allá de la ventana residente en GPU mediante paginación en NVMe. La licencia del artefacto de pesos es Apache-2.0, mientras que el runtime WarpBit se distribuye bajo AGPL-3.0 con opción de licencia comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B); cuantización WarpBit v0.6 256-State De Bruijn Dual-Pipeline |
| Parametros totales | ~27B (modelo base denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 240.640 tokens residentes en GPU (WarpInf-F2); ampliable a 1M-10M+ tokens mediante paginación en NVMe (Tier-2) |
| Tipos de cuantizacion | 2,50 bits por peso (2,64 b/w efectivo) en el cuerpo del modelo; H4-Chirp en lm_head; embed_tokens en RAM fijada con copia cero |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 / licencia comercial |
| Formato de pesos | Pesos cuantizados propios de WarpBit v0.6 (repo de 16,4 GB); compatible con vLLM 0.34+ con kernels CUDA/ROCm |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27.000 millones de parámetros. La versión WarpBit-v6 no reentrena ni ajusta el modelo: es una compresión 100% data-free y weight-only. En lugar de recurrir a GPTQ, LDLQ u otros métodos dependientes de calibración, aplica una pre-rotación ortogonal F2-Chirp y codifica los pesos con un esquema de 256 estados (De Bruijn) ejecutado mediante un pipeline dual en memoria compartida de 32 KB. El pipeline reparte la carga entre un 62,5% de operaciones LSU en SMEM y un 37,5% de ALU INT32 en paralelo, con 4 hilos por grupo de 128 pesos mediante `__shfl_up_sync`. El autor reporta una SQNR ponderada de 13,945 dB (92,7% del límite de Shannon) y un ancho de banda sostenido del kernel de 225,8 GB/s en una RTX 3060.

Además, el libro de códigos está ligado a una clave de 384 bytes (VaultKey), de modo que una clave incorrecta produce una similitud coseno de aproximadamente 0,013. El componente WarpInf-F2 añade compresión de caché KV a 2 bits (F2-Chirp Max-Lloyd, factor 7,11x) y paginación en NVMe con `os.pread` para sostener contextos de millones de tokens con VRAM constante. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en ARC-Challenge, ARC-Easy y BoolQ).
- Razonamiento matemático de nivel escolar (evaluado en GSM8K).
- Generación y ejecución de código Python (evaluado con una suite de tests unitarios ejecutados realmente).
- Contexto largo: hasta 240.640 tokens residentes en GPU y hasta 1M-10M+ tokens mediante paginación en NVMe con WarpInf-F2.
- Despliegue con vLLM 0.34+ y CUDA Graphs; soporte de ROCm según las etiquetas del repositorio.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Despliegue en GPU de consumo: el modelo cabe en 8,14 GiB de VRAM, por lo que puede ejecutarse en una RTX 3060 de 12 GB con unos 5.802 tokens de caché KV libres, algo inviable con el modelo en BF16 (~54 GiB).
- Asistentes conversacionales multilingües (inglés y chino) en entornos locales o de borde, donde no hay acceso a clústeres multi-GPU.
- Procesamiento de documentos extensos: con WarpInf-F2 se pueden analizar corpus de cientos de miles o millones de tokens manteniendo la VRAM acotada mediante paginación en NVMe.
- Generación de código en estaciones de trabajo: el modelo obtuvo 10/10 en una suite de tests unitarios de Python ejecutados en vivo, lo que lo hace adecuado para asistencia de programación local.
- Resolución de problemas matemáticos de nivel escolar en pipelines educativos o de evaluación automatizada.
- Prototipado e investigación en cuantización extrema: sirve como referencia reproducible para estudiar compresión a 2,5 bits por peso sin calibración.
- Inferencia con requisitos de privacidad: al ejecutarse en hardware local con pesos cifrados mediante VaultKey, es apto para entornos donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

| Benchmark | Resultado | Protocolo |
|---|---|---|
| WikiText-2 Test PPL | 8,1289 | Split oficial `wikitext-2-raw-v1`, 32 x 512 = 16.352 tokens (no estándar) |
| ARC-Challenge | 98,0% (49/50) | Split de test oficial, n = 50 |
| ARC-Easy | 98,0% (49/50) | Split de test oficial, n = 50 |
| BoolQ | 92,0% (46/50) | Split de validación oficial, n = 50 |
| GSM8K | 80,0% (20/25) | Split de test principal oficial, n = 25 |
| Python pass@1 | 100,0% (10/10) | Suite de tests unitarios ejecutados con `exec()` |

Rendimiento medido en una única RTX 3060 de 12 GB con vLLM 0.34+ y CUDA Graphs:

| Metrica | Resultado |
|---|---|
| Huella de pesos en GPU | 8,14 GiB |
| Decodificación B=1 (código Python, 256 tokens) | 22,42 tok/s |
| Decodificación B=1 (ciencia en chino, 128 tokens) | 20,85 tok/s |
| Arranque de vLLM + captura de grafos | 11,39 s |
| Ancho de banda del kernel (64 capas) | 225,8 GB/s |
| Escaneo de 1M tokens en GPU | 0,506 ms |
| Recuperación NIAH a 1M | 5/5 |

Advertencia: las muestras de evaluación son muy pequeñas (n = 25 a 50), por lo que los porcentajes tienen una incertidumbre estadística elevada. La perplejidad de WikiText-2 se calculó con una ventana de contexto de 512 tokens, un protocolo no estándar que no es directamente comparable con resultados publicados con ventanas más largas.

## Requisitos de hardware

- VRAM estimada: 8,14 GiB para los pesos cuantizados, más aproximadamente 0,65 GiB para el lm_head en H4-Chirp y 0,19 GiB de sobrecarga de grafos CUDA; los embed_tokens residen en RAM fijada con copia cero.
- GPU recomendada: NVIDIA RTX 3060 de 12 GB (configuración de referencia del autor); cualquier GPU con 12 GB o más de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores.
- Opciones de despliegue: vLLM 0.34+ con CUDA Graphs; soporte de ROCm según las etiquetas del repositorio. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,85-22,42 tokens por segundo en decodificación B=1 sobre RTX 3060; arranque completo en 11,39 s.
- Contexto extendido: WarpInf-F2 permite hasta 240.640 tokens en GPU y deriva el exceso a NVMe mediante `os.pread`, con VRAM constante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella en GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-WarpBit-v6 | ~27B (denso) | 240K GPU + 1M-10M+ NVMe | 8,14 GiB | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Qwen/Qwen3.8-27B (BF16) | ~27B (denso) | No disponible | ~54,0 GiB | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de 2-4 bits del mismo base | ~27B (denso) | Depende del runtime | No disponible | Apache-2.0 | No disponible |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Las evaluaciones se realizaron con muestras muy pequeñas (n = 25 a 50), lo que limita la fiabilidad estadística de los resultados.
- La perplejidad de WikiText-2 se midió con contexto de 512 tokens, un protocolo no estándar no comparable con cifras publicadas habitualmente.
- La cuantización a 2,5 bits por peso introduce pérdida de precisión (SQNR de 13,945 dB); no se han publicado evaluaciones exhaustivas en tareas de razonamiento complejo o generación creativa.
- El modelo solo declara soporte para inglés y chino; el rendimiento en castellano no está evaluado.
- Los pesos están ligados a una clave VaultKey de 384 bytes; una clave incorrecta degrada la salida (similitud coseno de aproximadamente 0,013), lo que exige gestionar la clave en producción.
- El runtime WarpBit se distribuye bajo AGPL-3.0; el uso comercial puede requerir una licencia comercial adicional de Lishu-Technologies.
- La compatibilidad de despliegue está documentada únicamente para vLLM 0.34+; no hay soporte conocido para llama.cpp, Ollama o TGI.
- El contexto extendido más allá de 240.640 tokens depende de NVMe y del componente WarpInf-F2, con la latencia adicional que ello implica.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- El repositorio tiene pocas descargas (205) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-27B-WarpBit-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Resultados de telemetría (Raw JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen3.8-27B-WarpBit-v6
