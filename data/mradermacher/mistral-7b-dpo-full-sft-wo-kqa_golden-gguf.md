# mradermacher/mistral-7b-dpo-full-sft-wo-kqa_golden-GGUF

## Resumen
`mistral-7b-dpo-full-sft-wo-kqa_golden-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo `Minbyul/mistral-7b-dpo-full-sft-wo-kqa_golden`, publicada por el usuario mradermacher. El modelo base es un Mistral-7B de 7.241.732.096 parametros afinado con un pipeline de *alignment-handbook* (SFT completo seguido de DPO) sobre el dataset `HuggingFaceH4/ultrafeedback_binarized`, orientado a alineacion de preferencias en ingles.

Esta ficha cubre principalmente los artefactos GGUF, pensados para inferencia local con llama.cpp, Ollama o servidores compatibles con GGUF. Al tratarse de cuantizaciones *estaticas* (sin imatrix), la ficha documenta los niveles de cuantizacion disponibles y sus tamanos, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), con recomendacion de Q4_K_S/Q4_K_M para un equilibrio calidad/velocidad.

Su relevancia practica reside en que permite ejecutar un modelo afinado con DPO en GPUs de consumo (RTX 3060/4060 en adelante) sin necesidad de infraestructura de datacenter. La licencia apache-2.0 y el soporte `endpoints_compatible` facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF estaticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo generado desde el modelo base en formato transformers) |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Mistral-7B, un transformer decoder-only de ~7,24 mil millones de parametros. Segun las etiquetas de la model card, el afinado se realizo con `alignment-handbook`, `trl` y `dpo`, y la salida se marca como `generated_from_trainer`. El dataset utilizado es `HuggingFaceH4/ultrafeedback_binarized`, un corpus de preferencias binarizadas ampliamente usado para DPO. El identificador del modelo (`dpo-full-sft`) sugiere un pipeline de SFT completo seguido de DPO, aunque no se detallan hiperparametros, numero de pasos ni tokens de entrenamiento.

La publicacion de mradermacher no entrena el modelo: convierte los pesos originales a GGUF y genera cuantizaciones estaticas (quantize_version 2, `output_tensor_quantised: 1`, `convert_type: hf`). No se han generado cuantizaciones con imatrix/pesos ponderados segun indica la propia model card. No hay informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades
- Generacion de texto en ingles.
- Afinado especifico para alineacion con preferencias humanas mediante DPO sobre ultrafeedback, orientado a respuestas mas alineadas.
- Soporte de inferencia via llama.cpp y servidores GGUF (el tag `endpoints_compatible` indica compatibilidad con endpoints).
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- Capacidad multilingue: limitada al ingles segun el campo `language: en`.

## Casos de uso
- **Asistente conversacional local en ingles**: desplegar en un equipo de desarrollo con una RTX 4090 usando Q4_K_M (4,5 GB) para pruebas de chatbots de soporte interno, aprovechando la alineacion DPO para respuestas mas seguidas de instrucciones.
- **Evaluacion de modelos alineados en investigacion**: comparar el efecto del pipeline SFT+DPO frente a variantes base usando llama.cpp con cuantizaciones Q4/Q8 en benchmarks de preferencia.
- **Generacion de texto en entornos sin GPU dedicada**: usar Q2_K (2,8 GB) o Q3_K_S (3,3 GB) en portatiles o CPUs para prototipado rapido de aplicaciones de texto.
- **Integracion en pipelines de CI para evaluacion de calidad**: cuantizacion Q4_K_S (4,2 GB, "fast, recommended") permite ejecutar tests de generacion en runners con GPU modesta.
- **Servidores de inferencia compatibles con GGUF**: usar el artefacto con endpoints compatibles (tag `endpoints_compatible`) o servidores tipo llama.cpp/Ollama para exponer el modelo como servicio interno.
- **Fine-tuning posterior y comparativa de cuantizaciones**: Q8_0 (7,8 GB) o f16 (14,6 GB) sirven como referencia de alta fidelidad para medir la degradacion de las cuantizaciones mas agresivas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia** (segun tamano de fichero GGUF; anadir ~1-2 GB para contexto y overhead):
  - Q2_K: ~2,8 GB de pesos; cabe en GPUs de 6 GB.
  - Q4_K_S / Q4_K_M: ~4,2-4,5 GB; cabe en GPUs de 8 GB (RTX 3060, 4060) con margen.
  - Q6_K: ~6,0 GB; recomendable GPU de 8-10 GB.
  - Q8_0: ~7,8 GB; recomendable GPU de 12 GB o superior.
  - f16: ~14,6 GB; requiere GPU de 16 GB o más (RTX 4080/4090, A100, H100).
- **GPU recomendadas**: RTX 4090 (24 GB) para Q8_0/f16 con holgura; RTX 3080/4070 (10-12 GB) para Q6_K/Q8_0; RTX 3060/4060 (8 GB) para Q4_K_M; A100/H100 para carga concurrente o f16.
- **Despliegue**: llama.cpp, Ollama, y servidores compatibles con GGUF (`endpoints_compatible`). No se menciona soporte directo de vLLM o TGI para estos ficheros GGUF en la informacion proporcionada.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- El repo completo (63,9 GB) contiene todas las cuantizaciones; descargar solo el fichero necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mistral-7b-dpo-full-sft-wo-kqa_golden-GGUF | ~7,24 B | No disponible | GGUF | apache-2.0 | Cuantizaciones estaticas, solo ingles, 297 descargas |
| Modelo base Minbyul/mistral-7b-dpo-full-sft-wo-kqa_golden | ~7,24 B | No disponible | transformers | apache-2.0 | Fuente de las cuantizaciones |
| Otras cuantizaciones GGUF de Mistral-7B afinado (p. ej. TheBloke) | ~7,24 B | No disponible | GGUF | Variable (segun base) | No evaluado en la informacion proporcionada |

Datos de rendimiento comparativo no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles segun la informacion del repo; el uso en castellano no esta garantizado.
- Modelo pequeno (7,24 B) con alta probabilidad de alucinacion en tareas factuales; no apto para produccion sin validacion.
- Cuantizaciones estaticas (sin imatrix): la calidad puede degradarse notablemente en Q2_K y Q3_K_S; la model card marca Q3_K_M como "lower quality".
- No hay datos de entrenamiento detallados (tokens, hiperparametros, epochs) ni evaluaciones de seguridad/red team.
- No se documenta soporte de tool calling, agentes ni contexto largo; no asumir estas capacidades.
- El repo pesa 63,9 GB en total; descargar cuantizaciones individuales para evitar consumo excesivo de disco.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de Mistral antes de productos derivados.
- Solo 297 descargas y 0 likes: comunidad reducida, sin validacion externa de calidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/mistral-7b-dpo-full-sft-wo-kqa_golden-GGUF
- Modelo base: https://huggingface.co/Minbyul/mistral-7b-dpo-full-sft-wo-kqa_golden
- Pagina de descarga del autor: https://hf.tst.eu/model#mistral-7b-dpo-full-sft-wo-kqa_golden-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
