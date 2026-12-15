# mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF

## Resumen

`mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con `imatrix` (quantizacion ponderada) a partir del modelo `italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated`. El modelo base pertenece a la familia Gemma 4 en su variante 26B-A4B, una arquitectura Mixture of Experts con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token (de ahi el sufijo A4B), afinada para instrucciones y posteriormente modificada mediante una tecnica de "abliteration" y un ajuste denominado "Rogue".

El repositorio no aporta model card descriptiva propia: la unica documentacion es un bloque de metadatos de cuantizacion y el enlace al modelo base. El peso total de los parametros registrados en el Hub es de 25.233.142.046 (25,2 B), y el tamano del repositorio es de 90,3 GB, lo que refleja la inclusion de multiples variantes de cuantizacion en un mismo repositorio. Es relevante para desarrolladores que necesitan ejecutar localmente un modelo MoE de gran tamano con cuantizaciones agresivas (hasta IQ1/IQ2) en hardware de consumo o servidores con VRAM limitada, aceptando las contrapartidas de calidad y las incertidumbres legales que introduce el abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.233.142.046 (aprox. 26 B) |
| Parametros activos | aprox. 4 B (indicado por el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, convert_type: hf) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts de la familia Gemma 4, con 26 B de parametros totales y aproximadamente 4 B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. El repositorio es una derivacion de `italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated`, que a su vez parte de la version instruct de Gemma 4 26B-A4B. Sobre ese modelo se aplico una tecnica de abliteration (modificacion de pesos para eliminar direcciones de rechazo) y un ajuste adicional etiquetado como "Rogue".

Las cuantizaciones se han generado con `quantize_version: 2` y `output_tensor_quantised: 1`, empleando matrices de importancia (`imatrix`) para minimizar la perdida de calidad en las cuantizaciones de baja precision (IQ1, IQ2, IQ3). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas especificas mas alla del esquema MoE y del proceso de cuantizacion ponderada.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (heredadas del modelo base, aunque no documentadas en este repositorio).
- Razonamiento y resolucion de problemas de varios pasos, con modo de pensamiento si el modelo base lo soporta (no confirmado en la informacion disponible).
- Generacion y comprension de codigo, matematicas y tareas tecnicas, segun las capacidades de la familia Gemma 4.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en el repositorio).
- Capacidad de ejecucion en CPU y GPU mediante el formato GGUF y llama.cpp.
- Multiples niveles de cuantizacion para ajustar el equilibrio entre calidad y requisitos de memoria.
- Comportamiento "abliterated": reduccion de rechazos en respuestas, lo que amplia el rango de prompts aceptados pero con riesgos de seguridad.

## Casos de uso

- Inferencia local en estaciones de trabajo: las variantes Q4_K_M o Q5_K_M permiten ejecutar un MoE de 26 B con unos 4 B activos en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) usando llama.cpp u Ollama, con throughput superior al de un modelo denso equivalente.
- Servidores con VRAM limitada: las cuantizaciones IQ2/IQ3 permiten desplegar el modelo en GPUs de 12-16 GB o incluso en configuraciones CPU+GPU, a costa de una perdida notable de calidad.
- Asistentes conversacionales sin filtros estrictos: el proceso de abliteration reduce los rechazos del modelo, lo que puede interesar en entornos de investigacion sobre seguridad y alineamiento, o en aplicaciones donde se requiere respuesta directa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que facilita estudios empiricos sobre el impacto de IQ1/IQ2/IQ3/IQ4/IQ5/IQ6 en tareas de razonamiento y codigo.
- Prototipado de agentes con tool calling: si el modelo base conserva las capacidades de function calling de Gemma 4, puede integrarse en pipelines de agentes mediante servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere esta compatibilidad).
- Generacion de codigo en entornos offline: al ejecutarse en local con GGUF, el modelo es adecuado para entornos con requisitos de privacidad o sin acceso a internet, siempre que se valide la calidad de la cuantizacion elegida.
- Investigacion sobre modelos MoE cuantizados: permite estudiar el comportamiento de un MoE con 4 B activos bajo cuantizaciones extremas y su efecto en latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, aproximada por el tamano del modelo):
  - Q6_K: aproximadamente 21-22 GB.
  - Q5_K_M: aproximadamente 18-19 GB.
  - Q4_K_M: aproximadamente 15-16 GB.
  - Q3_K_M: aproximadamente 12-13 GB.
  - IQ2_M / Q2_K: aproximadamente 9-11 GB.
  - IQ1_S / IQ1_M: aproximadamente 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas; RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; RTX 4080/4070 Ti (16 GB) para Q3_K_M; GPUs de 12 GB o configuraciones CPU+GPU para IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o menores; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles con la API de OpenAI (el tag `endpoints_compatible` lo indica); vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un MoE con unos 4 B activos, el throughput por token deberia acercarse al de un modelo denso de 4-7 B, pero no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF | 25,2 B totales / ~4 B activos | no disponible | no disponible | GGUF (24 cuantizaciones) | Derivado abliterated de Gemma 4 26B-A4B |
| italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated | ~26 B totales / ~4 B activos | no disponible | no disponible | safetensors (base) | Modelo fuente del que se generan los GGUF |
| Gemma 4 26B-A4B-it (original) | ~26 B totales / ~4 B activos | no disponible | Gemma Terms of Use (segun familia Gemma) | safetensors | Version oficial sin abliteration |
| Qwen3-30B-A3B (referencia MoE similar) | ~30 B totales / ~3 B activos | no disponible | Apache 2.0 (segun Qwen) | safetensors, GGUF | Alternativa MoE de tamano comparable |

La comparativa se limita a modelos de la misma categoria (MoE de 25-30 B con 3-4 B activos). No hay datos de benchmarks en la informacion disponible para comparar rendimiento real.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; el modelo base Gemma suele estar sujeto a los Gemma Terms of Use, pero debe verificarse antes de cualquier uso comercial.
- El proceso de abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas daninas, sesgadas o inapropiadas; no es recomendable en produccion orientada al publico sin capas adicionales de moderacion.
- El ajuste "Rogue" no esta documentado, por lo que se desconoce su impacto en la calidad, la seguridad y la fidelidad del modelo.
- Las cuantizaciones IQ1 e IQ2 degradan significativamente la calidad; no se recomiendan para tareas de razonamiento o codigo en produccion.
- No hay informacion sobre la longitud de contexto soportada ni sobre los idiomas cubiertos; debe validarse empiricamente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por cuantizaciones agresivas.
- El repositorio no incluye model card descriptiva ni resultados de evaluacion; la reproducibilidad y el soporte son limitados.
- El tag `endpoints_compatible` sugiere compatibilidad con la API de OpenAI, pero no se documenta que servidor ni que version de llama.cpp la implementa.
- El tamano del repositorio (90,3 GB) implica descargar todas las cuantizaciones si se clona completo; conviene descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated
