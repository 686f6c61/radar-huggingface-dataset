# mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`. El nombre indica un modelo derivado de la familia Qwen4 con arquitectura MoE (35B de parametros totales y aproximadamente 3B activos) y una variante "uncensored" con ajuste adicional denominado "lucid2-v2". La model card del repositorio es practicamente un volcado de metadatos de la herramienta de cuantizacion y no incluye informacion tecnica narrativa, benchmarks ni detalles de entrenamiento.

El valor de este repositorio es practico: ofrece el modelo en multiples niveles de cuantizacion (desde IQ1_S e IQ2_XXS hasta Q6_K) para ejecucion local en llama.cpp y derivados. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la licencia, los idiomas y el pipeline no estan declarados. Al tratarse de una derivacion "uncensored" sin ficha tecnica del autor, la evaluacion en produccion exige auditar el comportamiento y los aspectos legales antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de la familia Qwen4 (segun el identificador del modelo; no confirmada en la model card) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | ~3B (segun el identificador "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/pesos ponderados) |
| Versión de cuantizacion | quantize_version 2; output_tensor_quantised 1; convert_type hf |

## Arquitectura y entrenamiento

Segun el identificador, el modelo sigue una arquitectura Mixture of Experts (MoE) de 35B parametros totales con ~3B activos por token. Los metadatos de la model card unicamente confirman que las cuantizaciones se han generado con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf) usando pesos ponderados e imatrix, a partir del modelo `electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`.

No hay informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni si se aplicaron tecnicas como RLHF, DPO o ajuste fino adicional en la variante "lucid2-v2". Tampoco se documentan innovaciones especificas de atencion o decodificacion. El sufijo "uncensored" indica que el ajuste elimina o reduce los filtros de rechazo del modelo original, sin que se detalle la metodologia.

## Capacidades

- Generacion de texto en base a la arquitectura Qwen4 original, aunque no hay evaluacion publicada en la model card.
- Razonamiento y codigo: presumibles por la familia Qwen, sin datos verificables en el repositorio.
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Vision y audio: no disponible.
- Comportamiento "uncensored": sin filtros de rechazo segun la denominacion del autor, sin detalles tecnicos.

## Casos de uso

- Ejecucion local de un modelo MoE de 35B en hardware de consumo: las cuantizaciones IQ4_XS, Q4_K_M o Q3_K_M permiten desplegar el modelo en GPUs de 16-24 GB de VRAM, aprovechando que solo ~3B parametros estan activos por token.
- Experimentacion en investigacion sobre alineamiento: el ajuste "uncensored" permite estudiar diferencias de comportamiento entre el modelo base y la variante sin filtros, siempre que el uso cumpla la politica de la institucion.
- Generacion de codigo en local: si el modelo hereda las capacidades de Qwen4, puede integrarse en entornos de desarrollo sin conexion para autocompletado y explicacion de codigo.
- Chat multi-turno offline: el formato GGUF y las cuantizaciones Q5_K_M o Q6_K permiten desplegar el modelo en llama.cpp/Ollama para conversaciones privadas sin enviar datos a servicios externos.
- Prototipado de agentes: el modelo puede actuar como backend en frameworks de agentes para pruebas de concepto, aunque no hay confirmacion de soporte de tool calling.
- Evaluacion comparativa de cuantizaciones: este repositorio es util para comparar calidad y velocidad entre los 24 niveles de cuantizacion disponibles (de IQ1_S a Q6_K) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantizaciones IQ1_S/IQ2_XXS (calidad muy degradada), 6-8 GB con Q3_K_M/IQ3_S, 10-12 GB con Q4_K_M, 14-16 GB con Q5_K_M y 18-20 GB con Q6_K. Cifras aproximadas basadas en el tamano de 35B parametros y el tipo de cuantizacion; no confirmadas por el autor.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para cuantizaciones Q4_0, Q4_K_M, Q5_K_M y Q6_K; L4/A10 (24 GB) o L40S/A100 (40-80 GB) para mayor throughput con mayor contexto.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_0, Q4_1, Q4_K_M, IQ4_XS y superiores en GPUs de 12-24 GB; las cuantizaciones Q2/Q3 permiten incluso GPUs de 6-8 GB con calidad inferior.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, y servidores derivados como llama-server o vLLM si soporta GGUF via llamacpp backend.
- Latencia y throughput estimados: no disponibles; al ser un MoE con ~3B activos, se espera una tasa de generacion similar a modelos de 3B densos en cuantizaciones Q4_K_M, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF | 35B (3B activos) | no disponible | no disponible | no disponible | GGUF, 24 cuantizaciones |
| electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2 (modelo fuente) | 35B (3B activos) | no disponible | no disponible | no disponible | safetensors presumible; no confirmado |
| Modelo original Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados para comparar rendimiento, licencia ni contexto entre estas variantes.

## Limitaciones y advertencias

- La model card no contiene informacion sobre licencia, idiomas, contexto ni evaluaciones; el uso comercial requiere verificar la licencia del modelo fuente (`electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`).
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- El ajuste "uncensored" implica ausencia de filtros de rechazo; puede generar contenido sensible, sesgado o inapropiado y no es adecuado para aplicaciones de cara al usuario sin moderacion adicional.
- Riesgo de alucinacion no medido; sin benchmarks publicados no se puede estimar su fiabilidad frente al modelo original.
- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS, IQ2_S) degradan notablemente la calidad y el seguimiento de instrucciones.
- No hay confirmacion de soporte de tool calling, razonamiento multi-paso ni multilinguismo.
- Al ser un repositorio de cuantizaciones derivado, cambios o mejoras del modelo base pueden no estar reflejados.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF
- Modelo fuente: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2
- Herramienta de cuantizacion de mradermacher: https://huggingface.co/mradermacher (perfil del autor)
