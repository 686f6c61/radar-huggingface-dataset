# esraderey/chispa-arges-40m-python

## Resumen

CHISPA-Arges-40M-python es un modelo de lenguaje diminuto (39.733.120 parámetros) especializado en completado de código Python, desarrollado por el autor independiente esraderey como segundo miembro de la serie CHISPA. Se trata de un artefacto de investigación entrenado desde cero, no de un asistente conversacional: su función es rellenar el hueco entre un prefijo y un sufijo de código (fill-in-the-middle) y aprovechar contexto a nivel de repositorio para resolver dependencias entre módulos.

El modelo emplea la arquitectura Qwen3 (`Qwen3ForCausalLM`) con 20 capas, dimensión oculta de 384, atención GQA de 8 cabezas de consulta y 2 de clave/valor, SwiGLU de 1.024, QK-Norm, RMSNorm, RoPE con theta 100.000, embeddings atados y una ventana de contexto de 4.096 tokens. Incorpora un tokenizador BPE a nivel de byte propio (Arges-BPE-16k) con tokens de control específicos para FIM, separación de archivos y stubs de símbolos.

Su relevancia actual reside en demostrar que un modelo de menos de 40M de parámetros, entrenado con 6.000 millones de tokens en 4,4 horas sobre una H100, puede alcanzar un rendimiento útil en completado de código a nivel de repositorio, con una tasa de compilación del 97,6 % en los cursores evaluados. Está publicado bajo licencia MIT y es compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer decoder-only con GQA, QK-Norm, SwiGLU, RMSNorm y RoPE |
| Parametros totales | 39.733.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el tokenizador es compatible con llama.cpp) |
| Idiomas soportados | código (Python) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension oculta | 384 |
| Capas | 20 |
| Cabezas de atencion | 8 de consulta, 2 de clave/valor (hd 64) |
| Tokenizador | Arges-BPE-16k (BPE a nivel de byte, 16.384 piezas) |
| Cache KV | 10.240 bytes por token en bf16 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Qwen3: 20 capas de dimensión 384, atención con grouped-query attention (8 cabezas de consulta y 2 de clave/valor con dimensión 64), QK-Norm, activación SwiGLU de 1.024, RMSNorm, RoPE con theta 100.000, embeddings atados y contexto de 4.096 tokens. El tokenizador Arges-BPE-16k es un BPE a nivel de byte de 16.384 piezas con la pretokenización de Qwen2, piezas de sangría de 2 a 24 espacios y 8 tokens de control (`<|endoftext|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`, `<|repo_name|>`, `<|file_sep|>` y `<|sym_stub|>`). Según la model card, usa un 4,6 % menos de tokens que el tokenizador de CHISPA-20M sobre el mismo código.

El entrenamiento consumió 6.000 millones de tokens en 22.889 pasos de 262.144 tokens sobre una H100 SXM durante 4,4 horas. Se usó Muon para las matrices y AdamW para los embeddings, con un calendario WSD: calentamiento de 0,15B tokens, tramo estable de 4,65B con ventana de 2.048 (75 % archivos sueltos, 25 % Repo-Packs) y decaimiento de 1,2B con ventana de 4.096 (60 % / 40 %). La atención se enmascaró por documento con FlexAttention y posiciones reiniciadas en cada documento. Se añadió una cabeza auxiliar de predicción multitoken (MTP, t+2) con peso 0,15 que decae a 0, y en la fase de decaimiento la pérdida pondera ×1,35 los identificadores y ×0,25 los comentarios y docstrings. La pérdida final de entrenamiento fue de 1,207 nats por token (entropía cruzada sin ponderar, ventana de 4.096). La cabeza MTP no se incluye en los pesos publicados.

Los datos provienen de `codeparrot/codeparrot-clean`, restringido a repositorios con licencia permisiva (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC) y filtrado para descartar archivos que no parsean con Python 3.12, con más del 65 % de literales, autogenerados, con caracteres de control o con anidamiento patológico: quedaron 2.406.925 archivos de 226.119 repositorios (23,3 mil millones de caracteres). El 3 % de los repositorios (6.958 repositorios, 75.138 archivos) se reservó para evaluación por hash del nombre, la misma partición que CHISPA-20M. Se descontaminó eliminando archivos de entrenamiento cuyo AST coincide con uno retenido y los que coinciden con HumanEval+ o MBPP+ por AST o por fragmentos de 12 palabras. La corriente de archivos sueltos se filtró con `HuggingFaceTB/python-edu-scorer` (umbral 2,0 sobre 5), resultando en 1,75M documentos y 2,54 mil millones de tokens; los Repo-Packs usan todos los archivos sin ese filtro. La mitad de los archivos sueltos van en formato FIM (PSM y SPM a partes iguales, con el 85 % de los huecos alineados a nodos del AST), y los Repo-Packs encadenan los módulos de un repositorio en orden topológico de imports, con dependencias enteras o resumidas a firmas (`<|sym_stub|>`) y el archivo objetivo al final, la mitad de las veces en FIM. No se emplearon datos sintéticos.

## Capacidades

- Completado de código Python con fill-in-the-middle (FIM) en los formatos PSM y SPM.
- Completado a nivel de repositorio: usa contexto de imports, firmas de módulos locales y nombre del repositorio para resolver dependencias entre archivos.
- Generación de código a nivel de línea y de cursor, con alineación a nodos del AST (llamadas, asignaciones, retornos y bloques).
- Manejo de stubs de símbolos (`<|sym_stub|>`) para resumir dependencias enteras a sus firmas.
- Tokenizador con piezas de sangría específicas (2 a 24 espacios), útil para código Python formateado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No es multilingüe: está entrenado exclusivamente sobre código Python.
- No dispone de modo thinking, visión ni audio.
- No sigue instrucciones ni genera funciones a partir de un enunciado en lenguaje natural.

## Casos de uso

- Autocompletado en editores de código: el modelo rellena el hueco entre prefijo y sufijo en el punto del cursor, integrándose en extensiones de editor mediante el formato FIM; su reducido tamaño permite inferencia local con baja latencia.
- Completado de línea en IDE: dado el contexto previo y el sufijo posterior, genera el resto de la línea actual con una tasa de coincidencia exacta del 16,1 % en el benchmark Repo-FIM sin contexto.
- Resolución de dependencias entre módulos: usando el formato de Repo-Packs (nombre del repositorio, separadores de archivo y stubs de símbolos), el modelo puede completar código que invoca funciones definidas en otros archivos del mismo proyecto.
- Generación de stubs y firmas: a partir de un módulo, el modelo puede producir firmas de funciones y clases con anotaciones de tipo, útiles para documentación automática o para alimentar otras herramientas.
- Filtrado y evaluación de código educativo: el modelo puede puntuar la plausibilidad de fragmentos de código Python, sirviendo como señal auxiliar en pipelines de curación de datasets.
- Investigación sobre modelos diminutos: como artefacto de investigación reproducible (entrenamiento de 4,4 horas en una H100), sirve para estudiar el efecto del contexto de repositorio, el FIM y las cabezas MTP en modelos de menos de 40M de parámetros.
- Prototipado de asistentes de código embebidos: al caber en repositorios de 0,1 GB y ser compatible con llama.cpp a través del tokenizador, puede desplegarse en entornos con recursos muy limitados.

## Benchmarks y rendimiento

Los resultados se midieron sobre los 6.958 repositorios retenidos con el protocolo Arges-Eval. La comparación con CHISPA-20M no es controlada: este último tiene la mitad de parámetros, ventana de 1.024 tokens y se entrenó con 521M tokens.

| Métrica | Arges-40M | CHISPA-20M |
|---|---|---|
| Bits por byte (2.000 archivos, 22,9 MB) | 0,443 | 0,590 |
| Cursores: completado exacto (20.000 cursores) | 7,9 % | 0,3 % |
| Cursores: primera línea exacta | 9,0 % | 1,9 % |
| Cursores: el archivo compila con lo generado | 97,6 % | 23,7 % |
| Cursores: nombres fuera de ámbito (entre los que compilan) | 4,3 % | 10,8 % |
| Repo-FIM sin contexto: resto de línea exacto (5.000 llamadas) | 16,1 % | 1,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (39,7M de parámetros, aproximadamente 80 MB de pesos) y en torno a 40 MB en cuantización de 8 bits; la caché KV consume 10.240 bytes por token en bf16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU y en dispositivos de borde.
- Opciones de despliegue: transformers (probado con la versión 5.2), text-generation-inference (el modelo declara compatibilidad con endpoints), llama.cpp (el tokenizador es compatible con la pretokenización de Qwen2) y, previsiblemente, Ollama a través de GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño del modelo sugiere latencias de milisegundos en GPU consumer, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHISPA-Arges-40M-python | 39,7M | 4.096 | Completado Python con FIM y contexto de repositorio | MIT | Hugging Face |
| CHISPA-20M | no disponible (aproximadamente la mitad) | 1.024 | Completado Python con FIM | no disponible | Serie CHISPA |
| Modelos de completado de código de gran tamaño (p. ej., CodeLlama, StarCoder) | miles de millones | 4.096-16.384 | Completado y generación de código multilingüe | licencias variables | Hugging Face |

La comparación directa con modelos de gran tamaño no es equitativa por diferencia de parámetros y datos de entrenamiento; la información disponible solo permite comparar con CHISPA-20M dentro de la misma serie.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un asistente de código: no sigue instrucciones ni genera funciones a partir de un enunciado en lenguaje natural.
- Entrenado exclusivamente sobre código Python; no soporta otros lenguajes de programación.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para archivos o repositorios grandes sin truncar.
- Riesgo de alucinación en identificadores, APIs y nombres de funciones no presentes en el contexto; la tasa de nombres fuera de ámbito entre los archivos que compilan es del 4,3 %.
- La tasa de completado exacto en cursores es del 7,9 %, por lo que la mayoría de las sugerencias no coinciden exactamente con el código de referencia.
- Sesgos potenciales derivados del corpus `codeparrot-clean` y del filtro educativo `python-edu-scorer`, que puede favorecer cierto estilo de código.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y sin soporte del autor.
- No se han publicado datos de cuantización ni de rendimiento en producción; la compatibilidad con llama.cpp se infiere del tokenizador, no está verificada en la model card.
- La cabeza auxiliar MTP del entrenamiento no se incluye en los pesos publicados, por lo que no puede aprovecharse la decodificación especulativa que habilitaría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esraderey/chispa-arges-40m-python
- Repositorio de la serie CHISPA y RFCs: https://github.com/esraderey/chispa
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Filtro educativo: https://huggingface.co/HuggingFaceTB/python-edu-scorer
