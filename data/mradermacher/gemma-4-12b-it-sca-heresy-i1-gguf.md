# mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo base `MuXodious/gemma-4-12B-it-SCA-heresy`, un fine-tuning de la familia Gemma 4 de 12B en su variante instruct. El repositorio no contiene pesos originales ni informacion sobre el proceso de entrenamiento del modelo fuente: se limita a redistribuir versiones cuantizadas con el metodo i1 (imatrix) para su uso en motores de inferencia locales.

El modelo subyacente tiene aproximadamente 11.907 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos densos de ~12B. El repo ocupa 28,5 GB e incluye un amplio abanico de niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por IQ1, IQ2, IQ3, IQ4 y Q5), lo que permite desplegarlo desde GPUs de consumo hasta hardware mas limitado.

Su relevancia practica radica en que facilita ejecutar un modelo de 12B en entornos locales con llama.cpp u Ollama, con opciones de compromiso entre calidad y huella de memoria. No obstante, la ausencia de model card detallada, licencia explicita y datos de evaluacion limita su uso en produccion sin verificacion previa del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; arquitectura transformer densa segun nomenclatura, sin detalle en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion i1 / imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `MuXodious/gemma-4-12B-it-SCA-heresy` en la documentacion proporcionada. Por el nombre y el tamano (11,9B parametros) se trata presumiblemente de un transformer denso derivado de Gemma 4 en variante instruct, pero no se detalla el numero de capas, dimensiones de atencion, tipo de atencion (global/local, sliding window), ni si emplea tecnicas como RoPE o atencion lineal.

Tampoco se documenta el proceso de entrenamiento: no hay datos sobre el numero de tokens, composicion del dataset, uso de RLHF, DPO o tecnicas de alineacion. El sufijo "SCA-heresy" sugiere un fine-tuning comunitario (posiblemente con alguna tecnica o dataset especifico), pero no se aporta ninguna descripcion verificable. Las cuantizaciones i1 se han generado con el metodo imatrix (importance matrix) de llama.cpp, que calibra la cuantizacion usando estadisticas de activaciones para preservar mejor la calidad en niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional en formato instruct (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Gemma 4, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la documentacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Ejecucion local en estaciones de trabajo: usar la cuantizacion Q4_K_M o Q5_K_M con llama.cpp u Ollama para tener un asistente conversacional de 12B en una GPU de consumo de 16-24 GB de VRAM, sin depender de servicios en la nube.
- Prototipado de aplicaciones conversacionales: integrar el GGUF mediante llama-cpp-python o el servidor de llama.cpp para construir chatbots de uso interno con baja latencia y control total del dato.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 variantes, lo que permite medir el impacto de Q2/IQ2 frente a Q5/Q6 en tareas concretas antes de fijar un nivel de despliegue.
- Despliegue en entornos con VRAM limitada: las variantes IQ2_XXS, IQ2_XS o Q2_K permiten ejecutar el modelo en GPUs de 6-8 GB o incluso en CPU con RAM suficiente, a costa de una perdida de calidad no cuantificada en la informacion disponible.
- Fine-tuning posterior o adaptacion: al estar en GGUF, no es adecuado para reentrenamiento directo; sin embargo, sirve como referencia para validar el comportamiento del modelo fuente antes de invertir en adaptaciones LoRA sobre los pesos originales.
- Servicio de inferencia compatible con API: gracias al tag `endpoints_compatible`, puede desplegarse en infraestructuras que exponen una API estilo OpenAI/Hugging Face para pruebas de integracion con aplicaciones cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - IQ1_S / IQ1_M: ~3-4 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~4-5 GB.
  - Q2_K / Q2_K_S: ~4,5-5,5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: ~6-8 GB.
  - IQ4_XS / IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: ~8-10 GB.
  - Q5_K_S / Q5_K_M: ~10-12 GB.
  - Q6_K: ~12-14 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q5; A100 40 GB, H100 o L40S para Q6_K con contexto largo y mayor concurrencia.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2/Q2 en GPUs de 6-8 GB, y con Q4/Q5 en GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con la API de llama.cpp; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF | ~11,9B | no disponible | no disponible | GGUF (multiples quants) | Fine-tuning comunitario de Gemma 4 12B instruct; sin benchmarks publicados |
| Gemma 4 12B it (oficial) | ~12B | no disponible en esta ficha | no disponible | safetensors / GGUF oficiales | Referencia base de la que deriva el modelo; usualmente con model card completa |
| MuXodious/gemma-4-12B-it-SCA-heresy | ~11,9B | no disponible | no disponible | safetensors (presumible) | Modelo fuente del que se generan estas cuantizaciones |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que impide evaluar sesgos y riesgos de alucinacion con rigor.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Antes de cualquier despliegue en produccion es imprescindible verificar la licencia del modelo fuente `MuXodious/gemma-4-12B-it-SCA-heresy` y, en su caso, la de Gemma 4.
- Idiomas no declarados: no hay garantia de calidad multilingue fuera del idioma dominante del fine-tuning.
- Contexto no especificado: no se conoce la ventana maxima soportada, lo que afecta al diseno de aplicaciones con conversaciones largas o documentos extensos.
- Cuantizaciones agresivas (IQ1, IQ2, Q2): pueden degradar notablemente la coherencia y la fidelidad factual; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Modelo derivado de un fine-tuning comunitario ("SCA-heresy"): el comportamiento puede diferir del Gemma 4 oficial en seguridad, rechazo de peticiones daninas y estilo de respuesta.
- Riesgo de alucinacion: inherente a los modelos de ~12B sin datos de evaluacion publicados; se recomienda validacion humana en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF
- Modelo fuente: https://huggingface.co/MuXodious/gemma-4-12B-it-SCA-heresy
