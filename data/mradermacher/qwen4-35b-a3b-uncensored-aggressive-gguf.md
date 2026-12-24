# mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una recuantización estática en formato GGUF realizada por el usuario mradermacher a partir del modelo base hletrd/Qwen4-35B-A3B-Uncensored-Aggressive. El repositorio contiene exclusivamente ficheros cuantizados en GGUF (formato consumible por llama.cpp y derivados como Ollama o LM Studio), no los pesos originales en safetensors.

El modelo subyacente se presenta como una variante "uncensored" y "aggressive" de la familia Qwen4, con una arquitectura Mixture-of-Experts de 35B de parámetros totales y 3B activos (A3B), una configuración que reduce el coste de inferencia a los parámetros efectivamente activados por token. Los metadatos del Hub informan de 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con los 35B del nombre, por lo que conviene tratarla con cautela.

Es relevante porque ofrece versiones GGUF estáticas listas para deployments locales y consumer, con el etiquetado conversational y endpoints_compatible, si bien no hay información publicada sobre licencia, idiomas, benchmarks ni detalles de entrenamiento más allá del enlace al modelo padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) inferida del sufijo A3B; estructura interna no disponible |
| Parametros totales | 35B nominales según el nombre; metadatos del Hub: 56.376.690.560 |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas derivadas del original en formato HF/safetensors) |

## Arquitectura y entrenamiento

La model card de este repositorio es meramente técnica y documenta únicamente el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada sobre el modelo padre. No se describe la arquitectura interna, la composición de datos, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Existe una nota no rellenada en la tarjeta para vocabulario, LoRAs, sobreajuste de tipos y otros metadatos del proceso de cuantización.

Por el nombre (Qwen4-35B-A3B) puede inferirse un transformers MoE con 35B totales y 3B activos, similar a diseños ya vistos en la familia Qwen3 de Mixture-of-Experts compactos. El sufijo "Uncensored-Aggressive" sugiere un ajuste fino orientado a eliminar filtros de seguridad y a producir respuestas más directas, pero no hay documentación técnica pública sobre ese ajuste en la información proporcionada.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en el Hub).
- Compatible con endpoints estándar de servidores de inferencia (etiqueta endpoints_compatible).
- Diseño MoE con 3B de parámetros activos que favorece throughput alto en hardware consumer.
- Capacidad potencial de tool calling y razonamiento si el modelo base Qwen4 los soporta: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (no hay lista de idiomas).
- Capacidades de visión, audio o modo "thinking": no disponibles.

## Casos de uso

- Deployment local en estaciones de trabajo con GPU consumer: las versiones Q4_K_M o Q5_K_M permiten ejecutar un MoE de 35B totales con solo 3B activos por token, reduciendo el coste por token frente a un modelo denso equivalente.
- Automatización de chat en entornos sin conexión: el formato GGUF permite servir el modelo desde llama.cpp, Ollama o LM Studio en máquinas sin acceso a APIs externas, útil para prototipado y entornos aislados.
- Backend de aplicaciones conversacionales con requisitos de latencia moderados: la combinación MoE + cuantización Q4/K hace viable responder en time constraints funcionando en una sola RTX 4090 o equivalente.
- Evaluación de modelos "uncensored" para líneas de investigación sobre seguridad y alineamiento: el sufijo Aggressive y Uncensored lo convierte en una muestra útil para comparar comportamientos frente a versiones alineadas, siempre que el uso cumpla la licencia del modelo padre.
- Integración en pipelines de generación de contenido sujetos a menos restricciones editoriales, con las advertencias legales y de responsabilidad oportunas.
- Prototipado de agentes conversacionales con tool calling, si el modelo base hereda esa capacidad (no verificable con la información disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso total del repositorio: 36,7 GB (conjunto de todas las cuantizaciones publicadas).
- Ficheros GGUF individuales estimados por el tamaño del modelo:
  - Q2_K: aprox. 20-24 GB de VRAM/RAM.
  - Q3_K_M / Q3_K_L: aprox. 24-28 GB.
  - Q4_K_S / IQ4_XS: aprox. 28-32 GB.
  - Q4_K_M: aprox. 30-34 GB.
  - Q5_K_M / Q5_K_S: aprox. 34-40 GB.
  - Q6_K: aprox. 40-46 GB.
  - Q8_0: aprox. 48-55 GB.
  - x-f16: aprox. 70 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada/RTX 6000 Pro (48-96 GB) o configuraciones multi-GPU.
- GPU consumer: una RTX 4090 24 GB es insuficiente para cargar el modelo completo sin offload; es viable con Q2_K/Q3_K con descarga a memoria RAM, o con dos GPUs de 24 GB en tándem. En GPUs de 32 GB (RTX 5090) caben cuantizaciones Q4_K_S/IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; cualquier runtime compatible con GGUF. No se menciona vLLM (no soporta GGUF estándar) ni TGI.
- Latencia y throughput: no disponibles. Por la arquitectura MoE (3B activos) se espera mayor throughput que un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive (GGUF) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (mradermacher) |
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive (base) | 35B / 3B activos | no disponible | no disponible | Hugging Face (hletrd) |
| Familia Qwen3 MoE (p. ej. variantes 30B-A3B) | ~30B / 3B activos | 32K+ típico en la familia | Apache 2.0 en versiones oficiales Qwen | Hugging Face (Qwen) |
| Mixtral 8x7B (referencia histórica MoE) | 46,7B / 12,9B activos | 32K | Apache 2.0 | Hugging Face, ampliamente recuantizado |

Comparativa estricta con alternativas equivalentes no disponible: la información pública del repositorio no permite extraer más detalles que el nombre, el enlace al modelo padre y la lista de cuantizaciones.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial libre; verificar la licencia del modelo padre (hletrd/Qwen4-35B-A3B-Uncensored-Aggressive) antes de cualquier deploy.
- La etiqueta "Uncensored-Aggressive" implica una reducción o eliminación de filtros de seguridad; alto riesgo de generar contenido sensible, ofensivo o potencialmente ilegal sin salvaguardas.
- Al ser una recuantización de terceros, la calidad puede degradarse respecto al original en formatos agresivos (Q2_K, Q3_K_S).
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56,37B de parámetros): puede indicar contabilidad de pesos distinta o un error en el nombre; conviene verificarlo antes de asumir el tamaño real.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento no es extrapolable.
- Riesgo elevado de alucinación inherente a cualquier LLM y agravado por el ajuste "Aggressive".
- Contexto máximo e idiomas no documentados: no asumir capacidad multilingüe ni contextos largos sin pruebas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no validado por la comunidad.
- El modelo no incluye vision ni otras modalidades según la información disponible; verificar si el padre las incorpora.
- Los tamaños en GB por cuantización son estimaciones; las cifras exactas deben consultarse en la lista de ficheros del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo padre: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
