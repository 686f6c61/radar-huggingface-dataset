# mradermacher/ngo-nepali-dococr-4b-GGUF

## Resumen

El modelo ngo-nepali-dococr-4b es un modelo de visión-lenguaje de 4.022 millones de parámetros, desarrollado por nepalgetonline, especializado en OCR y extracción de información clave de documentos en nepalí (escritura devanagari). Está construido sobre la arquitectura Qwen3-VL y se ha ajustado mediante LoRA para tareas de document AI, incluyendo facturas, documentos del IRD (Inland Revenue Department) y gestión del VAT nepalí. La versión aquí descrita es la cuantización GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo.

El modelo resuelve un problema concreto y poco cubierto: la digitalización y extracción estructurada de información de documentos administrativos y fiscales en nepalí, un idioma con escasa representación en los modelos multimodales generalistas. Al estar basado en Qwen3-VL, hereda capacidades de razonamiento visual y comprensión de documentos, pero el ajuste LoRA lo especializa en el dominio fiscal nepalí.

La relevancia actual radica en que ofrece una alternativa open source (licencia Apache 2.0) para pipelines de automatización documental en el contexto nepalí, con cuantizaciones que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), lo que facilita su despliegue tanto en servidores como en estaciones de trabajo con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con ajuste LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es nepalgetonline/ngo-nepali-dococr-4b, construido sobre la arquitectura Qwen3-VL, un transformer multimodal que procesa entradas de imagen y texto. El ajuste se realizó mediante LoRA (Low-Rank Adaptation), lo que indica que se partió de un checkpoint Qwen3-VL preentrenado y se especializó en tareas de OCR y extracción de información de documentos nepalíes. El modelo incluye un componente multimodal separado (mmproj) que se distribuye en cuantizaciones Q8_0 (0,6 GB) y f16 (0,9 GB).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los tags del modelo indican especialización en dominios concretos: facturas, documentos del IRD, VAT y extracción de información clave (key information extraction), lo que sugiere un dataset de entrenamiento centrado en documentos fiscales y administrativos nepalíes. La cuantización GGUF ha sido realizada por mradermacher con cuantizaciones estáticas (no se han publicado cuantizaciones ponderadas/imatrix en el momento de la ficha).

## Capacidades

- OCR de documentos en nepalí (escritura devanagari) e inglés.
- Extracción de información clave (key information extraction) de facturas y documentos fiscales.
- Comprensión de documentos del IRD (Inland Revenue Department) y gestión de VAT nepalí.
- Procesamiento multimodal: entrada de imagen de documento y salida de texto estructurado.
- Generación de texto conversacional (tag conversational).
- Capacidades multilingües limitadas a nepalí e inglés.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas fiscales nepalíes: el modelo puede procesar imágenes de facturas y extraer campos clave (importes, números de VAT, datos del emisor) para alimentar sistemas de contabilidad, gracias a su especialización en documentos del IRD y VAT.
- Automatización de la declaración de VAT: integrado en un pipeline, el modelo puede leer documentos tributarios y extraer la información necesaria para pre-rellenar formularios de declaración, reduciendo la entrada manual de datos.
- Procesamiento de documentos administrativos en nepalí: digitalización de formularios y documentos oficiales en devanagari, un caso donde los modelos OCR generalistas tienen un rendimiento limitado por la baja representación del idioma.
- Extracción de información clave en archivos históricos: el modelo puede extraer entidades y campos estructurados de documentos escaneados, facilitando la indexación y búsqueda en archivos administrativos.
- Validación de documentos en procesos de auditoría: comparación de datos extraídos de facturas contra registros contables, usando el modelo como primer paso de extracción antes de la validación humana.
- Despliegue en entornos con hardware limitado: gracias a las cuantizaciones GGUF (desde 1,8 GB en Q2_K), el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo, lo que facilita su adopción en pymes nepalíes.
- Integración en aplicaciones de atención al ciudadano: el modelo puede procesar documentos aportados por ciudadanos y extraer la información relevante para tramitar solicitudes administrativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~1,8 GB de pesos + overhead de contexto y mmproj (~0,6 GB en Q8_0).
  - Q4_K_M: ~2,6 GB de pesos + mmproj.
  - Q8_0: ~4,4 GB de pesos + mmproj.
  - f16: ~8,2 GB de pesos + mmproj.
- GPU recomendadas: para cuantizaciones Q4_K_M y superiores, una GPU con 8-12 GB de VRAM es suficiente (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). Para f16, se recomienda 12-16 GB (RTX 4080, RTX 4090, A100).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q2_K a Q8_0) en GPUs con 6-8 GB de VRAM o más.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede desplegarse con transformers, vLLM o TGI, aunque la versión GGUF está pensada para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ngo-nepali-dococr-4b (este) | 4.022 M | no disponible | ne, en | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-VL-3B | ~3.000 M | 32k (típico) | multilingüe | Apache 2.0 | safetensors, GGUF |
| Qwen3-VL-4B (base) | ~4.000 M | no disponible | multilingüe | Apache 2.0 | safetensors, GGUF |
| Donut (OCR generalista) | ~200 M | limitado | multilingüe | MIT | safetensors |

Nota: los datos de Qwen2.5-VL-3B y Donut son orientativos y no provienen de la información proporcionada; se incluyen como referencia de categoría. El modelo destaca frente a alternativas generalistas por su especialización en nepalí y documentos fiscales, pero carece de benchmarks publicados que permitan comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado con documentos fiscales nepalíes, puede tener sesgos hacia ese tipo de documentos y formatos concretos.
- Riesgo de alucinación: como todo modelo generativo, puede inventar campos o valores en la extracción de información; se recomienda validación humana en contextos fiscales.
- Limitaciones de contexto o idioma: solo soporta nepalí e inglés; no se ha especificado la longitud de contexto, lo que limita el procesamiento de documentos muy extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (nepalgetonline/ngo-nepali-dococr-4b) y de Qwen3-VL.
- Caveat para producción: las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar la precisión en OCR de devanagari; se recomienda Q4_K_M o superior para tareas de extracción crítica.
- No se han publicado cuantizaciones ponderadas/imatrix, lo que puede afectar la calidad en cuantizaciones pequeñas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/ngo-nepali-dococr-4b-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-dococr-4b
- Página de descargas del cuantizador: https://hf.tst.eu/model#ngo-nepali-dococr-4b-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
