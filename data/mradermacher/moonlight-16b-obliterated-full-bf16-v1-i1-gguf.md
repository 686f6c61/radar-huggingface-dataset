# mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo Moonlight-16B-OBLITERATED-Full-BF16-v1, publicada por el usuario mradermacher. Se trata de un modelo conversacional de aproximadamente 15.960 millones de parametros (16B), derivado a su vez del modelo base Moonlight-16B, un modelo MoE desarrollado originalmente por Moonshot AI. La version "OBLITERATED" hace referencia a un proceso de fine-tuning o modificacion no documentado en la informacion disponible, orientado presumiblemente a eliminar restricciones de alineamiento o filtros de seguridad.

El repositorio contiene unicamente pesos cuantizados en GGUF generados con tecnicas de cuantizacion ponderada (imatrix), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El tamano del repositorio es de solo 0,1 GB, lo que sugiere que los archivos se distribuyen de forma externa o que la informacion del repositorio esta incompleta.

La relevancia de esta ficha es limitada desde el punto de vista de la evaluacion tecnica rigurosa: no hay model card sustantiva, no se documentan datos de entrenamiento, benchmarks ni licencia. Se trata de un artefacto derivado de un modelo original sobre el que no se aporta informacion verificable en la fuente consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer MoE, segun el modelo base Moonlight-16B) |
| Parametros totales | 15.960.110.208 (~16B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura concreta en la model card proporcionada. El nombre del modelo base (Moonlight-16B) sugiere que se trata de un transformer con mezcla de expertos (MoE), pero no se confirma en la fuente. El proceso de cuantizacion se realizo con tecnicas ponderadas (weighted/imatrix), lo que tipicamente mejora la calidad de las cuantizaciones de baja precision al calibrar los pesos segun su importancia.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF o DPO. Tampoco se describe el proceso "OBLITERATED" de modificacion del modelo original. Toda esta informacion se considera no disponible.

## Capacidades

- Generacion de texto conversacional (el unico tag funcional declarado es "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que indica que puede servirse mediante infraestructura de inferencia estandar.
- Capacidades adicionales (razonamiento, codigo, matematicas, tool calling, agentes, vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion local con modelos de ~16B en formato GGUF: el modelo puede cargarse en llama.cpp u Ollama para pruebas de generacion de texto en hardware de consumo, aprovechando las cuantizaciones de baja precision (Q2_K, IQ2_M) para reducir requisitos de memoria.
- Investigacion sobre modificaciones de alineamiento: la variante "OBLITERATED" puede interesar a investigadores que estudian el efecto de eliminar capas de seguridad o alineamiento en modelos conversacionales, siempre dentro de marcos eticos y legales.
- Evaluacion comparativa de cuantizaciones: al ofrecerse multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K), permite analizar el impacto de la precision en la calidad de salida.
- Prototipado de chatbots conversacionales: para pruebas internas de conversacion multi-turno en entornos controlados.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2 y IQ2 permiten ejecutar un modelo de ~16B en GPUs con 8-12 GB de VRAM.
- Fine-tuning o adaptacion posterior: los pesos BF16 originales (referenciados en el nombre) podrian servir de base para adaptaciones, aunque este repositorio solo contiene GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (16B parametros):
  - Q2_K / IQ2_M: aproximadamente 5-6 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 9-10 GB.
  - Q6_K: aproximadamente 13-14 GB.
  - BF16 (referencia): aproximadamente 32 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4; RTX 4090 (24 GB) para Q6_K; A100/H100 para precision completa o servicio de alto throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 o inferiores con GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-OBLITERATED (este) | ~16B | no disponible | no disponible | GGUF | Cuantizacion de un derivado no documentado |
| Moonlight-16B (base original) | ~16B (MoE) | no disponible | no disponible | safetensors | Modelo base de Moonshot AI |
| Mistral 7B Instruct (GGUF) | 7B | 32k (tipico) | Apache 2.0 | GGUF | Alternativa consolidada, licencia clara |
| Qwen2.5 14B Instruct (GGUF) | 14B | 32k (tipico) | Apache 2.0 | GGUF | Alternativa con licencia permisiva y benchmarks publicos |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado para contrastar con las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre entrenamiento, datos, sesgos o evaluaciones.
- Licencia no especificada: no se puede determinar si el uso comercial esta permitido. Se recomienda contactar con el autor antes de cualquier uso en produccion.
- El proceso "OBLITERATED" sugiere la eliminacion de filtros de seguridad o alineamiento; esto implica un riesgo elevado de generar contenido inapropiado, toxico o danino, y posibles incumplimientos legales segun jurisdiccion.
- Riesgo de alucinacion: no cuantificado, pero inherente a modelos de este tamano sin evaluacion publicada.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano.
- Repositorio de 0,1 GB: posiblemente los archivos GGUF no estan completamente alojados o la informacion esta incompleta; verificar integridad antes de usar.
- Sin benchmarks: imposible estimar calidad relativa frente a alternativas.
- Uso en produccion desaconsejado sin auditoria previa de seguridad, licencia y calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Modelo de origen referenciado: https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Modelo base original (Moonlight-16B, Moonshot AI): no disponible en la informacion proporcionada.
