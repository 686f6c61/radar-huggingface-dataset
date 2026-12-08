# mradermacher/Gleam-30B-Heretic-v2-pruned-i1-GGUF

## Resumen

Gleam-30B-Heretic-v2-pruned-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Gleam-30B-Heretic-v2-pruned, publicado por el usuario meepen en Hugging Face. El modelo subyacente cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones), lo que lo situa en la categoria de modelos de talla media-grande orientados a uso conversacional. La model card del repositorio es extremadamente escueta y no aporta informacion sobre arquitectura, datos de entrenamiento ni licencia.

El interes de esta publicacion reside en el formato: se distribuyen cuantizaciones GGUF con tecnicas de imatrix (importance matrix) y pesos ponderados, lo que permite ejecutar un modelo de casi 28 mil millones de parametros en hardware de consumo mediante llama.cpp y derivados. El nombre "Heretic" y el sufijo "pruned" sugieren un proceso de ajuste o recorte respecto a un modelo original, pero el autor no documenta dicho proceso.

La relevancia es practica: para desarrolladores que quieran desplegar un modelo conversacional de ~28B en local con cuantizaciones agresivas (desde Q2_K hasta Q6_K), este repositorio ofrece 24 variantes de cuantizacion en un unico paquete de 23,5 GB. La ausencia de documentacion tecnica, licencia explicita y benchmarks limita seriamente su uso en produccion sin una evaluacion previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small-IQ4_NL), Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 23,5 GB |
| Metodo de cuantizacion | imatrix / weighted quants |
| Compatibilidad | endpoints_compatible, conversational |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "Gleam-30B" sugiere un transformer denso de aproximadamente 30 mil millones de parametros, y el recuento real de safetensors (27,85 mil millones) es coherente con esa denominacion comercial. No obstante, no se confirma si emplea atencion completa, atencion lineal, mezcla de expertos (MoE) u otra variante, ni se detalla la longitud de contexto nativa.

Respecto al entrenamiento, la model card no aporta datos sobre numero de tokens, composicion del dataset, fases de RLHF/DPO ni tecnicas de alineacion. El sufijo "Heretic" podria indicar un ajuste de tipo abliteration o eliminacion de capas de rechazo (practica comun en la comunidad para producir variantes sin censura), y "pruned" sugiere un recorte de capas o cabezas, pero ninguna de estas hipotesis esta confirmada por el autor. La unica innovacion tecnica documentada es el uso de imatrix para las cuantizaciones, que mejora la fidelidad de los pesos cuantizados respecto a la cuantizacion estandar.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno.
- Cuantizaciones de alta fidelidad: el uso de imatrix permite preservar mejor la calidad en cuantizaciones bajas (Q2, Q3).
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el estandar de Hugging Face.
- Capacidades especificas (codigo, matematicas, vision, tool calling, agentes): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking o razonamiento extendido: no disponible.

## Casos de uso

- Despliegue local de un chatbot conversacional: con cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en una GPU de consumo de 24 GB (RTX 3090/4090) mediante llama.cpp u Ollama, ofreciendo un asistente privado sin dependencia de APIs externas.
- Prototipado de aplicaciones de dialogo: el tag "endpoints_compatible" permite montar un servidor compatible con la API de Hugging Face y probar integraciones de frontend antes de migrar a un modelo mayor o a un servicio en la nube.
- Evaluacion comparativa de cuantizaciones: al incluir 24 variantes en un mismo repositorio, es util para medir el impacto de la cuantizacion (de Q2_K a Q6_K) en la calidad de las respuestas sobre una misma tarea.
- Investigacion sobre modelos "abliterated" o "pruned": si el modelo base efectivamente elimina capas de rechazo, sirve como caso de estudio para analizar el comportamiento de modelos sin alineacion de seguridad en entornos controlados.
- Fine-tuning ligero sobre GGUF: mediante tecnicas de LoRA sobre cuantizaciones (por ejemplo, con llama.cpp o Unsloth), se puede adaptar el modelo a dominios especificos partiendo de una base ya cuantizada.
- Generacion de texto en entornos con recursos limitados: las variantes IQ2 e IQ3 permiten ejecutar un modelo de ~28B en GPUs de 8-12 GB, aunque con perdida de calidad que debe validarse por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y longitud de contexto):
  - IQ1_S / IQ1_M: ~6-8 GB
  - Q2_K / IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~8-11 GB
  - Q3_K_S / Q3_K_M / Q3_K_L / IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: ~11-14 GB
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / IQ4_NL: ~15-18 GB
  - Q5_K_S / Q5_K_M: ~18-21 GB
  - Q6_K: ~22-24 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para cuantizaciones altas con contexto largo y mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) para cuantizaciones Q4-Q5; en GPUs de 12-16 GB para Q3; en GPUs de 8 GB solo con cuantizaciones IQ2/IQ3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (soporte GGUF limitado). El tag "endpoints_compatible" sugiere compatibilidad con el endpoint de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gleam-30B-Heretic-v2-pruned-i1-GGUF | ~27,85 B | no disponible | no disponible | GGUF | Hugging Face |
| Modelos de ~30B de la familia Llama (p. ej., Llama 3.x 32B) | ~32 B | 128K (segun version) | Llama Community License | safetensors, GGUF | Hugging Face, Ollama |
| Qwen 2.5 32B | ~32 B | 32K-128K (segun variante) | Apache 2.0 (segun variante) | safetensors, GGUF | Hugging Face, Ollama |
| Mistral Small 24B | ~24 B | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa fiable con estas alternativas.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se puede determinar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el modelo base antes de usarlo en produccion.
- Documentacion tecnica practicamente inexistente: sin arquitectura, contexto, idiomas ni datos de entrenamiento, la evaluacion rigurosa es imposible sin pruebas propias.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no se puede estimar la tasa de error.
- El sufijo "Heretic" sugiere un modelo potencialmente sin capas de rechazo (abliterated), lo que implica riesgo de generar contenido inapropiado o danino sin filtros; requiere moderacion externa en cualquier despliegue publico.
- El sufijo "pruned" indica un recorte respecto al modelo original, con posible perdida de capacidades no documentada.
- Idiomas soportados desconocidos: no se garantiza un rendimiento adecuado en castellano.
- Cuantizaciones muy bajas (IQ1, IQ2) degradan la calidad de forma significativa; no se recomienda su uso en produccion sin validacion por tarea.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-08) en los metadatos: inconsistencia que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gleam-30B-Heretic-v2-pruned-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/meepen/Gleam-30B-Heretic-v2-pruned
