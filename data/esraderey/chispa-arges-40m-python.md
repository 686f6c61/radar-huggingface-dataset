# esraderey/chispa-arges-40m-python

## Resumen

CHISPA-Arges-40M-python es un modelo de lenguaje diminuto (39,7 millones de parámetros) especializado en completado de código Python, desarrollado por el autor independiente esraderey como segundo miembro de la serie CHISPA. No es un asistente conversacional ni un generador de código a partir de instrucciones: su única función es rellenar el hueco entre un prefijo y un sufijo de código (fill-in-the-middle), opcionalmente con contexto de repositorio. Se trata, en palabras del propio autor, de un artefacto de investigación.

El modelo emplea la arquitectura Qwen3 (`Qwen3ForCausalLM`) con 384 dimensiones de modelo, 20 capas, atención GQA (8 cabezas de consulta, 2 de clave/valor), QK-Norm, SwiGLU de 1.024, RMSNorm, RoPE con theta 100.000 y embeddings atados. La ventana de contexto es de 4.096 tokens. Se entrenó desde cero sobre 6.000 millones de tokens extraídos de `codeparrot/codeparrot-clean`, filtrando solo repositorios con licencia permisiva.

Su relevancia radica en demostrar hasta dónde puede llegar un modelo de completado de código de tamaño extremadamente reducido cuando se entrena con objetivos específicos (FIM alineado al AST, contexto de repositorio, tokenizador adaptado al código). Con 39,7M de parámetros logra un 7,9 % de completado exacto en cursores y un 97,6 % de archivos que compilan con lo generado, muy por encima de su predecesor CHISPA-20M. Está pensado para experimentación en investigación, no para producción como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer decoder-only con GQA, QK-Norm, SwiGLU, RMSNorm, RoPE theta=100.000, embeddings atados |
| Parametros totales | 39.733.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; tokenizador compatible con llama.cpp, lo que permite cuantización GGUF, aunque no se listan variantes publicadas) |
| Idiomas soportados | código (Python); el campo `language` de la model card indica `code` |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); tokenizador BPE compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 384 dimensiones ocultas y 20 capas. Usa atención de grupo (GQA) con 8 cabezas de consulta y 2 de clave/valor de dimensión 64, con normalización QK-Norm. La MLP es SwiGLU con dimensión intermedia de 1.024, normalización RMSNorm, RoPE con theta 100.000 y embeddings de entrada/salida atados. La caché KV ocupa 10.240 bytes por token en bf16. El tokenizador, denominado Arges-BPE-16k, es un BPE a nivel de byte de 16.384 piezas con la pretokenización de Qwen2, piezas de sangría de 2 a 24 espacios y 8 tokens de control (`<|endoftext|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`, `<|repo_name|>`, `<|file_sep|>`, `<|sym_stub|>`); según el autor usa un 4,6 % menos de tokens que el tokenizador de CHISPA-20M sobre el mismo código.

El entrenamiento consumió 6.000 millones de tokens en 22.889 pasos de 262.144 tokens, en una H100 SXM durante 4,4 horas. Se usó Muon para las matrices y AdamW para los embeddings, con un calendario WSD (calentamiento de 0,15B, tramo estable de 4,65B con ventana de 2.048 y decaimiento de 1,2B con ventana de 4.096). La atención se enmascaró por documento con FlexAttention y posiciones reiniciadas en cada documento. Se añadió una cabeza auxiliar de predicción multitoken (MTP, t+2) con peso 0,15 que decae a cero, y en la fase de decaimiento la pérdida pondera ×1,35 los identificadores y ×0,25 los comentarios y docstrings. Los datos proceden de `codeparrot/codeparrot-clean` filtrado a licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC) y a archivos que parsean con Python 3.12, resultando 2.406.925 archivos de 226.119 repositorios (23,3 mil millones de caracteres). La mitad de los archivos sueltos se formatean en FIM (PSM y SPM a partes iguales, con el 85 % de los huecos alineados a nodos del AST), y los Repo-Packs encadenan módulos en orden topológico de imports con dependencias enteras o resumidas a firmas. Se descontaminó contra HumanEval+ y MBPP+ por AST y por fragmentos de 12 palabras. No se usaron datos sintéticos. La pérdida final de entrenamiento fue de 1,207 nats por token.

## Capacidades

- Completado de código Python mediante fill-in-the-middle (FIM) en los modos PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle).
- Completado con contexto de repositorio: acepta el nombre del repositorio, separadores de archivo y firmas de módulos importados mediante los tokens `<|repo_name|>`, `<|file_sep|>` y `<|sym_stub|>`.
- Completado a nivel de línea y de bloque, con especial énfasis en llamadas, asignaciones, retornos y bloques alineados al AST.
- Generación de identificadores coherentes con el contexto (la pérdida pondera más los identificadores durante el decaimiento).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta instrucciones en lenguaje natural: no es un modelo instruct ni chat.
- No tiene capacidades de visión, audio ni modo thinking.
- Multilingüe solo en el sentido de que procesa código; no se documenta soporte de lenguaje natural más allá de comentarios y docstrings en el código.

## Casos de uso

- Investigación sobre completado de código a pequeña escala: sirve como banco de pruebas controlado para estudiar el efecto del contexto de repositorio y del formato FIM en modelos diminutos, gracias a su bajo coste de entrenamiento (4,4 horas en una H100) y a su partición de evaluación documentada.
- Autocompletado en entornos con recursos muy limitados: al ocupar 0,1 GB en safetensors y tener una caché KV de 10.240 bytes por token, puede ejecutarse en CPU o en GPUs de gama baja para experimentos de autocompletado dentro de editores o notebooks.
- Estudio de tokenizadores específicos de código: el tokenizador Arges-BPE-16k con piezas de sangría y tokens de control permite analizar cómo afecta la tokenización al rendimiento en completado, comparándolo con el de CHISPA-20M.
- Evaluación de técnicas de FIM alineadas al AST: los huecos alineados a nodos del AST (85 % de los casos) permiten investigar la relación entre estructura sintáctica y calidad de completado.
- Reproducción de experimentos de descontaminación: el pipeline de filtrado por AST y por fragmentos de 12 palabras contra HumanEval+ y MBPP+ puede reutilizarse como referencia metodológica.
- Docencia y divulgación: un modelo de 39,7M de parámetros entrenado desde cero con un pipeline documentado de principio a fin es un caso de estudio asequible para explicar arquitecturas transformer, FIM y contexto de repositorio.
- Prototipado de extensiones de editor que necesiten completado de una línea en Python sin depender de servicios externos, aceptando la baja tasa de acierto exacto (7,9 % en cursores) como limitación conocida.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 6.958 repositorios retenidos (protocolo Arges-Eval). El autor advierte que la comparación con CHISPA-20M no es controlada: este último tiene la mitad de parámetros, ventana de 1.024 tokens y se entrenó con 521M tokens.

| Metrica | Arges-40M | CHISPA-20M |
|---|---|---|
| Bits por byte (2.000 archivos, 22,9 MB) | 0,443 | 0,590 |
| Cursores: completado exacto (20.000 cursores) | 7,9 % | 0,3 % |
| Cursores: primera línea exacta | 9,0 % | 1,9 % |
| Cursores: el archivo compila con lo generado | 97,6 % | 23,7 % |
| Cursores: nombres fuera de ámbito (entre los que compilan) | 4,3 % | 10,8 % |
| Repo-FIM sin contexto: resto de línea exacto (5.000 llamadas) | 16,1 % | 1,1 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en bf16 ocupa aproximadamente 80 MB (39,7M parámetros × 2 bytes); en fp32, unos 160 MB. La caché KV añade 10.240 bytes por token en bf16, es decir, unos 42 MB para una ventana completa de 4.096 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. También puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en hardware integrado.
- Opciones de despliegue: transformers (probado con la versión 5.2 según el autor), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` está presente) y llama.cpp gracias a la compatibilidad del tokenizador con la pretokenización de Qwen2; Ollama y vLLM no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles. El tamaño del modelo sugiere latencias muy bajas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| CHISPA-Arges-40M-python | 39,7M | 4.096 | MIT | Completado FIM con contexto de repositorio | Hugging Face (esraderey) |
| CHISPA-20M | ~20M (la mitad, según el autor) | 1.024 | no disponible en la información | Completado FIM, predecesor de la serie | Hugging Face (serie CHISPA) |
| Modelos de completado de código de gran tamano (p. ej. CodeLlama, StarCoder) | miles de millones | 4.096–16.384 | licencias variables | Completado y generación de código | Hugging Face |

La comparación con CHISPA-20M es la única disponible con datos medidos bajo el mismo protocolo, aunque el autor advierte que no es una comparación controlada por las diferencias de tamaño, contexto y tokens de entrenamiento. No se dispone de datos de benchmarks frente a modelos de mayor escala en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente de código: no sigue instrucciones ni genera funciones a partir de un enunciado; solo completa huecos entre prefijo y sufijo.
- Tasa de acierto exacto baja: 7,9 % en completado exacto de cursores y 16,1 % en resto de línea exacto sin contexto de repositorio. No es apto para producción como autocompletado de alta precisión.
- Ventana de contexto limitada a 4.096 tokens, lo que restringe la cantidad de contexto de repositorio que puede aprovecharse.
- Solo Python: el entrenamiento se limita a archivos que parsean con Python 3.12; no se documenta soporte de otros lenguajes.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir identificadores o llamadas inexistentes; el 4,3 % de nombres fuera de ámbito entre los archivos que compilan lo evidencia.
- Sesgos: no se documentan análisis de sesgo; al entrenarse solo con repositorios de licencia permisiva, la distribución de código puede estar sesgada hacia ciertos estilos y proyectos.
- Licencia MIT: permite uso comercial, pero el autor lo describe explícitamente como artefacto de investigación, no como producto.
- La cabeza auxiliar MTP usada en entrenamiento no se incluye en los pesos publicados, por lo que no puede reproducirse la decodificación especulativa que habilitaría.
- Diferencias de logits en la conversión de formato: 7,6e-05 en fp32 y 5,8e-05 al recargar en bf16, según el autor.
- No se publican datos de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta la comparación con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esraderey/chispa-arges-40m-python
- Repositorio de la serie CHISPA (código y RFCs): https://github.com/esraderey/chispa
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Filtro educativo usado: https://huggingface.co/HuggingFaceTB/python-edu-scorer
