# mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF

## Resumen

Repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun, un derivado afinado de la familia Gemma 4 en su variante E4B instruction-tuned. El modelo base pertenece a la arquitectura Gemma de Google, y esta version concreta ha sido sometida a un ajuste fino adicional (las siglas SDFT, Heretic y RP en el nombre apuntan a tecnicas de fine-tuning y a un enfoque orientado a roleplay y conversacion) antes de su conversion a formato GGUF.

El interes practico de este repositorio es que ofrece los pesos pre-cuantizados en una bateria amplia de niveles de precision (desde Q2_K hasta Q8_0 y F16), lo que permite desplegar el modelo en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de repetir el proceso de cuantizacion. El repositorio, sin embargo, no incluye model card descriptiva, licencia declarada ni datos de benchmarks, por lo que la evaluacion tecnica queda limitada a los metadatos del Hub y a la naturaleza derivada del modelo.

Con 7.463.013.674 parametros totales segun los metadatos del Hub y un tamano de repositorio de 76.4 GB (suma de todos los ficheros de cuantizacion), el modelo se situa en la gama de 7-8B, adecuada para inferencia en GPU de consumo con cuantizaciones de 4 bits y superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B; detalles exactos no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado desde pesos HF, convert_type: hf) |
| Versión de cuantizacion | quantize_version: 2 (output_tensor_quantised: 1) |
| Repositorio origen | Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun |
| Tamano del repositorio | 76.4 GB |

## Arquitectura y entrenamiento

El modelo deriva de la arquitectura Gemma 4 de Google en su variante E4B instruction-tuned, segun se desprende del nombre del repositorio. Sobre esa base, el autor Amyclas aplico un ajuste fino adicional identificable por el sufijo SDFT_Heretic_RP-ApostateRerun, orientado presumiblemente a mejorar el comportamiento conversacional y de roleplay. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO en el proceso.

La contribucion especifica de este repositorio de mradermacher es exclusivamente la cuantizacion: la model card indica que se trata de quants estaticos generados con quantize_version 2 y output_tensor_quantised 1, cubriendo desde Q2_K hasta F16. No se ha saltado la proyeccion multimodal (skip_mmproj esta vacio), lo que sugiere que el proceso de conversion ha tratado los tensores multimodales de forma estandar, aunque no se confirma si el modelo conserva capacidades de vision.

## Capacidades

- Generacion de texto conversacional multi-turno, segun los tags del Hub (conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servirlo como API.
- Ajuste fino orientado a roleplay y conversacion (inferido del nombre del modelo).
- Capacidades de codigo, matematicas y razonamiento: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilinguismo: no disponible.
- Capacidades multimodales (vision, audio): no confirmadas; el repositorio no incluye informacion al respecto.

## Casos de uso

- Roleplay y personajes conversacionales: el ajuste fino RP del modelo base lo hace adecuado para chatbots de personajes en aplicaciones de entretenimiento o narrativa interactiva, desplegables en local con cuantizaciones Q4_K_M o Q5_K_M.
- Asistentes conversacionales locales en escritorio: con los pesos GGUF de 4-5 bits se puede ejecutar en GPUs de consumo mediante llama.cpp u Ollama, ofreciendo una alternativa privada sin dependencia de la nube.
- Prototipado rapido de aplicaciones de chat: la compatibilidad con endpoints permite exponer el modelo como servicio HTTP y conectarlo a frontends de conversacion sin infraestructura adicional.
- Evaluacion comparativa de tecnicas de fine-tuning: el nombre del modelo (SDFT, Heretic, ApostateRerun) sugiere que forma parte de una experimentacion sobre metodos de ajuste; los distintos niveles de cuantizacion permiten medir la degradacion por precision.
- Investigacion sobre cuantizacion: la bateria de 12 niveles de cuantizacion permite estudiar el impacto de la precision en el comportamiento conversacional de un modelo afinado para roleplay.
- Integracion en pipelines de generacion de narrativa o contenido creativo: el modelo puede servir como motor de generacion en herramientas de escritura asistida o generacion de dialogos, siempre que se validen previamente sus caracteristicas de seguridad y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7.46B parametros):
  - F16: aproximadamente 15 GB (solo pesos; sumar overhead de contexto y KV cache).
  - Q8_0: aproximadamente 8 GB.
  - Q6_K: aproximadamente 6-7 GB.
  - Q5_K_M: aproximadamente 5,5-6 GB.
  - Q4_K_M: aproximadamente 4,5-5 GB.
  - Q3_K_M: aproximadamente 3,5-4 GB.
  - Q2_K: aproximadamente 2,5-3 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, RTX 4080 para cuantizaciones Q4-Q8 con margen amplio; A100 o H100 para despliegues de mayor concurrencia o precision F16.
- Cabe en GPU de consumo: si, desde tarjetas con 6-8 GB de VRAM usando Q4_K_M o inferiores (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF en general. No se confirma soporte de vLLM (que normalmente requiere pesos en safetensors).
- Latencia y throughput estimados: no disponibles. Dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF | 7.46B | no disponible | no disponible | GGUF | Fine-tune RP sobre Gemma 4 E4B; 12 niveles de cuantizacion |
| Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun | no disponible | no disponible | no disponible | HF (safetensors) | Repositorio origen sin cuantizar |
| Otros Gemma 4 E4B it en GGUF | ~7-8B | no disponible | no disponible | GGUF | Modelos de la misma familia sin ajuste RP; comparacion de rendimiento no disponible |
| Llama 3.1 8B Instruct (GGUF) | 8B | 128K (segun modelo oficial) | Llama 3.1 Community License | GGUF | Alternativa generalista de tamano comparable; no disponible en la informacion proporcionada para comparar rendimiento |

La comparativa detallada de rendimiento no es posible con la informacion disponible, dado que el repositorio no publica benchmarks ni datos de evaluacion.

## Limitaciones y advertencias

- La model card no declara licencia; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base Gemma 4 y del repositorio origen (Amyclas), ya que las condiciones de uso de Gemma suelen incluir restricciones y obligaciones especificas.
- No hay informacion sobre sesgos; los modelos de la familia Gemma pueden heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion inherente a modelos de 7-8B, especialmente en tareas de razonamiento complejo o hechos verificables; no hay evaluaciones publicadas que lo cuantifiquen.
- Se desconoce la longitud de contexto soportada; el despliegue con contextos largos debe validarse empiricamente antes de llevarlo a produccion.
- El ajuste fino orientado a roleplay (RP) puede degradar el comportamiento instructivo general y la adherencia a instrucciones tecnicas o de seguridad; se recomienda evaluacion previa en el dominio de uso objetivo.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del modelo; para uso en produccion se recomienda Q4_K_M o superior.
- El repositorio es una cuantizacion de terceros (mradermacher) sin model card descriptiva; no hay garantia de que los pesos convertidos reproduzcan fielmente el comportamiento del modelo original.
- Al tratarse de un fine-tune con nombres como Heretic y ApostateRerun, se desconoce si se han aplicado tecnicas de ablacion de salvaguardas ("uncensoring"); esto puede suponer riesgos de generacion de contenido inapropiado y debe considerarse antes del despliegue en aplicaciones de cara al publico.
- No se confirma soporte de tool calling, agentes ni capacidades multimodales; cualquier integracion que dependa de estas funciones requiere verificacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF
- Repositorio origen (modelo sin cuantizar): https://huggingface.co/Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
