# ggufvault/Olmo-3-1025-7B-GGUF

## Resumen

Olmo-3-1025-7B-GGUF es la distribucion cuantizada en formato GGUF del modelo base allenai/Olmo-3-1025-7B, publicada por el usuario ggufvault. El modelo original lo desarrolla el Allen Institute for AI (AI2) y forma parte de la familia Olmo 3, una linea de modelos abiertos que incluye datos de entrenamiento y recetas reproducibles. Este repositorio concreto ofrece los pesos convertidos con llama.cpp en cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 7.298.011.136 parametros (7,30B) y una ventana de contexto maxima de 65.536 tokens, segun los metadatos de la model card. Su arquitectura es `Olmo3ForCausalLM`, un transformer causal de tipo decoder-only. El interes practico de esta publicacion es que traslada un modelo de pesos abiertos con licencia Apache 2.0 a un formato que se ejecuta en GPU de consumo, sin necesidad de infraestructura de servidor, manteniendo una ventana de contexto de 64K que es notable para un modelo de 7B.

Los archivos se generaron mediante conversion K-Quant estatica con llama.cpp y calibracion sobre un corpus hibrido denominado `bartowski_v6`, que combina datos de chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo. El repositorio ocupa 24,7 GB en total y acumula 2.121 descargas desde su creacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatica); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Tamano del repositorio | 24,7 GB |
| Modelo base | allenai/Olmo-3-1025-7B |
| Dataset de entrenamiento (base) | allenai/dolma3_mix-6T-1025 |
| Libreria declarada | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es `Olmo3ForCausalLM`, un transformer causal de tipo decoder-only con 7,30B parametros totales. No hay informacion en la documentacion disponible que indique que sea un modelo Mixture-of-Experts (no se declara parametros activos), ni que use arquitecturas hibridas como SSM o attention lineal. La ventana de contexto declarada es de 65.536 tokens.

El entrenamiento del modelo base se asocia al dataset `allenai/dolma3_mix-6T-1025`, que por su nomenclatura corresponde a una mezcla de aproximadamente 6 billones (trillion) de tokens en el ecosistema Dolma de AI2. La model card del repositorio cuantizado no detalla la composicion del dataset, el numero exacto de tokens procesados ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La unica informacion sobre calibracion se refiere al proceso de cuantizacion, no al entrenamiento: los K-Quants se generaron usando el corpus `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multi-turno, function y tool calling, matematicas con cadena de pensamiento y fragmentos de codigo.

Como innovacion destacable del empaquetado, el repositorio separa las cuantizaciones K-Quant estaticas (este repo) de las cuantizaciones ponderadas con iMatrix (IQ4_NL, IQ4_XS, IQ3_M), disponibles en `ggufvault/Olmo-3-1025-7B-i1-GGUF`. No se documentan en la informacion disponible innovaciones de inferencia como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, con ventana de contexto de hasta 65.536 tokens.
- Codigo: los benchmarks heredados del modelo base incluyen HumanEval, MBPP, BigCodeBench, MultiPL HumanEval y MultiPL MBPP, lo que indica capacidad de generacion y resolucion de problemas de programacion.
- Matematicas: el modelo base reporta resultados en Olmo 3-Eval Math, GSM8K (usado tambien en calibracion) y DeepMind Math.
- Razonamiento de multiples pasos: los benchmarks incluyen BBH (BIG-Bench Hard) y LBPP, indicativos de tareas de razonamiento compuesto.
- Tool calling y function calling: el conjunto de calibracion de la cuantizacion incorpora datos de funcion y tool calling, y los tags del repositorio siguen la convencion de `endpoints_compatible`; no obstante, no se detalla en la informacion disponible un formato de plantilla de herramientas especifico para Olmo 3.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`. No se declaran otros idiomas soportados.
- Conocimiento de dominio cientifico y medico: los benchmarks del modelo base incluyen MedMCQA, MedQA, SciQ y MMLU STEM.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito (etiquetas think) en la documentacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: los archivos Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de consumo mediante Ollama o LM Studio, lo que resulta adecuado para desarrolladores que necesitan un asistente de texto sin enviar datos a servicios externos.
- Asistente de programacion en IDE: con soporte de generacion de codigo demostrado en HumanEval y MBPP en el modelo base y un peso Q6_K o Q8_0, el modelo puede integrarse en extensiones tipo Continue o similar para autocompletado y explicacion de codigo en local.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o articulos de investigacion de decenas de miles de palabras en una sola pasada.
- Pipelines de evaluacion y experimentacion con llama.cpp: al estar cuantizado con la cadena de herramientas de llama.cpp, es util para pruebas reproducibles de cuantizacion comparando calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre tareas de chat y codigo.
- Generacion aumentada por recuperacion (RAG) en entornos privados: el contexto de 64K permite inyectar varios fragmentos recuperados de una base documental interna junto con la pregunta, operando completamente en local con el backend de llama.cpp o Ollama.
- Educacion y formacion en IA abierta: al derivar de un modelo Olmo 3 de AI2 con licencia Apache 2.0 y dataset Dolma documentado, sirve como material didactico para estudiar el impacto de la cuantizacion en un modelo de pesos abiertos con trazabilidad de datos.
- Prototipado de agentes y tool calling: aunque no se detalla una plantilla de herramientas especifica, la calibracion incluye datos de function calling, por lo que el modelo puede emplearse en pruebas preliminares de agentes con llamadas a funciones en entornos controlados, validando el comportamiento antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base allenai/Olmo-3-1025-7B antes de la cuantizacion. No se han publicado en la informacion disponible resultados de benchmarks medidos sobre los archivos GGUF de este repositorio concreto.

| Modelo | Olmo 3-Eval Math | BigCodeBench | HumanEval | MBPP | ARC MC | MMLU STEM | MMLU Pro MC | BBH | LBPP |
|---|---|---|---|---|---|---|---|---|---|
| Marin-8B | 39,6 | 21,5 | 31,6 | 36,5 | 89,2 | 58,1 | 38,8 | 55,6 | 5,8 |
| Apertus-8B | 29,2 | 20,9 | 21,6 | 33,5 | 87,9 | 52,4 | 33,9 | 48,1 | 7,1 |
| OLMo 2-7B | 41,7 | 8,8 | 16,3 | 21,2 | 85,7 | 53,2 | 33,1 | 49,6 | 3,1 |
| Qwen3-8B | 67,2 | 42,5 | 71,7 | 66,2 | 95,4 | 76,7 | 50,3 | 76,5 | 25,7 |
| Nemotron MiniD 8B | 49,8 | 43,2 | 71,7 | 62,3 | 94,1 | 71,1 | 50,2 | 77,0 | 31,7 |
| Gemma-2-9B | 48,8 | 30,9 | 40,0 | 49,1 | 92,7 | 62,8 | 44,7 | 68,8 | 12,4 |
| Qwen-2.5-7B | 60,7 | 39,7 | 66,1 | 55,4 | 93,4 | 67,6 | 48,1 | 54,7 | 22,1 |
| Llama-3.1-8B | 36,9 | 30,7 | 40,4 | 12,1 | 86,4 | 55,7 | 33,8 | 69,0 | no disponible |

Nota: la tabla de la model card no incluye una fila con los resultados del propio Olmo-3-1025-7B en la informacion proporcionada, solo los modelos comparativos listados. Las cifras de OLMo 2-7B se incluyen como referencia de la generacion anterior de la familia. Otras metricas recogidas en la tabla original (DS 1000, MultiPL, CSQA, MedMCQA, MedQA, SciQ, SQuAD, DROP, CoQA, NaturalQs, Jeopardy, HellaSwag, Winogrande, Lambada, PIQA, SocialIQA) estan disponibles en la model card enlazada, pero se omiten aqui por extension.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de archivo por cuantizacion y la ventana de contexto):
  - Q8_0: en torno a 8 GB de VRAM para los pesos, mas overhead de contexto.
  - Q6_K: en torno a 6-6,5 GB de VRAM.
  - Q5_K_M: en torno a 5-5,5 GB de VRAM.
  - Q4_K_M: en torno a 4,5-5 GB de VRAM.
  - Con ventana de contexto de 64K completa, la cache KV anade varios GB adicionales; en GPU de consumo conviene reducir la longitud de contexto o usar offload parcial a CPU.
- GPU compatibles y recomendadas:
  - Consumer GPU: RTX 4090 (24 GB) ejecuta cualquier cuantizacion con margen y contexto largo; RTX 4080/4070 Ti (16 GB) ejecutan Q8_0 con contexto amplio; RTX 3060 (12 GB) y RTX 4060 Ti (16 GB) ejecutan Q5_K_M y Q4_K_M sin problemas.
  - GPU de datacenter: A100 40/80 GB y H100 son sobredimensionadas para un 7B, pero permiten batching alto y contexto completo.
  - Tambien es viable en Apple Silicon (M-series con memoria unificada) y en CPU con llama.cpp, a menor velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card). El repositorio esta marcado como `endpoints_compatible`. vLLM y TGI no se mencionan en la informacion disponible para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran de la cuantizacion, la GPU y la implementacion runtime.

## Comparativa con modelos similares

Comparativa con alternativas de tamano equivalente (7-9B) segun los datos de la model card del modelo base y las caracteristicas de los repositorios:

| Aspecto | Olmo-3-1025-7B (base de este GGUF) | Qwen3-8B | Llama-3.1-8B | Gemma-2-9B |
|---|---|---|---|---|
| Parametros | 7,30B | 8B | 8B | 9B |
| Contexto | 65.536 tokens | no disponible en la info | no disponible en la info | no disponible en la info |
| HumanEval | (base no listado) | 71,7 | 40,4 | 40,0 |
| BigCodeBench | (base no listado) | 42,5 | 30,7 | 30,9 |
| MMLU STEM | (base no listado) | 76,7 | 55,7 | 62,8 |
| BBH | (base no listado) | 76,5 | 69,0 | 68,8 |
| Licencia | apache-2.0 | no disponible en la info | no disponible en la info | no disponible en la info |
| Disponibilidad GGUF | si (este repositorio) | no disponible en la info | no disponible en la info | no disponible en la info |

Segun las cifras de la model card, Qwen3-8B y Nemotron MiniD 8B superan ampliamente al resto de modelos comparados en practicamente todas las metricas de codigo, matematicas y razonamiento. OLMo 2-7B, generacion anterior de esta familia, obtiene los resultados mas bajos en codigo (HumanEval 16,3; MBPP 21,2). No hay datos de Olmo-3-1025-7B en la tabla comparativa, por lo que no es posible situar numericamente a este modelo frente a sus competidores con la informacion disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles. El rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior al del ingles.
- Alucinacion: no hay documentacion en la informacion disponible sobre tasas de alucinacion, calibracion de incertidumbre ni mitigaciones aplicadas (RLHF/DPO no documentados). En tareas factuales debe validarse la salida.
- Sesgos: no se documentan analisis de sesgos en la model card disponible. Al derivarse del corpus Dolma3, el modelo puede reflejar sesgos de datos web a gran escala.
- Licencia: Apache 2.0, permisiva para uso comercial, modificacion y redistribucion con atribucion. No se indican restricciones adicionales.
- Cuantizacion: los modelos GGUF introducen perdida de calidad frente al modelo en precision completa, mayor en Q4_K_M que en Q8_0. No se han publicado evaluaciones del impacto de la cuantizacion especifica de este repositorio.
- Tool calling: aunque el corpus de calibracion incluye datos de function calling, no se documenta una plantilla de herramientas oficial para este modelo, por lo que el comportamiento en agentes puede requerir ajuste.
- Repositorio de terceros: la cuantizacion la realiza ggufvault, no AI2, y no hay garantia de equivalencia exacta con el modelo base.
- Contexto largo: el uso de la ventana completa de 64K incrementa de forma notable la memoria de la cache KV, lo que puede hacer inviable el despliegue con esa longitud en GPU de consumo baja.
- Sin datos de benchmarks del modelo cuantizado ni resultados del propio Olmo-3-1025-7B en la tabla comparativa disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento del modelo base: allenai/dolma3_mix-6T-1025 (referenciado en los metadatos del repositorio)
- Calibracion: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (referenciados en la model card)
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
