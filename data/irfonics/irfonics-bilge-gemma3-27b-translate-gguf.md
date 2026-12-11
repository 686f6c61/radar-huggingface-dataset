# irfonics/Irfonics-Bilge-gemma3-27B-translate-GGUF

## Resumen

Irfonics-Bilge-gemma3-27B-translate-GGUF es una cuantizacion en formato GGUF del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un modelo especializado en traduccion construido sobre la arquitectura Gemma 3 de Google. Lo publica el usuario irfonics en Hugging Face y esta pensado para su uso con llama.cpp y entornos compatibles con GGUF, lo que facilita el despliegue en hardware modesto mediante cuantizacion. El modelo cubre el par de idiomas turco-ingles-aleman (tr, en, de) y se distribuye con la licencia Gemma.

El modelo base parte de Gemma 3 de 27.000 millones de parametros, una arquitectura transformer densa con atencion multitesta y ventana de contexto larga. La variante Bilge ha sido ajustada especificamente para tareas de traduccion, y esta publicacion ofrece unicamente los pesos cuantizados en GGUF generados con imatrix, sin informacion adicional sobre el proceso de ajuste o los datos utilizados.

La relevancia de esta ficha es limitada por la escasez de documentacion publica: no hay model card detallada, no se han publicado benchmarks y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. Aun asi, se trata de una opcion a considerar para traduccion turco-ingles-aleman en local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma 3) |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | turco (tr), ingles (en), aleman (de) |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 90,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 3, un transformer denso de 27.000 millones de parametros desarrollado por Google. La variante Bilge-gemma3-27b-translate ha sido ajustada por BILGEM-AI para tareas de traduccion, presumiblemente mediante fine-tuning supervisado sobre el modelo base, aunque no se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion de irfonics consiste en la conversion a GGUF con cuantizacion asistida por imatrix, una tecnica que calcula una matriz de importancia para preservar mejor los pesos criticos durante la cuantizacion y reducir la perdida de calidad en comparacion con la cuantizacion uniforme. No se detalla la herramienta exacta de conversion ni los niveles de cuantizacion incluidos en el repositorio.

## Capacidades

- Traduccion entre turco, ingles y aleman en ambas direcciones.
- Generacion de texto conversacional (etiqueta conversational en Hugging Face).
- Uso previsto como pipeline de traduccion automatica.
- Compatibilidad con endpoints y llama.cpp.
- Capacidades de razonamiento y codigo heredadas de Gemma 3: no confirmadas para esta variante ajustada.
- Soporte de tool calling: no disponible.
- Capacidades multimodales: no disponibles en esta variante GGUF (Gemma 3 base es multimodal, pero no se confirma para este ajuste).
- Modo thinking: no disponible.

## Casos de uso

- Traduccion turco-ingles en documentacion tecnica: el modelo puede traducir manuales y articulos manteniendo terminologia especializada, aprovechando el ajuste especifico sobre Gemma 3.
- Localizacion de contenido turco-aleman para mercado editorial: util para editoriales que necesiten versiones en aleman de obras turcas con control de costes al ejecutarse en local.
- Atencion al cliente multilingue en turco e ingles: integrable en pipelines de respuesta automatica con llama.cpp para entornos con requisitos de privacidad.
- Traduccion de correos y comunicaciones internas en empresas con equipos en Turquia, Reino Unido y Alemania: despliegue en servidor propio sin enviar datos a APIs externas.
- Subtitulado y transcripcion: combinado con un modelo ASR, puede traducir transcripciones turcas a ingles o aleman para generar subtitulos.
- Investigacion en traduccion automatica: como baseline cuantizado para comparar calidad frente a otros modelos de traduccion en entornos con recursos limitados.
- Procesamiento por lotes de corpus: al ser GGUF, permite ejecucion en CPU o GPU consumer para traducciones masivas sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 27B en cuantizacion Q4_K_M se estiman en torno a 16-18 GB de VRAM; en Q8 se aproximaria a 28-30 GB; en Q2-Q3 podria caber en 10-12 GB, con perdida notable de calidad.
- GPU recomendadas: A100 40GB o H100 para cuantizaciones altas; RTX 4090 (24 GB) para Q4-Q5; RTX 3090 (24 GB) tambien viable en Q4.
- GPU consumer: si cabe en RTX 4090, RTX 3090 y, con cuantizaciones bajas, en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependeran del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Irfonics-Bilge-gemma3-27B-translate-GGUF | 27B | no disponible | tr, en, de | Gemma | GGUF |
| Gemma 3 27B (base) | 27B | contexto largo (Gemma 3) | multilingue | Gemma | safetensors/GGUF |
| NLLB-200 (Meta) | hasta 54B | 512 tokens | 200 idiomas | CC-BY-NC | safetensors |
| Helsinki-NLP opus-mt | variable (small) | 512 tokens | pares especificos | Apache 2.0 / MIT | safetensors |

La comparativa es aproximada: no hay datos de rendimiento publicados para este modelo que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Ausencia de model card detallada: no se documentan datos de entrenamiento, hiperparametros ni evaluacion.
- Sin benchmarks publicados: imposible validar la calidad de traduccion frente a alternativas.
- Sesgos: heredados de Gemma 3 y del dataset de ajuste de BILGEM-AI, no documentados.
- Riesgo de alucinacion: presente en cualquier modelo generativo; mayor en traduccion de textos muy tecnicos o de baja frecuencia.
- Limitaciones de idioma: solo turco, ingles y aleman; no cubre otras lenguas.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar en produccion.
- Cuantizacion: la conversion a GGUF puede degradar la calidad respecto al modelo original en safetensors, especialmente en niveles bajos.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/irfonics/Irfonics-Bilge-gemma3-27B-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-27b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
