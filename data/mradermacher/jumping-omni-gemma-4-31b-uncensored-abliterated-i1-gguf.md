# mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF es una cuantizacion GGUF del modelo Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia Gemma con aproximadamente 30.700 millones de parametros (30.697.345.596 segun los pesos en safetensors), sobre el que se han aplicado tecnicas de "abliteration" y "uncensoring" para eliminar o reducir los mecanismos de rechazo y alineacion del modelo original. El autor de la cuantizacion no es el autor del modelo base: mradermacher actua como empaquetador de pesos en formato GGUF con cuantizaciones ponderadas (imatrix).

La relevancia de esta ficha es limitada y conviene ser transparente: el repositorio no incluye model card sustantiva, no declara licencia, no especifica idiomas ni pipeline, y no aporta resultados de benchmarks. La informacion disponible se reduce a metadatos del repo, el recuento de parametros y la lista de cuantizaciones generadas. Cualquier evaluacion de capacidades concretas seria especulativa.

Por tanto, esta ficha documenta lo que se puede verificar (estructura del repo, cuantizaciones, tamano, procedencia) y marca explicitamente como "no disponible" todo lo que no consta en la informacion proporcionada. No debe interpretarse como una recomendacion de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only de la familia Gemma, no confirmado en la informacion) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL (small), IQ4_XS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 11,9 GB); el modelo base referenciado se distribuye presumiblemente en safetensors |
| Repositorio base | master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated |
| Tag adicional | imatrix, conversational, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o similar. El nombre del modelo sugiere una base Gemma (familia de Google) de aproximadamente 31B parametros, modificada mediante "abliteration" (una tecnica de edicion de pesos orientada a suprimir direcciones de activacion asociadas al rechazo) y etiquetada como "uncensored". Sin embargo, la model card no documenta el proceso, y no hay paper, blog ni repositorio de referencia en la informacion proporcionada.

Lo unico verificable tecnicamente es el proceso de cuantizacion: mradermacher ha generado un conjunto amplio de cuantizaciones GGUF (desde IQ1_S hasta Q6_K) usando cuantizacion ponderada con imatrix, segun los metadatos del README (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`). Esto implica que los pesos se convirtieron desde formato Hugging Face (safetensors) a GGUF y se cuantizaron con una matriz de importancia, lo que suele mejorar la calidad en cuantizaciones agresivas (Q2, IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional: el tag `conversational` sugiere uso en dialogos multi-turno, aunque no se detalla el formato de plantilla ni el tokenizador.
- Razonamiento y codigo: no disponible; no hay evidencia en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Efecto del "uncensoring/abliteration": por construccion, se espera una reduccion de rechazos y filtros de seguridad, pero no hay evaluacion publicada que lo cuantifique.

## Casos de uso

Dada la ausencia de documentacion y benchmarks, los casos de uso deben plantearse como escenarios de evaluacion o experimentacion, no como despliegues en produccion sin validacion previa.

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el Gemma base, midiendo cambios en tasas de rechazo y en calidad general.
- Experimentacion con cuantizaciones extremas: el repo ofrece desde IQ1_S hasta Q6_K, lo que permite analizar la degradacion de calidad por nivel de cuantizacion en un modelo de ~30B, util para estudiar tecnicas imatrix.
- Despliegue local en hardware de consumo: las variantes Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~30B en GPUs con 24 GB o en configuraciones CPU+RAM, aunque con latencia alta; util para pruebas offline.
- Generacion creativa sin filtros: para prototipos de escritura o roleplay donde se busca menor tasa de rechazos, siempre con revision humana y cumplimiento legal.
- Evaluacion comparativa de derivados "uncensored": como punto de comparacion frente a otros derivados abliterated de la misma familia, midiendo coherencia, toxicidad y fidelidad al prompt.
- Base para fine-tuning posterior: los pesos GGUF no son ideales para fine-tuning, pero el modelo base en safetensors referenciado podria servir como punto de partida, previa verificacion de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, aproximada segun cuantizacion y ~30,7B parametros):
  - IQ1_S / IQ2_XXS: ~5-8 GB (calidad muy degradada, no recomendado para uso real).
  - Q3_K_M / IQ3_M: ~13-15 GB.
  - Q4_K_M: ~18-20 GB.
  - Q5_K_M: ~21-23 GB.
  - Q6_K: ~25-27 GB.
  - FP16 (no incluido en este repo GGUF): ~61 GB.
- GPU recomendadas: para Q4_K_M o superiores, RTX 3090/4090 (24 GB) o A100/H100; para cuantizaciones bajas, RTX 4080/4070 Ti (16 GB) o incluso 12 GB con IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o IQ3; en 12 GB solo con cuantizaciones muy agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (el tag `endpoints_compatible` sugiere soporte en endpoints de Hugging Face). vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles; dependen fuertemente del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF | ~30,7B | no disponible | no disponible | GGUF | Derivado abliterated, sin benchmarks |
| Gemma base (familia, ~27B/31B) | ~27-31B | no disponible | Gemma Terms of Use | safetensors | Modelo original, con alineacion |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Otro derivado abliterated empaquetado por el mismo autor |
| Derivados abliterated de Llama 3.1 8B / 70B | 8B / 70B | no disponible | Llama license | GGUF/safetensors | Alternativas de tamano distinto, misma practica de edicion |

La comparativa con Qwen3-30B-A3B es la mas cercana en tamano y en practica (abliteration + GGUF por mradermacher), pero no hay datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones; esto impide cualquier garantia de calidad.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; el modelo base parece derivar de Gemma, cuyos terminos podrian aplicar, pero no consta en la informacion.
- Riesgo elevado de alucinacion y de contenido inapropiado: la abliteration elimina filtros de seguridad, lo que aumenta la probabilidad de respuestas toxicas, incorrectas o daninas.
- Sin benchmarks: no se puede verificar que las capacidades del modelo base se conserven tras la edicion de pesos; la abliteration suele degradar ligeramente la coherencia.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Contexto no declarado: no se puede planificar su uso en tareas de contexto largo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Cuantizaciones muy bajas (IQ1_S, IQ2_XXS) probablemente inutilizables para tareas serias; solo utiles para experimentacion.
- Uso responsable: no desplegar en atencion al cliente, educacion o salud sin revision humana y sin cumplimiento normativo (RGPD, AI Act).
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene verificar la integridad del repo antes de confiar en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF
- Modelo base referenciado: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones del autor: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
- Otro derivado del autor (referencia comparativa): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
