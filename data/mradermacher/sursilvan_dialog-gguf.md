# mradermacher/sursilvan_dialog-GGUF

## Resumen

`sursilvan_dialog-GGUF` es una conversión a formato GGUF, realizada por el usuario mradermacher, del modelo `sursilvan_dialog` publicado originalmente por fhgr. Se trata de un modelo conversacional de aproximadamente 12.250 millones de parámetros (12,25 B), orientado a diálogo en romanche sursilvano, una de las variantes del romanche hablada en el cantón suizo de los Grisones. El modelo base está disponible en Hugging Face y esta ficha documenta únicamente la versión cuantizada en GGUF, que ocupa 7,1 GB en el repositorio.

La relevancia de esta publicación es práctica: permite ejecutar un modelo conversacional de tamaño medio en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de GPU de centro de datos. El repositorio incluye múltiples niveles de cuantización (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS), lo que facilita ajustar el equilibrio entre calidad y requisitos de memoria.

La información pública disponible es escasa: no se documentan la arquitectura exacta, la licencia, los idiomas soportados ni resultados de benchmarks. Los datos de parámetros y tamaño del repositorio provienen de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (por el nombre del modelo, orientado a romanche sursilvano) |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversión estática de un modelo en formato Hugging Face) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. Los metadatos de la conversión indican `convert_type: hf`, lo que confirma que el GGUF se generó a partir de un checkpoint en formato Hugging Face (probablemente safetensors), pero no especifican si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida. El recuento de parámetros (12,25 B) es compatible con un transformer denso de tamaño medio, pero no hay confirmación.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. El nombre del modelo (`sursilvan_dialog`) sugiere un ajuste orientado a diálogo conversacional en romanche sursilvano, pero se desconoce si parte de un modelo base multilingüe preentrenado o si se entrenó desde cero. No se han identificado innovaciones técnicas destacables en la información proporcionada.

## Capacidades

- Generación de texto conversacional, orientada a diálogo multi-turno según el nombre del modelo.
- Capacidad multilingüe: no confirmada; el nombre indica foco en romanche sursilvano, pero no se documenta el resto de idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`, lo que indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Asistentes conversacionales en romanche sursilvano: el modelo puede gestionar diálogos multi-turno en esta variante lingüística, un caso de uso poco cubierto por los modelos generalistas y relevante para preservación y digitalización de lenguas minoritarias.
- Aplicaciones educativas para aprendizaje del romanche: integrado en una interfaz de chat, puede servir como tutor conversacional para estudiantes de sursilvano, aprovechando su ajuste específico a diálogo.
- Despliegue local en hardware de consumo: al estar en GGUF con cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en equipos con GPU de gama media o incluso en CPU, facilitando prototipos sin infraestructura cloud.
- Investigación en PLN para lenguas minoritarias: sirve como punto de partida para evaluar el rendimiento de modelos de 12 B en una lengua de bajos recursos y comparar con modelos multilingües generales.
- Generación de contenido y traducción asistida en contextos administrativos o culturales de los Grisones, donde el sursilvano tiene presencia oficial.
- Integración en pipelines de inferencia compatibles con GGUF (llama.cpp, Ollama, text-generation-webui) para pruebas de concepto y demostraciones offline.
- Servido mediante endpoints de Hugging Face para aplicaciones web ligeras que necesiten un chat en sursilvano sin gestionar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización y overhead de contexto):
  - F16: ~24,5 GB de pesos; requiere GPU de 32 GB o más (A100 40 GB, H100, RTX 6000 Ada).
  - Q8_0: ~13 GB; cabe en RTX 4090 (24 GB) o A6000.
  - Q6_K: ~10 GB; cabe en RTX 4090, RTX 3090 o A5000.
  - Q5_K_M: ~8,5 GB; cabe en RTX 4080, RTX 3090 o GPUs de 12 GB con contexto moderado.
  - Q4_K_M: ~7,3 GB; cabe en RTX 4070, RTX 3060 12 GB o similares.
  - Q3_K_M: ~5,8 GB; cabe en GPUs de 8 GB.
  - Q2_K: ~4,5 GB; opción para GPUs de 6-8 GB o CPU con RAM suficiente.
  - IQ4_XS: ~6,5 GB; alternativa de baja pérdida para GPUs de 8 GB.
- GPU recomendadas: A100/H100 para F16; RTX 4090 o A6000 para Q8_0/Q6_K; RTX 3090/4080 para Q5; RTX 3060 12 GB o RTX 4070 para Q4.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M y superiores en GPUs de 8-12 GB; en Q3/Q2 incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio, vLLM (con soporte GGUF experimental), TGI (si se reconvierte a safetensors), endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo es un ajuste conversacional para una lengua minoritaria (romanche sursilvano) de ~12 B de parámetros, una combinación para la que no se han identificado modelos comparables en la información proporcionada. Como referencia general de tamaño, podría compararse con modelos densos de 12-13 B como Llama 2 13B o Mistral NeMo 12B, pero no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sursilvan_dialog (GGUF) | 12,25 B | no disponible | no disponible | Hugging Face (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado o ajustado para una lengua minoritaria, es probable que herede sesgos de los datos disponibles, pero no hay información al respecto.
- Riesgo de alucinación: no evaluado; no se han publicado benchmarks ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el foco en romanche sursilvano implica que el rendimiento en otros idiomas puede ser limitado o desconocido.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar el repositorio del modelo base (`fhgr/sursilvan_dialog`) antes de cualquier uso en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; no hay información sobre la calidad de las cuantizaciones ni sobre el proceso de conversión.
- La conversión GGUF es estática y realizada por un tercero (mradermacher); conviene verificar la fidelidad respecto al modelo original en formato Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sursilvan_dialog-GGUF
- Modelo base original: https://huggingface.co/fhgr/sursilvan_dialog
- Perfil del autor de la conversión: https://huggingface.co/mradermacher
- Perfil del autor del modelo base: https://huggingface.co/fhgr
